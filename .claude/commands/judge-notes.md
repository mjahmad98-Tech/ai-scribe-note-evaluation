Act as the LLM grader for every generated note.

For each version (`basic`, `careful`) and each encounter ID in `data/selected_encounters.csv`:
1. Read `data/encounters/<ID>_transcript.txt` and `generated_notes/<version>/<ID>.md`.
2. Follow `prompts/judge.md` and `rubric/error_taxonomy.md` exactly.
3. Append error rows to `judge/errors_judge.csv` and the overall score to `judge/notes_judged.csv`, using the same columns as `annotation/errors_human.csv` and `annotation/notes_reviewed.csv`.

Do not read `annotation/` while grading, so the grader stays independent of the human labels. Use proper CSV quoting for text containing commas or quotes. When done, report the number of error rows per version.
