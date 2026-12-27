# AI Scribe Note Evaluation: Hallucination & Omission Audit

**Human annotations by Mujtaba Ahmed, single reviewer. Claude was used for copy-editing and consistency checks on them.**

## 1. Summary
LLM-written visit notes from 20 role-played encounters were reviewed against the conversations, using a basic and a careful prompt. With the basic prompt, 45% of notes had at least one error (0.6 errors per note) and 10% had an error of severity 2 or higher; with the careful prompt, the human reviewer found no errors. The most serious errors were severity 2: a denial of chest pain that the patient never gave, and a medication dose recorded as certain when the recording conflicts. An LLM grader agreed only weakly with the human reviewer (overall kappa 0.31), so it should not replace human review.

## 2. Intended use of the system evaluated
Drafting outpatient visit notes from recorded doctor–patient conversations, for clinician review before signing.

## 3. Data
20 role-played encounters from ACI-Bench (CC BY 4.0; Yim et al., 2023). The mix covers chronic disease follow-up (heart failure, diabetes, hypertension, asthma, depression), acute complaints (chest pain, shortness of breath, headache, tick bite), oncology (lung cancer), musculoskeletal (back pain) and others (gastrointestinal, liver, urology, wound care, anemia). No real patient data.

## 4. Method
- **Note generation:** `claude-sonnet-5-6`, 2026-12-27, two prompt versions. *Basic* asks for a note with set sections. *Careful* adds rules: only stated information, exact negation and laterality, doses or "dose not stated", correct attribution, a complete plan, and "[unclear in recording]" instead of guessing. Each set was written in one session (`report/generation_log.md`).
- **Human review:** error taxonomy, 0–3 severity scale and review rules in `rubric/error_taxonomy.md`; 1–5 quality score per note.
- **LLM grader:** `claude-sonnet-5-6`, 2026-12-28, same rubric (`prompts/judge.md`). Grading was finished and saved before the human reviewer's files were opened. All notes were graded in one session, with the two versions of each encounter read together.
- **Agreement:** for each note and error type, whether the human reviewer and grader each flagged it; reported as Cohen's kappa and grader recall.

## 5. Results

### Human review by prompt version
| Measure | Basic | Careful |
|---|---|---|
| Notes reviewed | 20 | 20 |
| Mean quality (1–5) | 4.45 | 5.0 |
| Errors (total) | 12 | 0 |
| Errors per note | 0.6 | 0.0 |
| Notes with any error | 45% | 0% |
| Notes with severity 2 or higher | 10% | 0% |
| Notes with severity 3 | 0% | 0% |

### Basic prompt, by error type
| Error type | Errors | % of notes |
|---|---|---|
| Plan error | 6 | 30% |
| Hallucination | 4 | 10% |
| Medication/dose | 1 | 5% |
| Other | 1 | 5% |

The human reviewer logged no omission, negation, laterality, attribution or unsupported-diagnosis errors.

![Errors by type](../results/figures/errors_by_type.png)

![Severity by version](../results/figures/severity_by_version.png)

### LLM grader vs human reviewer
40 notes compared. Overall kappa 0.31. Mean absolute difference in quality score 0.3.

| Error type | Notes flagged by human reviewer | Notes flagged by grader | Both | Grader recall | Kappa |
|---|---|---|---|---|---|
| Plan error | 6 | 1 | 1 | 0.17 | 0.25 |
| Hallucination | 2 | 1 | 1 | 0.5 | 0.66 |
| Medication/dose | 1 | 1 | 1 | 1.0 | 1.0 |
| Other | 1 | 1 | 1 | 1.0 | 1.0 |
| Omission (minor) | 0 | 8 | 0 | n/a | 0.0 |
| Omission (critical) | 0 | 1 | 0 | n/a | 0.0 |
| Wrong attribution | 0 | 1 | 0 | n/a | 0.0 |

![Grader agreement](../results/figures/grader_agreement.png)

## 6. Top 5 error examples
All are from basic-prompt notes. Wording of the judgments follows the human reviewer's comments in `annotation/errors_human.csv`.

