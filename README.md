# AI Language Learning

[![Ko-fi](https://img.shields.io/badge/Ko--fi-support-yellow.svg)](https://ko-fi.com/kobuster) [![Donate with PayPal](https://img.shields.io/badge/PayPal-Donate-blue?logo=paypal)](https://PayPal.me/Kobuster)

A system for learning a language with an AI tutor, from a source you choose — a textbook, a course — kept in a GitHub repository of your own.

The tutor teaches from your source, segment by segment, and makes you do the thinking: you attempt before you're told, you put rules in your own words, you correct your own texts. Everything it observes goes into a log of evidence. A small engine turns that evidence into spaced review — what to revise, which words to practise and how — and GitHub keeps the course: one milestone per module, one issue per segment, owed work and recurring weak points as issues too.

Built and tested with Claude, on a Colombian Spanish course.

## How it works

- **Your source is the course.** The system teaches *from* material you provide and never improvises a curriculum. Each module is built from the source on its own branch, checked against the source with you, then merged.
- **Evidence, not opinions.** Every attempt is logged: what was asked, what you said, whether it was cold (tested after a gap) or hot (right after the correction — worth nothing). Only cold evidence moves anything.
- **Spaced review is computed.** Grammar points move through five boxes by what you can actually do; words climb from *new* to *solid* by producing them, not by reading them. Change a rule, and the engine replays your whole history under it.
- **Vocabulary by topic.** Words are reviewed by topic across chapters, so practice texts have a thread — a story in a kitchen uses the kitchen words.
- **Plain files.** Notes in Markdown, words in a table, evidence one line per attempt. Readable in any editor, with full history in git.

## What you need

- A GitHub account.
- An AI assistant that can clone a GitHub repository, run Python 3 and use the GitHub API — for example Claude with code execution and GitHub access.
- A source for the language you want to learn, which you have the right to use.

## Getting started

1. Click **Use this template** and create your own repository. **Make it private**: it will hold your evidence, texts and mistakes.
2. Open a chat with your assistant, attach your new repository, and ask it to follow `CLAUDE.md`.
3. It finds no `LANGUAGE.md`, so it runs onboarding: your target language and variety, your other languages, your source and its outline. Then it builds your first module with you, and teaching begins.

Every later chat: attach the repository and say what the session is for — review, new material, or building the next module.

## Updates

The engine, docs and tutor prompt improve here. To bring them into your course:

```
python3 tools/ll.py update
```

It replaces `tools/`, `docs/`, `CLAUDE.md` and the licence files from this template, and never touches your notes, evidence, texts or `LANGUAGE.md`.

## What's in here

| Path | What |
|---|---|
| `CLAUDE.md` | the tutor's instructions, the same for every language |
| `tools/ll.py` | the engine (Python standard library only), `tools/test_ll.py` its tests |
| `docs/` | the rules and their reasons, onboarding, building modules, vocabulary exercises, activity forms |
| `archive/` | the system's earlier design, kept as history |

Your course adds `LANGUAGE.md`, `config.json`, `notes/`, `data/`, `state/`, `course/` and `texts/` during onboarding.

## Licence

Free for non-commercial use. Code (`tools/`, `.githooks/`): PolyForm Noncommercial 1.0.0. Everything else: CC BY-NC-SA 4.0. Details in [`LICENSE.md`](LICENSE.md).

## Contributing

Ideas and bug reports are welcome as issues. Pull requests are not accepted for now.

## Support

If this helps you learn, you can support it:

[![Ko-fi](https://img.shields.io/badge/Ko--fi-support-yellow.svg)](https://ko-fi.com/kobuster) [![Donate with PayPal](https://img.shields.io/badge/PayPal-Donate-blue?logo=paypal)](https://PayPal.me/Kobuster)
