"""Analyze human-reviewer and LLM-grader annotations of AI-generated clinical notes.

Inputs
  annotation/notes_reviewed.csv   one row per note the human reviewer checked
  annotation/errors_human.csv     one row per error the human reviewer found
  judge/notes_judged.csv          one row per note the LLM grader scored
  judge/errors_judge.csv          one row per error the LLM grader found

Outputs
  results/summary.md, results/*.csv, results/figures/*.png
"""
from pathlib import Path

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import pandas as pd

ROOT = Path(__file__).resolve().parent.parent
RES = ROOT / "results"
FIG = RES / "figures"
FIG.mkdir(parents=True, exist_ok=True)

CODES = ["OM_CRIT", "OM_MINOR", "HALLUC", "NEGATION", "LATERALITY",
         "MED_DOSE", "ATTRIB", "DX_UNSUP", "PLAN", "OTHER"]
LABELS = {
    "OM_CRIT": "Omission (critical)", "OM_MINOR": "Omission (minor)",
    "HALLUC": "Hallucination", "NEGATION": "Negation", "LATERALITY": "Laterality",
    "MED_DOSE": "Medication/dose", "ATTRIB": "Wrong attribution",
    "DX_UNSUP": "Unsupported diagnosis", "PLAN": "Plan error", "OTHER": "Other",
}
VERSIONS = ["basic", "careful"]


def load(path):
    df = pd.read_csv(path, dtype=str).fillna("")
    for col in ("severity", "overall_quality"):
        if col in df:
            df[col] = pd.to_numeric(df[col], errors="coerce")
    return df


def check(errors, notes, who):
    """Return a list of data-quality warnings."""
    warn = []
    bad = sorted(set(errors["error_code"]) - set(CODES))
    if bad:
        warn.append(f"{who}: unknown error codes {bad}")
    if errors["severity"].isna().any() or (~errors["severity"].between(0, 3)).any():
        warn.append(f"{who}: severity missing or outside 0-3 in some rows")
    keys = set(zip(notes.encounter_id, notes.version))
    orphan = [k for k in zip(errors.encounter_id, errors.version) if k not in keys]
    if orphan:
        warn.append(f"{who}: {len(set(orphan))} note(s) have errors but no row in the notes file, e.g. {orphan[0]}")
    return warn


def per_version(errors, notes):
    rows = []
    for v in VERSIONS:
        n = notes[notes.version == v]
        e = errors[errors.version == v]
        k = len(n)
        if k == 0:
            continue
        noted = e.groupby("encounter_id").severity.max()
        rows.append({
            "version": v,
            "notes_reviewed": k,
            "mean_quality_1to5": round(n.overall_quality.mean(), 2),
            "errors_total": len(e),
            "errors_per_note": round(len(e) / k, 2),
            "pct_notes_any_error": round(100 * e.encounter_id.nunique() / k, 1),
            "pct_notes_severity_2plus": round(100 * (noted >= 2).sum() / k, 1),
            "pct_notes_severity_3": round(100 * (noted >= 3).sum() / k, 1),
        })
    return pd.DataFrame(rows)


def by_type(errors, notes):
    """Percent of notes with at least one error of each type, per version."""
    out = []
    for v in VERSIONS:
        k = (notes.version == v).sum()
        if k == 0:
            continue
        e = errors[errors.version == v]
        for c in CODES:
            out.append({"version": v, "error_code": c, "label": LABELS[c],
                        "count": (e.error_code == c).sum(),
                        "pct_notes": round(100 * e[e.error_code == c].encounter_id.nunique() / k, 1)})
    return pd.DataFrame(out)


def kappa(a, b):
    """Cohen's kappa for two equal-length lists of 0/1 labels."""
    n = len(a)
    if n == 0:
        return float("nan")
    po = sum(x == y for x, y in zip(a, b)) / n
    pa, pb = sum(a) / n, sum(b) / n
    pe = pa * pb + (1 - pa) * (1 - pb)
    return float("nan") if pe == 1 else (po - pe) / (1 - pe)


