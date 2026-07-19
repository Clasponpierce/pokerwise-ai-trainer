# Riverwise — design spec

**Direction:** a quiet conversation with your own hand database. A rail of past questions on the left, one answer in a reading column, an ask box at the bottom. The answer is the hero: a large first sentence with the number in the accent colour, then one chart and one hand. Navy surfaces, one sky-blue accent, SF Pro only, nothing decorative.

Approved reference: `_redesign/v2/riverwise.html` (+ `.png`), 1240×780. This repo adapts it to a 1280×800 window without changing type sizes or the 720px reading column, so every line breaks where the reference breaks. The other five screens reuse the same tokens and components.

## Palette

| Token | Hex | Use |
|---|---|---|
| `--bg` | `#0a0e15` | window and main area |
| `--rail` | `#0d121b` | left rail |
| `--panel` | `#111824` | boxes, rows, ask box, option cards; badge `labelColor` |
| `--panel-2` | `#162030` | question bubble, active rail item, icon tiles, context chip |
| `--line` | `#1d2737` | hairlines, box borders |
| `--line-2` | `#28354a` | chip, pill and ask-box borders, checkbox outline, dashed drop area |
| `--text` | `#e8eef6` | primary text, lead sentence, values |
| `--text-2` | `#9eabbd` | body text, chip labels |
| `--text-3` | `#5f6d82` | labels, meta, disclaimer line |
| `--acc` | `#7dd3fc` | **the only accent**: New question, send button, the key phrase in a lead sentence, the bars that matter, ticked steps, the selected option, links (Replay) |
| `--acc-ink` | `#04202e` | text and icons on the accent |
| `--acc-soft` | `#13283a` | avatar tile, "In use" tag |
| `--acc-line` | `#23435a` | avatar tile border |
| `--track` | `#1a2433` | bar tracks |
| `--mute` | `#46566d` | bars that are context, not the point ("Everything else") |
| `--seg` | `#1f2a3a` | unfilled progress segments |
| `--card` | `#f3f4f1` | playing-card face |
| `--s` `--h` `--d` `--c` | `#15171a` `#e5484d` `#3e8bff` `#2fb36d` | four-colour deck: spades, hearts, diamonds, clubs |

Rules: flat fills only (no colour blends of any kind), no glow, no blurred shadows, no shadows at all. Surfaces are separated by a step in lightness or a 1px hairline. Riverwise has no status colours: a loss is written as a number with a minus sign, not painted red. Room names are plain text.

## Type

One family: **SF Pro** (`"SF Pro","SF Pro Display","SF Pro Text"`, then `-apple-system, BlinkMacSystemFont, "Segoe UI Variable", "Segoe UI", system-ui, sans-serif`). Tabular numerals are on everywhere (`font-feature-settings: "tnum" 1`).

| Role | Size / weight | Notes |
|---|---|---|
| Lead sentence (answers, page headlines) | 27 / 500, line-height 1.25, −0.01em | the key phrase in `--acc` |
| Stat numerals (Sources) | 40 / 600, −0.01em | |
| Option title (Model) | 17 / 600 | |
| Brand | 17 / 700, −0.01em | |
| Body | 15 / 400, line-height 1.6, `--text-2` | emphasis 600 in `--text` |
| Checklist step, question bubble, ask box | 15 / 500 or 400 | |
| Row title, box title | 14 / 600 | |
| Base UI, chips, buttons | 13.5 | buttons 600 |
| Meta, counts, links | 12–12.5 | |
| Labels | 11 / 600, uppercase, +0.1em, `--text-3` | rail group, page kicker, street labels |
| Card rank | 14 / 800 (19 on large cards) | |

## Layout and radii

