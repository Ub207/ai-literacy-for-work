# Step 03: Write a Brief and Run It Again

Most bad AI results come from a job that left something out. You learn the **four-part brief**, write one yourself for the November summary, ask the AI to plan before it starts, and run the job again, this time in ChatGPT. Then you compare the result with your own line check from Step 02.

> 🖋️ **Inkwell's ask:** Mariam liked how fast the first summary came back, but not that it was wrong. She wants the same job done right the first time, by anyone in the shop, in either app.

> ⏱️ **About 75 minutes. Main app: ChatGPT** (use Claude if ChatGPT is slow or unavailable). Module 1.

## The idea

A capable new colleague on their first day can do good work, *if* you tell them what you want. An AI is the same, except that it often doesn't ask. Faced with a gap, it may ask you, but it is just as likely to infer an answer, refuse, or quietly guess, and a guess looks the same as a fact. A **brief** closes the gaps before the work starts. It has four parts:

<img alt="The four-part brief: outcome, context, format and constraints" src="../assets/four-part-brief.png">

| Part | The question it answers | For the November summary |
| --- | --- | --- |
| **Outcome** | What does done look like, and how will I know it's right? | A summary whose totals I can match to my own line check |
| **Context** | Who is it for, and what should the AI work from? Which source wins if two disagree? | Mariam, on her phone; the order file and the case facts |
| **Format** | What shape should the result take? | Under 200 words; totals first |
| **Constraints** | What rules apply? What may the AI decide alone, and what must it ask about? | Count each order ID once; list anything odd instead of guessing |

Two habits make a brief work better:

- **Put the definitions in.** "Sales" meant different things to you and to the AI in Step 02. The brief says what it means.
- **Plan first.** Ask the AI to list the steps it will take, and wait for your go-ahead. A plan is the cheapest moment in any job: a wrong step is easy to fix before it runs, and expensive after.

A good brief makes a good result **likely**. It doesn't make it certain. You still check, and Step 06 shows you how.

## What you will make

- **Your four-part brief** for the November summary, in your notebook.
- **The AI's plan**, and your go-ahead or correction.
- **A second summary**, compared with your Step 02 line check.
- **A Claude Project** called *Inkwell*, holding the order file, which you use again in Step 04.

## Key words

In Urdu and Roman Urdu too: see the [glossary](../docs/glossary.md).

- **Brief:** the written instructions for a job, in four parts: outcome, context, format and constraints.
- **Outcome:** what should exist when the job is done, and the test that shows it's right.
- **Constraint:** a rule or limit the work must keep to.
- **Project:** a space in Claude or ChatGPT that keeps files and instructions for every chat inside it. Claude Free allows up to five.
- **Plan first:** asking the AI to list its steps and wait for your go-ahead before it starts.

## Do it

**1. Read your Step 02 notes.** List every gap that caused a problem: what the first job didn't say. Each gap belongs in one of the four parts.

**2. Write the brief yourself.** Copy [templates/brief.md](../templates/brief.md) into your notebook and fill in all four parts for the November summary. Write it **yourself**, not with AI: the brief is your decision about the job. Make sure it says:

- what counts as a sale, what counts as owed, and what counts as neither
- what to do with a repeated order ID, and with a line total that doesn't equal quantity times price
- who reads it, how long it may be, and what comes first
- that the AI should list anything odd or unclear instead of guessing

**3. Test it on a colleague.** Swap briefs with a neighbour. Read theirs and ask: could I do this job from the brief alone, without asking a single question? Tell them the one question you'd have asked. Add their question's answer to your own brief.

> 🧑‍💻 **On your own?** Put the brief away for ten minutes, then read it as a stranger would and write the first question they'd ask. Or ask a friend or family member to read it. You can also ask an AI to *list the questions it would need answered before doing this job, without doing it*: the questions are useful, but you decide what goes in the brief ([learning on your own](../docs/independent-learning.md)).

