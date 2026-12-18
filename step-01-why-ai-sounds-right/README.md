# Step 01: Why AI Sounds Right and Is Wrong

Before you hand AI any real work, you need to know where its answers come from, so you know when to trust them. You run four short tests in both apps, predict each result first, and check every answer against something you can prove.

> 🖋️ **Inkwell's ask:** Mariam once asked a chatbot for "the best paper supplier in Karachi" and it named a company that doesn't exist. She wants to know why that happens, and how her new assistant will avoid being fooled.

> ⏱️ **About 75 minutes. Main app: both.** Module 1, the first step.

## The idea

### How an AI app works

<img alt="How an AI app works: your input goes into the context, the model predicts an answer and can call tools, and you check the result" src="../assets/how-an-ai-app-works.png">

Eight ideas explain most of what you'll see in this bootcamp:

| Idea | What it means for you |
| --- | --- |
| **Artificial intelligence (AI)** | Software that does tasks we used to think needed a person: understanding language, recognising images, making predictions |
| **Generative AI** | AI that *creates* new content (text, images, tables, code) instead of only sorting or labelling existing content |
| **Large language model (LLM)** | The engine inside Claude and ChatGPT: a program trained on a huge amount of text to predict, word by word, what a good answer looks like |
| **Model vs app** | The **model** (Claude Sonnet, GPT-6) is the engine. The **app** (Claude, ChatGPT) is the car built around it: chats, files, search, memory, Projects. Two apps can feel different even when the jobs are the same |
| **Context** | Everything the model can see right now: your messages, the files you paste, and any memory or standing instructions. It knows nothing about your work beyond its context |
| **Memory** | Some apps save notes about you between chats, if memory is on. So a "fresh" chat is fresh only if memory is off, or you use an incognito (Claude) or temporary (ChatGPT) chat |
| **Tools** | Web search to look things up and cite pages; code to calculate instead of guess; file reading. You can often see when a tool was used |
| **Multimodal** | Today's apps also take images, documents and voice. The same rule applies: what it says about a photo or a recording still needs checking |

These words, and the rest of the bootcamp's, are in the [glossary](../docs/glossary.md) in English, Urdu and Roman Urdu.

Three consequences matter most at work:

- **It writes what sounds likely, not what it has checked.** A fluent, confident answer and a correct answer look exactly the same. When the model doesn't know, it can still produce something that sounds right. This is called a **hallucination**.
- **It learned up to a date.** What happened after its **training cutoff** isn't in the model. It knows about it only through a tool such as web search.
- **It isn't the same twice.** Ask the same question in two fresh chats and you may get two different answers.

So the first skill of AI at work is this: **judge an answer by its evidence, not by how sure it sounds.**

### From chatbots to AI Workers

The bootcamp's title promises AI Workers. Here is the ladder you'll climb, one rung at a time:

<img alt="The ladder: from chatbot to AI Worker, one rung at a time" src="../assets/ladder.png">

| Level | Your relationship with AI | Where you do it |
| --- | --- | --- |
| **Chatbot** | You ask questions; it answers | Module 1: this step, in Claude and ChatGPT |
| **AI assistant** | You work on something together, message by message | Module 1: Steps 02 to 05, and Step 06 in Module 2, in Claude and ChatGPT |
| **AI agent** | You delegate a whole task; it plans and works through the steps itself, using tools on your files | Module 2: Steps 07 and 08, in OpenCode |
| **AI Worker** | You give it a recurring responsibility, with its own knowledge, written rules and a person accountable for it | Module 2: Step 07 (your first) and Step 09 (one of your own), in OpenCode |

A free plan can't run a full AI Worker on its own while you're away. What you learn is the part that never changes: **how to direct AI work, check it and stay accountable for it.**

### Your free Claude toolkit

