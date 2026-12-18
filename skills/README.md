# Two skills for this bootcamp

Two Claude skills, made for *AI Literacy for Work*. They are **optional**: nothing in the bootcamp needs them, and they don't score you. Add them once you've learned to upload a skill in [Step 05](../step-05-skills-and-connectors/README.md).

| Skill | What it does | Use it |
| --- | --- | --- |
| **practice-questions** ([ZIP](practice-questions.zip)) | Asks a step's practice questions one at a time, exactly as written, waits for your answer, then tells you whether it's right and explains why. Answers your questions afterwards, in Urdu or Roman Urdu if you ask | After any of Steps 01 to 09: *Quiz me on step 6* |
| **job-record-checker** ([ZIP](job-record-checker.zip)) | Reads your job record and shows what your partner will look for at show-and-tell: missing fields, unclear decisions, text that looks private, and leads with quotes on your evidence and the three must-haves. It never scores, never decides and never rewrites your record | After Step 06's first job record, and before Step 09's show-and-tell: *Check my job record* and paste it |

## Add them to Claude

1. In Claude, open **Settings**, then **Capabilities**, and make sure **Code execution and file creation** (in newer layouts, **Create and edit files**) is on. Both skills run a small piece of code that does the counting, so the answers come from the bootcamp, not from the AI's memory.
2. Download the two ZIP files above (on GitHub, open each one and choose **Download raw file**). Save them in your **My AI work** folder.
3. Open **Customize**, then **Skills**, choose **Add** (or **+**), upload one ZIP, and switch it on. Repeat for the other.
4. Test each: start a new chat and type *Quiz me on step 1*, or *Check my job record*, then paste one.

They work on Claude's free plan. Use them like anything else from an AI: the practice-questions skill gives the bootcamp's own key, but the job-record checker's leads are AI output. Read the quote it points to, and decide yourself.

## What they never do

- Give the practice case's answers (Inkwell's totals, the right quote, the right replies), or open the Instructor Key.
- Show a question's answer before you've answered it.
- Score your job record, decide for you, or rewrite your work.

---

*For maintainers:* `skills/<name>/` is the source. After changing a step's practice questions, the final job assessment or a skill, run `python3 tools/build_skills.py`: it rebuilds the question bank, the checker's copy of the standard and both ZIPs. Run each skill's `selftest` before committing.
