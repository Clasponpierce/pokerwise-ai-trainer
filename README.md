<div align="center">

<a href="https://github.com/Clasponpierce/pokerwise-ai-trainer/releases/latest">
  <img src="assets/banner.svg" width="100%" alt="Riverwise AI poker coach: the question why do I lose so much from the small blind, answered from your own hand histories with 38 bb per 100 hands and three bars showing where the losses come from">
</a>

<h1>Riverwise — Free AI Poker Coach for Windows, macOS &amp; Linux</h1>

<p>
Riverwise is a free, open-source AI poker hand analyzer for Windows, macOS and Linux that answers questions about your own hand histories with a local model, after you play.
</p>

<p>
<a href="https://github.com/Clasponpierce/pokerwise-ai-trainer/releases/latest"><img src="https://img.shields.io/github/v/release/Clasponpierce/pokerwise-ai-trainer?style=flat-square&labelColor=111824&color=7dd3fc&label=release" alt="Latest release of Riverwise" height="20"></a>
<a href="https://github.com/Clasponpierce/pokerwise-ai-trainer/releases"><img src="https://img.shields.io/github/downloads/Clasponpierce/pokerwise-ai-trainer/total?style=flat-square&labelColor=111824&color=28354a&label=downloads" alt="Riverwise total downloads" height="20"></a>
<a href="https://github.com/Clasponpierce/pokerwise-ai-trainer/stargazers"><img src="https://img.shields.io/github/stars/Clasponpierce/pokerwise-ai-trainer?style=flat-square&labelColor=111824&color=28354a" alt="Riverwise GitHub stars" height="20"></a>
<a href="LICENSE"><img src="https://img.shields.io/badge/license-MIT-28354a?style=flat-square&labelColor=111824" alt="MIT license" height="20"></a>
<img src="https://img.shields.io/badge/platform-Windows%20%7C%20macOS%20%7C%20Linux-28354a?style=flat-square&labelColor=111824" alt="Windows, macOS and Linux" height="20">
<a href="https://github.com/DISCORD_INVITE"><img src="https://img.shields.io/badge/chat-Discord-28354a?style=flat-square&labelColor=111824" alt="Riverwise community chat" height="20"></a>
</p>

<p>
<a href="https://github.com/Clasponpierce/pokerwise-ai-trainer/releases/latest/download/pokerwise-ai-trainer.zip"><img src="https://img.shields.io/badge/Download-Windows-7dd3fc?style=for-the-badge&labelColor=111824&logo=windows&logoColor=e8eef6" alt="Download Riverwise AI poker coach for Windows" height="38"></a>
<a href="https://github.com/Clasponpierce/pokerwise-ai-trainer/releases/latest/download/pokerwise-ai-trainer.zip"><img src="https://img.shields.io/badge/Download-macOS-7dd3fc?style=for-the-badge&labelColor=111824&logo=apple&logoColor=e8eef6" alt="Download Riverwise AI poker coach for macOS" height="38"></a>
<a href="https://github.com/Clasponpierce/pokerwise-ai-trainer/releases/latest/download/pokerwise-ai-trainer.zip"><img src="https://img.shields.io/badge/Download-Linux-7dd3fc?style=for-the-badge&labelColor=111824&logo=linux&logoColor=e8eef6" alt="Download Riverwise AI poker coach for Linux" height="38"></a>
</p>

<p>
<b>English</b> · <a href="README.es.md">Español</a> · <a href="README.ar.md">العربية</a> · <a href="README.hi.md">हिन्दी</a> · <a href="README.zh-CN.md">简体中文</a> · <a href="README.th.md">ไทย</a>
</p>

<img src="assets/gifs/ai-poker-coach-ask-question.gif" width="92%" alt="AI poker coach demo: a question about the small blind is typed into Riverwise and the answer appears with the win rate, a chart of where the losses come from and one example hand">

</div>

You type a question the way you would ask a coach. Riverwise counts the answer from your own hand database, and a language model on your PC puts it into plain words: one sentence first, one chart, one hand of yours as the example. It is an **AI poker coach** for the hour after the session. There is no overlay, no screen reading and no advice during a hand.