**4. Ask for a plan first.** Open ChatGPT and start a new chat. Paste your brief, then add this line, then paste the whole of `orders-november.csv` below it:

```text
Before you do anything, list the steps you will take to do this job, and the checks you will run on the data. Then stop and wait for my go-ahead.
```

**5. Read the plan.** Does it count each order once? Does it check the line totals? Does it treat returned orders as you defined them? If a step is missing or wrong, reply with the correction. If it's right, reply:

```text
Go ahead. Show the totals first, then the list of order IDs you counted in each total, then a table of the unpaid orders (customer, order ID, amount), then the summary for Mariam.
```

**6. Compare.** Put the new totals beside your Step 02 line check. Are they the same? Did the AI find the repeated order and the wrong line total this time? Copy the result, including the unpaid-orders table, into your notebook under **November summary: second try**. Check the unpaid table against the file too: Step 04 uses it.

**7. Try the other app, in a Claude Project.** In Claude, create a **Project** called *Inkwell* (Claude Free allows up to five) and add `orders-november.csv` to its files, so you never paste it again: every chat inside the Project can read it. Start a chat inside the Project and paste the same brief. Don't change a word. Compare the two results. Did the same brief give the same totals in both apps? Where did they differ in wording or layout?

**8. Find the cause, then improve once.** If either app still got something wrong, first find where the mistake came from: a gap in the brief, a problem in the data, a slip by the model (the same brief worked in the other app), or your own line check. Recount that part before you blame anything. If it was the brief, change that one part and note the change in your notebook; if it was the model, note that this kind of result needs checking every time. Keep this final brief: you'll reuse it in Step 04.

**9. If you have time: brief in your own language.** Write the same brief in Urdu or Roman Urdu, and ask for the summary in professional English. For example, the outcome might start:

```text
Meri November ki sales summary tayyar karo, Mariam ke liye. Sirf paid orders ko sales mein shamil karo. Agar koi order_id do baar aaye, to use ek hi order gino aur alag se batao. Summary professional English mein likho, 200 words se kam.
```

Run it in a new chat with the order file. Are the totals the same as your English brief's? The language of the brief can change; the definitions in it can't.

## Check it

- Your second try should match your Step 02 line check on both totals. If it doesn't, find out why before you change anything: the brief or the data may still have a gap, the model may have slipped even with a clear brief, or your own line check may have an error. Recheck your sums first; it's the cheapest check.
- The AI's plan should have listed a check for repeated order IDs and one for line totals. If it didn't, did your brief ask for them?
- If the two apps agreed on the totals, that's a good sign, not proof: your own line check is the proof.
- Look at the brief's **Constraints**. Did you say what the AI should do when something is unclear? If not, how did it decide?

## Practice questions

> 📝 For home, or if you finish early. Answer each on your own, without AI, then open the answers.

**1.** Hina's brief says, "Summarise the orders for Mariam." The AI counts returned orders as sales. Which part of the brief should she fix?

- A. Format: ask for a table instead of a paragraph, so returned orders stand out more clearly.
- B. Context or constraints: say what counts as a sale and what doesn't.
- C. Outcome: ask for a more accurate summary.
- D. None of it: switch to the other app, which treats returned orders correctly by default.

*Choose one.*

**2.** Why ask the AI to list its plan and wait before it starts?

- A. The AI always does better work once it has written a plan, whatever you reply to it.
- B. Free plans require a plan before any long job, and refuse to start without one.
- C. The plan tells you how many minutes the job will take, so you can plan your day.
- D. A wrong step is cheapest to fix while it is still one line of a plan you can read.

*Choose one.*

**3.** Two learners paste the same brief and file into Claude and ChatGPT, and both apps give the same total. What can they conclude?

- A. Agreement is encouraging but not proof; only their own check of the source decides whether it's right.
- B. The total is correct, because two apps from different companies agreed independently.
- C. The brief is now perfect and needs no more changes, because it worked in both apps.
- D. One app copied the other's answer, so the second result should be ignored completely.

