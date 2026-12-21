# Instructor Guide: Teach AI Literacy for Work

This guide is for anyone who teaches this bootcamp: a trainer with a room of forty, a teacher with a class, or a graduate teaching it to one friend in [Step 10](../step-10-teach-it-forward/README.md). It is public on purpose: **we encourage every graduate to teach the bootcamp once**, so the guide is written for a first-time teacher who has done the steps but never taught them.

The bootcamp has two modules of about 8 and 7 hours, including breaks: **Module 1, Understanding and Using AI** (Steps 01 to 05, in Claude and ChatGPT) and **Module 2, Working with AI Workers** (Steps 06 to 09, in OpenCode from Step 07 on the full AI Worker route, or in Claude and ChatGPT on the browser route). Step 00 is done at home before the first session. Learners work on their own laptops, on free plans and free models, over whatever internet they have.

> [!NOTE]
> **The answers are in a separate file.** The practice case's right totals, replies and supplier are in the [Instructor Key](instructor-key.md), not in this guide or the slides, so a learner reading along isn't handed them. Redo the practice case yourself first (see [Before you teach](#before-you-teach)), then compare with the key. For each step this guide tells you **how to check** a learner's answer from the files, which is exactly what you want them to learn too.

## Contents

- [What you are teaching](#what-you-are-teaching)
- [Before you teach](#before-you-teach)
- [The slide decks](#the-slide-decks)
- [Choose a format](#choose-a-format)
- [Sample timetable: two full days](#sample-timetable-two-full-days)
- [The opening demonstration](#the-opening-demonstration-15-minutes)
- [How each block runs](#how-each-block-runs)
- [Step by step: what to say, what to watch, how to check](#step-by-step-what-to-say-what-to-watch-how-to-check)
- [Final job assessment](#final-job-assessment)
- [What goes wrong in the room, and what to do](#what-goes-wrong-in-the-room-and-what-to-do)
- [After you teach](#after-you-teach)

## What you are teaching

One idea, practised nine times: **hand AI a whole job, check what comes back before anyone relies on it, and decide what AI may do on its own.** Learners climb a ladder (chatbot, AI assistant, AI agent, AI Worker) and at every rung the human part stays the same: the first 10 percent (define the job, give the material, set the rules) and the last 10 percent (check, correct, decide). The AI does the 80 in the middle.

Five habits carry the whole bootcamp. Name them often, in the same words, until learners say them back to you:

1. **Judge an answer by its evidence**, not by how confident it sounds (Step 01).
2. **Brief the whole job** in four parts: outcome, context, format, constraints (Step 03).
3. **Write the checks before the result comes back**, then recompute, trace, match and compare (Step 06).
4. **Decide what AI may do**, must ask first about, and must never do, and let the app enforce what it can (Step 07).
5. **Find where a failure lives** (brief, sources, rules, outside text, or the model) before you change anything (Step 08).

Your three rules as a teacher are the ones in Step 10: **let them catch the AI being wrong, ask don't fix, and stay a learner.** When you don't know, say "let's check", and check together.

## Before you teach

Work through this list in the week before. Tick each item.

- [ ] **Do the bootcamp yourself**, all of Steps 00 to 09, if you haven't. A graduate has already done this.
- [ ] **Redo the practice case**, fresh, in a new notebook: the November totals and money owed (Steps 02 to 04), the paper quote (Step 06), the five replies (Step 07) and the bad run's problems (Step 08). Check your own work the way the steps teach. These are **your answers**. Then compare them with the [Instructor Key](instructor-key.md), and where you differ, work it out again from the files until you see why; never ask AI for the answer and trust it.
- [ ] **Check the free plans** against [What the free plans can do](free-plans.md): sign in to free Claude and free ChatGPT, and confirm projects, canvas, artifacts and incognito or temporary chats still work as the steps describe. Plans change.
- [ ] **Check OpenCode's free models.** Open OpenCode, look at the models marked Free, and run Step 07's instruction 3 once in `inkwell-desk`. The list rotates every few weeks. Note two that work, so you can name them in the room.
- [ ] **Send Step 00 to your learners** a few days before, with a message like: "Please do Step 00 at home on Wi-Fi before we start. Choose your route: the browser route takes about 35 minutes, the full AI Worker route about 75. Bring your laptop, charged, and your charger." Ask them to reply when they've finished it.
- [ ] **Choose your format** (below), and the place: power sockets for every laptop, a screen or a large monitor for your demonstration, and Wi-Fi or a hotspot as a backup.
- [ ] **Find a helper** if you have more than six learners: someone who has done the bootcamp. One helper per ten to fifteen learners works well.
- [ ] **Print or save** the [final job assessment](final-job-assessment.md) sheet, one per learner, and the [example job record](example-job-record.md) to show what good looks like.
- [ ] **Read the speaker notes** for your first two decks the day before: open each deck and press **O**, or print the overview.

## The slide decks

Every block has a slide deck with **speaker notes on every slide**, in the [`slides`](../slides/README.md) folder of your clone: a welcome and opening-demonstration deck, one deck for each of Steps 01 to 09, and a short Step 10 briefing for new teachers. The notes carry this guide's step notes in more detail: what to say, what to ask, timings, what to watch for, and how to check without giving answers.

**How they work:**

- Each deck is one HTML file that opens in any web browser. It works offline, with nothing to install.
- Press **F** for full screen and the arrow keys to move.
- Press **N** to show the speaker notes under the slide.
- Press **O** for an overview of every slide beside its notes, which a teacher can print and keep in hand.

**Open them on the web, or from your clone.** Every deck is also online at [panaversity.github.io/ai-literacy-for-work/slides](https://panaversity.github.io/ai-literacy-for-work/slides/), so you can present from any browser without downloading anything. To work offline, open the `slides` folder of your clone and double-click a deck.

| Block | Deck | On the web |
| --- | --- | --- |
| Welcome and opening demonstration | [00: Welcome and the opening demonstration](../slides/00-welcome-and-opening-demo.html) | [Open](https://panaversity.github.io/ai-literacy-for-work/slides/00-welcome-and-opening-demo.html) |
| Step 01 | [01: Why AI Sounds Right and Is Wrong](../slides/01-why-ai-sounds-right.html) | [Open](https://panaversity.github.io/ai-literacy-for-work/slides/01-why-ai-sounds-right.html) |
| Step 02 | [02: Your First Whole Job](../slides/02-your-first-whole-job.html) | [Open](https://panaversity.github.io/ai-literacy-for-work/slides/02-your-first-whole-job.html) |
| Step 03 | [03: Write a Brief and Run It Again](../slides/03-write-a-brief.html) | [Open](https://panaversity.github.io/ai-literacy-for-work/slides/03-write-a-brief.html) |
| Step 04 | [04: Turn the Result into a Finished Document](../slides/04-finished-document.html) | [Open](https://panaversity.github.io/ai-literacy-for-work/slides/04-finished-document.html) |
| Step 05 | [05: Teach Claude a Skill and Connect It to a Source](../slides/05-skills-and-connectors.html) | [Open](https://panaversity.github.io/ai-literacy-for-work/slides/05-skills-and-connectors.html) |
| Module 2 opening and Step 06 | [06: Check Before You Trust](../slides/06-check-before-you-trust.html) | [Open](https://panaversity.github.io/ai-literacy-for-work/slides/06-check-before-you-trust.html) |
| Step 07 | [07: Your First AI Worker](../slides/07-your-first-ai-worker.html) | [Open](https://panaversity.github.io/ai-literacy-for-work/slides/07-your-first-ai-worker.html) |
| Step 08 | [08: When AI Goes Wrong](../slides/08-when-ai-goes-wrong.html) | [Open](https://panaversity.github.io/ai-literacy-for-work/slides/08-when-ai-goes-wrong.html) |
| Step 09 | [09: Your Final Job](../slides/09-final-job.html) | [Open](https://panaversity.github.io/ai-literacy-for-work/slides/09-final-job.html) |
| Teaching it forward | [10: Teach It Forward](../slides/10-teach-it-forward.html) | [Open](https://panaversity.github.io/ai-literacy-for-work/slides/10-teach-it-forward.html) |

The slides follow the steps, and the step is always the source: if they ever disagree, follow the step.

## Choose a format

The steps carry no calendar (only estimated lengths), so you can run them in any format: [Flexible delivery](flexible-delivery.md) covers university courses, schools, companies, online, self-paced and community groups, and the [localization guide](localization-guide.md) explains how to adapt the practice case to your country and language. Keep the order of the steps, and keep each step in one sitting where you can (Step 07 splits cleanly after instruction 2).

| Format | How to split it |
| --- | --- |
| **Two full days** | Module 1 on the first day, Module 2 on the second. See the sample timetable below |
| **Four half-days** | Steps 01 and 02; Steps 03, 04 and 05; Steps 06 and 07; Steps 08 and 09 (about 3.5 to 4 hours each) |
| **Weekly sessions** | About nine 2-hour sessions, roughly one step each; Step 06 and Step 07 each take a full session |
| **One to three people** (teaching it forward, [Step 10](../step-10-teach-it-forward/README.md)) | Any of the formats above; evenings or weekends work well. Sit beside them rather than in front, and let them drive the keyboard. The opening demonstration and the show-and-tell still work, at a kitchen table |
| **Self-paced** | Learners follow the steps in order on their own; the step times are a guide, and Step 09's show-and-tell becomes a partner check online |

Between Module 1 and Module 2, learners spend 15 minutes choosing the job for Step 09 (Step 05's reflection and Step 09, instruction 1).

## Sample timetable: two full days

The first day has about 6 hours 50 minutes of teaching and 85 minutes of breaks; the second has about 6 hours 5 minutes of teaching and 70 minutes of breaks. Move the breaks to suit local prayer and meal times. If the first day is too long for your room, move Step 05 to the start of the second day, before Step 06.

### First day: Module 1, Understanding and Using AI

| Time | Block | Step |
| --- | --- | --- |
| 0:00 to 0:20 | Welcome and setup check | [Step 00](../step-00-before-you-come/README.md), the last part: fix anyone who isn't signed in to both apps, and ask each learner which route they chose; note any full-route learner who hasn't cloned their fork or installed OpenCode (fix at the first break, on a helper's hotspot if needed) |
| 0:20 to 0:35 | Opening demonstration: watch AI do a business assignment | [Below](#the-opening-demonstration-15-minutes) |
| 0:35 to 1:50 | How AI works, and why it sounds right and is wrong | [Step 01](../step-01-why-ai-sounds-right/README.md) |
| 1:50 to 2:55 | Your first whole job | [Step 02](../step-02-your-first-whole-job/README.md) |
| 2:55 to 3:15 | Break | |
| 3:15 to 4:30 | Write a brief and run the job again | [Step 03](../step-03-write-a-brief/README.md) |
| 4:30 to 5:20 | Meal break | |
| 5:20 to 6:50 | Turn the result into a finished document: Claude Docs, plus a Sheet, Slides, Whiteboard or Design | [Step 04](../step-04-finished-document/README.md) |
| 6:50 to 7:05 | Break | |
| 7:05 to 8:05 | Your own skill, and a connector to an official source | [Step 05](../step-05-skills-and-connectors/README.md) |
| 8:05 to 8:15 | Recap of Module 1. Learners choose their Step 09 job (15 minutes) at home before Module 2 | Step 09, instruction 1 |

### Second day: Module 2, Working with AI Workers

| Time | Block | Step |
| --- | --- | --- |
| 0:00 to 0:15 | Recap of Module 1, and the climb ahead | Three learners each say one thing that went wrong in Module 1 and how they caught it. Then show the ladder from the README: Module 1 was chatbot and AI assistant, in Claude and ChatGPT; Module 2 is AI agent and AI Worker, in OpenCode |
| 0:15 to 2:00 | Write your checks before the run, and trace claims to their sources | [Step 06](../step-06-check-before-you-trust/README.md) |
| 2:00 to 2:45 | Your first AI Worker in OpenCode: standing rules and limits | [Step 07](../step-07-projects-and-rules/README.md), instructions 1 and 2 |
| 2:45 to 3:05 | Break | |
| 3:05 to 3:50 | Your first AI Worker: drafting, checking and testing the limits. If the room is behind, commit and push becomes home work | Step 07, instructions 3 to 8 |
| 3:50 to 4:30 | When AI goes wrong, and the responsible-use round | [Step 08](../step-08-when-ai-goes-wrong/README.md) |
| 4:30 to 5:20 | Meal break | |
| 5:20 to 6:35 | A final job from start to finish | [Step 09](../step-09-final-job/README.md) |
| 6:35 to 7:00 | Show-and-tell: present the job you checked (scored on the final job assessment) | Step 09, instruction 7 |
| 7:00 to 7:15 | Look ahead: MCP Apps, ambient AI Workers (Claude Duet, OpenAI Dots), the three layers (chat, proactive, hands-on), and why professionals use a paid plan and Claude Desktop's Chat and Code tabs | [Step 09, Look ahead](../step-09-final-job/README.md#look-ahead-where-ai-work-is-going-about-15-minutes) |

## The opening demonstration (15 minutes)

Before learners touch a keyboard, show them what is possible, and what is still their job. Project your screen; with one or two learners, just turn your laptop round.

1. **The assignment (2 minutes).** Show the Inkwell files: the order list, the policy, the five customer emails and the paper quotes. "This is a Monday morning's work for a small business. Watch."
2. **One brief, five results (6 minutes).** In a fresh Claude or ChatGPT chat, paste all four files and this brief:

```text
I run Inkwell Stationers. Using the files below, prepare: (1) a five-line management summary of November, (2) the total paid sales and money still owed, (3) draft replies to the five customer emails that follow the policy, (4) a recommendation for which paper quote to accept, and (5) a list of actions for me this week. Mark anything you're unsure about.
```

3. **Read it aloud (3 minutes).** Let the room see how much came back, how fast, and how good it looks.
4. **Find one mistake (4 minutes).** Pick one figure or one reply and check it in front of them: recompute a total, or trace a reply to the policy. Most runs have at least one error; the bad run in `case/bad-run/` shows the kinds to expect. If this run is clean, check anyway and say so: "Clean this time. We only know because we checked." End with: "AI did eighty percent of this in two minutes. The other twenty percent, deciding what to ask and checking what came back, is what you'll learn in this bootcamp."

Don't reveal the right totals or the right quote: learners find them in Steps 02 to 06.

## How each block runs

Every step block has the same shape, so learners know what comes next:

1. **Ten minutes of concept** from the front, using the step's slide deck (or, with no screen, the step's **The idea** section, which is short enough to talk through). The **Say it** line in the step notes below is the heart of it.
2. **Do it.** Learners follow the step's instructions. You and your helpers walk the room, and ask "how do you know?" more than you answer.
3. **Five minutes of "what did you find?"** Ask two or three learners to read out what their AI got wrong, and how they knew. This is the moment the lesson lands, so don't skip it, even when you're behind.

The **Practice questions** at the end of each step are for home, or for anyone who finishes early. Learners answer on their own, without AI, then open the answers. The **Reflection** is for the notebook; a minute of it at the end of a block is enough.

**When you're behind:** cut the optional parts first (Step 01's Urdu test, Step 03's instruction 9, Step 08's second view), never the checks. A step done with its checks is worth more than two steps without.

## Step by step: what to say, what to watch, how to check

For each step: the **say it** line to open with, what to **watch for** as you walk the room, and **how to check** a learner's answer from the files. Your own redone practice case, compared with the [Instructor Key](instructor-key.md), is your reference.

### Step 00: Before You Come (at home)

- **Say it:** "Setup at home, so our time together is for the work."
- **Two routes.** The **browser route** (Part A only: both chat apps, training off, a notebook, the practice files from a ZIP, about 35 minutes) and the **full AI Worker route** (Part B adds GitHub Desktop, a fork and clone, and OpenCode, about 75 minutes). Both finish the bootcamp; nothing in the final job assessment depends on the route. Recommend the full route, never require it: absolute beginners, shared office laptops and very old laptops do better on the browser route.
- **Watch for:** learners who arrive without Part A done. Note names in the welcome; fix them at the first break, not during it. A full-route learner whose Part B failed moves to the browser route for now.
- **How to check:** everyone shows both chat apps signed in and the practice files open. Full route: OpenCode with `inkwell-desk` open and a reply from a free model, and GitHub Desktop showing their own fork (`<their-username>/ai-literacy-for-work`, not `panaversity`'s).

### Step 01: Why AI Sounds Right and Is Wrong

- **Say it:** "An AI writes the most likely next words. Likely isn't the same as true, so we judge an answer by its evidence."
- **Watch for:** learners who mark a "source" as real because the title looks right. Ask: "Did you open it? Are the authors and the year right?" And learners who write "trust it when it sounds sure" as their rule.
- **The free Claude toolkit:** walk through the step's toolkit table in two minutes, as a map of Module 1, not a lecture. Learners meet each feature when a step uses it. Skills and connectors get their own step (Step 05), so just name them here.
- **How to check:** Inkwell is made up, so any owner or history an app gives is invented. For the sources, open one yourself in front of the learner. A good rule in instruction 8 names **evidence**: a source opened, a number worked out, a fact checked.

### Step 02: Your First Whole Job

- **Say it:** "Hand over the whole job, then check it, because what reaches Mariam is your responsibility."
- **Watch for:** learners who check the AI's sum against the AI's own table. The line check goes back to `orders-november.csv`.
- **How to check:** the file has two planted errors and one order that looks like a sale but isn't (the step says so). Ask the learner to show you three things in the file: a row where quantity times price doesn't equal the line total; an order ID that appears twice (sort or scan the ID column); and which statuses count as a sale. Then compare their totals with your own. If they differ, ask them to recount one customer's orders aloud with you.
- **Instruction 6b (code):** the lesson is that code is exact about what it was told, not right about what it should count. Ask: "Did the code's total match yours? If not, which rows did it count that you didn't?"

### Step 03: Write a Brief and Run It Again

- **Say it:** "Most bad results come from a job that left something out. Four parts: outcome, context, format, constraints."
- **Watch for:** briefs written by AI (the brief is the learner's decision), and constraints that don't say what to do when something is unclear. Make sure the plan-first line is used.
- **How to check:** the second run's totals should match the learner's own Step 02 line check. If two apps agree, that's a sign, not proof: ask "and what does your line check say?" The colleague test (instruction 3) is the real test of a brief: could a neighbour do the job without asking a question?
- **The Inkwell Project (instruction 7):** make sure every learner ends Step 03 with a Claude Project holding the order file. Step 04 runs inside it. If a learner already has five Projects, they archive one or use a plain chat and paste the file.

### Step 04: Turn the Result into a Finished Document

- **Say it:** "A right answer in a chat isn't finished work. Shape it for the reader, and lose nothing true on the way."
- **Watch for:** caveats dropped from the memo (the most common failure), and new numbers that weren't in the checked summary. For Faraz's Urdu or Roman Urdu message, order IDs or amounts changed in translation.
- **How to check:** the compare table (instruction 4). Every caveat counted in instruction 1 must be in the memo. Every customer in Faraz's message must be an unpaid order in the learner's checked table, once each, with the same ID and amount. A good learner checks the translation by asking the other app to translate it back, then traces each ID and amount.
- **The extra deliverable (instruction 3b):** a Sheet, Slides, a Whiteboard or a Design. Slides and designed pages are where new numbers appear (a made-up percentage, a rounded total), because they look like they need one. Every number on them must be in the checked summary. If a learner's app doesn't show the one they chose, an artifact is fine.

### Step 05: Teach Claude a Skill and Connect It to a Source

- **Say it:** "A skill is instructions you write once, so any chat can do the job your way. A connector brings in a source. You still test the one and trace the other."
- **Watch for:** skills written by AI (the instructions are the learner's own, from Steps 03 and 04), a ZIP whose folder name doesn't match the skill's `name` (the usual upload error), and tests run inside the *Inkwell* Project, where the Project's instructions can carry the format instead of the skill. For the connector: learners who choose **allow always**, and who skip the three questions or copy them from a neighbour.
- **How to check:** there is no single right skill. Ask the learner to show you their `SKILL.md` (it must be their text), the two tests in the notebook (it loaded for the memo, not for the birthday message), and the memo's compare check against their checked summary: same numbers, every caveat kept. For the connector, ask them to open the page one step came from and show you the step on it. Their real-account decision should keep sending as **ask first** at the least, and they connected no real account.
- **The two bootcamp skills:** point learners to [skills/README.md](../skills/README.md) after instruction 7: practice-questions (a quiz on any step's questions) and job-record-checker (what a partner will look for, without a score). Optional; most learners add them at home. Full-route learners already have both in OpenCode (they work by reading there, because the desk denies commands). Try both yourself first.
- **The connector demonstration (optional, 5 minutes):** if you want to show a connector that reaches a real account, connect a practice Google account or calendar on your own laptop, show Claude reading it and asking permission before it acts, then disconnect. Learners don't connect real accounts in the bootcamp.
- **If Claude is at its limit, or the account can't add skills or connectors:** the learner takes the step's **manual route** (skill pasted into a fresh chat, answer checked against Microsoft's own page), which finishes the step; or pairs with a neighbour for the tests.

### Step 06: Check Before You Trust (Module 2 starts)

- **Say it:** "Write your checks before the result comes back, or the result will write them for you." This is the step the bootcamp turns on; protect its time.
- **Watch for:** checks written after the run (look at the notebook order), recomputes copied from the AI, and "cheapest per ream" taken as "cheapest". Learners who accept because ChatGPT and Claude agreed.
- **How to check:** the learner's recompute should put all three quotes on the same footing: **the total cost of 100 reams, delivered, with tax**, and a delivery date checked against 11 December. Ask them to show you, for each quote, the price basis (per ream or per box?), whether tax is included, the delivery fee and the delivery days, each traced to a line in `supplier-quotes.md`. Compare with your own recompute. The job record must say **who decides** (look it up in the policy's section 8 together, if they're unsure).

### Step 07: Your First AI Worker

- **Say it:** "Three layers: the AI is told (AGENTS.md), the app enforces (opencode.jsonc), and you read every change (GitHub Desktop). Nothing is kept until a person has read it."
- **Watch for:** learners who open the whole bootcamp folder instead of `inkwell-desk` (the agent then writes without asking); rules asked from the AI instead of written from the policy; "allow always" clicked without thought; Email 3's note followed.
- **Routes:** full-route learners work in OpenCode; browser-route learners follow the step's *The browser route* section, in a Claude Project, and skip instructions 4b and 8. Pair one of each if you can: the browser-route learner sees what an enforced limit adds. Step 07's second part is the fullest block of the bootcamp; if the room is behind, make the commit and push (instruction 8) home work, but never skip reading the changes.
- **How to check:** for each draft reply, ask the learner which policy section allows it, and read that section together in `shop-policy.md`. Check the order and its date in `orders-november.csv` (how many days since purchase?) for the returns and refunds. Any refund or discount over the limits, any delivery promise and Email 3 must be on the "Needs Mariam" list with a holding reply. On the full route, the policy edit test must say "Permission denied" or similar, and the learner should point to the line in `opencode.jsonc` that caused it. GitHub Desktop must show changes only to `AGENTS.md` and `drafts/`.

### Step 08: When AI Goes Wrong

- **Say it:** "Find where the failure lives before you fix anything. 'Use a better model' is almost never the answer."
- **Watch for:** problem lists without evidence, and fixes that blame the model. Let the second view in OpenCode come last, after the learner's own diagnosis.
- **How to check:** each problem in the learner's table should point to a line in `case/bad-run/what-came-back.md` and to the evidence that it's wrong: their Step 02 numbers, or a section of the policy. There are more than five problems. For each, ask "which of the five places does it live in: brief, sources, rules, outside text or the model?" Look hard at what the brief's "be helpful and keep customers happy" pushed the AI towards. Compare the one change with a neighbour's: the best change covers the most rows. The responsible-use round has its good answers in the step, inside the fold; let pairs decide first.

### Step 09: Your Final Job

- **Say it:** "Everything together, on a job of your own. Your job record is the proof."
- **Watch for:** private or confidential material (stop it kindly: practice-safe material only, and the fork is public); checks written below the result; decisions with no "who decides next".
- **The AI Worker challenge:** learners may take it instead of a job of their own: a small AI Worker with written limits, run on two different sets of practice inputs. Encourage it for confident learners; the second run is the evidence that standing rules hold on a new case.
- **How to check:** you can't know the answer to a learner's own job, and you don't need to. Check the method: checks above the result, at least one recompute or trace with evidence the learner produced, **the deliverable itself** (or a rejection with evidence and a recovery plan), a decision with a reason, and who decides next. Score it on the [final job assessment](final-job-assessment.md).
- **Look ahead (15 minutes, after show-and-tell):** the end of Module 2. Show, don't sell: if you have a paid plan, open Claude Desktop and show the **Code** tab working on a copy of `inkwell-desk` for two minutes, and show an MCP App (an interactive connector) on your own practice account. Then link it to what they learned: an ambient AI Worker such as Claude Duet or OpenAI Dots acts while you're away, so it needs exactly the limits, checks and job records of Steps 06 to 09. Be honest that a paid plan isn't needed to finish, and that work data needs the employer's permission (often a business plan). Learners write their three Look ahead lines in the notebook.

### Step 10: Teach It Forward (after the bootcamp)

- **Say it, at the end of Step 09:** "You've finished the bootcamp. The best next step is to teach it once to someone new. This guide and the slides are yours." Deck 10 is a 20-minute briefing for graduates who want to teach: it has no slot in the two-day timetable, so run it after the bootcamp, online, or share the deck for them to read.
- **How to check:** a teaching record from the [template](../templates/teaching-record.md), with a line from one of their learners.

## Final job assessment

Each learner's Step 09 job record is scored on the [final job assessment](final-job-assessment.md): it meets the standard at 70 points out of 100, with the three must-haves (an independent check with real evidence; the finished deliverable shown, or a justified rejection with a recovery plan; and safe data). Show-and-tell runs in **pairs**, so it scales to any room: each learner presents to a partner for two minutes, and the partner scores the record on the sheet. You and your helpers then check a sample (at least one record in five, and every record scored near 70), and settle disagreements. The score is based on the record, not on the noise of the room. With one or two learners, score the records together with them.

## What goes wrong in the room, and what to do

| Problem | What to do |
| --- | --- |
| A learner can't sign in: the email code doesn't arrive | Step 00 asks them to sign in at home. If they didn't, pair them with a neighbour for the first hour and fix it at the first break, not during the welcome |
| "You've reached your limit" in Claude | Switch to ChatGPT for the rest of the step. Every step works in either app. Say it out loud to the room the first time it happens: it's expected |
| ChatGPT won't take another upload | Paste the file's text instead. The steps already ask for pasting |
| The network is slow | Learners don't need to download anything during class; Step 00 has them download the practice files at home |
| The network or an app is down for everyone | Switch to the paper route: learners do the checks by hand on the practice files (Steps 02, 06, 07 and 08 work on paper, using the AI results in [`case/offline/`](../case/offline/README.md): the bad run for Steps 02, 07 and 08, and a planted supplier recommendation for Step 06), and run the AI part when the network returns |
| OpenCode won't install or run (very old laptop) | Move the learner to the browser route: Step 07's Claude Project and Step 08's ChatGPT second view. Nothing in the final job assessment depends on OpenCode |
| A free model in OpenCode stops answering, or has gone | Choose another model marked Free, or a Gemini model if the learner connected a Google AI Studio key in Step 00. The list rotates every few weeks: check it the week before and update `docs/free-plans.md` |
| A learner wants to add a key in class | Not during the sessions: new accounts and keys cost time and a key is a password. The Google key is an optional Step 00 item, done at home; OpenRouter is for afterwards (`docs/free-plans.md`). Helpers may keep their own keys on the demo laptop as a backup |
| The agent writes a file without asking | The learner opened the whole bootcamp folder, or a folder without `opencode.jsonc`. They must open the `inkwell-desk` folder itself |
| GitHub sign-up or cloning fails in the session | Download the bootcamp as a ZIP from the green **Code** button, unzip it to Documents, and open its `inkwell-desk` in OpenCode. They skip the commits; everything else works. Fix GitHub at a break |
| GitHub Desktop shows changes outside `drafts/` and `AGENTS.md` | The learner opened the whole bootcamp folder, or a folder without `opencode.jsonc`, in OpenCode. Discard those changes in GitHub Desktop (right-click, **Discard changes**) and reopen `inkwell-desk` itself |
| A learner is about to commit private material | Stop them: the fork is public. Keep that job folder outside the clone |
| A learner clicks "allow always" on a write | Fine for `drafts/`, but use it to teach: they just turned an "ask first" into a "may do". Ask whether Mariam would agree |
| A learner's AI gets everything right | Good: ask them to check it properly anyway. Then ask them to try the job in the other app, or in a fresh chat, and compare. The same brief doesn't give the same answer twice |
| A learner pastes real work or customer data | Stop them kindly, and point to Step 00's privacy rules. Practice data only, until they know their employer's rules |
| A learner asks which app is better | Neither is the answer. Step 03 runs the same job in the other app to show that the brief matters more than the app |

## After you teach

- **Write your teaching record** ([template](../templates/teaching-record.md)): who you taught, how, what they found, what went wrong and what you'd change. Step 10 asks for it.
- **Ask your learners to teach it forward.** It isn't required to finish, but it's how the bootcamp spreads. Point them to [Step 10](../step-10-teach-it-forward/README.md) and to this guide.
- **Improve the bootcamp.** If a prompt, a link or an instruction confused your learners, open an issue on the bootcamp's GitHub page saying what happened. Never put anyone's personal details in it.
- **Point them to what comes next.** Seven more bootcamps go further, starting with *Put AI Workers to Work* ([Next steps](../README.md#next-steps-seven-more-bootcamps)). Deck 09 has a slide on them.
- **Don't hand out the answers.** The [Instructor Key](instructor-key.md) is in the repo so every teacher has it, but don't paste it, or your own answers, into a group chat or a slide. A learner who copies an answer loses the one thing the bootcamp teaches: checking.
