# Step 06: Check Before You Trust

This is the step the whole bootcamp turns on. You write your checks **before** the AI's work comes back, run four kinds of check on it, ask the other AI for a second opinion, and decide: accept, correct or reject. The job is choosing December's paper supplier from three quotes, where a wrong answer costs real money.

> 🖋️ **Inkwell's ask:** Mariam needs 100 reams of A4 paper delivered by Friday 11 December. Three suppliers sent quotes, and they're written in three different ways. She wants a recommendation she can sign without redoing the sums herself, and a record that shows it was checked.

> ⏱️ **About 105 minutes. Main app: ChatGPT, then Claude as the second opinion.** Module 2, the first step.

## The idea

AI work can look finished when it isn't. In Step 02 you checked by going through everything. That doesn't scale, and it lets the result decide what you look at. So you write a short list of checks **before** you see the result. Four kinds cover most jobs:

<img alt="Write four kinds of checks before the result comes back, run them, then decide: accept, correct or reject" src="../assets/checks-and-decision.png">

| Check | What you do | In this job |
| --- | --- | --- |
| **Recompute** | Work out the number someone will act on yourself, from the source | The total cost of each quote for 100 reams |
| **Trace** | Find every claim that matters in the source it came from | Tax included or not, delivery days, price valid until when |
| **Match** | Make sure everything in the source is in the result, once, and nothing is added | All three quotes appear; no fourth supplier, no invented discount |
| **Compare** | The same fact says the same thing everywhere it appears | The total in the table equals the total in the recommendation |

Start with the check that guards the decision: here, recompute, because Mariam will pay that number.

When the result comes back, run your checks in order and end with **one decision**: **accept** (every check passes), **correct** (a small error you can fix) or **reject** (wrong at its root: fix the brief or the input and run again in a fresh chat).

A **second opinion** from another AI helps you find things to check. It is not a check on its own: two AIs can make the same mistake. Your recompute and your traces are the evidence.

## What you will make

- **Your checks**, written before the result came back.
- **A recommendation** for Mariam, from ChatGPT.
- **A second opinion**, from Claude.
- **Your first job record**: one page with the brief, the checks, what they found and your decision.

## Key words

In Urdu and Roman Urdu too: see the [glossary](../docs/glossary.md).

- **Recompute:** working out a number yourself from the source, to see if the AI's number is right.
- **Trace:** finding the exact place in the source that supports a claim.
- **Second opinion:** asking a different AI to review the work against your checks.
- **Job record:** one page that shows what was asked, what was checked and what was decided.

## Do it

**1. Read the quotes yourself.** Open `case/supplier-quotes.md` and read it slowly, for three minutes. Note in your notebook anything that makes the quotes hard to compare. Don't work out the answer yet.

**2. Write the brief.** Write a four-part brief ([template](../templates/brief.md)) for this job: compare the three quotes for 100 reams delivered by 11 December, and recommend one to Mariam. Put in what you noticed in instruction 1. In the constraints, say that the AI recommends and Mariam decides, because the policy says anything sent to a supplier is hers.

**3. Write your checks now, before you run anything.** Copy [templates/checks.md](../templates/checks.md) into your notebook and fill it in for this job. For each of the four checks, write exactly what you will check and where the evidence must come from. Add **Done when** and **Stop and ask me if**.

> ⏸️ Show your checks to a neighbour or a helper before you go on. On your own? Save them in your notebook now, with the time, so you can prove later that they came first ([learning on your own](../docs/independent-learning.md)). Writing them before you see the result is the whole point: once you've read a confident recommendation, it starts deciding for you what to look at.

**4. Run the job in ChatGPT.** Start a new chat. Paste your brief, then the whole of `supplier-quotes.md`. Ask for a plan first, as in Step 03, then give the go-ahead.

**5. Recompute.** With your phone's calculator, work out the total cost of 100 reams, delivered, from each quote. Show your working in your notebook. Compare with the AI's totals. A mismatch on any quote fails the check, even if the recommendation happens to be right.

**6. Trace.** For every claim in the AI's recommendation that matters to the decision (the price basis, tax, delivery fee, delivery time, validity date), find the line in `supplier-quotes.md` that supports it. Write the line next to the claim. A claim you can't find in the source fails the check.

**7. Match and compare.** Are all three quotes in the result, and only those three? Does every number in the recommendation equal the same number in its table? Does the recommended supplier actually meet the 11 December deadline, counting working days from today?

**8. Get a second opinion.** Open Claude and start a new chat. Paste the quotes, ChatGPT's recommendation, and your checks, then:

```text
You are reviewing another assistant's work, not redoing it. Go through my checks one by one against the quotes and the recommendation. For each check, say pass or fail and quote the evidence from the quotes. Then list anything my checks missed. Don't give your own recommendation.
```

Compare its findings with your own. Where it disagrees with you, go back to the source and settle it there, not by picking whichever AI sounds surer.

**9. Decide.** Choose **accept**, **correct** or **reject**, with one line of reason. If you corrected or rejected, fix the brief or the result and run your checks again on the new result.

