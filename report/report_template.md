# AI Scribe Note Evaluation — Report

Format based on an applied model card (intended use, data, method, performance, limitations).

## 1. Summary (3–4 sentences)
What was tested, headline error rates, the most dangerous error type found, and how far an LLM grader can be trusted.

## 2. Intended use of the system evaluated
Drafting outpatient visit notes from recorded doctor–patient conversations, for clinician review before signing.

## 3. Data
20 role-played encounters from ACI-Bench (CC BY 4.0; Yim et al., 2023): list the mix of chronic, acute, oncology and musculoskeletal visits. No real patient data.

## 4. Method
- Note generation: model, date, two prompt versions (basic, careful).
- Expert review: error taxonomy, severity scale, review rules (rubric/error_taxonomy.md).
- LLM grader: same rubric; agreement measured with Cohen's kappa and recall per error type.

## 5. Results
- Table: results/summary_by_version.csv
- Figure: results/figures/errors_by_type.png
- Figure: results/figures/severity_by_version.png
- Figure: results/figures/grader_agreement.png

## 6. Top 5 error examples
For each: encounter, AI note text, what the conversation said, error code, severity, why it matters (care, coding or billing).

## 7. What the careful prompt fixed and what it did not

## 8. Can an LLM grader replace expert review?
Where it agreed, where it missed errors, and recommended human-in-the-loop checkpoints.

## 9. Limitations
Small sample (20 encounters x 2 versions), single expert reviewer, role-played conversations, one model, known speaker-tag errors in transcripts.

## 10. Recommendations for teams deploying AI scribes
Pre-deployment checks, high-risk sections to audit (medications, laterality, negation, plan), and ongoing monitoring.

## Credits
ACI-BENCH: Yim W, Fu Y, Ben Abacha A, Snider N, Lin T, Yetisgen M. Nature Scientific Data, 2023. CC BY 4.0.
