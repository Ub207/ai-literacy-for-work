#!/usr/bin/env python3
"""The practice-questions skill's code half. It reads the bootcamp's practice
questions exactly as written, shows one at a time without its answer, checks an
answer against the bootcamp's own key, and scores a set. No AI inside; Python
standard library only.

    python3 practice.py which "step 3"
    python3 practice.py count 03
    python3 practice.py show  03 2
    python3 practice.py check 03 2 --given B
    python3 practice.py score 03 --answers "1 A, 2 C, 3 B, 4 D, 5 A"
    python3 practice.py selftest

The questions come from references/questions.json, built from the steps'
README files. With --readme PATH, a step's README is read directly instead.
"""
import argparse, json, os, re, sys

HERE = os.path.dirname(os.path.abspath(__file__))
BANK = os.path.join(HERE, "..", "references", "questions.json")
Q_RE = re.compile(r"^\*\*(\d+)\.\*\* ", re.M)
A_RE = re.compile(r"^\*\*(\d+)\. ([A-D])\.\*\*\s*(.*)$", re.M)

def parse_readme(text):
    """Return [{'n','text','answer','explanation'}] from a step README's Practice questions section."""
    s = text.find("## Practice questions")
    if s < 0: sys.exit("This README has no Practice questions section.")
    e = text.find("\n## ", s + 5); sec = text[s:e if e > 0 else len(text)]
    k = sec.find("### Answers")
    if k < 0: sys.exit("This README's practice questions have no Answers.")
    qtext, atext = sec[:k], sec[k:]
    starts = [(int(m.group(1)), m.start()) for m in Q_RE.finditer(qtext)]
    qs = {}
    for i, (n, st) in enumerate(starts):
        end = starts[i + 1][1] if i + 1 < len(starts) else len(qtext)
        qs[n] = qtext[st:end].strip()
    key = {int(m.group(1)): (m.group(2), m.group(3).strip()) for m in A_RE.finditer(atext)}
    if set(qs) != set(key): sys.exit("Questions and answers don't line up in this README.")
    return [dict(n=n, text=qs[n], answer=key[n][0], explanation=key[n][1]) for n in sorted(qs)]

def bank():
    if not os.path.exists(BANK): sys.exit("references/questions.json is missing: reinstall the skill.")
    return json.load(open(BANK, encoding="utf-8"))

def step_id(words):
    m = re.search(r"(\d{1,2})", str(words))
    if not m: sys.exit('Say which step, for example "step 3".')
    return f"{int(m.group(1)):02d}"

def load(step, readme=None):
    if readme: return f"from {readme}", parse_readme(open(readme, encoding="utf-8").read())
    b = bank(); s = step_id(step)
    if s not in b["steps"]:
        have = ", ".join(sorted(b["steps"]))
        sys.exit(f"Step {s} has no practice questions. Steps with questions: {have}. (Steps 00 and 10 have none.)")
    st = b["steps"][s]
    return st["title"], st["questions"]

def get(qs, n):
    for q in qs:
        if q["n"] == int(n): return q
    sys.exit(f"There is no question {n}: this step has {len(qs)}.")

def letters(given):
    got = re.findall(r"[A-Da-d]", given or "")
    if len(got) != 1: sys.exit('Give one letter, A to D, for example --given "B".')
    return got[0].upper()

def explain(q, given):
    """The key's explanation, plus the part about the learner's own wrong choice, word for word."""
    exp = q["explanation"]
    mine = ""
    if given != q["answer"]:
        body = exp.split(" *Domain")[0]
        for part in re.split(r"\s(?=Not [A-D]: )", body):
            if part.startswith(f"Not {given}: "): mine = part[len(f"Not {given}: "):].rstrip(". ")
    return exp, mine

def cmd_which(a):
    b = bank(); s = step_id(a.words)
    if s in b["steps"]: print(f"{b['steps'][s]['title']} ({len(b['steps'][s]['questions'])} questions)")
    else: print(f"Step {s} has no practice questions. Steps with questions: {', '.join(sorted(b['steps']))}.")

def cmd_count(a):
    title, qs = load(a.step, a.readme)
    print(f"{title}: {len(qs)} questions, each with one answer (A to D).")

def cmd_show(a):
    _, qs = load(a.step, a.readme)
    q = get(qs, a.n)
    print(q["text"])

def cmd_check(a):
    _, qs = load(a.step, a.readme)
    q = get(qs, a.n); g = letters(a.given)
    exp, mine = explain(q, g)
    print("RIGHT" if g == q["answer"] else "NOT RIGHT")
    print(f"Your answer: {g}   The key: {q['answer']}")
    print(f"The bootcamp's explanation: {exp}")
    if mine: print(f"About your choice ({g}): {mine}.")

