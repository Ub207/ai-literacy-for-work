# Step 02: Your First Whole Job

Stop asking AI one question at a time and hand it a whole job: the material, the reader and what to hand back. You turn Faraz's November order list into a summary for Mariam, then check it line by line, because what reaches Mariam is still your responsibility.

> 🖋️ **Inkwell's ask:** Every month Mariam asks Faraz, "How did we do?", and every month he spends an evening with a calculator. She wants to know whether AI can produce the November summary, and what someone would still need to check.

> ⏱️ **About 65 minutes. Main app: Claude** (use ChatGPT if Claude says you've reached your limit). Module 1.

## The idea

Most people use AI like a search box: one question, one answer, and they join up the pieces themselves. Today's AI apps can do more. Give them the material and describe the result you want, and they can do the whole job and hand back something nearly finished.

Your role changes. You stop doing the adding up, and you do the two things no AI can do for you:

1. **Describe the job well**: what you're giving it, who the result is for, and what to hand back.
2. **Check what comes back** before anyone relies on it.

This is the **10-80-10** way of working that the whole bootcamp follows:

<img alt="10-80-10: you direct the first 10 percent, AI does the middle 80, you verify the final 10" src="../assets/ten-eighty-ten.png">

| The first 10 percent: you direct | The middle 80 percent: AI does the work | The final 10 percent: you verify |
| --- | --- | --- |
| Say what you want, give the material and set the rules | AI works through the job | Check the result, correct it and decide |

The numbers show roughly how the work is shared, not exact times. The two 10 percents are short, and everything depends on them. A question gets you an answer. A job gets you a result you can use, *if* you do your final 10 percent. That "if" is the rest of this bootcamp.

## What you will make

- A **November summary** for Mariam, from the AI.
- A **line check** in your notebook: every order in the file, checked against the summary.

## Key words

In Urdu and Roman Urdu too: see the [glossary](../docs/glossary.md).

- **10-80-10:** you direct the first 10 percent of a job, AI does the middle 80 percent, and you verify the final 10 percent.
- **Whole job:** a task you hand over complete, with its material and the result you want, instead of a series of questions.
- **Source:** the material the AI must work from. Here, `orders-november.csv`.
- **Spot check:** checking a few items by hand. A **line check** is checking every one.

## Do it

**1. Try it as a question first.** In Claude, start a new chat and send only this:

```text
What were our sales in November?
```

Read the answer. The AI has no idea who "our" is, and no data. Note in your notebook what it did instead: did it ask for the data, explain how to work it out, or invent something?

**2. Open the source.** Open `case/orders-november.csv` from your practice files (it opens in Excel, Numbers, Google Sheets or any text editor). Read it for two minutes. How many rows are there? What do the columns mean? Read the **Facts you can rely on** in [case/README.md](../case/README.md#facts-you-can-rely-on) again.

**3. Hand over the whole job.** Start a **new chat** in Claude. Paste this, then open `orders-november.csv` in a text editor (or the GitHub page), copy all of it, and paste it on the line below:

```text
I work for Inkwell Stationers, a small stationery shop in Karachi. Below is our list of November 2026 orders, one row per order.

Write a short summary of November for Mariam, the owner. She reads it on her phone, so keep it under 200 words. Include:
- total sales for the month
- how much money customers still owe us
- our three best-selling items by value
- anything in the data that looks odd or that she should know about

Here are the orders:
```

**4. Read it as Mariam would.** Is it short? Can she act on it? Does it say anything she'd question? Copy the summary into your notebook under the heading **November summary: first try**.

**5. Do the line check.** This is the slow part, and it's the part that catches errors. In your notebook, write the AI's numbers for **total sales** and **money still owed**. Then go through the file yourself:

- Check each `line_total_rs` with your phone's calculator: `qty` × `unit_price_rs`. There are 24 rows; it takes about 10 minutes.
- Look down the `order_id` column. Does any order appear more than once?
- Look at the `status` column. Which orders count as **sales**? Which are **owed**? Which are neither? (The case README's **Facts** tell you.)

Then work out total sales and money owed **yourself**, and compare them with the AI's.

**6. Ask the AI what it did.** In the same chat, send:

```text
Show me exactly which orders you counted in total sales and which in money owed, as a list of order IDs with amounts. Did you count any order twice? Did you check that each line total equals quantity times price?
```

Compare its list with your own line check. Where do they disagree?

**6b. Ask it to calculate with code.** Claude Free can run code. In the same chat, send:

```text
Now work out total sales and money still owed again by running code on the order list, not by reading it. Show me the code's result, and say which rows the code counted.
```

Code calculates instead of guessing, so its sums are exact. But it counts exactly what it was told to count, from exactly the rows it was given: if it counts a repeated order twice, or a returned order as a sale, its total is exactly wrong. Compare the code's totals with yours, and write in your notebook which problems the code fixed and which it didn't.

**7. Record what you found.** In your notebook, under the summary, write:

```text
AI's total sales:            My total sales:
AI's money still owed:       My money still owed:
Problems the AI missed or got wrong:
Problems the AI caught:
Would I send the first try to Mariam?  Yes / No, because...
```

## Check it

- Did your totals and the AI's agree? If they did, did you check the same three things it should have: the line totals, repeated order IDs, and which statuses count as sales?
- The file has two errors planted in it on purpose, of the kind real order lists have, and one order that looks like a sale but isn't. Your line check should find all three. If you found fewer, compare notes with a neighbour.
- Did the AI's answer to instruction 6 match what it actually did in instruction 3? An AI's account of its own work is a claim, too.

Step 03 fixes the job itself, so the next run gets these right.

## Practice questions

> 📝 For home, or if you finish early. Answer each on your own, without AI, then open the answers.

**1.** Faraz pastes the order file and asks, "Any problems?" The AI says, "No problems found." What is the best next step?

- A. Accept the answer, because the AI read every row of the file before it replied.
- B. Ask the same question again in a fresh chat, and accept the answer if it comes back the same.
- C. Ask the AI to rate its confidence from 1 to 10, and check the file only if it is below 8.
- D. Tell it which problems to look for, such as repeated order IDs, and check a sample yourself.

*Choose one.*

**2.** What is the main difference between asking AI a question and handing it a whole job?

- A. A whole job makes the app switch to a more powerful model than it uses for questions.
- B. A whole job includes the material, the reader and the result wanted, so the AI can finish it.
- C. A question is free on every plan, while a whole job uses up part of a paid plan's monthly allowance of messages.
- D. A whole job lets the AI skip the parts it isn't sure about and finish the rest faster.

*Choose one.*

**3.** The AI's summary says "Total sales: Rs 176,980." You find the file includes unpaid and returned orders, a repeated order and a typed total that is wrong. Where does most of the error come from?

- A. The job never said what counts as a sale, and nobody asked the AI to look for errors in the data.
- B. The AI's arithmetic, which is known to be unreliable when it adds up long lists of numbers.
- C. The free plan, which uses a weaker model that can't tell paid orders from unpaid ones.
- D. The phone screen, which cut off the part of the summary that explained the total.

*Choose one.*

**4.** You ask the AI, "Did you count any order twice?" and it says no. You find one order counted twice. What does this teach?

- A. The AI lied on purpose, so don't use it for numbers.
- B. Your question was worded in a confusing way, and a clearer question would have got the truth.
- C. An AI's description of its own work is a claim you check, not evidence you can rely on.
- D. Free plans can't see repeated rows in a file, so you need a paid plan for this kind of job.

*Choose one.*

**5.** Mariam reads summaries on her phone. Which instruction in the job helps that most?

- A. "Be detailed and thorough, and don't leave anything out."
- B. "Use professional language suitable for a business owner."
- C. "Keep it under 200 words."
- D. "Include every order so that she can see the full picture."

*Choose one.*

**6.** In a new chat, you ask only, "What were our sales in November?" What is the AI most likely to do?

- A. Ask you for the data, explain how to work it out, or make up some figures.
- B. Give the right total: it can reach the shop's records once you mention November.
- C. Refuse to answer, because questions about money need a paid plan.
- D. Look up the shop's sales on the web, since small shops publish them every month.

*Choose one.*

**7.** You ask Claude to recompute November's totals by running code. Its totals still differ from yours. What is the most likely reason?

- A. Code on a free plan rounds every number, so small differences are normal and can be ignored.
- B. Code can't read a CSV file, so it must have guessed the numbers it used instead.
- C. The code counted rows it was told to count, such as a repeat or a return.
- D. Your own total is wrong: code is more accurate than a person doing sums.

*Choose one.*

**8.** The order list has 24 rows and the total will go to the owner. What kind of check should you do?

- A. A spot check of three rows, because errors usually show up near the top of a file.
- B. A line check of every row, because the total depends on every one.
- C. No check: the AI read the whole file, and the file is short.
- D. Ask the AI to check its own work, which is faster than a check by hand.

*Choose one.*

**9.** In 10-80-10, which parts of a job are yours?

- A. The middle 80 percent, since that's where the real work of the job happens.
- B. Only the final 10 percent, since the AI can work out the brief for itself.
- C. All of it, since the AI only types up what you've already worked out.
- D. The first 10 percent, directing, and the final 10 percent, verifying.

*Choose one.*

**10.** A colleague says, "10-80-10 means I spend exactly six minutes of every hour checking." What is wrong with this?

- A. The numbers show roughly how the work is shared, not exact times.
- B. Nothing, because the method fixes how long each part of a job should take.
- C. The checking should take 80 percent, because AI makes so many mistakes.
- D. The checking is optional when the AI's summary looks short and clear.

*Choose one.*

**11.** Which file decides what counts as a sale when the AI and you disagree?

- A. The AI's summary, since it has read the file more quickly and more carefully than you.
- B. A second AI's summary, since two apps that agree have to be right.
- C. The facts in the case README, which say exactly which statuses count as sales.
- D. Whichever total is larger, since a summary that leaves sales out misleads Mariam.

*Choose one.*

### Answers

<details>
<summary>Open the answers</summary>

**1. D.** Naming the problems (repeated order IDs, totals that don't equal quantity times price) gives the AI a target, and your sample tests the result. Not A: reading every row doesn't mean checking every row. Not B: a second run can miss the same things. Not C: a confidence score is not evidence. *Domain 2, Output Evaluation and Quality Control (Output Evaluation and Fitness for Purpose).*

**2. B.** A whole job carries what the AI needs to finish the work. Not A: the model doesn't change with the size of the request. Not C: both are free on a free plan, within its limits. Not D: nothing permits skipping, and you'd want the opposite. *Domain 1, Task Definition and Prompting (Prompt Construction).*

**3. A.** Nobody defined "sales" or asked the AI to look for the data's errors, so it added everything. Not B: the sum of every row is right, but the AI added the wrong rows. Not C: a stronger model given the same job could make the same choice. Not D: nothing was cut off. *Domain 1, Task Definition and Prompting (Prompt Diagnosis and Iteration).*

**4. C.** An AI's description of what it did can be wrong without any intent, so you check it against the work. Not A: it isn't lying on purpose; it produces a likely answer. Not B: the question was clear. Not D: free plans see the same text. *Domain 2, Output Evaluation and Quality Control (Hallucination Detection and Verification).*

**5. C.** A length limit shapes the result for a phone screen. Not A: works against a phone-sized summary. Not B: says nothing about length. Not D: makes it longer, not more useful. *Domain 2, Output Evaluation and Quality Control (Output Adaptation and Format Selection).*

**6. A.** It has no idea who "our" is and no data, so it can only ask, explain or make something up. Not B: nothing gives it the shop's records unless you paste or connect them. Not C: free plans answer questions about money; the data is what's missing. Not D: a shop's sales aren't on the web to find. *Domain 1, Task Definition and Prompting (Prompt Construction).*

**7. C.** Code calculates exactly, but only what it was told to count, from the rows it was given. Not A: code sums exactly; the difference comes from which rows were counted. Not B: code reads the file; it counts what it was told to count. Not D: code can be exactly wrong if the instructions were wrong. *Domain 2, Output Evaluation and Quality Control (Output Evaluation and Fitness for Purpose).*

**8. B.** A spot check covers only a few items; a total someone acts on needs every row checked. Not A: an error can sit in any row, and three rows miss most of them. Not C: reading isn't checking, however short the file. Not D: an AI's account of its own work is a claim, not a check. *Domain 2, Output Evaluation and Quality Control (Output Evaluation and Fitness for Purpose).*

**9. D.** You direct and you verify; AI does the middle 80 percent. Not A: the middle is AI's part; yours are the two ends. Not B: the AI can't know what you want unless you direct it. Not C: in a whole job the AI does the work in the middle. *Domain 4, Workflow Design and Integration (Delegation and Workflow Design).*

**10. A.** The percentages are a rough guide; the two 10 percents are short, and everything depends on them. Not B: it shows a rough share of the work, not a timetable. Not C: the middle 80 is the AI's work, not your checking. Not D: the final 10 percent is never optional. *Domain 4, Workflow Design and Integration (Delegation and Workflow Design).*

**11. C.** The source and its stated facts decide, not the AI's reading of them. Not A: speed of reading isn't authority, and its summary is what's being checked. Not B: two apps can make the same mistake. Not D: size doesn't decide which orders are sales. *Domain 2, Output Evaluation and Quality Control (Output Evaluation and Fitness for Purpose).*

</details>

## Reflection

In your notebook, answer in a line or two each:

1. What did handing over the whole job save me, and what did it not save me?
2. What was hard about the line check, and how did I keep going?
3. One thing I'd put in the job next time.

## Done when

- [ ] Your notebook has the first-try summary, your line check, and your own totals beside the AI's.
- [ ] You found the planted problems (or know which ones you missed, after comparing with a neighbour or, on your own, with the Check it list).
- [ ] You've answered "Would I send the first try to Mariam?" with a reason.

---

[← Step 01: Why AI Sounds Right and Is Wrong](../step-01-why-ai-sounds-right/README.md) · [Roadmap](../README.md#the-two-modules) · [Step 03: Write a Brief and Run It Again →](../step-03-write-a-brief/README.md)
