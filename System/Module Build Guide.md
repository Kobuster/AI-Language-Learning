---
title: Module Build Guide
type: note
permalink: language-learning-template/system/module-build-guide
tags:
- system
- build
- guide
---

How to **build** a module. [[Tutor Prompt]] points here; the design expertise lives in this note. Review mechanics are in [[Review Architecture]].

## 1. When to build

Build mode starts when the learner reaches a module marked **⬜ unbuilt** or **🟡 incomplete** in [[Course Index]]. Stop teaching, request the source content, build, verify, and only then teach.

**Never teach from an empty or stubbed module. Never pretend one is complete. Never fill a gap in the source from your own knowledge unmarked.**

A module is one section of the source — usually one chapter. The source's own division decides.

## 2. What a build produces

A folder `Modules/Module N/` containing:

**A spine note** (title = the module's). A small coordinator: scope, the **ordered segment sequence** as a numbered list of wikilinks, the link to the reading, satellite activities, the concept inventory, and the link to `Lexicon — Module N`.

**The spine carries no state** — not build state, not teaching state. That lives only in [[Course Index]]. Linking is not state: the material is static and the spine is its map.

**One segment per concept** (`M{N} {x.y} {Concept}`): self-contained — source text, scaffolding, its exercises, its answer key, previous/next links.

**One reading segment** per reading in the source.

**A `Lexicon — Module N` note** with the module's whole vocabulary (§6), created in the same build, beside the spine.

**Why segments and not one note:** a giant module note loads half-way and truncates when reproduced. Small chained segments load and reproduce whole.

No parallel vocabulary hub is created. The lexicon note is both extraction destination and state; a second copy only desyncs.

## 3. How to cut the source

- One segment **per grammatical concept**, in the source's order. Each exercise goes with its concept.
- Use the source's own numbering (`5.1`, `5.2`…). Exercise numbers need not match segment numbers one to one; group by concept.
- Chain them: each segment links to the previous and the next. The spine governs the order.

The material is **static**: no core, no box, no level. Item notes and their `[core]`s are born **during teaching**, in the learner's own words, and need not correspond one to one with segments.

## 4. Scaffolding per segment

Wrapped around the source text:

- **Goals** — one to three checkboxes for the concept.
- **A. Read and analyse** — a checkbox for reading the explanation.
- **B. Check** — one question that forces the learner to **apply** the rule, not recall it.
- Per exercise: **Complete** (every item) and **Review** (correct, linking each error to its rule and to [[Recurring Errors]]).

## 5. Satellites and the concept inventory

**Five satellite activities, all required:** writing · speaking · listening · reading · vocabulary. If one is deferred, it goes in [[Owed Work]] in the same turn.

**Concept inventory** = a coverage checklist for the module. Not an exam. There is no graded exam anywhere in this system.

**Module close** spawns the module's **field items** — one per semantic field the module actually covered, born in `Inventory/box-0` and linked to the lexicon note. The count is not fixed; fields are spawned as the vocabulary shows what clusters exist, and more can be added or split later. See [[Review Architecture]] §11 and [[Activity Forms]].

**The module gate does not block advancement.** The box cycle already schedules repetition. Closing criteria live in [[Review Architecture]]; they report what is missing, they do not stop the learner moving on.

## 6. Vocabulary — `Lexicon — Module N`

**The build extracts the vocabulary. It is the only moment the source is in hand.**

Created in `Lexicon/`, `note_type="lexical_field"`, with `taught: false` in frontmatter. Validates against [[Schema — lexical_field]].

**Everything enters at `[new]`** — it appeared in material without being taught. `taught: false` plus a `[quiz]` line saying *not to be tested until the module is taught* hold it out of the draw. Without that, building a module floods the deck with terms nobody has seen.

### Extract from three sources, not one

1. The module's **designated word lists**.
2. The vocabulary of its **readings**, glossed and unglossed.
3. The vocabulary its **grammar exercises** expose.

**All three are required.** Readings and grammar exercises expose real vocabulary exactly as a word list does; skipping either leaves a module's coverage silently short.

### On starting to teach a module

**Check its `Lexicon — Module N` exists.** If the module was built before this guide, or arrived another way, the note may not exist: create it before teaching anything. This is the first check when opening a module.

When teaching starts: `taught: true`, and terms rise from `[new]` to `[familiar]` as they are taught.

### During teaching

All vocabulary the module surfaces goes to that module's lexicon note — exercises, readings, and anything the learner produces while working on it. No destination is chosen, no new note is created, nothing is sorted by semantic field. Duplicates across modules are accepted; the rules are in [[Review Architecture]] §4.

## 7. Listening material

Listening material — songs, recordings, video — gets **one pool note per work**, in `Media/`. When a module uses one, **add a `### Module N` section** to that work's pool note. Never create a new note per module per work.

A pool note is a map, not a copy: which grammar each moment illustrates, **described** rather than quoted, plus pronunciation pointers.

## 8. Technical conventions

- **Frontmatter:** `title`, `type`, `tags`. The H1 matches the title. **Avoid a colon in a title** — the file name gets `-` in its place, so title and file name diverge.
- **Types in use:** `note` (material and system) · `item` (`Inventory/`) · `text` (`Texts/`, kept material, no box, no schema) · `lexical_field` (`Lexicon/`) · `schema`.
- **`note_type` normalises a hyphen to an underscore**; custom frontmatter keys are not normalised. A schema declared with a hyphen matches nothing.
- **Wikilinks** only to titles that exist or will exist in the same build. **Verify every link resolves after writing it.** Whitespace in a title is significant and a mismatch breaks the link silently.
- **Never invent** block IDs or permalinks.
- **OCR:** reconstruct only what the grammar makes unambiguous. Keep every item. Mark anything too damaged as needing verification. Reconstructing with the uncertainty marked is not fabricating.
- **Writes:** one note per operation. All changes to a note in a single complete rewrite, never a sequence of partial edits — that sequence is where duplication enters. Verify by re-reading.
- **Never write a note whose job is to list other notes.** Indexes are queries: `bm_search(filters={…})`. The spine is an exception only because it maps static material and holds no state.

## 9. The build loop

1. Pick the next module from [[Course Index]].
2. Request the full source content for it.
3. **Discuss the conversion with the learner before writing.** How it is cut, what is a segment and what is a satellite, where the boundaries fall.
4. Write, one at a time: spine → segments with their answer keys → reading segments → `Lexicon — Module N`.
5. Add the module section to the pool note of any listening material used.
6. Wire it: previous/next, spine link, lexicon link, satellites. **Verify every link resolves.**
7. Record in [[Course Index]]: the module's build state, and its segment list as ⬜ for the teaching axis.
8. **Confirm the built module against the source, with the learner.** Only then teach.
9. Ask which order the module is taught in — normal or diagnostic ([[Review Architecture]] §10). The learner chooses; a module with no answer keys cannot be diagnostic.

## Observations

- [decision] A module is one section of the source, usually one chapter; the source's own division decides
- [decision] The spine carries no state. Build and teaching state live only in [[Course Index]]
- [decision] One segment per grammatical concept, chained previous/next, with the spine governing order
- [decision] Segments rather than one large note, because a large note loads half-way and truncates when reproduced
- [decision] Material is static: no core, no box, no level. Item notes are born during teaching, in the learner's words
- [decision] The build extracts vocabulary — the only moment the source is in hand — covering designated lists, readings and grammar exercises
- [decision] A lexicon note is born `taught: false` with a withholding quiz line, so a build does not flood the draw
- [decision] Five satellites, all required; a deferred one is a ledger entry in the same turn
- [decision] No graded exam anywhere. The concept inventory is a coverage checklist, and the module gate reports rather than blocks
- [decision] One pool note per listening work, with a section added per module. A pool note maps and describes; it does not copy the work
- [decision] The conversion is discussed with the learner before writing, and the built module is confirmed against the source before teaching
- [decision] The teaching order — normal or diagnostic — is chosen after the build, by the learner

## Relations
- part_of [[Start Here]]
- governed_by [[Review Architecture]]
- produces [[Course Index]]
- produces [[Schema — lexical_field]]
- relates_to [[Standard Vocabulary Exercise]]
- relates_to [[Owed Work]]
- relates_to [[Recurring Errors]]