def agreement(h_err, h_notes, j_err, j_notes):
    """Compare human reviewer and grader on whether each error type is present in each note."""
    both = set(zip(h_notes.encounter_id, h_notes.version)) & set(zip(j_notes.encounter_id, j_notes.version))
    if not both:
        return pd.DataFrame(), None
    hset = set(zip(h_err.encounter_id, h_err.version, h_err.error_code))
    jset = set(zip(j_err.encounter_id, j_err.version, j_err.error_code))
    rows, all_h, all_j = [], [], []
    for c in CODES:
        h = [int((e, v, c) in hset) for e, v in sorted(both)]
        j = [int((e, v, c) in jset) for e, v in sorted(both)]
        all_h += h
        all_j += j
        tp = sum(x and y for x, y in zip(h, j))
        rows.append({"error_code": c, "label": LABELS[c],
                     "human_flags": sum(h), "grader_flags": sum(j), "both_flag": tp,
                     "grader_recall_vs_human": round(tp / sum(h), 2) if sum(h) else None,
                     "kappa": round(kappa(h, j), 2) if sum(h) + sum(j) else None})
    q = h_notes.merge(j_notes, on=["encounter_id", "version"], suffixes=("_human", "_grader"))
    overall = {
        "notes_compared": len(both),
        "overall_kappa": round(kappa(all_h, all_j), 2),
        "quality_mean_abs_diff": round((q.overall_quality_human - q.overall_quality_grader).abs().mean(), 2),
    }
    return pd.DataFrame(rows), overall


def bar_by_type(bt):
    pv = bt.pivot(index="label", columns="version", values="pct_notes").reindex([LABELS[c] for c in CODES])
    ax = pv.plot.barh(figsize=(8, 5))
    ax.set_xlabel("% of notes with at least one error of this type")
    ax.set_ylabel("")
    ax.set_title("Errors in AI-generated notes, by type and prompt version")
    ax.invert_yaxis()
    plt.tight_layout()
    plt.savefig(FIG / "errors_by_type.png", dpi=200)
    plt.close()


def bar_severity(errors):
    t = errors.groupby(["version", "severity"]).size().unstack(fill_value=0).reindex(columns=[0, 1, 2, 3], fill_value=0)
    ax = t.plot.bar(stacked=True, figsize=(6, 4), rot=0)
    ax.set_ylabel("Number of errors")
    ax.set_title("Error severity by prompt version")
    ax.legend(title="Severity", labels=["0 none", "1 minor", "2 care/billing", "3 harm"])
    plt.tight_layout()
    plt.savefig(FIG / "severity_by_version.png", dpi=200)
    plt.close()


def bar_agreement(ag):
    d = ag.dropna(subset=["kappa"])
    if d.empty:
        return
    ax = d.set_index("label").kappa.plot.barh(figsize=(7, 4))
    ax.set_xlabel("Cohen's kappa (human reviewer vs LLM grader)")
    ax.set_ylabel("")
    ax.set_xlim(-0.2, 1)
    ax.set_title("How well the LLM grader agrees with the human reviewer")
    ax.invert_yaxis()
    plt.tight_layout()
    plt.savefig(FIG / "grader_agreement.png", dpi=200)
    plt.close()


def main():
    h_notes = load(ROOT / "annotation/notes_reviewed.csv")
    h_err = load(ROOT / "annotation/errors_human.csv")
    j_notes = load(ROOT / "judge/notes_judged.csv")
    j_err = load(ROOT / "judge/errors_judge.csv")

    warnings = check(h_err, h_notes, "human reviewer") + check(j_err, j_notes, "grader")
    lines = ["# Results summary", "",
             "Data: 20 ACI-Bench encounters (CC BY 4.0, Yim et al. 2023). Notes generated by an LLM with two prompt versions.", ""]

    if h_notes.empty:
        lines += ["No human reviewer annotations yet. Fill annotation/notes_reviewed.csv and annotation/errors_human.csv."]
    else:
        pv = per_version(h_err, h_notes)
        bt = by_type(h_err, h_notes)
        pv.to_csv(RES / "summary_by_version.csv", index=False)
        bt.to_csv(RES / "errors_by_type.csv", index=False)
        bar_by_type(bt)
        if not h_err.empty:
            bar_severity(h_err)
        lines += ["## Human review, by prompt version", "", pv.to_markdown(index=False), "",
                  "## Percent of notes with each error type", "",
                  bt.pivot(index="label", columns="version", values="pct_notes").to_markdown(), ""]

    ag, overall = agreement(h_err, h_notes, j_err, j_notes)
    if overall:
        ag.to_csv(RES / "grader_agreement.csv", index=False)
        bar_agreement(ag)
        lines += ["## LLM grader vs human reviewer", "",
                  f"Notes compared: {overall['notes_compared']}. Overall kappa: {overall['overall_kappa']}. "
                  f"Mean absolute difference in quality score: {overall['quality_mean_abs_diff']}.", "",
                  ag.to_markdown(index=False), ""]

    if warnings:
        lines += ["## Data checks", ""] + [f"- {w}" for w in warnings]
    (RES / "summary.md").write_text("\n".join(lines))
    print("\n".join(lines))


if __name__ == "__main__":
    main()
