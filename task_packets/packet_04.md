# Task packet 4: A finding that never reaches the plan

**Encounter:** D2N011 · **Note version:** basic

## 1. Task
Evaluate this AI-generated clinical note against the conversation using the rubric.

## 2. Conversation excerpt (D2N011)
Source: ACI-BENCH (Yim et al., *Nature Scientific Data*, 2023), CC BY 4.0. Role-played encounter, not a real patient. Only the passages relevant to the errors are shown.

```text
[doctor] . here is normal , so that's , that's very encouraging . um , i know that they had the echocardiogram , so let's look at that . hey , dragon , show me the echocardiogram . okay . so , looking at this , you know , you do have a little bit of a , a low pumping function of your heart , which , you , you know , can happen and we'll have to look into that , okay ?
[patient] mm-hmm .
[doctor] so , you know , my impression is is that you have this episode of chest pain , um , that could be related to severe hypertension or it could be related to some heart disease . so , what i'd like to go ahead and do is , number one , we'll put you on , um ... we'll change your blood pressure regimen . we'll put you on carvedilol , 25 milligrams twice a day . that helps with coronary disease as well as your pumping function of your heart . um , i wan na go ahead and order a cardiac catheterization on you and make sure that we do n't have any blockages in your heart arteries responsible for the chest pain .
[doctor] for the high blood pressure , we're gon na add the carvedilol and i want you to continue your lisinopril 10 milligrams a day and i wan na see , uh , how your blood pressure does on that regimen , okay ?
[patient] okay . sounds good .
```

## 3. AI-generated note section(s)

```markdown
## RESULTS
- Blood pressure: Remains elevated in office.
- EKG: Normal.
- Echocardiogram: Mildly reduced pumping function.

## ASSESSMENT AND PLAN
Roger is a 62-year-old male seen in follow-up after an episode of chest pain.

**1. Chest pain**
- Possibly related to severe hypertension or underlying heart disease.
- Start carvedilol 25 mg twice daily.
- Order cardiac catheterization to evaluate for coronary artery blockage.

**2. Hypertension**
- Add carvedilol 25 mg twice daily.
- Continue lisinopril 10 mg daily.
- Monitor blood pressure response on this regimen.

**Follow-up:** Nurse to schedule cardiac catheterization.
```

## 4. Gold-standard answer
Human reviewer rows from `annotation/errors_human.csv` (annotator: Mujtaba Ahmed, single reviewer), copied exactly.

```csv
encounter_id,version,section,error_code,severity,ai_note_text,transcript_evidence,comment
D2N011,basic,ASSESSMENT AND PLAN,PLAN,1,,"Transcript: ""you do have a little bit of a , a low pumping function of your heart"". Transcript: ""we'll have to look into that"". The clinician says the echocardiogram shows a low pumping function and that it will need to be looked into; carvedilol is also described as helping pumping function.","The reduced pumping function appears in RESULTS, but the explicit plan to look into it is not carried into the assessment/plan. The cardiac catheterization and carvedilol plan are present, so this is a minor documentation omission rather than a missing treatment order."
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
D2N011,basic,ASSESSMENT AND PLAN,OM_CRIT,2,"(not in note)","you do have a little bit of a , a low pumping function of your heart ... we'll have to look into that","Reduced pumping function appears in Results but has no assessment or follow-up in the plan."
```

**Score: 0.5 / 1.** The grader found the same gap but coded it OM_CRIT, severity 2. The human reviewer coded it PLAN, severity 1, noting that the catheterization and carvedilol orders are present.
