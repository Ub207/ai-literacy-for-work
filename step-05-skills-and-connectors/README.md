# Step 05: Teach Claude a Skill and Connect It to a Source

You've written the same instructions several times now. A **skill** lets you write them once, so any chat can do the job your way. A **connector** lets Claude reach a source outside the chat. You build your own skill for Mariam's monthly memo, test that it loads when it should (and only then), and connect Claude to an official documentation source, then check what it brings back.

> 🖋️ **Inkwell's ask:** Mariam wants every monthly memo to look the same, without anyone explaining the format again. And Hina keeps asking AI how to do things in Excel, and twice it named menus that don't exist.

> ⏱️ **About 60 minutes. Main app: Claude** (skills and connectors are on Claude Free). ChatGPT has its own versions; what its free plan offers changes, so instruction 10 says how to look. Module 1, the last step.

## The idea

Since Step 02 you've been handing AI the same kind of guidance again and again: who the reader is, what format, what to keep. There are four places to put guidance like that, and each fits a different job:

| Where | What it is | Good for |
| --- | --- | --- |
| **A prompt** | What you type or paste in one chat | A one-off job |
| **Project instructions** | Standing instructions for every chat inside one Project (Step 03) | One area of work, with its files |
| **A skill** | A small folder of know-how: a `SKILL.md` file with a **name**, a **description** that says *when* to use it, and **instructions** that say *how* | A job you repeat, in any chat: Claude reads every skill's description, and loads a skill only when the job matches |
| **A connector** | A link from Claude to another app or service (built on MCP, the Model Context Protocol), so it can look things up there, and sometimes act there | Information or actions that live outside the chat |

A skill is **instructions**, so it can still be missed or ignored, just like a brief: you test it. A connector brings in a **source**, so what it returns is something you trace, like any other source. Neither replaces your checks.

Connectors need one more habit. Before you connect anything, answer **three questions**:

1. **What can it read?** Public pages, or your email, files and calendar?
2. **What can it do?** Only look things up, or also write, send, delete or buy?
3. **Whose account is it?** No account, a practice account, or your real one?

When Claude wants to use a connector's tool, it asks you first, and you can allow it once or always. That is **may do, ask first, never** again: reading public pages can be a may do; anything that writes or sends stays ask first; and in this bootcamp, connecting your real work or personal accounts is a never. A connector to a real account reaches real data, so it waits until you know your employer's rules.

## What you will make

- **Your own skill**, `inkwell-monthly-memo`, written by you, packaged by Claude, uploaded and turned on.
- **Two tests** of it in your notebook: one where it should load, one where it shouldn't.
- **A connector** to Microsoft Learn, Microsoft's official documentation, which needs no account and can only read public pages, with your three answers written first.
- **A traced answer**: one step from a connector answer, checked against the page it cites.

## Key words

In Urdu and Roman Urdu too: see the [glossary](../docs/glossary.md).

- **Skill:** a folder of know-how (`SKILL.md`, plus any files it needs) that Claude loads when a job matches its description.
- **Description (of a skill):** the line that tells Claude *when* to use the skill. If it doesn't match how people ask, the skill never loads.
- **Connector:** a link that lets Claude look things up, or act, in another app or service.
- **MCP (Model Context Protocol):** the open standard most connectors are built on, so one connector can work in many AI apps.
- **Tool permission:** Claude's request to use a connector's tool, which you allow once, allow always, or refuse.

## Do it

> 🔁 **Can't upload a skill or add a connector?** Some accounts can't: a work account whose organisation turns these off, or a free account whose one custom connector is already in use. Take the **manual route**: write your skill in your notebook (instruction 2), then paste it at the top of a fresh chat as instructions and run both tests (instructions 5 to 7). For the connector, answer the three questions (instruction 8), ask the PivotTable question with web search on, and check the answer against Microsoft's own page, [Create a PivotTable to analyze worksheet data](https://support.microsoft.com/en-us/office/create-a-pivottable-to-analyze-worksheet-data-a9a84538-bfe9-40a9-a8e9-f99134456576). In your notebook, write what the skill and the connector would have done for you automatically, and which permissions they would have needed. The manual route finishes the step.

