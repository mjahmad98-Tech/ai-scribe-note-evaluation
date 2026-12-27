# Project: AI Scribe Note Evaluation (Hallucination & Omission Audit)

You are helping a clinical data QA specialist build a public portfolio project. The owner is the human reviewer; you do the file handling, note generation, scripting and charts. Never make clinical judgments on the owner's behalf in `annotation/` — that folder holds the owner's human reviewer labels only.

## Goal
Measure how accurately an LLM writes clinical visit notes from doctor–patient conversations, using a rubric designed by the human reviewer and error taxonomy, then compare an LLM grader against the human reviewer.

## Data rules (important)
- Source: ACI-Bench (Yim et al., 2023, *Nature Scientific Data*), CC BY 4.0. Conversations are role-played, not real patients. Keep `data/ATTRIBUTION.md` intact and credit the paper in every public output.
- 20 encounters are in `data/encounters/` as `<ID>_transcript.txt` and `<ID>_reference_note.txt`. The list is `data/selected_encounters.csv`.
- Never add real patient data, MIMIC, n2c2, CPT code descriptions, X12 CARC text or HEDIS specification text to this repo.

## Workflow (slash commands in .claude/commands)
1. `/generate-notes basic` and `/generate-notes careful` — write one note per encounter into `generated_notes/<version>/<ID>.md` using `prompts/note_<version>.md`. Use ONLY the transcript, never the reference note.
2. Owner reviews notes and fills `annotation/notes_reviewed.csv` and `annotation/errors_human.csv` (see `rubric/`).
3. `/judge-notes` — score every generated note with `prompts/judge.md`, writing `judge/errors_judge.csv` and `judge/notes_judged.csv` in the same format as the human files.
4. `/analyze` — run `python scripts/analyze.py` to produce `results/summary.md`, `results/*.csv` and `results/figures/*.png`.
5. `/task-packets` — build 5 example packets in `task_packets/` from human-annotated notes.
6. Owner writes `report/report.md` from `report/report_template.md`; README is updated with headline numbers.

## Conventions
- Encounter IDs look like `D2N001`. Versions are `basic` and `careful`.
- Error types and severity codes must exactly match `rubric/error_taxonomy.md`.
- CSVs use UTF-8, comma-separated, header row as in the templates. Do not change column names.
- Keep scripts simple, commented, and runnable with `pip install -r requirements.txt`.
