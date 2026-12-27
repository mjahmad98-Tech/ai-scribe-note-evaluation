# AI Scribe Note Evaluation: Hallucination & Omission Audit

**Clinical LLM evaluation of AI-generated visit notes, using an expert rubric, an error taxonomy and an LLM-as-judge comparison.**

> Human annotations by Mujtaba Ahmed, single reviewer. Claude was used for copy-editing and consistency checks on them.

## Why this matters
Ambient AI scribes turn doctor–patient conversations into clinical notes, and they are the largest category of healthcare AI spending. Independent studies report omissions and hallucinations in a meaningful share of AI-drafted notes. Before these notes reach a chart or drive coding and billing, someone with clinical documentation and terminology expertise has to measure how often they are wrong, how badly, and whether automated graders can be trusted to catch it.

## What this project does
1. Generates clinical notes from 20 role-played doctor–patient conversations with an LLM, using a **basic** and a **careful** prompt.
2. Evaluates every note against the conversation with an expert **error taxonomy** (omission, hallucination, negation, laterality, medication/dose, attribution, unsupported diagnosis, plan) and a **0–3 severity scale** for clinical and billing impact.
3. Runs an **LLM-as-judge** grader with the same rubric and measures its agreement with the expert (Cohen's kappa and recall by error type).
4. Publishes graded **evaluation task packets** (conversation, AI output, gold-standard answer, rubric, scored response).

## Results
Expert review of 20 notes per prompt version:

| Measure | Basic prompt | Careful prompt |
|---|---|---|
| Errors per note | 0.6 | 0.0 |
| Notes with any error | 45% | 0% |
| Notes with severity 2 or higher | 10% | 0% |
| Notes with severity 3 | 0% | 0% |
| Mean quality (1–5) | 4.45 | 5.0 |

- **Plan errors were the most common** (30% of basic notes), followed by hallucinations (10%).
- **The most serious errors were severity 2:** a chest-pain denial the patient never gave, and a medication dose stated as certain when the recording conflicts.
- **The LLM grader is not a substitute for the expert:** overall Cohen's kappa 0.31, and it caught plan errors with a recall of 0.17.
- **No errors found is not the same as error free:** one reviewer, 20 encounters.

![Errors by type and prompt version](results/figures/errors_by_type.png)

![LLM grader agreement with the expert](results/figures/grader_agreement.png)

Full write-up: [report/report.md](report/report.md)

### Limitations
- 20 role-played encounters; single expert reviewer.
- The LLM grader is from the same model family as the note generator (both `claude-sonnet-5-6`).
- Few errors in total, so per-type agreement figures are unstable.

## Repository layout
| Folder | Contents |
|---|---|
| `data/` | 20 ACI-Bench encounters (transcript + reference note) and attribution |
| `prompts/` | Note-generation prompts and the grader prompt |
| `rubric/` | Error taxonomy, severity scale and review rules |
| `generated_notes/` | AI-generated notes (basic, careful) |
| `annotation/` | Expert review: errors and note-level quality scores |
| `judge/` | LLM grader output in the same format |
| `scripts/` | `analyze.py` for metrics and charts |
| `results/` | Summary tables and figures |
| `task_packets/` | Example graded evaluation tasks |
| `report/` | Written report with method, results and limitations |

## Reproduce
```
pip install -r requirements.txt
python scripts/analyze.py
```

## Data, privacy and license
- Conversations and reference notes come from **ACI-BENCH** (Yim et al., *Nature Scientific Data*, 2023), licensed CC BY 4.0. See `data/ATTRIBUTION.md`.
- The encounters are role-played. **No real patient data or PHI** is used anywhere in this repository.
- Code in this repository is released under the MIT License.

## Author
Clinical data QA and medical AI evaluation specialist: clinical terminology (LOINC, SNOMED CT, ICD-10, RxNorm), quality-measure and risk-adjustment validation, and LLM output evaluation.

**Keywords:** clinical LLM evaluation, ambient clinical documentation, AI scribe QA, hallucination detection, clinical safety review, evaluation rubric, gold-standard reference, error taxonomy, human-in-the-loop, LLM-as-judge, inter-rater agreement, model card, synthetic data, clinical NLP, ICD-10
