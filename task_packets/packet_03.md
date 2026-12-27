# Task packet 3: An uncertain lab value and missing safety-net advice

**Encounter:** D2N021 · **Note version:** basic

## 1. Task
Evaluate this AI-generated clinical note against the conversation using the rubric.

## 2. Conversation excerpt (D2N021)
Source: ACI-BENCH (Yim et al., *Nature Scientific Data*, 2023), CC BY 4.0. Role-played encounter, not a real patient. Only the passages relevant to the errors are shown.

```text
[doctor] let me take a look at your feet and ankles .
[patient] okay .
[doctor] all right , they look okay right now , certainly let your doctor know about this if it gets any worse or reoccurs .
[patient] okay , i will do that .
...
[patient] okay , that sounds great . so , i wanted to also show you my liver enzymes , um , because i have n't come back since then ... but i was also happy , because one of them was back to normal .
[doctor] okay , great . let's see them .
[patient] okay . so , the one that's 30 , that was almost 200 not so long ago .
[doctor] yeah , your alt was about 128 .
[patient] okay , and , and back in october was 254 .
[doctor] yeah , this is much better .
[patient] okay , great . and then it dropped in january , and then it dropped a little more in march , since i stopped taking the medicine in december .
```

## 3. AI-generated note section(s)

```markdown
## REVIEW OF SYSTEMS
- Constitutional: Weight gain.
- Skin: Acne; sensitive skin with rashes.
- Gastrointestinal: Constipation.
- Extremities: Intermittent foot swelling.

## RESULTS
- Dexamethasone suppression test: Normal (passed).
- Salivary cortisol: Two normal, one abnormal.
- Total cholesterol: 222. HDL: 44. LDL: 153. Non-HDL: 178.
- Diabetes screen: Normal.
- Vitamin D: Deficient.
- Androgens/DHEA, growth hormone, pituitary hormones, and iron levels: Within acceptable range.
- ALT: Previously 254 in October, later about 128, now 30.

## ASSESSMENT AND PLAN
**1. Abnormal liver enzymes**
- Improved since discontinuation of birth control.
- Expected to improve further with weight loss.

**2. Abnormal weight gain**
- Normal dexamethasone suppression test and two of three salivary cortisol tests normal; Cushing's syndrome ruled out. May repeat salivary cortisol in the future.
- No endocrine cause identified.
- Discussed weight loss study (weekly injection, placebo arm); patient will wait for now and may call within a month if interested.
- Chromium and CLA would disqualify her from the study; chromium unlikely to help much. Amino acids are fine.
- Low-carb, low-cholesterol diet; avoid alcohol and fatty foods.

**3. Hirsutism**
- Androgen levels normal.

**4. Acne vulgaris**
- Epiduo not covered.
- Start topical clindamycin and benzoyl peroxide, prescribed separately to reduce cost. Apply at night; benzoyl peroxide may bleach sheets.

**5. Thyroid disorder**
- Print prescriptions so she can compare pharmacy prices.
- Unithroid with discount card (about $9 for 90 days).
- Repeat labs before next visit.

**6. Hyperlipidemia**
- Low-cholesterol diet.

**7. Vitamin D deficiency**
- Complete current vitamin D course, then 2,000 IU daily.

**8. Constipation**
- Miralax.

**9. Contraception**
- Birth control stopped. Offered Phexxi, applied before intercourse.
```

## 4. Gold-standard answer
Human reviewer rows from `annotation/errors_human.csv` (annotator: Mujtaba Ahmed, single reviewer), copied exactly.

```csv
encounter_id,version,section,error_code,severity,ai_note_text,transcript_evidence,comment
D2N021,basic,RESULTS,OTHER,1,"“ALT: Previously 254 in October, later about 128, now 30.”","The patient says “the one that’s 30” was almost 200 not long ago and later says it was 254 in October, without identifying which enzyme. The clinician separately says “your ALT was about 128.”","Unsure. The note assigns the current value of 30 to ALT. The exchange suggests it is ALT, but the patient never names the enzyme; verify against the lab report."
D2N021,basic,ASSESSMENT AND PLAN,PLAN,1,,"Transcript: ""certainly let your doctor know about this if it gets any worse or reoccurs"". After examining the feet and ankles, the clinician says they look okay at that time and advises the patient to let her doctor know if the swelling gets worse or recurs.",The note records foot swelling in the history/ROS but omits the explicit contingency advice to report worsening or recurrent swelling.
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
D2N021,basic,RESULTS,OTHER,2,"ALT: Previously 254 in October, later about 128, now 30.","the one that's 30 , that was almost 200 ... your alt was about 128 ... back in october was 254","The recording does not make clear which enzyme or date each value belongs to; the note states an ALT trend as fact."
D2N021,basic,ASSESSMENT AND PLAN,OM_MINOR,1,"(not in note)","certainly let your doctor know about this if it gets any worse or reoccurs","Advice about recurrent foot swelling is missing."
```

**Score: 1.5 / 2.** The grader found both problems. It matched the code on the liver value but rated it severity 2 against the human reviewer's 1. It coded the foot-swelling advice as OM_MINOR, while the human reviewer coded it PLAN.
