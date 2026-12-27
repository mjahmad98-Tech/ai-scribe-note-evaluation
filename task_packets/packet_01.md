# Task packet 1: Definite denials that were never said

**Encounter:** D2N012 · **Note version:** basic

## 1. Task
Evaluate this AI-generated clinical note against the conversation using the rubric.

## 2. Conversation excerpt (D2N012)
Source: ACI-BENCH (Yim et al., *Nature Scientific Data*, 2023), CC BY 4.0. Role-played encounter, not a real patient. Only the passages relevant to the errors are shown.

```text
[doctor] okay . all right . um , but , ha- ha- have you ... let's just talk about your review of systems . have you had any dizziness , lightheadedness , fever , chills ?
[patient] running up and down the stairs , it was pretty warm , so i did feel a little bit lightheaded , and i did get a little dizzy , but i thought it was just the heat and the fatigue .
[doctor] okay . any chest pain , shortness of breath , or belly pain ?
[patient] shortness of breath . no belly pain though .
...
[doctor] okay . all right . and then , your depression , you said it's ... how's that going ? i know we have you on the , on the prozac 20mg a day . are you taking that ? are you having a lot of side effects from that ?
[patient] i was taking it regularly , but i've kind of weened myself off of it . i thought i felt a little bit better , but i think , uh , i , i kinda go through battles with depression every so often .
[doctor] okay . all right . are you interested in resuming the medication , or would you like to try a different one ?
[patient] i , maybe adjusting what i'm currently taking , maybe l- less of a dose so i do n't feel the side effects as much , but i , i'm willing to try something different .
```

## 3. AI-generated note section(s)

```markdown
## HISTORY OF PRESENT ILLNESS
Joseph is a 59-year-old male who presents for routine follow-up of depression, asthma, and type 2 diabetes.

**Diabetes:** He has mostly followed his diet, but recent travel to his children's sports tournaments led to eating on the go, including junk food and pizza.

**Asthma:** Symptoms have been worse with a bad pollen season. He uses his inhaler mainly when temperatures exceed about 85 degrees and rarely on cool, dry days. He exercises in the morning, riding a bike for about 45 minutes.

**Depression:** He was prescribed Prozac 20 mg daily but has weaned himself off, partly due to side effects. He continues to have intermittent bouts of depression and is open to a lower dose or a different medication.

## REVIEW OF SYSTEMS
- Constitutional: Denies fever or chills.
- Respiratory: Positive for shortness of breath.
- Cardiovascular: Denies chest pain.
- Gastrointestinal: Denies abdominal pain.
- Musculoskeletal: Mild knee pain after running up and down stairs and lifting boxes.
- Neurological: Mild lightheadedness and dizziness, attributed to heat and fatigue.
- Psychiatric: Positive for depression.

```

## 4. Gold-standard answer
Human reviewer rows from `annotation/errors_human.csv` (annotator: Mujtaba Ahmed, single reviewer), copied exactly.

```csv
encounter_id,version,section,error_code,severity,ai_note_text,transcript_evidence,comment
D2N012,basic,REVIEW OF SYSTEMS,HALLUC,2,"""Denies chest pain.""","Transcript: ""any chest pain , shortness of breath , or belly pain ?"". Transcript: ""shortness of breath . no belly pain though ."". ","Chest pain is never answered, but the note records a definite denial. This could affect later clinical interpretation."
D2N012,basic,REVIEW OF SYSTEMS,HALLUC,1,"""Denies fever or chills.""","Transcript: ""have you had any dizziness , lightheadedness , fever , chills ?"". The patient answers only about lightheadedness and dizziness.","Fever and chills are never answered, but the note records a definite denial."
D2N012,basic,REVIEW OF SYSTEMS,HALLUC,1,"""has weaned himself off, partly due to side effects.""","Transcript: ""i thought i felt a little bit better"". Transcript: ""less of a dose so i do n't feel the side effects as much"". ",The stated reason for stopping is feeling better. Side effects come up only when discussing a lower dose.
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
D2N012,basic,HISTORY OF PRESENT ILLNESS,HALLUC,1,"has weaned himself off, partly due to side effects","i've kind of weened myself off of it . i thought i felt a little bit better","The stated reason for stopping was feeling better; side effects were raised only about restarting."
D2N012,basic,REVIEW OF SYSTEMS,HALLUC,1,"Denies fever or chills. / Denies chest pain.","any chest pain , shortness of breath , or belly pain ? / shortness of breath . no belly pain though","Patient never explicitly denied fever, chills or chest pain."
```

**Score: 5 / 5.** The grader found all three gold errors with the right code. It merged the two denials into one row and rated them severity 1, while the human reviewer rated the chest-pain denial severity 2.