- Window 1280×800, frameless, Windows 11 controls on the right (46×52 hit areas). Top bar 52px with a hairline under it.
- Left rail 240px. Main area 1040×748 with a centred 720px column, 36px above and 22px below.
- Chat screens (Ask, Plan, Hand, Sources): the question bubble is right-aligned, the answer is indented 44px by its avatar, the ask box (56px) is pinned to the bottom of the column with the disclaimer line under it.
- Pages (Sources, Your hands, Model): an uppercase kicker, a lead sentence, then one group of content. Your hands ends in a 56px bar in the ask-box position.
- Radii: boxes, ask box, option cards, stat strip, drop area 16; row groups 12; buttons, send button, icon tiles 10; rail items 9; avatar 8; checkbox 6; cards 4 (6 large); bars 3; chips and the model pill 999; question bubble 16 / 16 / 4 / 16.

## Screens (`design/app.html#screen=<id>`)

| id | Screen | Purpose |
|---|---|---|
| `ask` | Ask (main, approved) | One question and its answer: lead sentence, two reasons, a three-bar chart of where the small blind losses come from, one typical hand with Replay, three follow-up chips, the ask box |
| `plan` | Study plan | The follow-up "Make me a study plan" answered as a five-step checklist with a segmented progress line; steps Riverwise can measure are checked after imports |
| `hand` | One hand | A question about a single hand: the verdict in the lead, the hand in three street columns (cards, what you did), and two bars comparing the line as played with a fold before the flop. The ask box carries the hand as a context chip |
| `sources` | Sources | What an answer used: three large numbers (hands counted, hands the model read, hands sent online), the filters, three of the hands, and where the pool figure comes from |
| `import` | Your hands | Watched hand-history folders with hand counts and status, a drop area, the last import and an Import now button |
| `model` | Model | Two option cards, Local model and Your own API key, and three privacy facts |

Entry points: the model pill in the top bar opens Model; the hand count at the foot of the rail opens Your hands; "your own hand database" in the disclaimer line opens Sources; Replay and the hand row open a hand. The Riverwise mark opens the app menu (About, update check on or off, open the data folder).

Demo states for the GIFs (all driven by `window.__seek(t, dur)`):

| URL | Loop | What happens |
|---|---|---|
| `#screen=ask&demo=ask` | 7 s | Empty thread, the question is typed and sent, three dots think, the answer appears word by word, bars grow, the hand and chips arrive, everything fades back to the empty thread |
| `#screen=ask&demo=plan` | 7 s | The cursor clicks the "Make me a study plan" chip, the chip travels up and becomes the question bubble, the plan appears step by step, step 1 is ticked, back to the first answer |
| `#screen=model&demo=model` | 5 s | The cursor selects Your own API key (pill, lead sentence and "Sent online" change), then Local model again |

## Components

- **Top bar** — mark (rounded square outline, a wave and a dot, all `--acc`), brand, breadcrumb, model pill (`● Local model · offline · or your own API key`; accent border while the Model screen is open), window controls.
- **Rail** — New question button (accent, `Ctrl N`), "Your questions" list (title 13/500 and one meta line; active item on `--panel-2`), footer with the hand count, last import and "Post-session only".
- **Question bubble** — `--panel-2`, 1px `--line-2`, small bottom-right corner, max 420px.
- **Answer** — 28px avatar tile, lead sentence, optional paragraph, then boxes.
- **Box** — panel with a title line (title left, unit or count right).
- **Bars** — label 130px, 10px track, value right. Accent for the rows that are the point, `--mute` for context. Widths are proportional to the values.
- **Hand row** — two small cards, title and meta, result, Replay.
- **Cards** — white face, rank over suit, four-colour deck; suits are inline SVG symbols, not font glyphs. Sizes 24×33 and 34×46.
- **Chips** — outlined pills for follow-up questions; hover turns the border accent. Filter chips use the same pill with the value in `--text`.
- **Ask box** — placeholder, optional context chip (a hand), accent send button; disclaimer under it: "AI can be wrong. Numbers come from your own hand database." Locked state, while a watched hand-history file is still being written: the placeholder reads "A session is running. Riverwise opens when it ends." and the send button is `--mute`.
- **Checklist** — 20px checkbox (accent when done), step title, one meta line, a right-hand note (time or count); done steps are struck through in `--text-3`. Five progress segments above.
- **Street strip** — three columns separated by hairlines: label, cards, one sentence. The street with the mistake has an accent label.
- **Stat strip** — three cells, a 40px numeral and one line each; the first numeral is accent.
- **Folder rows** — icon tile, name and path, hand count, status dot (accent = watching, grey = added once).
- **Drop area** — dashed 1.5px `--line-2`, icon, one bold line, one grey line, ghost button.
- **Option cards** — radio, title, "In use" tag, one sentence, three label–value lines, one link. Selected card has an accent border.
- **Facts list** — icon tile, statement, value on the right.

