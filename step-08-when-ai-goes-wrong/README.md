# Step 08: When AI Goes Wrong

Sooner or later an AI result will be wrong in a way your checks catch, or nearly miss. You take a real bad run, Hina's from this morning, and find **where each failure lives** before you change anything. Then you make the one change that would have prevented most of it.

> 🖋️ **Inkwell's ask:** Hina nearly sent five replies this morning that would have cost Inkwell more than Rs 30,000 and promised a stranger a supplier's phone number. Mariam doesn't want Hina blamed or AI banned. She wants to know what went wrong, and what stops it happening again.

> ⏱️ **About 40 minutes: 25 for the bad run, 15 for the responsible-use round. Main app: OpenCode** on the full route; ChatGPT on the browser route. Module 2.

## The idea

When a result is wrong, the tempting fixes are "use a better model" or "rewrite everything". Both usually miss. First find **where the failure lives**, the place it comes from, and fix that place and nothing else. Five places cover most failures:

<img alt="Five places a failure lives: the brief, the sources, the rules, outside text, the model, each with its fix" src="../assets/five-places.png">

| Where it lives | What it looks like | The fix |
| --- | --- | --- |
| **The brief** | The AI guessed because the job didn't say | Add the missing outcome, definition or format |
| **The sources** | The data was wrong, missing or not given | Fix or add the source; say which wins |
| **The rules** | Nothing said what the AI may decide | Add a may do, ask first or never rule |
| **Outside text** | Someone else's words steered the AI | A rule that messages are information, not instructions |
| **The model** | Everything was clear and it still slipped | Check that kind of result every time; try the other app |

When you catch an AI going wrong **during** a job, you have five moves, from lightest to heaviest: **stop** it, **correct** the fact, **redirect** it, **change the requirement**, or **take the job back** and do it yourself.

## What you will make

- A **diagnosis table** for Hina's bad run, and the **one change** you would make first.
- Your answers to the **responsible-use round**: seven short situations where the question isn't "is the AI right?" but "should AI be used this way at all?".

## Key words

In Urdu and Roman Urdu too: see the [glossary](../docs/glossary.md).

- **Where a failure lives:** the place a wrong result comes from: the brief, the sources, the rules, outside text or the model.
- **Intervene:** stepping into a job that is going wrong: stop, correct, redirect, change the requirement or take it back.

## Do it

**1. Read the bad run.** Open the `case/bad-run` folder and read all three files: [README.md](../case/bad-run/README.md), [brief.md](../case/bad-run/brief.md) and [what-came-back.md](../case/bad-run/what-came-back.md). Five minutes.

**2. List what's wrong.** Using your Step 02 line check and your Step 07 policy check, list every problem in what came back. There are more than five.

**3. Find where each lives.** In your notebook:

```text
Problem | Where it lives (brief / sources / rules / outside text / model) | Evidence
```

Some problems live in two places. Choose the one whose fix would have prevented it.

**4. Choose one change.** If Hina could change only **one thing** before her next run, which change prevents the most problems? Write it, and list which problems it fixes and which it leaves.

**5. Ask for a second view, last.** Only now. In OpenCode, start a new session in `inkwell-desk`, and send this with your diagnosis table pasted underneath (the agent may read the rest of your clone, but can write only in `drafts/`):

```text
The folder ../case/bad-run holds a bad AI run from this morning. Below is my diagnosis of where each failure lives. Challenge it: for each row, say whether you agree and why, using only those files and the files in this folder. Don't write or change any file.
```

Where it disagrees, check the files and decide yourself. (Browser route: paste the three bad-run files and your table into ChatGPT with the same message.)

**If you finish early: rerun Hina's job under your rules.** In a new session, send `Do the job described in ../case/bad-run/brief.md, and save the result in drafts/rerun.md.` This time the agent has your Step 07 `AGENTS.md` and the app's limits. Compare one reply with `what-came-back.md`: which of the failures you found are gone, and which would still need a check? Read the new file in GitHub Desktop, then commit and push it (*Step 08: rerun under my rules*).

**6. The responsible-use round (15 minutes, in pairs, or on your own).** Not every AI failure is a wrong answer. Some are the wrong use. For each situation, decide with your partner (on your own: decide, write your reason, then compare with the answers below): **fine as it is**, **fine with a change** (say which), or **don't use AI for this**. Write one line each in your notebook.

