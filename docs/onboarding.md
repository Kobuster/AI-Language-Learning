# Onboarding

How a fresh copy of the template becomes a course. The test is simple: **no `LANGUAGE.md`, no course yet.**

## 1. The repository

The learner creates their own repository from the template ("Use this template" on GitHub) and keeps it **private**: it will hold their evidence, texts and error history. Every chat clones it in full and loads `CLAUDE.md`.

## 2. The conversation

Ask in plain prose, one cluster at a time. Do not proceed on assumptions.

1. **Target language** and **variety**, if the source commits to one.
2. **Teaching language** — instruction, glosses, meta-conversation. Default English.
3. **Mother tongue and other fluent languages.** Load-bearing: a learner cannot self-check a contrast none of their languages mark, and the tutor must know which contrasts those are.
4. **Existing proficiency**, self-stated — and whether known material should be placed (§5).
5. **The source.** Title, kind, whether it has a chapter or section list, and how material will reach the tutor: pasted per module, uploaded, or already in the repo.
6. **Timezone**, for dates in the evidence.

**No source, no course.** This system teaches *from* a source that holds substantially all the material. A request to learn a language without one is not improvised around.

## 3. Set up

```
python3 tools/ll.py init --language "<language>" --variety "<variety>" --teaching "<teaching language>" --timezone "<Area/City>" --articles "<comma-separated articles, if the language has them>"
```

This writes `config.json` and `LANGUAGE.md` (from `docs/LANGUAGE.template.md`), creates the folders and the event log, and opens session 1. Then fill `LANGUAGE.md` with the answers above, including the correction format in the target language.

`--articles` lets the engine recognise the same word under another article (a term filed twice under different articles is one term). Skip it for a language without articles.

## 4. The course plan

Obtain the **source outline** — the sections the source divides itself into. If it has none, agree one with the learner before anything else. Write `course/plan.md`: **every** module the source contains, in order, in the table the engine reads:

```
| Mod | Ch | Topic | Readings / hub |
|---|---|---|---|
| M1 | 1–2 | … | … |
| M2 | 3 | … | … |
```

A module is a section of the source — usually one chapter, but the source's own division decides. The whole course shape exists from the start. Then:

```
python3 tools/ll.py setup-github
```

It creates the labels, one milestone per module and one `build` issue per module. Building the first module (`docs/building.md`) is the next step; the course has no teach issues until a module is built and merged.

## 5. Placement

The learner may say *I already know this* — about an exercise, a segment or a whole module. Every module is still built and worked through in order; placement is how existing knowledge gets seated, not a way past material.

Probe, don't re-teach from zero: a diagnostic pass against the source's own answer key. Then:

- **items:** `ll.py place item <id> --box 2` — box-3 only when the point is basic and the demonstration clean. Never higher: box-4 and graduated are earned by real cold passes.
- **terms:** `ll.py place lex --ch N --lemma … --gloss … --topic … --level known` (or `familiar`). Never `solid`.
- **segments:** close the `teach` issue with a comment saying it was placed, and what the probe showed.

`check` warns about any placement above those ceilings.

## 6. Upkeep

The engine, docs and this prompt come from the template. When the template improves:

```
python3 tools/ll.py update
```

It takes `tools/`, `docs/`, `CLAUDE.md`, the hook and the licence files from the template's `main` and never touches learner data or `LANGUAGE.md`. Review the diff, run the tests and `check`, commit. If the fetch fails, the chat needs read access to the template repository.
