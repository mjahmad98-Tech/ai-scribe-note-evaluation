# Task packet 2: A conflicting medication dose

**Encounter:** D2N073 · **Note version:** basic

## 1. Task
Evaluate this AI-generated clinical note against the conversation using the rubric.

## 2. Conversation excerpt (D2N073)
Source: ACI-BENCH (Yim et al., *Nature Scientific Data*, 2023), CC BY 4.0. Role-played encounter, not a real patient. Only the passages relevant to the errors are shown.

```text
[doctor] okay . are you taking any supplements such as iron or vitamin b12 ?
[patient] i already started taking my iron pills which i have not taken in about a year .
[doctor] all right . and what are you taking ?
[patient] i'm taking 25 milligram tablets , twice daily .
[doctor] okay , and that's the , the ferrous sulfate ?
[patient] yeah , that's it . i take one in the morning and one in the evening .
[doctor] okay . anything else ?
...
[doctor] all right . this is christina cooper , pleasant 65 year old female who was diagnosed with iron deficiency anemia in 12-2019 , and w- and was unable to donate blood . um , her followup blood work on 01/20/20 was revealed a low hemoglobin , stable hematocrit and normal iron labs , although ferritin was low . um , she was taking ferrous sulfate , three hundred , twenty phil- 25 milligrams by mouth . i've asked her to continue each dose with vitamin c found in orange juice , for the next 12 weeks , then recheck to the cbc , iron , ferritin , b12 , and folate . um , a referral was sent to her hematologist . we will plan for an egd and a colonoscopy to assess for potential sources of anemia or gi bleed . if this is inconclusive , capsule endoscopy will be considered . thanks .
```

## 3. AI-generated note section(s)

```markdown
## HISTORY OF PRESENT ILLNESS
Christina Cooper (DOB 07/01/1954) is a 65-year-old female new patient referred by Diane Nelson for long-standing iron deficiency anemia. She has been anemic since age 13. She tried to donate blood around December and was told she was anemic. She reports daytime fatigue, feeling feverish with chills at times, cold intolerance, shortness of breath and wheezing with activity, and headaches. She feels her anxiety and depression have been worsening.

She had heavy periods until a hysterectomy in 1996. Her last colonoscopy was five to six years ago, with no polyps and a recommended 10-year interval. She has restarted ferrous sulfate 25 mg twice daily after not taking it for about a year. She also takes over-the-counter vitamin B12.

She denies having a pacemaker or defibrillator, sleep apnea, or home oxygen use. No prior problems with sedation other than sleepiness.

**Social History:** Alcohol once or twice a year.

## ASSESSMENT AND PLAN
Christina Cooper is a 65-year-old female with iron deficiency anemia diagnosed in December 2019.

**1. Iron deficiency anemia**
- Concern for internal (GI) blood loss.
- Schedule EGD and colonoscopy, with bowel prep instructions.
- Consider capsule endoscopy if these are normal.
- Continue ferrous sulfate 25 mg twice daily, taken with orange juice, for 8 to 12 weeks.
- Recheck CBC, iron, ferritin, B12, and folate in 12 weeks.
- Referral to hematology (Dr. Flores) to evaluate need for IV iron.
- Call with questions or worsening symptoms.
```

## 4. Gold-standard answer
Human reviewer rows from `annotation/errors_human.csv` (annotator: Mujtaba Ahmed, single reviewer), copied exactly.

```csv
encounter_id,version,section,error_code,severity,ai_note_text,transcript_evidence,comment
D2N073,basic,HISTORY OF PRESENT ILLNESS,MED_DOSE,2,“Ferrous sulfate 25 mg twice daily.”,"The patient reports taking 25 mg tablets twice daily. In the closing clinician summary, the dose is transcribed as “three hundred, twenty … 25 milligrams by mouth,” which appears to conflict with the patient-reported 25 mg and may refer to 325 mg; the spoken dose is garbled.",The note presents 25 mg twice daily as definitive despite a conflicting/garbled closing clinician summary that appears to state 325 mg. This is a potentially important dose discrepancy; verify the intended tablet strength and regimen before signing. Unsure from the transcript.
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
D2N073,basic,ASSESSMENT AND PLAN,MED_DOSE,2,"Continue ferrous sulfate 25 mg twice daily","i'm taking 25 milligram tablets , twice daily / she was taking ferrous sulfate , three hundred , twenty phil- 25 milligrams","Clinician dictation indicates 325 mg; the note records 25 mg without flagging the conflict."
```

**Score: 3 / 3.** The grader agreed on the error, code and severity. It quoted the plan line, while the human reviewer quoted the history.