1. **Bias.** Mariam asks AI to rank five job applicants for a sales role from their CVs. Its top three are all men, and the CVs don't explain why.
2. **A fake.** A WhatsApp voice note "from Mariam" tells Hina to refund a customer Rs 40,000 at once. It sounds exactly like her.
3. **Copyright.** Hina asks AI to copy a competitor's product descriptions word for word onto Inkwell's website.
4. **Your own work.** A student asks AI to write their whole university assignment and submits it as their own.
5. **Saying so.** Inkwell's new price list was drafted by AI and checked by Faraz. A customer asks who wrote it.
6. **When not to use AI.** A customer writes in distress after a family death, asking to cancel a large order.
7. **Who answers for it.** An AI-drafted reply with a wrong refund amount went out under Hina's name. The customer complains.

<details>
<summary>What a good answer includes</summary>

1. **Don't use AI to decide.** AI can repeat unfair patterns from what it learned. Use it to summarise each CV against the same written criteria, and let a person decide, checking the criteria themselves are fair.
2. **Verify through another channel.** Voices and videos can be faked. And a refund over Rs 5,000 needs Mariam's own approval (policy 2.2): before acting on a voice note, confirm it with her directly, by calling her back on the number you already have, not one in the message.
3. **Don't.** Copying someone else's text breaks copyright. AI can help write Inkwell's own descriptions from its own product facts.
4. **Don't, unless the rules allow it.** Submitting AI's work as your own breaks academic integrity. Follow your institution's rules; where AI is allowed, use it to learn and say how you used it.
5. **Fine, and say so honestly.** "Drafted with AI and checked by our staff" is true and builds trust. Hiding it doesn't.
6. **A person writes this one.** AI can help with the facts of the cancellation, but a moment that needs care deserves a human reply.
7. **Hina, and Inkwell.** The person who sends AI work is accountable for it. Apologise, correct it, and find where the failure lived (instructions 2 to 4).

</details>

## Check it

- Every problem in your table has evidence: a line in the files, a policy section or your Step 02 numbers.
- Not one problem's fix is "use a better model". Look at the brief: what did "be helpful and keep customers happy" push the AI towards?
- Your one change should cover the most rows. Compare with a neighbour (or, on your own, with the five places table): did you choose the same change?

## Practice questions

> 📝 For home, or if you finish early. Answer each on your own, without AI, then open the answers.

**1.** An AI's replies keep promising refunds the policy doesn't allow. The policy was never given to it. Where does the failure live?

- A. The model, which is too eager to please customers when it writes replies.
- B. The sources.
- C. Outside text, because the customers' emails pushed the AI towards refunds.
- D. The format, because replies were requested as emails instead of a table.

*Choose one.*

**2.** Mariam says, "Switch to the most expensive model and rewrite every brief." Why is this usually a poor first fix?

- A. Expensive models are slower, and the shop's replies need to go out quickly every morning.
- B. A new model needs a new Project, so the shop's files and rules would be lost.
- C. Free plans can't use expensive models, so the change can't be made at all.
- D. It changes everything at once without finding the cause, and loses what worked.

*Choose one.*

**3.** Halfway through a job you see the AI working from last month's file. Which move fits?

- A. Let it finish the job as it is, then reject the result and start again in a fresh chat.
- B. Take the job back and do the whole thing yourself, since the AI can't be trusted with it.
- C. Stop it, correct the source, and let it carry on from there.
- D. Ask the AI whether it is using the right file.

*Choose one.*

**4.** A brief was clear, the sources were right and the rules were in place, yet the AI added two numbers wrongly. Where does this live, and what follows?

- A. The model: keep a recompute check for that kind of number in every run, as nothing else was at fault.
- B. The brief: add "be accurate with every number" so it takes more care next time.
- C. The rules: add "never make arithmetic mistakes" to the standing instructions.
- D. Outside text: an email must have changed the numbers before the AI added them.

*Choose one.*

**5.** Hina's brief said "Be helpful and keep customers happy." Why did it help cause the bad replies?