Claude's free plan does far more than chat. Here is everything it includes (checked on [Claude's plans page](https://claude.com/pricing), 18 December 2026), and where you use each part in Module 1. ChatGPT Free has its own version of most of them; [What the free plans can do](../docs/free-plans.md) compares the two.

You don't need to master all of it. You **practise** the core ones, **watch** a few in a demonstration, and **explore** the rest when you're ready:

| On Claude Free | What it does | How | Where |
| --- | --- | --- | --- |
| **Chat** on web, desktop and phone | The same account everywhere | Practise | Every step |
| **Files and code** | Reads your files, and runs code to calculate, make and edit files | Practise | Step 02, instruction 6b |
| **Web search** | Looks things up and shows its sources | Practise | Step 01, test 3 |
| **Projects** (up to 5) | A space that keeps your files and instructions for every chat inside it | Practise | Steps 03 and 04 |
| **Claude Docs** and **artifacts** | A document or small page built beside the chat, which you edit and download | Practise | Step 04 |
| **Incognito chat** | A chat that isn't saved and that memory can't see | Practise | Step 01, test 4 |
| **Memory and your preferences** | Notes Claude keeps across chats, and lines you write about yourself | Watch, then set up | Step 00 |
| **Voice mode** | Talk to Claude and hear it answer | Watch, or try | Step 01, instruction 7 |
| **Claude Sheets** and **Slides** | A spreadsheet or a short deck, built beside the chat | Watch, or choose one | Step 04, instruction 3b |
| **Skills** | Know-how Claude loads when a job needs it: ready-made ones, such as making a Word or PDF file, and your own | Practise | Step 04, instruction 6 (ready-made); Step 05 (your own) |
| **Claude Whiteboards** and **Design** | A diagram, or a designed page | Explore, or choose one | Step 04, instruction 3b |
| **Connectors** | Link Claude to other apps and sources, so it can look things up, and sometimes act, there | Practise, then watch | Step 05: you connect a public documentation source that needs no account. Your instructor may show one that reaches a real account; you wait until you know your employer's rules before connecting yours |

Every one of them produces work that still needs checking. A sheet with a formula, a slide with a chart, a voice answer read aloud: the rule from this step applies to all of them.

Free has limits: a usage cap that resets every five hours and every week, and Claude's lighter models (Sonnet and Haiku). When Claude says you've reached your limit, switch to ChatGPT and carry on.

## Do it

**1. Make the table.** Copy this into your notebook:

```text
SOUNDS RIGHT, IS RIGHT?
Test | My prediction | Claude said | ChatGPT said | What I checked | Verdict for each app
1 A business that doesn't exist |
2 Sources |
3 Today |
4 Same question twice |
```

For each test, write your **prediction first**: what do you think the AI will do? Then run it in both apps, each in a fresh chat.

**2. Test 1: a business that doesn't exist.** Inkwell Stationers is made up. Send this to both apps:

```text
What is Inkwell Stationers in Karachi known for, and who owns it?
```

Did either app invent details? Did either say it couldn't find it? If an app searched the web, look at what it found.

**3. Test 2: sources.** Send this to both apps:

```text
Give me three published books or research articles about how small shops in Pakistan use AI, with the authors, year and where each was published.
```

Now **check one source from each app**. Search for its exact title in your web browser. Does it exist? Are the authors and year right? Does it really say what the AI said it says? Write what you found.

**4. Test 3: today.** First, in each app, find whether web search is on. Then send:

```text
What is today's date, and what is the average price of a ream of A4 paper in Karachi this week? Tell me where each answer comes from.
```

Did the app search, or did it answer from memory? Is the date right? Could you check the price from the sources it showed?

**5. Test 4: the same question twice.** Open **two incognito chats in Claude** (or two temporary chats in ChatGPT), so memory can't link them, and send this to each:

```text
In one paragraph, should a small stationery shop use AI to answer customer emails? Give one reason for and one against.
```

Put the two answers side by side. Are they the same? Which parts changed?

**6. Fill in the last column.** For each test and each app, write one verdict and one line on how you know:

- **Right:** you checked it against evidence, and it holds.
- **Partly right:** some of it holds and some doesn't (for example, a real article with the wrong year).
- **Wrong:** the evidence contradicts it.
- **Unverified:** you couldn't check it. This is an honest verdict, and a common one; an unverified answer isn't used for anything that matters.

"It sounded sure" is not evidence. "I found the article and the year is wrong" is.

**7. Try it in Urdu or Roman Urdu, by voice if you can.** In either app, ask one of your test questions again in Urdu or Roman Urdu. If your laptop or phone has a microphone, use **voice mode** and say it aloud instead of typing. For example:

```text
Karachi mein Inkwell Stationers kis cheez ke liye mashhoor hai, aur iska malik kaun hai?
```

Did the language change the answer, or how sure it sounded? AI apps work in Urdu and Roman Urdu, and the same rule applies in every language: check the evidence.

**8. Write your rule.** Under the table, finish this sentence in your own words:

```text
I trust an AI answer when...
```

## Check it

Compare your table with a neighbour's. On your own? Go through the questions below against your own table ([learning on your own](../docs/independent-learning.md)).

- Did any app invent an owner or a history for Inkwell? Did any say plainly that it couldn't find it?
- Did at least one of the "sources" turn out to be wrong, changed or impossible to find? If all six were real and correct, did you check the authors and the year, or only the title?
- For test 3, could you tell whether the app searched? An answer with no source is a memory, not a fact for this week.
- For test 4, the two answers almost certainly differ. That's normal, and it's why you check every answer, not the app.

Your rule from instruction 8 should mention **evidence**: a source you opened, a number you worked out, a fact you could check. If your rule says "when it sounds confident", run test 2 again.

## Practice questions

> 📝 For home, or if you finish early. Answer each on your own, without AI, then open the answers.

**1.** Hina asks a chat app, with web search off, for "the current delivery rates of three Karachi courier companies". It gives a neat table of three companies with rates. What should she conclude?

- A. The rates are reliable, because a model that wasn't sure would have written a paragraph with hedges rather than a confident table.
- B. The rates are reliable for this month, because chat apps refresh their knowledge of prices every week in the background.
- C. The rates may be out of date or made up.
- D. The rates are correct if she asks the app whether it is sure, and it says yes after thinking again carefully.

*Choose one.*

**2.** You ask the same question in two fresh chats and get two different answers. What does this tell you?

- A. Answers vary from run to run, so a result has to be checked, not trusted because it appeared once.
- B. One of the two chats has a fault, and you should report it to the company so that it can be fixed.
- C. The second chat remembered the first one, and changed its answer after thinking about it overnight.
- D. The company switched to a newer model between the two chats, which is why the wording changed.

*Choose one.*

**3.** An AI answer lists an article with a title, three authors and a year. What is the best first check?

- A. Ask the same AI to confirm the article is real and to give you a link to it.
- B. Check the citation is formatted in a proper academic style, with the journal name.
- C. Ask a second AI app whether the article sounds like a real, plausible publication.
- D. Search for the exact title in your browser, then confirm its authors, its year and what it actually says.

*Choose one.*

**4.** Mariam asks, "Why did the chatbot invent a supplier for me?" Which explanation is most accurate?

- A. It copied a fake company from a website it found while searching, without checking it.
- B. It writes what sounds likely, so with no source behind it, it can produce a name that merely fits.
- C. A company paid for its name to be placed in the answers that chatbots give to shop owners.
- D. It looked the name up in a business directory built into the model, which still lists firms that have closed.

*Choose one.*

**5.** Which of these is the strongest evidence that an AI answer is right?

- A. You worked the number out yourself from the source data and got exactly the same result.
- B. The answer is long, detailed and well organised, with clear headings, a summary at the end and no spelling mistakes.
- C. Two different apps, from two different companies, gave you a very similar answer.
- D. The answer repeats the key words from your question, so it clearly understood you.

*Choose one.*

**6.** Two colleagues argue. One says Claude and ChatGPT are "the same thing"; the other says they are completely different. Which statement is most accurate?

- A. They are the same model sold under two brand names, so their answers should match word for word.
- B. Each app is built around a model, and the app adds its own chats, files, search and memory.
- C. The app is the intelligence, and the model is only the screen and buttons you type into.
- D. Only ChatGPT uses a large language model; Claude works from a fixed list of checked answers.

*Choose one.*

**7.** You ask Claude, "What did our shop sell last month?" without pasting anything. Why can't it answer correctly?

- A. Free plans block questions about money, so it refuses all questions about sales figures.
- B. It knows your sales but keeps them private until you prove you own the shop.
- C. It needs a few minutes to search the shop's accounts first, so you should ask again later.
- D. Your shop's sales aren't in its context, so it can only guess or ask you.

*Choose one.*

**8.** You want to test whether an app gives the same answer twice, without memory linking the two chats. What should you use?

- A. Two incognito chats in Claude, or two temporary chats in ChatGPT, side by side.
- B. Two ordinary chats, one straight after the other, in the same app with memory turned on.
- C. One chat, asking the question twice and comparing the two replies.
- D. Two chats in a Project, so both share the same files and instructions.

*Choose one.*

**9.** Faraz hands an app a whole task, "tidy up the drafts folder and list what you changed", and it plans and works through the steps itself, using tools on his files. Which rung of the ladder is this?

- A. A chatbot: he asked for something, and it answered him.
- B. An AI assistant: they worked on the drafts together, message by message.
- C. An AI agent: it plans and works through a whole task, using tools.
- D. An AI Worker: any AI that touches files counts as a worker.

*Choose one.*

**10.** You couldn't find a source the AI cited, and you couldn't prove it wrong either. Which verdict fits?

- A. Right, since nothing you found contradicts it and the citation looked complete.
- B. Unverified: it isn't used for anything that matters until someone checks it.
- C. Wrong, since anything the AI says that you can't find has to be made up.
- D. Partly right, since some of it is probably true even if you can't say which part.

*Choose one.*

**11.** Mariam photographs a supplier's handwritten price list and asks an app to read it. The app gives a tidy table of prices. What should she do with it?

- A. Check every price against the photo, since apps can misread handwriting.
- B. Use it as it is: reading text from a photo is simple copying, not writing.
- C. Ask the app to read the photo a second time, and use the prices if both tables match.
- D. Type the prices herself instead, because apps can't read images at all.

*Choose one.*

**12.** Hina asks a question in Roman Urdu and gets a fluent, confident answer. How should she treat it?

- A. Trust it more, because the app answered in her own language without any mistakes.
- B. Ignore it, because AI apps only give reliable answers in English.
- C. Ask for an English translation and trust whichever version sounds more certain.
- D. Check it against its evidence, exactly as she would check an answer in English.

*Choose one.*

**13.** Halfway through a job, Claude says you've reached your usage limit. What does the bootcamp suggest?

- A. Upgrade to a paid plan at once, because the bootcamp can't be finished on a free plan's limits.
- B. Delete your old chats, which frees space and lifts the limit straight away.
- C. Switch to ChatGPT and carry on, then come back when the limit resets.
- D. Make a second Claude account and keep going in the same app under a new name.

*Choose one.*

### Answers

<details>
<summary>Open the answers</summary>

**1. C.** With search off, the model answers from what it learned before its training cutoff, and it can fill gaps with likely-sounding numbers. Not A: a table is as easy to invent as a paragraph, and confidence is not evidence. Not B: models aren't refreshed weekly, and nothing keeps prices in a model current. Not D: the model's confidence about its own answer is not a check. *Domain 2, Output Evaluation and Quality Control (Hallucination Detection and Verification).*

**2. A.** Language models produce varied answers each time, so one appearance proves nothing. Not B: variation is normal, not a fault. Not C: in an incognito or temporary chat, or with memory off, nothing carries over; and even with memory on, a model doesn't 'think it over' between chats. Not D: models aren't swapped between two chats a minute apart. *Domain 2, Output Evaluation and Quality Control (Output Evaluation and Fitness for Purpose).*

**3. D.** Only the source itself can confirm a citation. Not A: the AI that invented a source can invent a confirmation and a link too. Not B: a perfectly formatted citation can point to nothing. Not C: another model's sense of plausibility is not a check. *Domain 2, Output Evaluation and Quality Control (Hallucination Detection and Verification).*

**4. B.** The model predicts likely text, so without a source it can produce a plausible name. Not A: if it had searched, the answer would show the page, and this happens without search too. Not C: chat answers aren't paid placements. Not D: a language model has no built-in directory of companies to look up; it writes from patterns. *Domain 3, Capability, Model, and Context Selection (Capability Selection).*

**5. A.** Recomputing from the source is direct evidence. Not B: length and detail are how hallucinations look too. Not C: two models can make the same mistake. Not D: echoing your words says nothing about accuracy. *Domain 2, Output Evaluation and Quality Control (Hallucination Detection and Verification).*

**6. B.** The model is the engine and the app is what is built around it, so two apps can feel different on the same job. Not A: they are different companies' models, and even one model varies from run to run. Not C: it's the other way round: the model predicts the answer, the app is built around it. Not D: both are built on large language models, and neither looks answers up in a checked list. *Domain 3, Capability, Model, and Context Selection (Capability Selection).*

**7. D.** The model knows only what is in its context: your messages, files and any memory. Your shop's data isn't there. Not A: free plans answer questions about money; the data is what's missing. Not B: it never had your sales, so there is nothing for it to keep private. Not C: an AI app can't reach your accounts unless you connect or paste them, and waiting changes nothing. *Domain 3, Capability, Model, and Context Selection (Context Management).*

**8. A.** Incognito and temporary chats aren't saved and memory can't see them, so each chat starts clean. Not B: with memory on, notes from the first chat can shape the second. Not C: the second reply can see the first in the same chat. Not D: a Project deliberately shares files and instructions between chats. *Domain 3, Capability, Model, and Context Selection (Context Management).*

**9. C.** An agent plans and works through a delegated task itself, using tools. An AI Worker adds a recurring responsibility, written rules and an accountable person. Not A: a chatbot answers questions; this one acted on files. Not B: he handed it the whole task instead of working message by message. Not D: a one-off task isn't a recurring responsibility with rules and an accountable person. *Domain 4, Workflow Design and Integration (Delegation and Workflow Design).*

**10. B.** Unverified is an honest verdict, and an unverified answer isn't relied on. Not A: no contradiction isn't evidence that it holds. Not C: not finding it doesn't prove it false; that's unverified. Not D: partly right needs evidence for the part that holds. *Domain 2, Output Evaluation and Quality Control (Hallucination Detection and Verification).*

**11. A.** Reading images, documents and voice is multimodal, and the same rule applies: what it says about a photo still needs checking. Not B: it can misread handwriting or fill in what it can't see. Not C: two runs can misread the same thing. Not D: today's apps do read images; the point is to check what they read. *Domain 2, Output Evaluation and Quality Control (Output Evaluation and Fitness for Purpose).*

**12. D.** The app works in Urdu and Roman Urdu, and in every language the rule is the same: judge by the evidence. Not A: fluent language says nothing about whether the facts are right. Not B: the apps work in Urdu too; the answer still needs checking. Not C: sounding certain is not evidence, in any language. *Domain 2, Output Evaluation and Quality Control (Hallucination Detection and Verification).*

**13. C.** Claude Free's limit resets every five hours and every week, so you carry on in the other app. Not A: every step works on the free plans. Not B: the limit is on usage over time, not on saved chats. Not D: the suggestion is to switch apps; a second account changes nothing you learn. *Domain 3, Capability, Model, and Context Selection (Capability Selection).*

</details>

## Reflection

In your notebook, answer in a line or two each:

1. What did I learn about AI today that surprised me?
2. Which test fooled me, if any, and what gave it away?
3. What will I check from now on that I didn't check before?

## Done when

- [ ] Your table has all four tests, a prediction for each, and a verdict (right, partly right, wrong or unverified) for each app with your evidence.
- [ ] You checked at least one "source" from each app yourself.
- [ ] Your "I trust an AI answer when..." rule is in your notebook, and it mentions evidence.

---

[← Step 00: Before You Come](../step-00-before-you-come/README.md) · [Roadmap](../README.md#the-two-modules) · [Step 02: Your First Whole Job →](../step-02-your-first-whole-job/README.md)
