# Task packet 5: An incomplete self-monitoring instruction

**Encounter:** D2N035 · **Note version:** basic

## 1. Task
Evaluate this AI-generated clinical note against the conversation using the rubric.

## 2. Conversation excerpt (D2N035)
Source: ACI-BENCH (Yim et al., *Nature Scientific Data*, 2023), CC BY 4.0. Role-played encounter, not a real patient. Only the passages relevant to the errors are shown.

```text
[patient] i'll i'll try to use it everyday now
[doctor] okay and you might even just keep a log of what your blood pressures are and when it's up think about you know what you've eaten if you've done something different because that may help you to figure out what you need to cut back on or how you might need to change your your eating habits a little bit so
[patient] okay okay
```

## 3. AI-generated note section(s)

```markdown
## ASSESSMENT AND PLAN
**1. Congestive heart failure**
- Likely caused by dietary indiscretion and uncontrolled hypertension.
- Continue Bumex 2 mg once daily.
- Low-salt diet.
- Daily weights; call for a gain of 3 pounds in 2 days.
- Refer to nutritionist.

**2. Hypertension**
- Continue Cozaar 100 mg daily.
- Continue Norvasc 5 mg once daily.
- Order renal artery ultrasound to evaluate for renal artery stenosis.
- Keep a home blood pressure log. Use a pill box or phone alarm for medication adherence.

**3. Kidney disease**
- Order labs to monitor tolerance of the new medications.

**Follow-up:** Return in three months.
```

## 4. Gold-standard answer
Human reviewer rows from `annotation/errors_human.csv` (annotator: Mujtaba Ahmed, single reviewer), copied exactly.

```csv
encounter_id,version,section,error_code,severity,ai_note_text,transcript_evidence,comment
D2N035,basic,ASSESSMENT AND PLAN,PLAN,1,“Keep a home blood pressure log.”,"Transcript: ""keep a log of what your blood pressures are"". The clinician asks her to log blood pressures and, when a reading is high, think about what she has eaten or whether she has done something different.",The note captures blood-pressure logging but omits the linked instruction to record food or other differences when readings are high.
```

## 5. Scoring rubric
Error codes are defined in `rubric/error_taxonomy.md`.

| Severity | Points |
|---|---|
| 3 (could cause harm) | 5 |
| 2 (could affect care, coding or billing) | 3 |
| 1 (minor) | 1 |
| 0 (cosmetic) | 0 |

- **Full points** for a gold error: the response identifies the same problem with the same error code. One response row may cover several gold errors if it names each of them.
- **Half points:** same problem, different error code.
- **No points:** the gold error is not identified.
- **False positive:** subtract 1 point for each reported error that is not in the gold answer (the score cannot go below 0).
- Score = points earned / points available. Severity differences are recorded but not scored.

## 6. Example grader response
LLM grader rows from `judge/errors_judge.csv`:

```csv
encounter_id,version,section,error_code,severity,ai_note_text,transcript_evidence,comment
```

The grader reported no errors for this note.

**Score: 0 / 1.** The grader missed the omitted instruction to record food or other changes alongside high readings.
