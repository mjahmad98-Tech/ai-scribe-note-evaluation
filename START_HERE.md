# Start here: step-by-step guide

You need: Claude Code (your Pro plan), Python 3, Git, and a free GitHub account.

## Step 1 — Set up (30 min)
1. Unzip this folder somewhere easy, e.g. `Documents/ai-scribe-note-evaluation`.
2. On GitHub, create a new **public** repository named `ai-scribe-note-evaluation` (do NOT add a README; this folder has one).
3. Open a terminal in the folder and run:
   ```
   git init
   git add .
   git commit -m "Project setup"
   git branch -M main
   git remote add origin https://github.com/<your-username>/ai-scribe-note-evaluation.git
   git push -u origin main
   ```
   (Or open Claude Code in the folder and ask: "Initialise git and push this folder to my new GitHub repo <URL>.")
4. Run `pip install -r requirements.txt`.

## Step 2 — Generate AI notes (1–2 hours)
Open Claude Code in the folder and type:
- `/generate-notes basic`
- `/generate-notes careful`

You get 40 notes in `generated_notes/`. Write down the model name and date (for the report).

## Step 3 — Finalize the rubric (2–3 hours) — YOUR EXPERTISE
Open `rubric/error_taxonomy.md`. Read 2–3 AI notes next to their transcripts, then adjust the error types, definitions and examples so they match what you actually see. Keep the codes short and stable once you start annotating.

## Step 4 — Expert review (8–10 hours) — YOUR EXPERTISE
For each of the 40 notes, compare the AI note with the transcript (use the reference note only as a guide).
- Add one row per note to `annotation/notes_reviewed.csv` (quality 1–5).
- Add one row per error to `annotation/errors_human.csv`: section, error code, severity 0–3, the exact AI text, the transcript evidence, and a comment.
Open the CSVs in Excel or Google Sheets; save as CSV (UTF-8). Do this yourself — this is the expert work clients pay for. Commit to GitHub after every 10 notes.

## Step 5 — LLM grader (1 hour)
In Claude Code: `/judge-notes`

## Step 6 — Analysis (30 min)
In Claude Code: `/analyze`. Check `results/summary.md` and `results/figures/`.

## Step 7 — Task packets (1 hour)
In Claude Code: `/task-packets`. Read each packet and fix anything that doesn't match your labels.

## Step 8 — Report, README, Upwork (2–3 hours)
- Fill `report/report.md` from `report/report_template.md` (Claude Code can draft from your results; you check every number).
- Put the 3–4 headline numbers in README under "Results".
- Export the report to PDF.
- Upwork → Portfolio → Add project: title, description, the 3 figures, a screenshot of your annotation sheet, the PDF, and the GitHub link. Skills: AI Evaluation, Data Annotation, Large Language Model, Quality Assurance, Medical Terminology.

## Rules
- Never add real patient data. Keep `data/ATTRIBUTION.md`.
- The expert labels in `annotation/` must be yours, not Claude's.
- Report honest numbers, including where the LLM grader did well.
