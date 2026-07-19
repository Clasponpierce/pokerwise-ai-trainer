# Contributing to Riverwise

Thanks for helping make Riverwise, the free AI poker coach for your own hand histories, better. Bug reports, hand-history parsers, prompt improvements, translations, docs and code are all welcome.

## Before you start
- Search [issues](https://github.com/Clasponpierce/pokerwise-ai-trainer/issues) and [Discussions](https://github.com/Clasponpierce/pokerwise-ai-trainer/discussions) first.
- For anything bigger than a small fix, open an issue so we can agree on the approach before you write code.

## What will not be merged
Riverwise is a study tool for after the session. Changes that cross that line are declined, however well they are written:
- reading a poker client's window, memory or network traffic;
- overlays, HUDs or anything shown over a table;
- answers, hints or statistics while a session is still running;
- playing hands, clicking buttons or filling bet sizes for the user;
- shared, bought or datamined hand databases.

## Reporting a bug
Use the **Bug report** template. The most useful things to include:
- Riverwise version, operating system, and which model you use (local file name and size, or "API").
- For import problems: the room, the game type and a hand-history file that fails. Remove or replace screen names first.
- For a wrong answer: the question, the answer, and what the Sources view showed (hands counted, filters). "The figure is wrong" and "the advice is wrong" are different bugs; say which one it is.

## Development setup
```bash
git clone https://github.com/Clasponpierce/pokerwise-ai-trainer
cd riverwise
# app source lives in /app (Tauri 2 + Rust + TypeScript)
npm install
npm run fetch-runtime   # downloads the llama.cpp runtime into app/src-tauri/bin/ (not committed)
npm run tauri dev
```
A small demo database with invented hands is created on first run, so you can work on the interface without your own hand histories.

## What a good pull request looks like
- One topic per PR, with a short description and a linked issue.
- Importer changes come with sample hands (screen names replaced) and a test that parses them.
- Figures are always counted by queries. A change that lets the model produce a number the database could have counted will be sent back.
- Prompt changes come with before and after answers for the same three questions on the demo database.
- No new network requests without discussion. With the local model Riverwise sends nothing; the only automatic request is the update check.
- UI changes follow `design notes`: SF Pro with the system stack as fallback, one flat accent `#7dd3fc`, flat fills only, no blurred shadows, no emoji in the UI. Re-render the screenshots with `python design/render.py .`
- Update `CHANGELOG.md` under **Unreleased**.

## Translations
UI strings are in `app/src/i18n/<lang>.json`. Copy `en.json`, translate it and open a PR. Keep the poker terms players use in English (bb, 3-bet, EV) and keep room names as they are. README translations live in `README.<lang>.md`; `README.md` is the source of truth.

## Code of conduct
Be kind, assume good intent, keep discussions about the work. Harassment of any kind is not tolerated.

By contributing you agree that your contribution is licensed under the MIT License.
