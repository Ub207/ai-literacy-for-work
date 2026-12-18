# Tools (maintainers only)

These scripts built the order file and the practice questions. Learners never need them; instructors don't either. They're here so anyone who improves the bootcamp can rebuild what they change.

| Script | What it builds | How to run it (from the repo root) |
| --- | --- | --- |
| `orders.py` | The order data behind `case/orders-november.csv`, with its planted problems | `python3 tools/orders.py` |
| `questions.py` + `patch.py` + `questions_more.py` | The practice questions in Steps 01 to 09: the first five (`patch.py` holds later rewordings), then the extra ones that cover the rest of each step | read by `build_q.py` |
| `build_q.py` | Writes the **Practice questions** section into each step README | `python3 tools/build_q.py .` |
| `build_skills.py` | The two skills in `skills/`: the practice-questions bank (from the steps), the job-record checker's copy of the standard, and both upload-ready ZIPs. Run it after changing practice questions or the final job assessment | `python3 tools/build_skills.py` |
| `qcheck.py` | Checks the questions: right answers spread across A to D, and the right answer not usually the longest or shortest option | `python3 tools/qcheck.py .` |

Before you rebuild:

- **`build_q.py` overwrites each step's Practice questions section.** Make question changes in `questions.py` or `patch.py`, not only in the step README, or the next rebuild undoes them.
- **A change to the case files must also change the [Instructor Key](../docs/instructor-key.md)**, and every step that cites the case must still be true.
- **Never put answers into a step, the Instructor Guide or a slide.** They belong in the Instructor Key.