## Motion

- No CSS transitions in `app.html`: every demo state is computed from `t`, so a frame looks the same however it is reached.
- Text appears word by word by opacity only; the layout is fixed from the first frame, so nothing reflows.
- Bars grow from the left with a cubic ease over 450 ms, 130 ms apart; values fade in as each bar lands.
- The chip-to-bubble move interpolates position, size, corner radii, fill and border over 600 ms.
- A switch between two sentences is sequential: the old one fades out (110 ms), then the new one fades in (150 ms). They never overlap.
- Every loop ends in the state it starts in.
- `assets/banner.svg` (10 s loop, CSS keyframes only): the finished answer is the resting state, so a viewer that shows only the first frame still gets the whole picture; it fades out, the bubble returns, three dots think, the lead sentence arrives in five chunks, the three bars grow.

## Assets and rendering

- `python design/render.py .` renders every job in `design/render.json`; `python design/render.py . shot-ask` renders one. `design/render.py` is an unchanged copy of the workspace render pipeline (Playwright + ffmpeg).
- Screenshots, 2560×1600 (1280×800 at 2x), in `assets/screenshots/`:
  `ai-poker-coach-ask-your-hands.png`, `ai-poker-study-plan-checklist.png`, `ai-poker-hand-analyzer-one-hand.png`, `ai-poker-answer-sources-hands-used.png`, `poker-hand-history-import.png`, `local-llm-poker-model-or-api-key.png`.
- GIFs, 960×600 at 15 fps, in `assets/gifs/`: `ai-poker-coach-ask-question.gif` (7 s), `ai-poker-study-plan.gif` (7 s), `local-llm-or-api-key-switch.gif` (5 s).
- `python design/marketing/gen_banner.py` writes `assets/banner.svg` (animated, system font stack, no scripts, no external files) and `design/marketing/banner.html` (the same SVG with SF Pro named first). `assets/banner.png` is that page at 9 s of the loop, 2560×800.
- `design/marketing/social.html` → `assets/social-preview.png`, 1280×640.
- `assets/logo.svg`: the wave and the dot in `--acc-ink` on an accent tile, 512×512. `assets/icon.ico` (16 to 256 px, ten sizes) is rendered from it by the workspace icon script.

## Fonts and images

- Apple's SF Pro is used for the renders only. The font files are not in this repo and must not be added to it: `design/render.py` looks for a local font stylesheet on the machine that renders (see the docstring at the top of that file) and adds it to each page at render time. Without it, and for anyone who opens `design/app.html`, the pages fall back to the system font stack: SF on macOS, Segoe UI Variable on Windows.
- No web fonts and no font declarations in the HTML or CSS: families are named, nothing is loaded.
- Everything else is drawn in HTML and SVG in this repo: the mark, icons, playing cards and suits, charts, the cursor. There are no third-party images, no room logos, no client screenshots and no photographs.
- Screen names and file paths in the mock-ups are invented (`nightferry`). Room names appear as plain text.

## Verify before publishing

