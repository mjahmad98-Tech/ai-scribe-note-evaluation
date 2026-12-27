Build 5 evaluation task packets in `task_packets/`, one Markdown file each (`packet_01.md` … `packet_05.md`).

Pick 5 human-annotated notes from `annotation/errors_human.csv` that together show different error types (prefer at least one severity 3 and one negation or laterality error).

Each packet contains:
1. Task: "Evaluate this AI-generated clinical note against the conversation using the rubric."
2. Conversation excerpt (only the parts relevant to the errors, with encounter ID and ACI-Bench credit).
3. The AI-generated note section(s) with the errors.
4. Gold-standard answer: the owner's error rows from `annotation/errors_human.csv` (copy exactly).
5. Scoring rubric: error codes and severity weights (severity 3 = 5 points, 2 = 3, 1 = 1, 0 = 0) and how a grader response is scored.
6. Example grader response: the matching rows from `judge/errors_judge.csv`, with a short line on where it agreed or disagreed with the gold answer.

Do not invent errors that are not in the owner's annotation file.