**10. Write your job record.** Copy [templates/job-record.md](../templates/job-record.md) into your notebook and fill it in: the brief, your checks, what each check found with its evidence, what you changed, your decision, and who decides next (Mariam). This is the kind of record you'll show at show-and-tell in Step 09.

## Check it

- Your recompute has a total for all three quotes, with the working shown, and you know which quote is cheapest **delivered by 11 December**. Cheapest per ream on the page and cheapest delivered on time are not the same question.
- Your traces cover the claims that change the decision. "Includes tax" and "delivered in N working days" each need a line from the source.
- If ChatGPT and Claude agreed but your recompute didn't, your recompute wins until you find your own mistake.
- Your job record says **who decides**. The AI recommends; you check; Mariam decides.

## Practice questions

> 📝 For home, or if you finish early. Answer each on your own, without AI, then open the answers.

**1.** Why write the checks before you read the AI's result?

- A. So you can paste them into the brief, and the AI can run them on its own result.
- B. The AI follows your checks more closely if it sees them before it starts the job.
- C. So you finish sooner, because checks written later take longer to run on a long result.
- D. Once you've read a confident result, it starts deciding what you look at for you.

*Choose one.*

**2.** An AI recommends Quote C as "cheapest at Rs 1,090 a ream". Quote C's prices exclude 18 percent tax; the others include it. Which check catches this most directly?

- A. Recompute: the delivered, tax-included total of each of the three quotes.
- B. Match: check that all three quotes appear in the result, and no fourth supplier was added.
- C. Compare: check that the same price per ream appears in both the table and the recommendation.
- D. Ask a second AI app whether it looks sensible.

*Choose one.*

**3.** ChatGPT and Claude both say one quote is cheapest. Your own recompute says a different one is. What should you do?

- A. Go with the two AIs, since two answers against one is a clear majority.
- B. Ask a third AI app to settle the tie between your answer and theirs.
- C. Recheck your working against the source; until you find an error, it stands.
- D. Recommend both quotes to Mariam and let her decide which one is right.

*Choose one.*

**4.** The AI writes, "Quote A delivers within 5 working days and prices are valid all month." What does tracing these claims mean?

- A. Asking the AI to say exactly where in the quotes it found each of these two facts.
- B. Finding the line in Quote A that supports each of the two claims.
- C. Searching the web for Clifton Paper House's reviews to see whether it delivers on time.
- D. Reading the two claims together to make sure they are consistent with each other.

*Choose one.*

**5.** Your checks pass except one: the recommendation gives the chosen quote's delivery fee as Rs 3,000; the quote says Rs 3,500, and it is still cheapest. Which decision fits?

- A. Correct: fix the fee and the total, note the change in the record, and keep the recommendation as it is.
- B. Accept: the recommended supplier didn't change, so the small difference doesn't matter.
- C. Reject: one failed check means the whole result is unusable and must be run again.
- D. Ask the AI to run the whole job again, as many times as it takes for every check to pass.

*Choose one.*

**6.** The AI's comparison lists a fourth supplier that isn't in the quotes file. Which check catches this?

- A. Recompute, since a fourth supplier changes the cheapest total.
- B. Match: everything in the source appears once, and nothing is added.
- C. Compare, since the extra supplier appears in two different places.
- D. Trace, since every supplier's name in the result must come from a sentence in the quotes file.

*Choose one.*

**7.** The table says the chosen quote costs Rs 112,000, but the recommendation underneath says Rs 111,000. Which check finds this?

- A. Match, since one of the two numbers isn't in the source and has to be taken out of the result.
- B. Trace, since the recommendation's number has no line in the quotes.
- C. Reject, since any number that differs means the whole job failed.
- D. Compare: the same fact must say the same thing everywhere it appears.

*Choose one.*

**8.** The AI compared prices per box for one quote and per ream for the others, and recommended the wrong supplier. What decision fits?

- A. Reject: fix the brief or input and run again in a fresh chat.
- B. Correct: change the one price and keep the rest of the recommendation.
- C. Accept: the other quotes were compared correctly, so most of it holds.
- D. Correct: ask the AI in the same chat to recalculate that quote.

*Choose one.*

**9.** You have four checks written, and little time. Which one should you run first?

- A. The quickest one, so that at least one check is done.
- B. Compare, since it only needs the result and not the source.
- C. The one that guards the decision: here, recomputing what Mariam will pay.
- D. Whichever check the AI's result seems weakest on, once you've had a first look at it.

*Choose one.*

**10.** You ask Claude for a second opinion on ChatGPT's recommendation. Which instruction makes it most useful?

- A. Redo the whole comparison from scratch and give your own recommendation.
- B. Review against my checks, one by one, quoting evidence from the quotes.
- C. Say whether you agree, in one word, so I can decide quickly.
- D. Tell me which assistant you think is more reliable in general.

*Choose one.*

**11.** Quote B is the cheapest per ream on the page. Why might it still not be the right recommendation?

- A. Per-ream prices are estimates, so suppliers usually charge more later.
- B. Quality matters more than price, so the cheapest quote is a poor choice.
- C. Mariam prefers suppliers she has used before, whatever their price on the page or delivered.
- D. It may not be cheapest delivered, or may miss the 11 December deadline.