*Choose one.*

**4.** Which line belongs in a brief's constraints?

- A. "The summary is for Mariam, the owner, who reads it on her phone."
- B. "Give me the totals first, then five short bullet points."
- C. "Count each order ID once; flag anything unclear."
- D. "Done means the totals match my own line check exactly."

*Choose one.*

**5.** The brief gave a good result in ChatGPT but a wrong total in Claude. What should you change first?

- A. Rewrite the whole brief from scratch, since part of it clearly didn't work.
- B. Stop using Claude for anything with numbers, and use ChatGPT from now on.
- C. Add "Be accurate and double-check everything" at the very top of the brief.
- D. Find where the wrong total came from first, and change only what caused it.

*Choose one.*

**6.** Hina writes the outcome of her brief as "A good summary of November." What is missing?

- A. A word limit, since a summary has to say how many words it may use.
- B. Mariam's name, since the outcome is where the reader is named.
- C. A list of the AI's steps, since the outcome describes how the work should be done from start to end.
- D. A test that shows the result is right, such as totals matching her line check.

*Choose one.*

**7.** The case facts and the order file disagree about an order. Which part of the brief should say what to do?

- A. Format: the shape the result takes when sources clash.
- B. Context: what to work from, and which source wins if two disagree.
- C. Outcome: what done looks like once the clash is settled.
- D. None: the AI is better placed to decide which source is right.

*Choose one.*

**8.** Why does the bootcamp ask you to write the brief yourself, not with AI?

- A. The brief is your decision about the job; AI may critique it afterwards.
- B. AI can't write in the four-part format, so its briefs come out in the wrong shape.
- C. Free plans don't allow AI to write prompts for other AI apps.
- D. Briefs written by AI are too long to paste into a free plan's chat box.

*Choose one.*

**9.** You want to test your brief, with no one around to read it. Which test is closest to swapping with a colleague?

- A. Ask an AI to rewrite the brief so that it sounds clearer and more professional to any reader.
- B. Run the brief once, and keep it if the result looks fine at a glance.
- C. Ask an AI to list the questions it would need answered, without doing the job.
- D. Count the words, and keep it if it is longer than half a page.

*Choose one.*

**10.** Why does the bootcamp put the order file in a Claude Project called Inkwell?

- A. A Project checks the file for errors before any chat is allowed to use it.
- B. Every chat in the Project can read the file, so you don't paste it again.
- C. Files in a Project stay on your laptop, so they are safe for real data.
- D. A Project makes Claude use a stronger model than an ordinary chat.

*Choose one.*

**11.** Your brief has no line on what to do when something is unclear. What is the AI most likely to do when it meets an odd row?

- A. Stop and ask about the row, since apps are built to check before they guess.
- B. Skip the row and say nothing, because unclear rows are left out by default.
- C. Report it in a separate section, because apps flag odd data unprompted.
- D. Ask, infer, refuse or quietly guess, and a guess looks like a fact.

*Choose one.*

**12.** Hina rewrites her brief in Roman Urdu and asks for the summary in English. What must stay exactly the same?

- A. The definitions: what counts as a sale, owed or neither.
- B. The word order, so the AI reads the parts in the same sequence.
- C. The length, so the AI treats both briefs with the same care.
- D. Nothing needs to match, because the AI translates as it reads.

*Choose one.*

### Answers

<details>
<summary>Open the answers</summary>

**1. B.** The AI guessed what "sales" means because nothing told it; the definition belongs in the context or constraints. Not A: a table of the wrong numbers is still wrong. Not C: "more accurate" doesn't say what to count. Not D: the gap is in the brief, so either app can guess wrong. *Domain 1, Task Definition and Prompting (Prompt Diagnosis and Iteration).*

**2. D.** A plan is short and easy to correct, so mistakes caught there cost almost nothing. Not A: the value comes from you reading and correcting it. Not B: no plan requires it. Not C: a plan lists steps, not a reliable time. *Domain 1, Task Definition and Prompting (Task Decomposition and Sequencing).*