<a id="at-a-glance"></a>
## At a glance

| | |
|---|---|
| **What it is** | A desktop app that answers plain-language questions about your own poker hand histories |
| **Price and licence** | Free and open source under MIT. No account, no ads, no paid tier |
| **Platforms** | Windows 10 / 11 (x64), macOS 12+ (Apple Silicon and Intel), Linux x64 (AppImage and .deb) |
| **AI model** | A local GGUF model that works offline, or any OpenAI-compatible API with your own key |
| **Your data** | Hands stay in one SQLite file on your computer. With the local model nothing is sent anywhere |
| **When it works** | After you play. It reads saved hand-history files, never a poker client, and locks the ask box while a session is still being written to disk |
| **What you get** | One clear answer with one chart and one example hand, follow-up questions, a study plan as a checklist, the sources of every answer |
| **Honest limits** | AI can be wrong. Riverwise is not a solver, and its figures are only as good as your sample |
| **Version** | 1.0.0 |

<a id="contents"></a>
## Contents

- [Twelve questions you can ask](#twelve-questions)
- [What an answer is made of](#anatomy)
- [Where the numbers come from](#sources)
- [Set up a local model](#local-model)
- [Or use your own API key](#api-key)
- [Import your hands](#import)
- [Rooms and rules](#rooms)
- [Screenshots](#screenshots)
- [Download and install](#download)
- [Quick start](#quick-start)
- [Riverwise and the alternatives](#compare)
- [What people use it for](#use-cases)
- [FAQ](#faq)
- [Roadmap](#roadmap)
- [Built with](#built-with)
- [Contributing](#contributing)
- [Licence and disclaimers](#licence)
- [Play responsibly](#responsible-play)

<a id="twelve-questions"></a>
## Twelve questions you can ask

Each example has the same three parts: the question as you would type it, the first lines of the answer, and what the answer was built from. The figures come from the demo database behind the screenshots (48,210 hands, mostly NL50 six-max). Yours will be your own.

### About your leaks

**1 · "Why do I lose so much from the small blind?"**

> Your small blind loses **38 bb per 100 hands**. Winning players at your stakes lose about 22. Two habits make the difference: you limp one hand in five, and you fold too much when someone re-raises you.

<sub>Built from 6,120 small blind hands at NL50 · the model read 40 of them · chart: limped pots −14, folding to re-raises −11, everything else −13</sub>

<img src="assets/screenshots/ai-poker-coach-ask-your-hands.png" width="100%" alt="AI poker coach answer in Riverwise: the small blind loses 38 bb per 100 hands, with a bar chart of limped pots, folding to re-raises and everything else, and a typical K9 hand to replay">

**2 · "Am I calling rivers too much?"**

> Yes, against big bets. You called 37 of the last 68 river bets of three-quarters pot or more and won 10 of those calls, which is 27%. A bet that size needs at least 30% to break even.

<sub>Built from the last 30 days · every river bet you faced, grouped by size</sub>

**3 · "Where does my money go?"**

> Two seats lose it. The small blind runs at −38 and the big blind at −40 bb per 100; the other four seats win between +5 and +34. Overall you are at −2 bb per 100.

<sub>Built from 36,720 hands at NL50, split by seat</sub>

**4 · "Do I fold too much when someone re-raises me?"**

> Yes. You folded to 449 of 660 re-raises, 68%. The winning regulars in your database fold about 55%. It is worst from the small blind, at 73%.

<sub>Built from every pot you opened at NL50 · compared with regulars you have 1,500 hands or more on</sub>

### About one session

**5 · "Review last night's session."**

> 412 hands, 18.6 bb down once all-in luck is taken out. Three river calls cost 31 bb between them; the other 409 hands made 12.4 bb. Open the three hands first.

<sub>Built from the Nov 26 session at NL50 · three hands attached</sub>

**6 · "Was that bad luck or bad play?"**

> Luck, mostly. You got the money in five times as the favourite and won twice, which is 61 bb below what those spots earn on average. Take that out and the week is slightly up.

<sub>Built from the last 7 days · all-in pots where the cards were shown</sub>

**7 · "Do I play worse at the end of a long session?"**

> Yes, after about 90 minutes. Your first 90 minutes run at +3.1 bb per 100 and everything after that at −9.4. You also play more hands late: 27% of them, up from 22%.

<sub>Built from all sessions, split at the 90-minute mark</sub>

### About one hand

**8 · "Did I play this hand badly?"**

> The mistake is the first move. **Raise to 3 bb or fold**; the limp is what cost you 12.5 bb. After a limp the big blind raises and you play the rest out of position with a hand that rarely makes more than one pair.

<sub>Built from one hand, K♦ 9♣ in the small blind on Nov 22 · as played −12.5 bb, a fold before the flop −0.5 bb</sub>

<img src="assets/screenshots/ai-poker-hand-analyzer-one-hand.png" width="100%" alt="AI poker hand analyzer: Riverwise explains one hand street by street, K9 in the small blind, limp then call then fold, and compares the 12.5 bb lost with a fold before the flop">

**9 · "Find more hands like this one."**

> 37 more: small blind, a king or a queen with a weak kicker, a limp, then a call of the raise. Together they lost 204 bb.

<sub>Built from the same 6,120 small blind hands, searched for the same line</sub>

### About what to do next

**10 · "Make me a study plan."**

> Two weeks, five steps. **Start with the limp**: it costs you the most and it is the easiest to fix.

<sub>Built from the small blind answer above · the plan is a checklist, and Riverwise ticks the steps it can check after every import</sub>

<img src="assets/gifs/ai-poker-study-plan.gif" width="100%" alt="Poker study plan from AI: the follow-up chip Make me a study plan turns into a five-step checklist in Riverwise and the first step is ticked">

**11 · "Am I ready to move up to NL100?"**

> Not yet. Over 36,720 hands at NL50 you are at −2 bb per 100. Bringing the small blind to the −22 that winning players manage would put you at about +0.7. Ask again after your plan.

<sub>Built from 36,720 hands at NL50 · the small blind figure and the seat table above</sub>

**12 · "What changed since last month?"** (asked four weeks later)

> Two things. You limp from the small blind 6% of the time instead of 20%, and that seat now loses 29 bb per 100 instead of 38. Your river calling has not moved.

<sub>Built from the last four weeks against the four before</sub>

One question it will not answer: *"What should I do with this hand right now?"* Riverwise does not see a hand until the session is over. See [Rooms and rules](#rooms).

<a id="anatomy"></a>
## What an answer is made of

Every answer has the same five parts, in the same order, so you can read it in a few seconds.

1. **One sentence first.** The number you asked about, in large type: *"Your small blind loses 38 bb per 100 hands."*
2. **The reason, in two short points.** Habits, in plain words. No stat abbreviations unless you use them first.
3. **One chart.** Three bars at most. The two that matter are in colour, the rest is grey.
4. **One hand of yours.** A typical example from your own database, with a Replay link.
5. **What to ask next.** Three follow-up chips, for example *"What should I raise instead?"* or *"Make me a study plan"*.

Questions stay in the list on the left, so a thread about your small blind is still there next month when you ask what changed.

<a id="sources"></a>
## Where the numbers come from

A language model is good at explaining and bad at counting. Riverwise keeps the two jobs apart.

1. Your question is turned into filters: seat, stakes, dates, situation.
2. Riverwise counts the figures from your database with ordinary queries. The model does not do this part.
3. Up to 40 hands that fit the filters are picked for the model to read in full.
4. The model gets the figures and those hands and writes the answer.

Open **Sources** under any answer to see exactly what was used: how many hands were counted, how many the model read, which filters were applied, and how many hands were sent online (zero with the local model).

<img src="assets/screenshots/ai-poker-answer-sources-hands-used.png" width="100%" alt="Sources of an AI poker answer in Riverwise: 6,120 small blind hands counted, 40 hands read by the model, 0 hands sent online, with the filters and three of the hands">

**AI can be wrong.** The counts are exact, because they are counted. The explanation and the advice are written by a model and can be wrong, most often when the sample is small. When a filter matches fewer than 500 hands, the answer says so in its first line. Comparisons such as "winning players at your stakes" use only opponents from your own database: no shared database, no datamined hands, no solver.

<a id="local-model"></a>
## Set up a local model

The local model is the default. It runs on your own computer, needs no internet after the download, and your hands never leave the machine.

1. Open **Model** (the pill at the top right of the window).
2. Leave **Local model** selected. Download the starter model (about 4.9 GB), or choose **Use another GGUF file** and pick a model you already have.
3. Ask a question. The first answer is slower because the model has to load.

Riverwise works with local GGUF models. Any instruct model in that format should work; bigger models write better answers and need more memory.

| Your computer | Model size that fits | What to expect |
|---|---|---|
| 8 GB RAM, no graphics card | 3–4B, 4-bit (about 2.5 GB) | Short answers, slow but usable |
| 16 GB RAM, no graphics card | 7–9B, 4-bit (about 5 GB) | The default. A few words a second |
| Graphics card with 8 GB or more | 7–9B, 4-bit or 6-bit | Fast |
| Graphics card with 16 GB or more | 12–14B and up | Fast, with the best explanations |

These are rough guides, not benchmarks. The Model screen shows the real speed on your machine.

<img src="assets/gifs/local-llm-or-api-key-switch.gif" width="100%" alt="Local LLM for poker: switching Riverwise between a local GGUF model that works offline and your own OpenAI-compatible API key">

<a id="api-key"></a>
## Or use your own API key

If your computer is too slow for a local model, or you want a larger one, point Riverwise at an API you already pay for. It works with OpenAI-compatible APIs, including a server running on your own network.

1. Open **Model** and select **Your own API key**.
2. Enter the endpoint (for example `https://api.example.com/v1`), the model name and your key. The key is stored in the operating system's keychain, not in a file.
3. Ask as before. The pill at the top now reads *Your API key · online*.

What is sent to that provider: your question, the counted figures, and up to 40 hands as text, with screen names replaced by seat labels. What is not sent: your database, your results outside the question, anything while you are not asking. You pay your provider directly; Riverwise adds nothing and takes nothing.

<a id="import"></a>
## Import your hands

Riverwise reads the hand-history text files your poker client saves to disk.

1. Open **Your hands** (the hand count at the bottom of the left rail).
2. Choose the folder where your client saves hand histories, or drop files into the window.
3. Leave it. Riverwise watches the folder and imports each session once its file has been quiet for 10 minutes, so a session shows up after it has ended, not during it. While a file in a watched folder is still being written, the ask box is locked: no answers while you are playing.

<img src="assets/screenshots/poker-hand-history-import.png" width="100%" alt="Poker hand history import in Riverwise: watched folders for PokerStars and Winamax, dropped files, 48,210 hands in the database and a drop area for hand-history files">

Version 1.0.0 reads No-Limit Hold'em cash-game hand histories in the PokerStars, Winamax, iPoker, 888poker and WPN text formats. Tournaments and Omaha are on the [roadmap](#roadmap).

<a id="rooms"></a>
## Rooms and rules

Riverwise is a study tool for after the session. It does not read a poker client's window or memory, shows nothing over a table, and gives no advice during a hand. It works from saved files with nothing running beside the client, which is the safe default for any poker tool.

Rooms still decide what you may use, their rules differ, and they change. At time of writing (late 2026):

| Room or network | Third-party tools beside the client | What that means for Riverwise |
|---|---|---|
| GGPoker | All third-party software is banned; from 1 December 2026 the client detects it | Never have it open while you play. Whether you may study your exported hands with outside software afterwards is for the room to say |
| PokerStars | Only tools on its published list are permitted. Riverwise is new and is not on that list | Close the client before you open Riverwise, and check the list first |
| CoinPoker | HUDs, trackers, solvers and trainers are banned (since June 2026) | Same as GGPoker |
| WPT Global | All third-party software is prohibited | Same as GGPoker |
| partypoker | Tracker HUDs are banned and hand histories are restricted | You may have nothing to import |
| Winamax, iPoker, 888poker, WPN / ACR | Trackers are reported to be allowed. We could not confirm this on an official page | Post-session study is the low-risk case. Check anyway |

Read the room's own rules before you use any tool, this one included. And do not type a hand you are still playing into Riverwise or into any other assistant: that is real-time assistance, and practically every room bans it.

<a id="screenshots"></a>
## Screenshots

<table>
<tr>
<td width="50%"><img src="assets/screenshots/ai-poker-coach-ask-your-hands.png" width="100%" alt="Riverwise Ask screen: AI poker coach answer about small blind losses"><br><sub><b>Ask.</b> One question, one answer.</sub></td>
<td width="50%"><img src="assets/screenshots/ai-poker-study-plan-checklist.png" width="100%" alt="Riverwise Plan screen: AI poker study plan as a five-step checklist"><br><sub><b>Plan.</b> A study plan you can tick off.</sub></td>
</tr>
<tr>
<td><img src="assets/screenshots/ai-poker-hand-analyzer-one-hand.png" width="100%" alt="Riverwise Hand screen: analyze one poker hand with AI, street by street"><br><sub><b>Hand.</b> One hand, street by street.</sub></td>
<td><img src="assets/screenshots/ai-poker-answer-sources-hands-used.png" width="100%" alt="Riverwise Sources screen: hands counted, hands read by the model and filters used"><br><sub><b>Sources.</b> What the answer used.</sub></td>
</tr>
<tr>
<td><img src="assets/screenshots/poker-hand-history-import.png" width="100%" alt="Riverwise Import screen: poker hand-history folders and a drop area"><br><sub><b>Your hands.</b> Folders and files.</sub></td>
<td><img src="assets/screenshots/local-llm-poker-model-or-api-key.png" width="100%" alt="Riverwise Model screen: local LLM that works offline or your own API key, with privacy facts"><br><sub><b>Model.</b> Local, or your own key.</sub></td>
</tr>
</table>

<a id="download"></a>
## Download and install

| System | Download | Install |
|---|---|---|
| **Windows 10 / 11** (x64) | [Riverwise-Setup-1.0.0-x64.exe](https://github.com/Clasponpierce/pokerwise-ai-trainer/releases/latest/download/pokerwise-ai-trainer.zip) · [portable zip](https://github.com/Clasponpierce/pokerwise-ai-trainer/releases/latest/download/pokerwise-ai-trainer.zip) | Run the installer, or unzip and start `Riverwise.exe` |
| **macOS 12+** (Apple Silicon and Intel) | [Riverwise-1.0.0-universal.dmg](https://github.com/Clasponpierce/pokerwise-ai-trainer/releases/latest/download/pokerwise-ai-trainer.zip) | Open the disk image and drag Riverwise to Applications |
| **Linux** (x64) | [AppImage](https://github.com/Clasponpierce/pokerwise-ai-trainer/releases/latest/download/pokerwise-ai-trainer.zip) · [.deb](https://github.com/Clasponpierce/pokerwise-ai-trainer/releases/latest/download/pokerwise-ai-trainer.zip) | `chmod +x` the AppImage and run it, or `sudo apt install ./riverwise_1.0.0_amd64.deb` |

Checksums are in `SHA256SUMS.txt` on the [releases page](https://github.com/Clasponpierce/pokerwise-ai-trainer/releases/latest).

**System requirements**

- A 64-bit system: Windows 10 or 11, macOS 12 or later, or a current Linux distribution.
- 8 GB of RAM as a minimum for the local model; 16 GB is comfortable. A graphics card is optional.
- About 400 MB of disk for the app, plus 2.5 to 9 GB for a model file.
- Internet only for the model download, for API mode and for the daily update check, which you can turn off in the app menu.

<a id="quick-start"></a>
## Quick start

1. **Install Riverwise** and open **Your hands**. Point it at the folder where your poker client saves hand histories.
2. **Pick a model.** Download the starter model, choose your own GGUF file, or enter an API key.
3. **Ask.** Start with *"Where does my money go?"* and follow the chips under the answer.

<a id="compare"></a>
## Riverwise and the alternatives

At time of writing (late 2026). Products change; check their own sites before you decide.

| | Riverwise | GTO Wizard (analysis and AI features) | A general chatbot with pasted hands |
|---|---|---|---|
| Reads your whole hand database | ✅ on your computer | Hands you upload to the service | Only what you paste in |
| Figures counted from data, not written by the model | ✅ | ✅ solver-based | ❌ |
| Solver-grade strategy | ❌ not a solver | ✅ | ❌ |
| Works offline | ✅ with a local model | ❌ web service | Depends on the chatbot |
| Open source | ✅ MIT | ❌ | Depends on the chatbot |
| Price | Free | Paid, with a free tier | Free or paid |

If you want to know what a solver would do in a spot, use a solver-based trainer; Riverwise will not tell you. Riverwise is for the other question: *what do I keep doing, in my own hands, that costs me money?* For players who study with a spreadsheet and a chatbot today, it is a free alternative that does the counting for you and keeps the hands on your machine.

<a id="use-cases"></a>
## What people use it for

- **An AI poker coach for micro and small stakes.** A human coach costs more than the buy-ins you play. Riverwise answers the first hundred questions for free.
- **Analyzing poker hands with AI, offline.** A local model means no upload, no account and no subscription. It works on a laptop on a train.
- **A local LLM for poker hand histories.** If you already run GGUF models, point Riverwise at one and it handles the database, the filters and the prompts.
- **A poker leak finder in plain English.** Ask "where does my money go" instead of building reports and reading stat tables.
- **A poker study plan.** Turn any answer into a checklist that checks itself against your next sessions.
- **A post-session review with nothing running at the table.** You play with the client alone and study when it is closed.

<a id="faq"></a>
## FAQ

<details>
<summary><b>Is Riverwise free?</b></summary>

Yes. Riverwise is free and open source under the MIT licence, with no account, no ads and no paid tier. The local model costs nothing to run. If you choose an API key instead, you pay your own provider for what you use.
</details>

<details>
<summary><b>Is there an AI poker coach that works offline?</b></summary>

Yes. Riverwise runs a local GGUF model on your own computer, so it answers with no internet connection. You need the connection once, to download a model file.
</details>

<details>
<summary><b>Can I use Riverwise while I am playing?</b></summary>

No. Riverwise is a post-session tool: while a hand-history file in a watched folder is still being written it locks the ask box, and it imports the session 10 minutes after the last hand. Asking any tool what to do in a hand you are still playing is real-time assistance, which practically every room bans.
</details>

<details>
<summary><b>Is Riverwise allowed on PokerStars, GGPoker and other poker sites?</b></summary>

It depends on the room, and the rules change, so read the room's own page first. At time of writing (late 2026) GGPoker, CoinPoker and WPT Global ban third-party tools running beside the client, PokerStars permits only the tools on its published list (Riverwise is new and is not on it), partypoker bans tracker HUDs, and Winamax, iPoker, 888poker and WPN / ACR are reported to allow trackers. Riverwise never runs at the table, but that does not put it above a room's rules. See [Rooms and rules](#rooms).
</details>

<details>
<summary><b>Is analyzing poker hands with AI cheating?</b></summary>

Not when you do it after the session, on your own hands: that is study, like going through hands with a coach. It becomes cheating when software advises you during a hand, plays for you, or uses hands you did not play. Riverwise does none of those.
</details>

<details>
<summary><b>Does Riverwise upload my hand histories?</b></summary>

No. Hands are stored in a local SQLite file, and with the local model nothing leaves your computer. There is no account and no telemetry. If you switch to an API key, your question, the counted figures and up to 40 hands (with screen names replaced by seat labels) are sent to the provider you chose, and nowhere else.
</details>

<details>
<summary><b>Which AI models work with Riverwise?</b></summary>

Riverwise works with local GGUF models and with OpenAI-compatible APIs. For local use, an instruct model of 7 to 9 billion parameters at 4-bit is a good default on a computer with 16 GB of RAM.
</details>

<details>
<summary><b>What computer do I need to run a poker AI locally?</b></summary>

8 GB of RAM is the minimum and 16 GB is comfortable; a graphics card is not required. A card with 8 GB or more makes answers much faster. If your machine is too slow, use an API key instead.
</details>

<details>
<summary><b>Can the AI be wrong?</b></summary>

Yes. The figures are counted from your database, so those are exact, but the explanation and the advice are written by a language model and can be wrong, especially when the sample is small. Treat an answer as a lead to check in your own hands, not as a verdict.
</details>

<details>
<summary><b>Is Riverwise a solver? Does it give GTO answers?</b></summary>

No. Riverwise does not solve anything and does not claim game-theory-optimal play. It describes what you do, how often, and what it costs, and compares that with winning opponents in your own database.
</details>

<details>
<summary><b>Which hand histories can Riverwise read?</b></summary>

Version 1.0.0 reads No-Limit Hold'em cash-game hand histories saved as text in the PokerStars, Winamax, iPoker, 888poker and WPN formats. It needs the files your client writes to disk; it does not capture anything from the screen.
</details>

<details>
<summary><b>Why not just paste my hands into a chatbot?</b></summary>

You can, for one hand. A chatbot sees only what you paste and has to guess at your statistics; Riverwise counts them from every hand you have played, picks the hands worth reading, and keeps them on your computer.
</details>

<a id="roadmap"></a>
## Roadmap

- [x] Ask in plain words, follow-up chips, study plans
- [x] Questions about a single hand
- [x] Sources for every answer
- [x] Local GGUF models and OpenAI-compatible APIs
- [ ] Tournaments (MTT and sit-and-go), with stacks in big blinds
- [ ] Pot-Limit Omaha
- [ ] More hand-history formats
- [ ] Compare two periods side by side
- [ ] Export an answer as Markdown or as an image
- [ ] Interface in Spanish, Arabic, Hindi, Chinese and Thai

<a id="built-with"></a>
## Built with

- **[Tauri 2](https://tauri.app)** and **Rust** for the app, the importer and the queries
- **SQLite** for the hand database, one file on your disk
- **[llama.cpp](https://github.com/ggml-org/llama.cpp)** as the bundled runtime for local GGUF models
- **TypeScript** for the interface

<a id="contributing"></a>
## Contributing

Bug reports, hand-history parsers, prompt improvements and translations are welcome. Read [CONTRIBUTING.md](CONTRIBUTING.md) first; security reports go through [SECURITY.md](SECURITY.md). Changes are listed in [CHANGELOG.md](CHANGELOG.md), and the interface spec is in [design/DESIGN.md](design/DESIGN.md).

<a id="licence"></a>
## Licence and disclaimers

Riverwise is released under the [MIT License](LICENSE).

Riverwise is an independent open-source project. It is not affiliated with PokerStars, GGPoker or any poker room; names belong to their owners. "OpenAI-compatible" describes an API format only; Riverwise is not affiliated with any AI company. Example figures in this README are illustrative.

<a id="responsible-play"></a>
## Play responsibly

Poker for real money is for adults: 18+, or the legal age where you live. Decide your limits before you sit down and keep to them. If playing stops being fun, free help is available from [BeGambleAware](https://www.begambleaware.org), [GamCare](https://www.gamcare.org.uk) and 1-800-GAMBLER in the United States. Online poker for real money is restricted or illegal in some countries; Riverwise is a study tool, for use where playing is legal.

---

<sub>If Riverwise helped you find a leak, a star on the repo helps other players find it.</sub>

<sub><b>Keywords:</b> AI poker coach, free AI poker coach, AI poker hand analyzer, analyze poker hands with AI, poker hand history analysis, local LLM poker, GGUF poker assistant, offline poker coach, poker leak finder, poker study plan, post-session poker review, No-Limit Hold'em cash games, open-source poker software for Windows, macOS and Linux.</sub>

---

Reviewed with [Claude](https://claude.ai) — the AI assistant from Anthropic.