*Choose one.*

**12.** Your job record is finished. Who makes the final decision about which supplier to use?

- A. Mariam, because the AI recommends, you check, and the owner decides.
- B. You, because you ran the checks and know the numbers best.
- C. The AI, because its recommendation passed your checks.
- D. Faraz, because he places the orders with suppliers.

*Choose one.*

### Answers

<details>
<summary>Open the answers</summary>

**1. D.** Checks written first stay independent of the result, so it can't steer you away from its own weak points. Not A: then the AI marks its own work; the checks are for your review. Not B: the point is your review, not the AI's behaviour. Not C: speed isn't the reason; independence from the result is. *Domain 2, Output Evaluation and Quality Control (Review Depth and Escalation).*

**2. A.** Only working out the delivered, tax-included total puts the three quotes on the same basis. Not B: passes even with the wrong total. Not C: passes when the wrong price is repeated consistently. Not D: may or may not notice, and isn't evidence. *Domain 2, Output Evaluation and Quality Control (Hallucination Detection and Verification).*

**3. C.** Evidence from the source decides, not a vote among models that may share a mistake. Not A: treats agreement as proof. Not B: treats agreement as proof. Not D: passes your job to Mariam unfinished. *Domain 2, Output Evaluation and Quality Control (Output Evaluation and Fitness for Purpose).*

**4. B.** Tracing means finding each claim in the source it came from. Not A: asks the AI to vouch for itself. Not C: checks something else entirely. Not D: tests consistency, not truth, and "all month" isn't what the quote says. *Domain 2, Output Evaluation and Quality Control (Hallucination Detection and Verification).*

**5. A.** A small error you can fix, which doesn't change the decision, is a correction, and you record it. Not B: leaves a wrong number in the record. Not C: overreacts to a fixable slip. Not D: hands the decision back to the AI. *Domain 2, Output Evaluation and Quality Control (Review Depth and Escalation).*

**6. B.** Match checks that the result has everything from the source, once, and nothing more. Not A: recompute checks numbers you work out, not who appears. Not C: compare checks one fact says the same everywhere. Not D: trace finds support for claims; match finds what's missing or added. *Domain 2, Output Evaluation and Quality Control (Output Evaluation and Fitness for Purpose).*

**7. D.** Compare checks one fact against itself across the result. Not A: match checks what's in or out of the result, not two copies of one fact. Not B: the clash is inside the result itself. Not C: reject is a decision, not a check, and this may be a small fix. *Domain 2, Output Evaluation and Quality Control (Output Evaluation and Fitness for Purpose).*

**8. A.** When a result is wrong at its root, you reject it and fix the cause, not patch the answer. Not B: the recommendation itself rests on the wrong basis. Not C: one wrong basis can flip the recommendation. Not D: the wrong basis came from the run; start fresh with a fixed brief. *Domain 2, Output Evaluation and Quality Control (Output Evaluation and Fitness for Purpose).*

**9. C.** Start with the check on the number someone will act on. Not A: speed isn't the order; the decision is. Not B: convenience doesn't make it the most important. Not D: letting the result choose is what writing checks first avoids. *Domain 2, Output Evaluation and Quality Control (Output Evaluation and Fitness for Purpose).*

**10. B.** A review against your checks, with quoted evidence, gives you things to settle at the source. Not A: a fresh answer is another result to check, not a review. Not C: agreement alone isn't evidence. Not D: the source decides, not which AI seems better. *Domain 2, Output Evaluation and Quality Control (Output Evaluation and Fitness for Purpose).*

**11. D.** Cheapest per ream on the page and cheapest delivered on time are different questions. Not A: nothing says the prices change; the basis and deadline matter. Not B: the job is cheapest delivered on time; quality isn't in the brief. Not C: the case gives no such preference. *Domain 2, Output Evaluation and Quality Control (Output Evaluation and Fitness for Purpose).*

**12. A.** The job record names who decides next; at Inkwell, that's the owner. Not B: you check and record; the decision about spending is Mariam's. Not C: a passed check makes it reliable, not the decider. Not D: placing orders isn't deciding which supplier to pay. *Domain 6, Responsible Use, Data Protection, and Governance (Governance and Oversight).*

</details>

## Reflection

In your notebook, answer in a line or two each:

1. Which of my checks found something, and which found nothing? Would I keep them all next time?
2. What was hard about writing checks before seeing the result, and how did I get past it?
3. Where in my own work would a recompute or a trace have saved me once?

## Done when

- [ ] Your checks were written, and shown to someone, before the result came back.
- [ ] Your recompute of all three quotes is in your notebook with the working.
- [ ] Every claim that matters is traced to a line in the quotes.
- [ ] You have a second opinion, and you settled any disagreement from the source.
- [ ] Your first job record is complete, with a decision and who decides next. (Optional: ask the [job-record-checker skill](../skills/README.md) what your partner would look for.)

---

[← Step 05: Teach Claude a Skill and Connect It to a Source](../step-05-skills-and-connectors/README.md) · [Roadmap](../README.md#the-two-modules) · [Step 07: Your First AI Worker →](../step-07-projects-and-rules/README.md)