**1. Turn on what skills need.** In Claude, open **Settings**, then **Capabilities**, and make sure **Code execution and file creation** (in newer layouts, **Create and edit files**) is on: skills need it. Then open **Customize**, then **Skills**, and look at the example skills Anthropic provides. Each one shows its name and description. Pick one and read its description: when would Claude load it?

**2. Write your skill yourself.** In your notebook, write your skill from your Step 03 brief and what you learned in Step 04. Use this shape, and fill in the instructions in your own words:

```text
---
name: inkwell-monthly-memo
description: Use when Mariam at Inkwell Stationers asks for a monthly results memo, or when a checked monthly sales summary needs to become a one-page memo for her.
---

# Inkwell monthly memo

Who it's for:
Format:
What to put first:
What must always be kept:
What never to do:
If something is unclear:
```

Write at least one line under each heading. The last three matter most: from Step 04 you know what an AI drops when it makes something tidy. Don't ask AI to write the instructions: you're the one who knows what Mariam needs.

**3. Have Claude package it.** In Claude, start a new chat (outside your *Inkwell* Project), paste your whole skill, and add:

```text
Package the text above, exactly as written, as an Agent Skill I can upload to Claude: a folder named inkwell-monthly-memo containing SKILL.md, zipped so that the folder sits at the top of the ZIP. Don't change my wording. If anything in it is unclear or breaks the skill format, tell me instead of fixing it.
```

Download the ZIP file and save it in your **My AI work** folder (Step 00), not inside your clone of the bootcamp. Before you upload it, ask Claude to show you the `SKILL.md` inside, and check it's your text, word for word.

**4. Upload it and turn it on.** In **Customize**, then **Skills**, choose **Add** (or **+**), upload your ZIP, and make sure the skill is switched on. If the upload is refused, read the message: the usual cause is the folder name not matching the skill's `name`.

**5. Test it where it should load.** Start a **new chat, not in a Project**, so nothing else carries your format. Paste your checked second-try summary from Step 03, and send:

```text
Make Mariam's memo for November from this summary.
```