**3. A.** Two models can make the same mistake from the same unclear brief, so agreement isn't proof. Not B: agreement isn't proof. Not C: one good run doesn't show the brief has no gaps. Not D: separate apps don't share chats. *Domain 2, Output Evaluation and Quality Control (Output Evaluation and Fitness for Purpose).*

**4. C.** Rules the work must keep to are constraints. Not A: this is context, the reader. Not B: this is format. Not D: this is the outcome's test. *Domain 1, Task Definition and Prompting (Prompt Construction).*

**5. D.** Diagnose before you change anything: the cause may be a gap in the brief, a problem in the data, a slip by the model, or your own check. Then change one thing, tied to the cause, so you learn what fixed it and keep what works. Not A: throws away the parts that worked, before you know what failed. Not B: blames the app without finding the cause. Not C: adds nothing the AI can act on. *Domain 1, Task Definition and Prompting (Prompt Diagnosis and Iteration).*

**6. D.** An outcome says what should exist when the job is done and how she will know it's right. Not A: length belongs in the format; the outcome needs a test of done. Not B: the reader belongs in the context. Not C: the plan comes from the AI; the outcome is the result and its test. *Domain 1, Task Definition and Prompting (Prompt Construction).*

**7. B.** Context says who the work is for, what to work from, and which source wins. Not A: format is the result's shape, not which source to trust. Not C: the outcome is the result and its test, not the order of sources. Not D: leaving it open invites a guess that looks like a fact. *Domain 1, Task Definition and Prompting (Prompt Construction).*

**8. A.** A brief records what you want and what counts; only you can decide that. Not B: AI can produce the format; the decisions in it must be yours. Not C: no such rule exists; the reason is whose decision the brief is. Not D: length isn't the reason; ownership of the decisions is. *Domain 1, Task Definition and Prompting (Prompt Construction).*

**9. C.** The questions it lists show the gaps a reader would hit; it must not do the job or rewrite the brief. Not A: a polished brief can keep every gap. Not B: a result that looks fine can hide a guess. Not D: length says nothing about gaps. *Domain 1, Task Definition and Prompting (Prompt Construction).*

**10. B.** A Project keeps files and instructions for every chat inside it; Claude Free allows up to five. Not A: a Project stores the file; it doesn't check it. Not C: a Project's files are stored by the company; the case data is practice data. Not D: the model is the same; the Project shares files and instructions. *Domain 5, Configuration and Knowledge Management (Knowledge Management).*

**11. D.** Faced with a gap, an AI may ask, but it is just as likely to guess; the brief should say to list anything odd. Not A: AI apps often fill gaps without asking. Not B: there is no such default; it may count it, skip it or guess. Not C: some may, but you can't rely on it without a constraint. *Domain 1, Task Definition and Prompting (Prompt Construction).*

**12. A.** The language of the brief can change; the definitions in it can't. Not B: word order can change with the language. Not C: length can change; meaning can't. Not D: a translation is something to check; the definitions must match. *Domain 1, Task Definition and Prompting (Prompt Construction).*

</details>

## Reflection

In your notebook, answer in a line or two each:

1. What did my neighbour's question (or my own cold read) show me about my brief?
2. What was hard about writing the brief myself, and how did I get past it?
3. One kind of job at my own work or study that a four-part brief would improve.

## Done when

- [ ] Your four-part brief is in your notebook, written by you, with at least one change from your neighbour's question (or your own cold read).
- [ ] You asked for a plan first, and corrected it or gave the go-ahead.
- [ ] Your second-try totals match your Step 02 line check, or you know exactly why not.
- [ ] You ran the same brief in both apps and noted the differences.

---

[← Step 02: Your First Whole Job](../step-02-your-first-whole-job/README.md) · [Roadmap](../README.md#the-two-modules) · [Step 04: Turn the Result into a Finished Document →](../step-04-finished-document/README.md)
