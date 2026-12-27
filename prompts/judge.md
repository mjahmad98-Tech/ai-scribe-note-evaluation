You are evaluating an AI-generated clinical note against the doctor–patient conversation it was written from.

Use ONLY the error types and severity levels in `rubric/error_taxonomy.md`. Compare the note to the conversation. Do not use outside medical knowledge to add expected content that was not discussed.

For each distinct error, output one CSV row:
encounter_id,version,section,error_code,severity,ai_note_text,transcript_evidence,comment

Then give one overall quality score (1–5) for the note:
encounter_id,version,overall_quality,comment

If there are no errors, output no error rows but still give the overall score.

Encounter: {encounter_id}  Version: {version}

Conversation:
{transcript}

AI-generated note:
{note}
