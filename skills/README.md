# Two skills for this bootcamp

Two skills, made for *AI Literacy for Work*, for Claude and for OpenCode. They are **optional**: nothing in the bootcamp needs them, and they don't score you. Add them once you've learned to upload a skill in [Step 05](../step-05-skills-and-connectors/README.md).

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

## Use them in OpenCode Desktop (full route)

Nothing to download or install. Your clone of the bootcamp already holds a copy of both skills in a hidden folder, `.agents/skills`, and OpenCode looks for skills there by itself, in the folder you open and every folder above it.

1. Open OpenCode Desktop and open the **`inkwell-desk`** folder inside your clone, as in Step 00 (or any other folder **inside** your clone).
2. Start a new session and ask in plain words: *Quiz me on step 6*, or *Check my job record*. To be sure it uses the skill, start your message with the skill's name: *@practice-questions quiz me on step 6* or *@job-record-checker check my job record*.
3. For the job record, paste it into the message. If you saved it in the desk's `drafts/` folder, name the file instead.

**One difference from Claude.** The Inkwell desk's limits deny every command (Step 07), so in OpenCode the skills can't run their counting code. They work by reading instead: the quiz reads each question from the step's README, and the checker goes through the record by hand. They say so at the start. That's the desk's limits doing their job: **don't loosen them** to let a skill run code. If you want the code's exact report, use the skill in Claude.

If you open a folder **outside** your clone, OpenCode won't find the skills. Work inside your clone, or use them in Claude.

## What they never do

- Give the practice case's answers (Inkwell's totals, the right quote, the right replies), or open the Instructor Key.
- Show a question's answer before you've answered it.
- Score your job record, decide for you, or rewrite your work.

---

*For maintainers:* `skills/<name>/` is the source. After changing a step's practice questions, the final job assessment or a skill, run `python3 tools/build_skills.py`: it rebuilds the question bank, the checker's copy of the standard, both ZIPs and the OpenCode copies in `.agents/skills/`. Run each skill's `selftest` before committing.