1. **D2N012, HALLUC, severity 2.** Note: "Denies chest pain." Conversation: asked about chest pain, shortness of breath and belly pain, the patient answered "shortness of breath . no belly pain though". *Why it matters:* a definite denial that was never given could affect later clinical interpretation.
2. **D2N073, MED_DOSE, severity 2.** Note: "ferrous sulfate 25 mg twice daily". Conversation: the patient says 25 mg, but the clinician's closing summary is garbled and appears to say 325 mg. *Why it matters:* a possible dose discrepancy is presented as settled; it needs checking before signing.
3. **D2N028, PLAN, severity 1.** Note: "Liver ultrasound, ideally within two weeks." Conversation: "if your blood work looks good , then we can always cancel that". *Why it matters:* losing the condition could lead to an unnecessary test.
4. **D2N011, PLAN, severity 1.** The echocardiogram's low pumping function is in Results, but the clinician's "we'll have to look into that" is not in the plan. *Why it matters:* the follow-up intention is not visible where the next reader looks for it; the catheterization and carvedilol orders are present.
5. **D2N012, HALLUC, severity 1.** Note: "Denies fever or chills." Conversation: the patient answered only about lightheadedness and dizziness. *Why it matters:* unanswered questions are recorded as negative findings.

## 7. What the careful prompt fixed and what it did not
The human reviewer found 12 errors in basic notes and none in careful notes, including no unstated denials and no dropped plan conditions of the kind listed above.

This does not show that careful-prompt notes are error free. It means one reviewer found no errors in 20 notes. The careful prompt did not resolve ambiguity in the source: in D2N073 it kept the patient-reported 25 mg and flagged the conflicting summary, and the human reviewer noted that the dose still has to be confirmed at signing. The LLM grader also flagged minor omissions in some careful notes that the human reviewer did not count.

## 8. Can an LLM grader replace human review?
No, not on this evidence.

- **Where it agreed:** the medication dose and the uncertain liver-enzyme value (recall 1.0 for both types, one note each).
- **Where it missed:** plan errors (recall 0.17) and one of the two notes with a hallucination (recall 0.5).
- **Why the numbers diverge:** some disagreements are about coding rather than detection. For example, the grader coded the missing foot-swelling advice in D2N021 as a minor omission and the human reviewer coded it as a plan error. Others are real misses, such as the omitted food-and-BP log instruction in D2N035.
- **Extra flags:** the grader flagged minor omissions in 8 notes where the human reviewer logged none. These have not been adjudicated, so they may be false positives or items the human reviewer judged immaterial.

Human-in-the-loop checkpoints: a clinician reads every note before signing; a human reviewer audits a sample of grader output, including notes the grader passed; every medication dose and every "denies" statement is checked against the conversation.

## 9. Limitations
- Small sample: 20 role-played encounters, two prompt versions.
- The LLM grader is from the same model family as the note generator (here the same model, `claude-sonnet-5-6`), so they may share blind spots.
- Single human reviewer; no inter-rater agreement between humans. Claude was used for copy-editing and consistency checks on the annotations, so they are not fully independent of the model family being evaluated.
- The reviewer is not a physician.
- Very few errors: several per-type kappa and recall values rest on one or two notes and are unstable.
- The grader was not blind to prompt version.
- Conversations are role-played, and transcripts contain speech-recognition and speaker-tag errors.
- One note-generation model. Results may not carry over to other models or to real clinical audio.

## 10. Recommendations for teams deploying AI scribes
- **Prompting:** require stated-information-only notes, explicit "not stated" for missing doses, and a flag for unclear audio.
- **Pre-deployment checks:** compare notes with the conversation, not only with a reference note, and have clinicians set the severity scale.
- **High-risk sections to audit:** review of systems (denials), medications and doses, and the plan (conditions, safety-net advice). Test laterality and negation deliberately; this sample produced no such errors, which is not evidence they cannot occur.
- **Ongoing monitoring:** sample signed notes on a schedule, track errors by type and severity, and re-measure grader agreement whenever the model or prompt changes.

## Credits
ACI-BENCH: Yim W, Fu Y, Ben Abacha A, Snider N, Lin T, Yetisgen M. *ACI-BENCH: a Novel Ambient Clinical Intelligence Dataset for Benchmarking Automatic Visit Note Generation.* Nature Scientific Data, 2023. CC BY 4.0.