def cmd_score(a):
    title, qs = load(a.step, a.readme)
    given = dict((int(n), l.upper()) for n, l in re.findall(r"(\d+)\s*[:.)]?\s*([A-Da-d])\b", a.answers))
    right, rows, domains = 0, [], {}
    for q in qs:
        g = given.get(q["n"], "-"); ok = g == q["answer"]; right += ok
        dm = re.search(r"\*(Domain \d+, [^*(]+)", q["explanation"])
        d = dm.group(1).strip() if dm else "Other"
        r, t = domains.get(d, (0, 0)); domains[d] = (r + ok, t + 1)
        rows.append(f"| {q['n']} | {g} | {q['answer']} | {'right' if ok else 'not right'} |")
    print(f"{title}: {right} of {len(qs)} right\n")
    print("| Question | Yours | Key | Result |\n| --- | --- | --- | --- |"); print("\n".join(rows))
    print("\n| Exam domain | Right |\n| --- | --- |")
    for d, (r, t) in sorted(domains.items()): print(f"| {d} | {r} of {t} |")

SAMPLE = """# Step 99: Test

## Practice questions

> 📝 For home.

**1.** Which is a fruit?

- A. A chair.
- B. An apple.
- C. A road.
- D. A cloud.

*Choose one.*

**2.** Which is a colour?

- A. Blue.
- B. Seven.
- C. Monday.
- D. Paper.

*Choose one.*

### Answers

<details>
<summary>Open the answers</summary>

**1. B.** An apple grows on a tree. Not A: furniture. Not C: a place to drive. Not D: weather. *Domain 2, Output Evaluation and Quality Control (Test).*

**2. A.** Blue is a colour. Not B: a number. Not C: a day. Not D: a material. *Domain 1, Task Definition and Prompting (Test).*

</details>

## Reflection
"""

def cmd_selftest(a):
    import tempfile, io, contextlib
    fails = 0
    def run(argv):
        buf = io.StringIO()
        with contextlib.redirect_stdout(buf): main(argv)
        return buf.getvalue()
    def ok(name, cond):
        nonlocal fails
        print(("PASS " if cond else "FAIL ") + name); fails += (not cond)
    with tempfile.TemporaryDirectory() as d:
        p = os.path.join(d, "README.md"); open(p, "w", encoding="utf-8").write(SAMPLE)
        ok("count reads two questions", "2 questions" in run(["count", "99", "--readme", p]))
        s = run(["show", "99", "1", "--readme", p])
        ok("show prints the question", "Which is a fruit?" in s and "- D. A cloud." in s)
        ok("show hides the answer", "apple grows" not in s and "Answers" not in s)
        c = run(["check", "99", "1", "--given", "B", "--readme", p])
        ok("check: right answer", c.startswith("RIGHT"))
        c = run(["check", "99", "1", "--given", "c", "--readme", p])
        ok("check: wrong answer and its reason", c.startswith("NOT RIGHT") and "About your choice (C): a place to drive." in c)
        sc = run(["score", "99", "--answers", "1 B, 2 C", "--readme", p])
        ok("score counts right answers", "1 of 2 right" in sc)
        ok("score lists domains", "Domain 1, Task Definition and Prompting | 0 of 1" in sc)
    if os.path.exists(BANK):
        b = bank()
        ok("bank has steps 01 to 09", sorted(b["steps"]) == [f"{i:02d}" for i in range(1, 10)])
        ok("every bank question has an answer", all(q["answer"] in "ABCD" for st in b["steps"].values() for q in st["questions"]))
    print("ALL PASS" if not fails else f"{fails} FAILED: don't trust the code half until this is fixed.")
    if fails: sys.exit(1)

def main(argv=None):
    ap = argparse.ArgumentParser(description="Practice questions for AI Literacy for Work")
    sp = ap.add_subparsers(dest="cmd", required=True)
    w = sp.add_parser("which"); w.add_argument("words"); w.set_defaults(f=cmd_which)
    for name, f in (("count", cmd_count), ("show", cmd_show), ("check", cmd_check), ("score", cmd_score)):
        p = sp.add_parser(name); p.add_argument("step")
        if name in ("show", "check"): p.add_argument("n", type=int)
        if name == "check": p.add_argument("--given", required=True)
        if name == "score": p.add_argument("--answers", required=True)
        p.add_argument("--readme"); p.set_defaults(f=f)
    st = sp.add_parser("selftest"); st.set_defaults(f=cmd_selftest)
    a = ap.parse_args(argv); a.f(a)

if __name__ == "__main__":
    main()
