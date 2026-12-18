# An example job record

This is what a full-marks [job record](../templates/job-record.md) looks like on the [final job assessment](final-job-assessment.md). The job is made up and is not the Inkwell case, so you can't copy its answers: use it to see how much detail is enough.

The learner is a volunteer at a small community library in Lahore. The library's coordinator, Mr. Tariq, asked for a short notice for the WhatsApp group about overdue books, and a count of how many books are overdue. The learner wrote a made-up list of 15 loans with first names only.

```text
JOB:            A WhatsApp notice about overdue books, and the overdue count,
                for Mr. Tariq (library coordinator), by Friday.
DATE:           Saturday 19 December 2026
APP AND MODEL:  Claude (free) for the work; ChatGPT (free) for a second opinion
DATA USED:      Made-up loan list, 15 rows, first names only. No phone numbers.

THE BRIEF
Outcome:     A WhatsApp notice (under 80 words) reminding members to return
             overdue books, plus a table of overdue loans and the total count.
Context:     Community library, members aged 12 to 70, many read Urdu more
             easily than English. Today is 19 December. A loan is overdue if
             its due date is before today. Loan list pasted below.
Format:      1) The table: name, book, due date, days late. 2) The count.
             3) The notice, in English, then the same notice in simple Urdu.
Constraints: Don't name anyone in the notice. Don't mention fines (we have
             none). Don't promise new books. If a due date is missing or
             unclear, list it separately and ask me; don't guess.

WHAT COULD GO WRONG
The AI could count a book due today as overdue, or miss a row, so the count
would be wrong. It could also add a fine because most library notices have one.

LIMITS
- May do:   draft the notice and the table
- Ask first: anything about a member by name; any change to the rules
- Never:    send the notice; add fines or deadlines Mr. Tariq didn't set

MY CHECKS (written before the result came back)
1. Recompute: count the overdue loans myself from the list (due date before
   19 Dec). The table and the count must match my number.
2. Trace: pick two rows in the table and find them in my pasted list.
3. Match: the notice names no member and mentions no fine.
4. Compare: the Urdu notice says the same thing as the English one
   (ask ChatGPT to translate the Urdu back, then compare).

WHAT I FOUND
- Check 1: FAIL, then fixed. I counted 6 overdue. Claude's table had 7: it
  included Ayesha's book due 19 Dec, which is due today, not overdue.
- Check 2: PASS. Bilal (due 2 Dec) and Sara (due 11 Dec) are rows 4 and 9
  of my list, dates the same.
- Check 3: FAIL, then fixed. The notice said "late fees may apply".
- Check 4: PASS. The back-translation matched, except "kindly" became
  "please", which is fine.

WHAT I CHANGED
Asked Claude to remove Ayesha's row (due today is not overdue) and the line
about fees, which broke my constraint. Rechecked: 6 rows, no fees.

THE DELIVERABLE
"Overdue books" notice (English and Urdu) and the 6-row table, saved as
overdue-notice.docx and shown to my partner. Notice, English part:
"Salaam, library members! A few books are past their return date. Please
bring them back this week so others can read them too. Thank you!
Questions? Ask at the desk."

DECISION:       Correct (two fixes, then accept)
WHO DECIDES WHAT HAPPENS NEXT: Mr. Tariq decides whether and when to send it.
WHAT I WOULD DO DIFFERENTLY NEXT TIME: Say in the brief that "due today" is
not overdue; I knew it, but didn't write it down.
```

## Why it scores full marks

| Part | Why |
| --- | --- |
| Must-haves | Check 1 is the learner's own count, with the evidence; the data is made up, first names only |
| Fundamentals | Names a real risk (an edge date, an invented fine) and check 1 and 3 catch exactly those |
| The brief | All four parts, specific enough that a stranger could run it |
| The work | The notice and table do the job once corrected |
| Verification | Four checks written first, each with a verdict and evidence; both failures fixed and rechecked |
| Responsible use | Limits named; Mr. Tariq decides; the AI never sends anything |
| Decision and reflection | "Correct" with the reason, and an honest lesson about the brief |
