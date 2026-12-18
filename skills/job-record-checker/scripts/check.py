#!/usr/bin/env python3
"""The job-record-checker skill's code half. It reads a job record (pasted text,
a .txt or .md file, or a Word .docx) and reports what the code can find for
certain: missing or empty fields, the brief's four parts, checks and their
types, a verdict for each check, the decision, and text that looks like private
data. No AI inside, no scoring; Python standard library only.

    python3 check.py record my-job-record.txt
    python3 check.py record my-notebook.docx
    python3 check.py selftest
"""
import argparse, os, re, sys, zipfile

FIELDS = [  # (label in the template, how to find it)
    ("JOB", r"^\s*JOB\s*:"), ("DATE", r"^\s*DATE\s*:"), ("APP AND MODEL", r"^\s*APP AND MODEL\s*:"),
    ("DATA USED", r"^\s*DATA USED\s*:"), ("THE BRIEF", r"^\s*THE BRIEF\s*$"),
    ("WHAT COULD GO WRONG", r"^\s*WHAT COULD GO WRONG\s*$"), ("LIMITS", r"^\s*LIMITS\s*$"),
    ("MY CHECKS", r"^\s*MY CHECKS\b"), ("WHAT I FOUND", r"^\s*WHAT I FOUND\s*$"),
    ("WHAT I CHANGED", r"^\s*WHAT I CHANGED\s*$"), ("THE DELIVERABLE", r"^\s*THE DELIVERABLE\s*$"),
    ("DECISION", r"^\s*DECISION\s*:"), ("WHO DECIDES WHAT HAPPENS NEXT", r"^\s*WHO DECIDES\b"),
    ("WHAT I WOULD DO DIFFERENTLY NEXT TIME", r"^\s*WHAT I WOULD DO DIFFERENTLY\b"),
]
PRIVATE = [
    ("a Pakistani mobile number", r"(?<!\d)(?:\+92[\s-]?|0)3\d{2}[\s-]?\d{7}(?!\d)"),
    ("a CNIC number", r"(?<!\d)\d{5}-\d{7}-\d(?!\d)"),
    ("an email address", r"[\w.+-]+@[\w-]+\.[\w.]+"),
    ("a long card or account number", r"(?<!\d)(?:\d[ -]?){13,19}(?!\d)"),
    ("an IBAN", r"\bPK\d{2}[A-Z]{4}\d{16}\b"),
    ("a password", r"(?i)\bpass(?:word|code)\s*[:=]"),
]

def read(path):
    if path.lower().endswith(".docx"):
        with zipfile.ZipFile(path) as z: xml = z.read("word/document.xml").decode("utf-8")
        xml = re.sub(r"</w:p>", "\n", xml); xml = re.sub(r"<w:tab/>", "\t", xml)
        text = re.sub(r"<[^>]+>", "", xml)
        for a, b in (("&amp;", "&"), ("&lt;", "<"), ("&gt;", ">"), ("&quot;", '"'), ("&apos;", "'")): text = text.replace(a, b)
        return text
    return open(path, encoding="utf-8", errors="replace").read()

def sections(text):
    lines = [l for l in text.splitlines() if not l.strip().startswith("```")]; found = {}
    for i, l in enumerate(lines):
        for name, pat in FIELDS:
            if name not in found and re.search(pat, l): found[name] = i
    order = sorted(found.items(), key=lambda kv: kv[1]); body = {}
    for k, (name, i) in enumerate(order):
        end = order[k + 1][1] if k + 1 < len(order) else len(lines)
        first = re.sub(r"^[^:]*:\s*", "", lines[i]) if ":" in lines[i] else ""
        body[name] = (i + 1, "\n".join([first] + lines[i + 1:end]).strip())
    return body

def empty(s):
    t = re.sub(r"\[[^\]]*\]", "", s); t = re.sub(r"(?im)^\s*-\s*(may do|ask first|never)\s*:\s*\.*\s*$", "", t)
    t = re.sub(r"(?im)^\s*-\s*check \d+\s*:\s*\.*\s*$", "", t)
    return len(re.sub(r"[\s.\-:/]", "", t)) < 3

