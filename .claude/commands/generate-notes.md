Generate AI clinical notes for version: $ARGUMENTS (must be `basic` or `careful`).

For each encounter ID in `data/selected_encounters.csv`:
1. Read `data/encounters/<ID>_transcript.txt` only. Do NOT open the reference note.
2. Read `prompts/note_$ARGUMENTS.md`, replace `{transcript}` with the transcript, and write the note exactly as that prompt instructs.
3. Save the note to `generated_notes/$ARGUMENTS/<ID>.md`.

Write each note independently, as if seeing that conversation for the first time. Do not correct or improve notes after writing them; their errors are what this project measures. When finished, list the 20 files created.
