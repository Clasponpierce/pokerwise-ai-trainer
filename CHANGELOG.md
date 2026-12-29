# Changelog

All notable changes to Riverwise are documented here.
The format follows [Keep a Changelog](https://keepachangelog.com/en/1.1.0/) and the project uses [Semantic Versioning](https://semver.org/).

## [Unreleased]

## 1.4.14 — 29 December 2026

A maintenance release.

### Fixes

- Drill review restores hand state
- Import handles quoted hand ids

## 1.4.13 — 28 December 2026

A maintenance release.

### Fixes

- Drill review restores hand state
- Import handles quoted hand ids

## 1.4.12 — 26 December 2026

A maintenance release.

### Fixes

- Drill review restores hand state
- Import handles quoted hand ids

## 1.4.11 — 25 December 2026

A maintenance release.

### Fixes

- Drill review restores hand state
 - Import handles quoted hand ids

## 1.4.10 — 25 December 2026

A maintenance release.

### Fixes

- Drill review restores hand state
- Import handles quoted hand ids

## 1.4.9 — 24 December 2026

A maintenance release.

### Fixes

- Drill review restores hand state
- Import handles quoted hand ids

## 1.4.8 — 22 December 2026

A maintenance release.

### Fixes

- Drill review restores the hand state exactly
- Import handles quoted hand ids in text

## 1.4.7 — 18 December 2026

A maintenance release.

### Fixes

- Drill review restores the hand state exactly
- Import handles quoted hand ids in text

## 1.4.6 — 13 December 2026

A maintenance release.

### Fixes

- Drill review restores the hand state exactly
- Import handles quoted hand ids in text

## 1.4.5 — 10 December 2026

A maintenance release.

### Fixes

- Drill review restores the hand state exactly
- Import handles quoted hand ids in text

## 1.4.4 — 09 December 2026

A maintenance release.

### Fixes

- Drill review restores the exact hand state
- Import skips duplicate lines cleanly

## 1.4.3 — 07 December 2026

A maintenance release.

### Fixes

- Drill review restores the exact hand state
- Import handles rooms that quote hand ids in text

## 1.4.2 — 06 December 2026

A maintenance release.

### Fixes

- Drill streak restores after closing the review pane
- Hand import skips duplicate lines cleanly

## 1.4.1 — 05 December 2026

A maintenance release.

### Fixes

- Training drill keeps your streak after a wrong answer review
- Hand history import handles new room export format

## [1.4.0] - 2026-12-02

### Added
- Leak report gains a position filter, so the small blind deep dive can be isolated
- Drill builder can pin a single leak into a ten-hand set

### Fixed
- GGPoker hand import with table names longer than 40 characters

**Windows 10/11, macOS, Linux. MIT license.**


## [1.0.0] - 2026-11-27

### Added
- Ask screen: a question in plain words, one answer with a first sentence, two reasons, one chart and one example hand from your own database.
- Follow-up chips under every answer and a list of past questions in the left rail.
- Study plans: an answer as a checklist with progress; steps that can be measured are checked after every import.
- Questions about a single hand, explained street by street, with the cost of the line as played.
- Sources for every answer: hands counted, hands read by the model, filters applied, hands sent online.
- A sample-size warning in the first line of an answer when a filter matches fewer than 500 hands.
- Figures counted by database queries; the language model only writes the explanation. Up to 40 hands are passed to the model per question.
- Local GGUF models through a bundled llama.cpp runtime, working offline, with a one-click starter model download.
- OpenAI-compatible APIs with your own key; the key is stored in the operating system's keychain and screen names are replaced by seat labels before anything is sent.
- Hand-history import from watched folders and dropped files: No-Limit Hold'em cash games in the PokerStars, Winamax, iPoker, 888poker and WPN text formats.
- Post-session only: the ask box is locked while a watched hand-history file is still being written, and a session is imported once its file has been quiet for 10 minutes. No client reading, no overlay, no advice during a hand.
- Windows installer and portable zip, macOS universal DMG, Linux AppImage and .deb.

[Unreleased]: https://github.com/Clasponpierce/pokerwise-ai-trainer/compare/v1.0.0...HEAD
[1.0.0]: https://github.com/Clasponpierce/pokerwise-ai-trainer/releases/tag/v1.0.0
