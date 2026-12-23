# What the Free Tools Can Do

This bootcamp runs entirely on free tools: the **free** plans of Claude and ChatGPT, and **OpenCode** with its free models. You never need to pay for anything. This page says what each free plan includes, what it doesn't, and how the bootcamp works around the limits.

> 📅 **Checked on 18 December 2026** against [Claude's plans page](https://claude.com/pricing), [ChatGPT's plans page](https://chatgpt.com/pricing) and [OpenCode's docs](https://opencode.ai/docs/). Plans change often. If your app shows something different, trust your app, and tell your instructor.

## What we use from each free plan

| Feature | Claude Free | ChatGPT Free | Where you use it |
| --- | --- | --- | --- |
| Chat on the web, desktop and phone | Yes | Yes | Every step |
| Voice mode (talk instead of typing) | Yes | Yes | Step 01, instruction 7 |
| Upload a file | Yes | Limited (a few a day) | Steps 02 to 09 |
| Run code to calculate, and create and edit files | Yes | Limited (data analysis) | Step 02, instruction 6b; Step 04, instruction 6 |
| Search the web | Yes | Yes | Step 01 |
| A document you edit beside the chat | Artifacts and Claude Docs | Canvas | Step 04 |
| A spreadsheet, short deck, diagram or designed page beside the chat | Claude Sheets, Slides, Whiteboards and Design | Canvas (documents and code only) | Step 04, instruction 3b |
| Skills (ready-made know-how, such as making Word or PDF files, and your own) | Yes, including uploading your own | Check your app | Step 04, instruction 6 (ready-made); Step 05 (your own) |
| Connectors (link to other apps and sources) | Yes; one custom connector | Check your app (ChatGPT calls them apps) | Step 05: one public source that needs no account (Microsoft Learn). Connectors to real accounts: shown by the instructor only |
| Desktop extensions | Yes, in Claude Desktop | Not offered | Not used |
| Projects (files and standing instructions that every chat inside can use) | Up to 5 | Yes | Steps 03 and 04 (your *Inkwell* Project), and Step 07 (the route without OpenCode) |
| Memory across chats, and your preferences | Yes | Limited | Step 00 (you write your preferences and decide whether to keep memory on) |
| A chat that isn't saved or remembered | Incognito chat | Temporary chat | Step 01, test 4 |
| Turn off training on your chats | Yes, in settings | Yes, in settings | Step 00 |

**GitHub** and **GitHub Desktop** are free too. A free GitHub account holds your fork (public), and GitHub Desktop needs no paid plan.

## What the free plans don't include

You won't need any of these. They are listed so you know why the bootcamp doesn't use them. Claude Free also has a usage limit that resets **every five hours and every week**; how fast you reach it depends on the model, how long your chats are and how big your files are. Keeping files in a Project, instead of pasting them into every chat, helps.

| Not on the free plan | Claude Free | ChatGPT Free |
| --- | --- | --- |
| Tasks that run on a schedule without you, or handed off to run alone | Not included | Not included |
| Working directly in the folders on your computer | Not included | Limited |
| The coding tools (Claude Code, Codex) | Not included | Limited |
| Claude's agent products (Claude Duet, Claude Data, Claude Science) | Not included | Not applicable |
| Claude in Chrome, and Claude for Microsoft 365 | Not included | Not applicable |
| The most capable models | Sonnet and Haiku only, no Opus or Fable | The default model only, with limited extras |
| Long research reports (Research, deep research) | Not included | Limited |

## OpenCode and its free models

[OpenCode](https://opencode.ai/) is a free, open-source **AI agent**: a desktop app for Windows, macOS and Linux that works on the files in a folder you open. It is what the two chat apps' free plans leave out: "working directly in the folders on your computer". You use it in Module 2, in Steps 07 to 09.

| | What it means for you |
| --- | --- |
| **No account** | Its free models work without signing up |
| **Free models, for a limited time** | It offers a changing set of free models; one disappears and another arrives every few weeks. Pick any model marked **Free** on the day |
| **Data use differs by model** | Some free models' providers keep nothing and don't train on it; others may use what you send to improve the model, or keep it for 30 days. Prefer one that says it isn't used for training, and use **practice data only** whichever you pick |
| **Usage** | Free use is limited, but the amount isn't published. If a model stops answering, choose another free model |
| **Limits it enforces** | `opencode.jsonc` in the folder sets what the agent may do (**allow**), must ask you about (**ask**) and may never do (**deny**). Without such a file, OpenCode allows almost everything, including writing anywhere in your clone and running git, which is why the Inkwell desk ships with one that allows writing only in `drafts/` and denies every command |
| **Old laptops** | It doesn't run on very old processors (for example Intel Core 2). those laptops take the browser route (Step 00), with a Claude Project in Step 07 |

Download it from [opencode.ai/desktop](https://opencode.ai/desktop).

**Files, not live documents.** OpenCode reads and writes the files in its folder. It can make Word, Excel and PowerPoint files that you open yourself, or upload to Google Drive to edit as Docs, Sheets or Slides. It has no artifacts and no documents that update in the chat: Claude's free plan has those (see the table above). So use Claude or ChatGPT when you want to see and edit the result in the chat, and OpenCode when the job is a folder of files.

### Today's free models (20 December 2026)

This changes every few weeks, and we update it when it does.

- **Our pick: DeepSeek V4.1 Flash 1214 Free.** Hosted, free for a limited time, and OpenCode lists it as keeping nothing and not training on it ([OpenCode Zen](https://opencode.ai/docs/zen/)). Choose it with `/models`. Hy4 flash Free has the same data terms. Other free models may keep or train on what you send.
- **Fully private, on your own laptop: Muse Glimmer 1.5.** Meta's open model runs on your computer through [Ollama](https://ollama.com/download), so nothing you type leaves it, and it works without internet after the download. Install Ollama, run `ollama run muse-glimmer-1.5` in a terminal (about 19 GB; when its chat prompt appears, type `/bye`), then choose `ollama/muse-glimmer-1.5:30b` with `/models` in OpenCode. It needs a strong laptop: Ollama says a 32 GB Mac or a 24 GB graphics card. It is for after the bootcamp, or for work that must stay private, and never installed during a session: the download is too big for mobile data.

**How free compares with paid.** A leading paid model, Claude Opus 5.6, costs 4 dollars per million tokens (pieces of words) it reads and 20 dollars per million it writes ([Claude pricing](https://platform.claude.com/docs/en/about-claude/pricing)). On its makers' own tests, the free hosted model comes close on much everyday work, and the paid model still leads on long, hard jobs. The local model is weaker and slower than both. Don't trust a table: give a new model a job you've already done, whose right answer you know, and check its work.

### More free use: your own free keys (optional)

OpenCode can also use free **API keys** from other services, added with its **connect** option (`/connect`). Two are popular. A **Google AI Studio** key is the optional backup in [Step 00](../step-00-before-you-come/README.md): made at home, it keeps Module 2 going if OpenCode's free models run short. **OpenRouter** is for after the bootcamp. Nobody sets up a key during the sessions: each needs an account, and a key is a password.

| Service | What's free (checked 18 December 2026) | What to know |
| --- | --- | --- |
| [OpenRouter](https://openrouter.ai/) | Models marked `:free`: 20 requests a minute and **50 a day** (1,000 a day after you've bought 10 dollars of credit once) | An agent can use several requests for one job, so 50 goes fast. Each free model's provider sets its own data terms |
| [Google AI Studio](https://aistudio.google.com/) (Gemini API) | A free tier with daily request limits that differ by model (some allow a few hundred a day) | On the free tier, Google **uses what you send to improve its products**, and people may review it. Practice data only, always |

Treat a key like a password: paste it only into OpenCode's connect box, never into a chat, a file you share or a screenshot. If one leaks, delete it on the service's website and make a new one.

## The two limits you will meet, and what to do

**1. Usage limits.** Claude Free gives you a limited amount of use every 5 hours and every week. A long session of hands-on work can reach it. ChatGPT Free allows unlimited everyday text chats but limits uploads and some tools.

What to do: the steps take turns between the two apps, so neither runs out. If one app says you've reached your limit, **switch to the other app and carry on**. Every step works in either app. This is also a lesson: a job that belongs to you, not to one app, survives an outage.

**2. How much you can paste.** ChatGPT Free reads about 12 pages of text in one go. Every practice file in this bootcamp is far shorter than that. When you bring your own job in Step 09, keep it under about 5 pages.

**Uploads.** ChatGPT Free allows only a few uploads a day. So you **paste** the practice files instead of uploading them: open the file, select all, copy, paste into the chat. Each step says which file to paste.

## Which app for which step

Each step names a **main app**. Use another one when the main one hits its limit.

| Step | Main app | Why |
| --- | --- | --- |
| 01 | Both | You compare them |
| 02 | Claude | |
| 03 | ChatGPT | The same job in the other app, so you see the brief matters more than the app |
| 04 | Claude | Claude Docs and Sheets; ChatGPT's canvas works too |
| 06 | ChatGPT, then Claude as the second opinion | |
| 07 | OpenCode | An agent on a folder: standing rules in `AGENTS.md`, limits enforced by `opencode.jsonc`. A Claude Project if OpenCode won't run |
| 08 | OpenCode | The bad run, read inside the same desk folder; ChatGPT if OpenCode won't run |
| 09 | Your choice | OpenCode if you want a reusable folder for your job |
