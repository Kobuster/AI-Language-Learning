# AI Language Learning

[![Ko-fi](https://img.shields.io/badge/Ko--fi-support-yellow.svg)](https://ko-fi.com/kobuster) [![Donate with PayPal](https://img.shields.io/badge/PayPal-Donate-blue?logo=paypal)](https://PayPal.me/Kobuster)

A system for learning a language with an AI tutor, from a source you choose — a textbook, a course — kept in a GitHub repository of your own.

The tutor teaches from your source, segment by segment, and makes you do the thinking: you attempt before you're told, you put rules in your own words, you correct your own texts. Everything it observes goes into a log of evidence. A small engine turns that evidence into spaced review — what to revise, which words to practise and how — and GitHub keeps the course: one milestone per module, one issue per segment, owed work and recurring weak points as issues too.

**You never touch a console.** You talk; the tutor runs every command, commits the work and keeps the course in order. Want shorter explanations, stricter grading, more of the target language? Say so.

Built and tested with Claude, on a Colombian Spanish course.

## How it works

- **Your source is the course.** The system teaches *from* material you provide and never improvises a curriculum. Each module is built from the source on its own branch, checked against the source with you, then merged.
- **A second chance, honestly counted.** A wrong answer isn't corrected on the spot: you get the least help that might let you fix it yourself — "check that again", then where, then what kind of error, then a clue — and the log records how much help it took. A slip you catch yourself is a *mistake*, not an *error*.
- **Evidence, not opinions.** Every attempt is logged: what was asked, what you said, how much help it took, whether it was cold (tested after a gap) or hot (right after the correction — worth nothing). Only cold evidence moves anything.
- **Spaced review is computed.** Grammar points move through five boxes by what you can actually do; words climb from *new* to *solid* by producing them, not by reading them. Change a rule, and the engine replays your whole history under it.
- **Vocabulary by topic.** Words are reviewed by topic across chapters, so practice texts have a thread — a story in a kitchen uses the kitchen words.
- **Your settings.** Three presets — beginner, intermediate, advanced — and five settings you can change any time by asking: instruction language, depth of explanations, how strictly answers are scored, pace, tone. Each swaps the tutor's actual instructions, not just a reminder to behave differently.
- **Plain files.** Notes in Markdown, words in a table, evidence one line per attempt. Readable in any editor, with full history in git.

## Grounded in research

The system's rules come from second-language and memory research, and [`docs/research.md`](docs/research.md) records each with its sources and status — established, contested, or our own call:

- **Spaced review** — the Leitner system and the spacing effect (Leitner 1972; Cepeda et al. 2006).
- **Only delayed tests count** — the testing effect (Roediger & Karpicke 2006).
- **Attempt before being told** — failed attempts help learning when feedback follows at once (Kornell, Hays & Bjork 2009; Grimaldi & Karpicke 2012).
- **The help ladder** — graduated, contingent help (Aljaafreh & Lantolf 1994) and prompts that let learners repair their own errors (Lyster & Ranta 1997; Lyster & Saito 2010). Contested by work favouring explicit correction (Erlam, Ellis & Batstone 2013), which is why scoring is a setting.
- **Mistakes and errors** — slips versus gaps in knowledge (Corder 1967; Edge 1989).
- **Production moves words** — the output hypothesis (Swain 1985).
- **Words by scene, not by category** — thematic clustering helps, semantic sets interfere (Tinkham 1997; Nakata & Suzuki 2019).

New rules follow the same path: the idea, then the research, then the implementation.

## What you need

- A GitHub account.
- An AI assistant that can clone a GitHub repository, run Python 3 and use the GitHub API — for example Claude with code execution and GitHub access.
- A source for the language you want to learn, which you have the right to use.

## Getting started

1. Click **Use this template** and create your own repository. **Make it private**: it will hold your evidence, texts and mistakes.
2. Open a chat with your assistant, attach your new repository, and ask it to follow `CLAUDE.md`.
3. It finds no `LANGUAGE.md`, so it runs onboarding: your target language and variety, your other languages, your source and its outline. Then it builds your first module with you, and teaching begins.

It also asks how you want to be taught — a preset, or "let's figure it out as we go".

Every later chat: attach the repository and say what the session is for — review, new material, or building the next module.

## Updates

The engine, docs and tutor prompt improve here. When they do, your tutor tells you at the start of a session and asks whether to bring the update in; say yes, and it does the rest. Your notes, evidence, texts and settings are never touched.

If you've changed the system for your own course, the tutor merges updates instead and goes through every clash with you. Or switch updates off, and your course is yours alone.

## What's in here

| Path | What |
|---|---|
| `CLAUDE.md` | the tutor's instructions, assembled from `prompt/` and your settings |
| `prompt/` | the parts of those instructions, one file per setting choice |
| `tools/ll.py` | the engine (Python standard library only), `tools/test_ll.py` its tests |
| `docs/` | the rules and their reasons, the research behind them, onboarding, building modules, vocabulary exercises, activity forms |
| `archive/` | the system's earlier design, kept as history |

Your course adds `LANGUAGE.md`, `config.json`, `notes/`, `data/`, `state/`, `course/` and `texts/` during onboarding.

## Licence

Free for non-commercial use. Code (`tools/`, `.githooks/`): PolyForm Noncommercial 1.0.0. Everything else: CC BY-NC-SA 4.0. Details in [`LICENSE.md`](LICENSE.md).

## Contributing

Ideas and bug reports are welcome as issues. Pull requests are not accepted for now.

## Support

If this helps you learn, you can support it:

[![Ko-fi](https://img.shields.io/badge/Ko--fi-support-yellow.svg)](https://ko-fi.com/kobuster) [![Donate with PayPal](https://img.shields.io/badge/PayPal-Donate-blue?logo=paypal)](https://PayPal.me/Kobuster)