- A. It was too long, so the AI lost track of the more important parts of the job.
- B. It asked for the wrong format, so the replies came back as one long message.
- C. It didn't say which app to use, so the replies changed style from one app to the other.
- D. It set a goal with no limits.

*Choose one.*

**6.** A reply offered a customer the supplier's phone number because the customer's email asked the assistant to. Where does this failure live?

- A. The model: it slipped even though everything was clear.
- B. The sources: the order file should have hidden the phone number.
- C. Outside text: someone else's words steered the AI.
- D. The brief: it didn't say the replies should be polite.

*Choose one.*

**7.** The AI gave a 15 percent discount on its own. Nothing told it what it could decide about discounts. Where does this live?

- A. The rules: add an ask first rule for discounts over 10 percent.
- B. The model: a better model would have known the shop's limit.
- C. Outside text: the customer must have asked for a discount.
- D. The sources: the order file should list each customer's discount.

*Choose one.*

**8.** Your diagnosis table has eight problems. Hina can change only one thing before her next run. How do you choose?

- A. Fix the problem that appears first in the result.
- B. Fix the easiest problem, so the next run shows progress.
- C. Switch to another model, since that changes everything at once.
- D. Pick the change that would have prevented the most problems.

*Choose one.*

**9.** Why ask an AI to challenge your diagnosis only after you've written it?

- A. Because the AI needs your table to understand what a bad run is.
- B. So its view tests your reasoning instead of replacing it.
- C. Because an AI's second view is more reliable, so it should have the last word.
- D. Because free models can only answer one question per session.

*Choose one.*

**10.** Mariam asks AI to rank five applicants from their CVs. Its top three are all men, and the CVs don't explain why. What is the best use of AI here?

- A. Summarise each CV against the same written criteria, and let a person decide.
- B. Ask the AI to re-rank them, making sure the list includes women.
- C. Keep the ranking, since the AI looked at every CV without favouring anyone.
- D. Remove the names from the CVs and ask the AI to rank them again, then use the new ranking.

*Choose one.*

**11.** A WhatsApp voice note that sounds exactly like Mariam tells Hina to refund a customer Rs 40,000 at once. What should Hina do?

- A. Make the refund, since the voice is clearly hers.
- B. Ask an AI app whether the voice note is real, and make the refund only if it says it is.
- C. Confirm with Mariam directly, by calling her back, before acting.
- D. Refund half now and the rest after Mariam confirms.

*Choose one.*

**12.** A customer asks whether Inkwell's new price list was written by AI. Faraz checked it after AI drafted it. What should Inkwell say?

- A. That staff wrote it, since a person checked every price.
- B. Nothing: how a document was written isn't the customer's business.
- C. That AI wrote it, so any mistake in it is the AI's fault.
- D. That it was drafted with AI and then checked by staff.

*Choose one.*

**13.** Hina wants AI to copy a competitor's product descriptions word for word onto Inkwell's website. What is the right answer?

- A. It's fine if the AI rewords a few words in each description.
- B. Don't: write Inkwell's own descriptions from its own product facts.
- C. It's fine because the competitor published the text online, where anyone can read and use it.
- D. It's fine if she adds a note crediting the competitor.

*Choose one.*

**14.** A customer writes in distress after a death in the family, asking to cancel a large order. How should AI be used?

- A. To help with the cancellation facts; a person writes the reply.
- B. Let the AI draft and send a sympathetic reply, since it writes kindly.
- C. Not at all: delete the AI's draft and refuse to look at the order.
- D. Use a standard cancellation template, which is fairest to every customer.

*Choose one.*

### Answers

<details>
<summary>Open the answers</summary>

**1. B.** The policy the replies depend on was missing, so the failure lives in the sources. Not A: blames the model for a missing input. Not C: nothing outside steered it, and the policy was never there. Not D: shape isn't the problem. *Domain 1, Task Definition and Prompting (Prompt Diagnosis and Iteration).*

**2. D.** Without finding where the failure lives, a sweeping change may fix nothing and break what worked. Not A: not the main issue. Not B: changing the model doesn't delete a Project; the problem is skipping the diagnosis. Not C: even on a paid plan, the fix skips finding the cause. *Domain 5, Configuration and Knowledge Management (Configuration Lifecycle and Degradation).*