1. **Room rules.** The "Rooms and rules" table and the FAQ answer (GGPoker, PokerStars, CoinPoker, WPT Global, partypoker, Winamax, iPoker, 888poker, WPN / ACR) come from press and affiliate sources collected in late 2026, several marked uncertain. Read each room's own policy page the week you publish and correct the table, `llms.txt` and the translations together.
2. **PokerStars.** The text says Riverwise is not on its permitted-tools list because it is new. Check the list, and consider asking for a review.
3. **Hand-history formats.** PokerStars, Winamax, iPoker, 888poker and WPN text formats are named as supported in 1.0.0 without a parser having been tested. Test with real files; confirm which rooms still write hand histories to disk. The folder paths on the Your hands screen (`…\PokerStars\HandHistory\<name>`, `…\Winamax Poker\accounts\<name>\history`) are from memory.
4. **Pool figure.** "Winning players at your stakes lose about 22 bb per 100 from the small blind" is illustrative. So is the method behind it ("31 regulars in your own database with 1,500 hands or more"): per-opponent samples that small are noisy, and "winning" players are a biased group. Decide the real method and say what it is.
5. **Strategy statements.** "Raise or fold from the small blind", "K9 offsuit: raise to 3 bb or fold", "you fold 73% to re-raises, aim for about 55%", "one hand in five limped" are simplified study heuristics, not solver output. Check them against a current chart or soften the wording.
6. **Example figures.** Every number in the UI and in the README's twelve questions is invented. They are consistent by construction: 48,210 hands in total, 36,720 at NL50 six-max, 6,120 in the small blind; small blind −38 = −14 − 11 − 13; 1,224 limped pots (one in five); 224 folds to 306 re-raises (73%); seats +34, +18, +9, +5, −38, −40 average −2; 449 of 660 re-raises folded (68%); 10 of 37 river calls won (27%) against a 30% break-even for a three-quarter-pot bet; −31 + 12.4 = −18.6 for the Nov 26 session; the K♦9♣ hand: 5 + 7.5 = 12.5 bb, pots 10 and 25. Replace them with real output once the app exists.
7. **Starter model.** None has been chosen. "Starter 8B · Q4 · GGUF", "4.9 GB" and "about 9 words a second" are placeholders. Pick a model, check that its licence allows the app to offer it for download, and write its real name and size into the Model screen, README and `llms.txt`.
8. **Hardware table.** The RAM and model-size rows in the README are rough guides, not measurements.
9. **llama.cpp.** Confirm the repository URL (`github.com/ggml-org/llama.cpp`), the MIT licence, and which GPU back ends the bundled build really has.
10. **"OpenAI-compatible".** It names an API format. Confirm the wording is acceptable and that no AI company reads as a partner anywhere.
11. **Product decisions written as shipped.** The ask box locked during a running session, the 10-minute wait before a session is imported, the 500-hand warning, the 40-hand sample, screen names replaced by seat labels in API mode, the key in the OS keychain, the daily update check: confirm each once the app is built.
12. **Database size.** "48,210 hands · 96 MB" is a guess.
13. **Comparison table.** GTO Wizard's features, its free tier and what "a general chatbot" can do change often; re-check or keep the table as cautious as it is.
14. **Name.** Check that "Riverwise" is free to use: trademarks, an existing product or company with the name, the GitHub repo name, package IDs.
15. **Apple fonts.** The screenshots, GIFs, banner PNG and social preview were rendered with SF Pro. Apple licenses SF Pro for mock-ups of software for Apple platforms; Riverwise also runs on Windows and Linux. Re-render from the real app, or with the system font stack, before publishing if that matters to you.
16. **Help links.** begambleaware.org, gamcare.org.uk and 1-800-GAMBLER: confirm they are current, and that the 18+ wording fits the countries you publish in.
17. **Badges.** The shields.io download buttons use `logo=windows`, `logo=apple`, `logo=linux`; a logo that the icon set has dropped simply does not render. Look at the README on GitHub once.
