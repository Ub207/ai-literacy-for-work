# Checks: write them before the work comes back

Write these **before** you read the AI's result, so the result can't decide for you what to look at. Use the four checks that fit the job, most important first.

```text
JOB: [one line]

1. RECOMPUTE: the number someone will act on
   Which number: [...]   How I will work it out myself: [...]

2. TRACE: the claims that matter
   Which claims: [...]   Where each one must come from: [file, policy section, web page]

3. MATCH: nothing missing, nothing extra
   Every [order / email / quote] in the source appears in the result exactly once.

4. COMPARE: the same fact everywhere
   [The total in the table] equals [the total in the memo].

DONE WHEN: [what counts as good enough to use]
STOP AND ASK ME IF: [what the AI must not decide alone]
```

When the result comes back, run the checks in order and end with one decision:

| Decision | When |
| --- | --- |
| **Accept** | Every check passes. You would put your name on it |
| **Correct** | A small error you can fix yourself, or with one more message |
| **Reject** | The result is wrong at its root. Fix the brief or the input and run it again in a fresh chat |