Look for a sign that Claude used your skill (it usually shows the skill's name while it works). Then check the memo against **every line** of your instructions, and run your Step 04 compare check on it: same numbers, every caveat kept. Write in your notebook which lines it followed and which it missed.

**6. Test it where it shouldn't load.** In another new chat, send:

```text
Write a short, friendly message wishing Faraz a happy birthday from the Inkwell team.
```

Your memo skill should **not** load: a birthday message isn't a monthly memo. If it did, your description is too broad.

**7. Improve it once.** If either test went wrong, find where the failure lives. The skill didn't load when it should have, or loaded when it shouldn't: fix the **description**. It loaded but missed a rule: fix that **instruction**. Change one thing, ask Claude to repackage the ZIP, upload it again (replacing the old one), and repeat the test that failed.

> 🧰 **Two skills made for this bootcamp.** Now that you can upload a skill, you can add two that were written for this bootcamp: **practice-questions** (it quizzes you on any step's practice questions, one at a time) and **job-record-checker** (it shows you what your partner will look for in your job record). Both are optional and free: see [skills/README.md](../skills/README.md). Add them to Claude now or at home. On the full route they're already in OpenCode, from Module 2 on: nothing to install.

**8. Answer the three questions, then connect a source.** Hina's problem is AI inventing Excel menus. A connector to an official source helps. Microsoft publishes one for its documentation, called **Microsoft Learn**. First, in your notebook, answer the three questions for it:

```text
CONNECTOR: Microsoft Learn
What can it read?
What can it do?
Whose account is it?
My decision (may do / ask first / never), and why:
```

Then compare your answers with Microsoft's own description of it on its [Microsoft Learn MCP Server page](https://learn.microsoft.com/en-us/training/support/mcp). If they differ, correct them before you go on. Then add it. In **Customize**, then **Connectors**, choose **Add**, then **Custom**, then **Web**. Name it `Microsoft Learn` and enter this address:

```text
https://learn.microsoft.com/api/mcp
```

It needs no sign-in. Claude Free allows **one** custom connector at a time; you can remove this one after the bootcamp.

**9. Use it, then trace it.** Start a new chat, turn the connector on for the chat (in the **+** menu, under **Connectors**), and send:

```text
Using Microsoft Learn, explain how to make a PivotTable in Excel that totals sales by customer. Give numbered steps, and after each step, the link to the Microsoft page it comes from.
```

When Claude asks permission to use the connector's tool, choose **allow once**, not always: you're still learning what it does. When the answer comes back, **open one link** and trace two of the steps to that page. Is each step really there? Then ask the same question in a chat with the connector **off** and web search off. Which answer names menus you could find on the page? Microsoft's own instructions are on [Create a PivotTable to analyze worksheet data](https://support.microsoft.com/en-us/office/create-a-pivottable-to-analyze-worksheet-data-a9a84538-bfe9-40a9-a8e9-f99134456576) if you want a third comparison. Write what you found.

**10. Look in ChatGPT, and decide about real accounts.** In ChatGPT, open its settings and look for **skills** and **apps** (its name for connectors). What its free plan offers changes, so just note what you see; if you try one, the same three questions apply first. Then, in your notebook, answer the three questions for one connector that reaches a **real** account, such as Gmail or Google Drive, and write what you'd allow: may it read? draft? send? Don't connect it. Your instructor may demonstrate one.

## Check it

- **The skill is yours:** the `SKILL.md` in the ZIP is your text, and its name, description and folder all match.
- **The two tests:** it loaded for the memo and stayed out of the birthday message. If not, you changed the description or one instruction, and the failed test now passes.
- **The memo still gets checked:** same numbers as your checked summary, every caveat kept. A skill makes a format repeatable; it doesn't make the numbers right.
- **The connector:** your three answers are written above the connection, and you traced at least two steps of its answer to the page it cited.
- **Real accounts:** you wrote a decision for one, and connected none.

## Practice questions

> 📝 For home, or if you finish early. Answer each on your own, without AI, then open the answers.

**1.** Your skill inkwell-monthly-memo never loads when someone asks "Can you do this month's report for Mariam?" What is the most likely cause?

- A. Free plans only load a new skill after it has been switched on for at least one full day.
- B. Its description doesn't match the words people use when they ask for this job.
- C. The instructions are too short, so Claude decided they weren't worth reading this time.
- D. Skills only work inside a Claude Project, and this one isn't in one.

*Choose one.*

**2.** Why might you put the memo format in a skill rather than in your Inkwell Project's instructions?

- A. A skill makes the numbers in the memo correct, so the Step 04 compare check is no longer needed.
- B. Project instructions are deleted after a week on the free plan, but skills are kept for good.
- C. Claude can ignore Project instructions, but it has to follow every line of a skill exactly.
- D. It's available in every chat, loading only when the job in front of Claude is a monthly memo.

*Choose one.*

**3.** A colleague wants to connect Claude to their Gmail. What should they find out before connecting it?

- A. Exactly what the connector would be able to read and do inside that account.
- B. Whether its logo is shown among the featured connectors in Claude this month.
- C. How much faster it finds an email than searching the inbox by hand would.
- D. Whether other people in the office have already connected their own inboxes to it.

*Choose one.*

**4.** A connector can send emails. Claude asks your permission to use its send tool for a reply it has drafted. What is the best choice?

- A. Allow always, so Claude stops asking.
- B. Refuse, and remove the connector too, since a tool that can send shouldn't be connected.
- C. Allow it once, after reading the reply it is about to send for you.
- D. Allow always, but only on the days when you plan to read your sent folder that evening.

*Choose one.*

**5.** A connector to official documentation gives you numbered steps, each with a link to the page it came from. What makes it safe to follow them?

- A. The links prove each step is right, because the connector only reads official pages.
- B. It came through a connector, so nothing in it is invented.
- C. Asking Claude to confirm that each step was copied exactly from the page it links.
- D. Opening a cited page yourself and finding each of the steps written there.

*Choose one.*

**6.** You need a one-off answer about a supplier's delivery date, and you'll never ask again. Where should the guidance go?

- A. In the prompt for that chat, since the job won't come up again.
- B. In a new skill, so Claude can load it whenever the date comes up again.
- C. In your Project's instructions, so every chat in it knows the date.
- D. In a connector, so Claude can reach the supplier's own systems.

*Choose one.*

**7.** Your memo skill loaded when you asked for a birthday message for Faraz. What should you change?

- A. The instructions, so the skill writes better birthday messages too.
- B. Nothing: a skill that loads more often is more useful.
- C. The description: it is too broad, so it matches jobs it shouldn't.
- D. The folder name, so Claude stops finding the skill so easily.

*Choose one.*

**8.** Your skill loads for the November memo, but the memo drops the caveats your skill says to keep. Where does the failure live?

- A. In the description, since a description that loads the skill controls what it keeps.
- B. In that instruction: it loaded, but the rule was missed or unclear.
- C. In the ZIP file, since the upload must have lost part of your text.
- D. Nowhere: skills only suggest a format, so missed rules are expected.

*Choose one.*

**9.** Your skill makes the memo in exactly the right format every time. Do you still need the compare check?

- A. No, because a skill that loads correctly has already checked the numbers.
- B. No, because the skill was tested twice when you uploaded it.
- C. Only if the memo is for a new month that the skill hasn't seen before.
- D. Yes: a skill makes the format repeatable, not the numbers right.

*Choose one.*

**10.** Claude refuses to upload your skill's ZIP. What is the usual cause?

- A. The folder name doesn't match the skill's name, or the folder isn't at the top of the ZIP.
- B. Free plans can't upload skills, so you need a paid plan for this.
- C. The skill is too short; Claude needs at least a page of instructions before it accepts an upload.
- D. The description mentions a person's name, which Claude doesn't accept.

*Choose one.*

**11.** What does MCP, the Model Context Protocol, make possible?

- A. It lets a model learn new facts permanently, so its cutoff moves forward.
- B. It guarantees that every answer from a connector is correct.
- C. One connector built on the standard can work in many AI apps.
- D. It makes a chat private, so the company can't keep any of it.

*Choose one.*

**12.** You're trying the Microsoft Learn connector for the first time, and Claude asks to use its search tool. What should you choose, and why?

- A. Allow always: a tool that only reads public pages can't give a wrong answer.
- B. Allow once, because you're still learning what the tool does.
- C. Refuse: a connector that runs tools is a risk you don't need to take.
- D. Allow always, since asking each time slows the work and teaches nothing.

*Choose one.*

### Answers

<details>
<summary>Open the answers</summary>

**1. B.** Claude reads each skill's description to decide when to load it; a description that only says "memo" may never match a request for a "report". Not A: a skill can be used as soon as it is uploaded and switched on. Not C: Claude chooses a skill by its description, not by the length of its instructions. Not D: skills work in any chat, inside a Project or not. *Domain 5, Configuration and Knowledge Management (Persistent-Instruction Design).*

**2. D.** Project instructions apply only inside one Project, to every chat there; a skill is available everywhere and loads when its description matches the job. Not A: a skill makes a format repeatable, not the numbers right. Not B: nothing deletes Project instructions after a week. Not C: a skill is instructions too, and can be missed; that's why you test it. *Domain 5, Configuration and Knowledge Management (Project Configuration).*

**3. A.** A connector reaches real data, so the first questions are what it can read, what it can do there (draft, send, delete) and whose account it is. Not B: being featured says nothing about what it can reach. Not C: speed matters less than what it can read and do. Not D: what others did doesn't tell you what it can do in your account. *Domain 6, Responsible Use, Data Protection, and Governance (Data Protection in Practice).*

**4. C.** Sending can't be undone, so it stays ask first: read what will be sent, then allow that one use. Not A: allow always turns an ask-first action into a may-do one. Not B: a send tool can be fine when each send is approved; the limit is ask first. Not D: reading the sent folder later can't stop an email that has already gone. *Domain 4, Workflow Design and Integration (Delegation and Workflow Redesign).*

**5. D.** A link is a claim about a source; tracing it is the check. Not A: an answer can cite a real page and still say something the page doesn't. Not B: the model still writes the answer, and can still fill gaps. Not C: asking the source of the answer to judge itself isn't a check. *Domain 2, Output Evaluation and Quality Control (Hallucination Detection and Verification).*

**6. A.** A prompt fits a one-off job; Project instructions, skills and connectors are for work that repeats or lives elsewhere. Not B: a skill is for a job you repeat. Not C: standing instructions are for one area of ongoing work. Not D: a one-off question needs no link to another app. *Domain 5, Configuration and Knowledge Management (Knowledge Management).*

**7. C.** The description says when to use the skill; loading for the wrong job means it is too broad. Not A: the skill shouldn't load at all for this job. Not B: loading for the wrong job can push the wrong format onto it. Not D: the folder name must match the skill's name; loading depends on the description. *Domain 5, Configuration and Knowledge Management (Knowledge Management).*

**8. B.** Loaded but missed a rule means fixing the instruction; not loading means fixing the description. Not A: the description decides when it loads, not what the memo keeps. Not C: you checked the SKILL.md matched your text before uploading. Not D: a skill is instructions, so you test it and fix the one that failed. *Domain 5, Configuration and Knowledge Management (Knowledge Management).*

**9. D.** A skill is instructions; the numbers still come from the run and still need checking. Not A: a skill doesn't check numbers unless you check them. Not B: the tests checked when it loads, not this memo's numbers. Not C: every run needs checking, whatever the month. *Domain 2, Output Evaluation and Quality Control (Output Evaluation and Fitness for Purpose).*

**10. A.** A skill's folder must match its name and sit at the top of the ZIP. Not B: Claude Free supports skills. Not C: there's no minimum length. Not D: naming the reader is fine. *Domain 5, Configuration and Knowledge Management (Knowledge Management).*

**11. C.** MCP is the open standard most connectors are built on. Not A: a connector brings in a source at the time; it doesn't retrain the model. Not B: what a connector returns is a source you still trace. Not D: MCP is about connecting tools, not privacy. *Domain 4, Workflow Design and Integration (Tool Integration).*

**12. B.** Allow once keeps the choice yours while you learn; allow always can come later for a read-only public source. Not A: read-only limits the risk, not the chance of an error you trace. Not C: the point is to use it with care, not never. Not D: each request shows you what the tool is doing. *Domain 6, Responsible Use, Data Protection, and Governance (Governance and Oversight).*

</details>


## Reflection

In your notebook, answer in a line or two each:

1. What job of my own would I turn into a skill, and what would its description say?
2. What was hard today, and how did I get past it?
3. Which connector would help my work most, and what are my three answers for it?
4. Before Module 2, 15 minutes: choose the job you'll bring to Step 09 (Step 09, instruction 1, says what makes a good one).

## Done when

- [ ] Your `inkwell-monthly-memo` skill, written by you, is uploaded and switched on.
- [ ] Your notebook has both tests: it loaded for the memo and didn't load for the birthday message (after at most one improvement).
- [ ] The memo from your skill passed the Step 04 compare check.
- [ ] Your three answers for Microsoft Learn are written, the connector is added, and two steps of its answer are traced to the page cited.
- [ ] You wrote a decision for one real-account connector, and didn't connect it.
- [ ] **Manual route instead:** your skill in your notebook, both tests run with it pasted into a fresh chat, two steps of an AI answer checked against Microsoft's page, and a note of what the skill and connector would have automated and the permissions they'd need.

---

[← Step 04: Turn the Result into a Finished Document](../step-04-finished-document/README.md) · [Roadmap](../README.md#the-two-modules) · [Step 06: Check Before You Trust →](../step-06-check-before-you-trust/README.md)