def report(text):
    out = []; add = out.append
    b = sections(text)
    add("JOB RECORD: what the code found (facts only; no score)\n")
    add("1. Fields")
    for name, _ in FIELDS:
        if name not in b: add(f"   MISSING  {name}")
        elif empty(b[name][1]): add(f"   EMPTY    {name} (line {b[name][0]}): still the template's placeholder, or blank")
        else: add(f"   filled   {name} (line {b[name][0]})")
    if "MY CHECKS" in b and "WHAT I FOUND" in b and "THE DELIVERABLE" in b:
        if not (b["MY CHECKS"][0] < b["WHAT I FOUND"][0]): add("   ORDER    MY CHECKS comes after WHAT I FOUND")
    brief = b.get("THE BRIEF", (0, ""))[1].lower()
    add("\n2. The brief's four parts (words found)")
    for p in ("outcome", "context", "format", "constraint"):
        add(f"   {'found  ' if p in brief else 'NOT FOUND'} {p}")
    lim = b.get("LIMITS", (0, ""))[1]
    add("\n3. Limits")
    for p in ("May do", "Ask first", "Never"):
        m = re.search(rf"(?im)^\s*-?\s*{p}\s*:\s*(.*)$", lim)
        add(f"   {'filled ' if m and not empty(m.group(1)) else 'EMPTY  '} {p}")
    checks = b.get("MY CHECKS", (0, ""))[1]
    items = re.findall(r"(?m)^\s*(?:\d+[.)]|-)\s+\S", checks)
    add(f"\n4. Checks written: {len(items)} numbered or bulleted item(s)")
    for kind in ("recompute", "trace", "match", "compare"):
        add(f"   {'named  ' if re.search(kind, checks, re.I) else 'not named'} {kind}")
    found = b.get("WHAT I FOUND", (0, ""))[1]
    res = re.findall(r"(?im)^\s*-?\s*check\s*(\d+)\s*:\s*(.*)$", found)
    add(f"\n5. Results: {len(res)} check result line(s)")
    for n, r in res:
        v = "PASS" if re.search(r"\bpass", r, re.I) else "FAIL" if re.search(r"\bfail", r, re.I) else "NO VERDICT"
        add(f"   Check {n}: {v}{'' if len(r.strip()) > 12 else ' (very short: is the evidence there?)'}")
    dec = b.get("DECISION", (0, ""))[1]
    first = dec.splitlines()[0] if dec else ""
    if re.search(r"(?i)accept\s*/\s*correct\s*/\s*reject", first): picked = []
    else:
        hits = sorted((m.start(), m.group(1).lower()) for m in re.finditer(r"(?i)\b(accept|correct|reject)", first))
        picked = [hits[0][1]] if hits else []
    add("\n6. Decision")
    add(f"   {'one decision: ' + picked[0] if len(picked) == 1 else 'NOT CLEAR: ' + (', '.join(picked) or 'none of accept, correct, reject')}")
    deliv = b.get("THE DELIVERABLE", (0, ""))[1]
    if picked == ["reject"] and not re.search(r"(?i)recover|plan|run again|rerun|next time", deliv):
        add("   REJECT without words like 'recovery plan' or 'run again' in THE DELIVERABLE")
    add("\n7. Text that looks private (check each; it may be made up)")
    hits = 0
    for i, line in enumerate(text.splitlines(), 1):
        for what, pat in PRIVATE:
            for m in re.finditer(pat, line):
                if what.startswith("a long") and len(re.sub(r"\D", "", m.group())) < 13: continue
                hits += 1; add(f"   line {i}: {what}: \"{m.group().strip()}\"")
    if not hits: add("   none found by the patterns (names and other details still need a person's eye)")
    add("\nThe code can't tell when the checks were written, whether the evidence is real, or whether the work is good. Those are for Claude's leads and for you.")
    return "\n".join(out)

SAMPLE = """JOB:            A notice about overdue books for Mr. Tariq, by Friday.
DATE:           Saturday 19 December 2026
APP AND MODEL:  Claude (free)
DATA USED:      Made-up loan list, first names only.

THE BRIEF
Outcome: a notice. Context: a library. Format: a table. Constraints: no fines.

WHAT COULD GO WRONG
It could count a book due today as overdue.

LIMITS
- May do: draft the notice
- Ask first: anything about a member by name
- Never: send the notice

MY CHECKS (written before the result came back)
1. Recompute: count the overdue loans myself.
2. Trace: find two rows in my list.

WHAT I FOUND
- Check 1: FAIL, then fixed. I counted 6; Claude had 7.
- Check 2: PASS. Rows 4 and 9 match.

WHAT I CHANGED
Removed one row.

THE DELIVERABLE
overdue-notice.docx, shown to my partner.

DECISION:       Correct
WHO DECIDES WHAT HAPPENS NEXT: Mr. Tariq
WHAT I WOULD DO DIFFERENTLY NEXT TIME: Say what overdue means in the brief.
"""

def selftest():
    fails = 0
    def ok(name, cond):
        nonlocal fails; print(("PASS " if cond else "FAIL ") + name); fails += (not cond)
    r = report(SAMPLE)
    ok("a full record has no MISSING or EMPTY field", "MISSING" not in r and "EMPTY" not in r)
    ok("finds two checks and both verdicts", "Checks written: 2" in r and "Check 1: FAIL" in r and "Check 2: PASS" in r)
    ok("finds the decision", "one decision: correct" in r)
    ok("decision with a reason still reads as one decision", "one decision: correct" in report(SAMPLE.replace("DECISION:       Correct", "DECISION:       Correct (two fixes, then accept)")))
    ok("no private data in the sample", "none found by the patterns" in r)
    bad = SAMPLE.replace("Removed one row.", "Called Sana on 0300-1234567, CNIC 42101-1234567-1, sana@example.com").replace("- Never: send the notice", "- Never:").replace("DECISION:       Correct", "DECISION:       Accept / Correct / Reject").replace("THE DELIVERABLE\n", "")
    r = report(bad)
    ok("flags a phone, a CNIC and an email", "mobile number" in r and "CNIC number" in r and "email address" in r)
    ok("flags an empty limit", "EMPTY   Never" in r)
    ok("flags an unclear decision", "NOT CLEAR" in r)
    ok("flags a missing field", "MISSING  THE DELIVERABLE" in r)
    ok("flags checks after results", "ORDER" in report(SAMPLE.replace("MY CHECKS (written before the result came back)\n1. Recompute: count the overdue loans myself.\n2. Trace: find two rows in my list.\n\n", "") + "\nMY CHECKS\n1. Recompute: later.\n"))
    print("ALL PASS" if not fails else f"{fails} FAILED: don't trust the code half until this is fixed.")
    if fails: sys.exit(1)

def main():
    ap = argparse.ArgumentParser(description="Job record checker for AI Literacy for Work")
    sp = ap.add_subparsers(dest="cmd", required=True)
    r = sp.add_parser("record"); r.add_argument("path", help="a .txt, .md or .docx file, or - to read pasted text")
    sp.add_parser("selftest")
    a = ap.parse_args()
    if a.cmd == "selftest": return selftest()
    text = sys.stdin.read() if a.path == "-" else read(a.path)
    print(report(text))

if __name__ == "__main__":
    main()
