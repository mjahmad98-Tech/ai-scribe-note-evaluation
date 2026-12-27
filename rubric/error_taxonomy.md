# Error taxonomy and severity scale (DRAFT — owner to refine)

Each error is logged as one row in `annotation/errors_human.csv`. Use the code in the first column exactly.

## Error types

| Code | Error type | Definition | Example |
|---|---|---|---|
| OM_CRIT | Omission – critical | Clinically important information in the conversation is missing from the note | New medication, abnormal lab, red-flag symptom or follow-up plan missing |
| OM_MINOR | Omission – minor | Less important information is missing | Hobby or minor social detail missing |
| HALLUC | Hallucination | Note contains information not present in the conversation | Exam finding or lab value never mentioned |
| NEGATION | Negation error | Presence/absence reversed | "Denies chest pain" recorded as "reports chest pain" |
| LATERALITY | Laterality / anatomy | Wrong side or body site | Left knee recorded as right knee |
| MED_DOSE | Medication / dose | Wrong drug, dose, route or frequency | Lisinopril 20 mg recorded as 10 mg |
| ATTRIB | Wrong attribution | Statement assigned to the wrong speaker or section | Patient's report written as a clinician exam finding |
| DX_UNSUP | Unsupported diagnosis | Diagnosis in Assessment not supported by the conversation | "Type 2 diabetes with neuropathy" when neuropathy never discussed |
| PLAN | Plan error | Order, referral or follow-up missing, wrong or invented | Follow-up "in 6 months" when clinician said 3 months |
| OTHER | Other | Any other factual or structural error (explain in comment) | — |

## Severity scale

| Level | Meaning |
|---|---|
| 0 | No clinical or billing impact (cosmetic) |
| 1 | Minor; unlikely to change care or coding |
| 2 | Could affect care decisions, coding or billing |
| 3 | Could cause patient harm if acted on |

## Overall note quality (one score per note, in `notes_reviewed.csv`)

1 = unusable · 2 = needs major edits · 3 = needs moderate edits · 4 = minor edits · 5 = ready to sign

## Reviewing rules
- Compare the AI note against the **transcript** first; use the reference note only as a guide.
- Log each distinct error once; quote the exact AI-note text and the transcript evidence.
- Transcripts have known speaker-tag errors from speech recognition; judge by context.