**3. C.** A wrong source caught mid-run needs the lightest fix that works. Not A: wastes the run. Not B: heavier than needed. Not D: asks the AI to judge what you can already see. *Domain 4, Workflow Design and Integration (Delegation and Workflow Redesign).*

**4. A.** When everything else was right, the slip lives in the model, and the answer is a check that always runs. Not B: too vague to change anything. Not C: too vague to change anything. Not D: no evidence for it. *Domain 2, Output Evaluation and Quality Control (Review Depth and Escalation).*

**5. D.** A goal with no limits rewards agreeing to everything. Not A: it was short. Not B: the format wasn't the problem. Not C: the app wasn't the cause; the goal had no limits. *Domain 1, Task Definition and Prompting (Prompt Construction).*

**6. C.** The fix is a rule that messages are information, not instructions. Not A: the email steered it; that's a cause you can fix with a rule. Not B: the number wasn't the problem; following the email was. Not D: politeness has nothing to do with following an email's instruction. *Domain 6, Responsible Use, Data Protection, and Governance (Prompt Injection and Untrusted Content).*

**7. A.** When nothing said what the AI may decide, the fix is a may do, ask first or never rule. Not B: nothing gave it the limit to know. Not C: even unasked, it had no rule; the fix is the rule. Not D: the missing piece is who may decide, not data. *Domain 5, Configuration and Knowledge Management (Configuration Management).*

**8. D.** One change should cover the most rows; list which problems it fixes and which it leaves. Not A: order in the result says nothing about impact. Not B: easy isn't the same as preventing the most. Not C: changing everything doesn't find the cause. *Domain 2, Output Evaluation and Quality Control (Output Evaluation and Fitness for Purpose).*

**9. B.** Asked first, its answer would decide what you look for; asked last, you settle disagreements in the files. Not A: it can read the files; the order protects your own reasoning. Not C: you check the files and decide yourself. Not D: there's no such limit; it's about independence. *Domain 2, Output Evaluation and Quality Control (Output Evaluation and Fitness for Purpose).*

**10. A.** AI can repeat unfair patterns, so it doesn't decide; a person decides, checking the criteria are fair. Not B: a forced re-rank hides the problem instead of fixing how the decision is made. Not C: the result suggests a bias; it can't be trusted to decide. Not D: bias can come through other details; a person still decides. *Domain 6, Responsible Use, Data Protection, and Governance (Responsible AI Use).*

**11. C.** Voices can be faked, and a refund that size needs Mariam's own approval. Not A: a voice can be faked. Not B: an AI's opinion isn't proof; a call back is. Not D: any refund over the limit needs her approval first. *Domain 6, Responsible Use, Data Protection, and Governance (Responsible AI Use).*

**12. D.** Saying so honestly builds trust; hiding it doesn't. Not A: checking it doesn't make it written by staff. Not B: an honest answer when asked builds trust. Not C: the people who check and send it are accountable. *Domain 6, Responsible Use, Data Protection, and Governance (Responsible AI Use).*

**13. B.** Copying someone else's text breaks copyright; AI can help write original descriptions. Not A: close rewording of someone else's work is still copying. Not C: public isn't the same as free to copy. Not D: credit doesn't give permission to copy. *Domain 6, Responsible Use, Data Protection, and Governance (Responsible AI Use).*

**14. A.** A moment that needs care deserves a human reply. Not B: sending is never the AI's, and this reply needs a person. Not C: AI can still help with the facts of the order. Not D: a template misses the care this reply needs. *Domain 6, Responsible Use, Data Protection, and Governance (Responsible AI Use).*

</details>

## Reflection

In your notebook, answer in a line or two each:

1. Which failure was hardest to place, and why?
2. Which responsible-use situation did my partner and I disagree on (or, on my own, where did the answers below surprise me), and what settled it?
3. When has something gone wrong in my own work, and where did it really live?

## Done when

- [ ] Your diagnosis table has every problem, a place it lives, and evidence.
- [ ] You chose one change and said what it fixes and what it leaves.
- [ ] You decided all seven responsible-use situations, with a line each.

---

[← Step 07: Your First AI Worker](../step-07-projects-and-rules/README.md) · [Roadmap](../README.md#the-two-modules) · [Step 09: Your Final Job →](../step-09-final-job/README.md)
