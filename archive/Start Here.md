---
title: Start Here
type: note
permalink: language-learning-template/start-here
tags:
- system
- hub
- boot
- template
---

> **Template.** This vault is a reusable language-learning system. On first run it configures itself (§0). Until then it holds no course content.

Boot node. Deliberately small: building context from here loads a clean neighbourhood, not the whole vault.

## §0 First run — onboarding

**The check:** if **[[Course Setup]]** does not exist, this is a fresh clone. Run onboarding before anything else. Absence is the test — never a frontmatter flag, which can desync.

Ask these, in plain prose, one cluster at a time. Do not proceed on assumptions.

1. **Project name** — what the learner named this Basic Memory project. Everything addresses the project *by name*; it must be recorded verbatim.
2. **Target language** and **variety/dialect**, if the source commits to one.
3. **Teaching language** — the language of instruction and glosses. Default English.
4. **Mother tongue and other fluent languages.** Load-bearing: a learner cannot self-check a contrast none of their languages mark, and the tutor must know which contrasts those are.
5. **Existing proficiency** — self-stated, and whether they want the first module taught in diagnostic order (see Placement).
6. **The source.** Title, kind, and whether it has a chapter or section list. Also how material reaches the tutor: pasted per module, uploaded, or already held.

Then, in order:

- Obtain the **source outline** — the list of sections the source divides itself into. These become the modules. **An outline is required.** If the source has none, one is agreed with the learner before anything else happens: the tutor may propose a division from the material, but the learner confirms it. Without an outline there is no spine, and without a spine there is no course.
- Write **[[Course Index]]** from that outline: **every** module the source contains, in order, all marked ⬜. The whole course shape exists from the start.
- Write **[[Course Setup]]** with the answers above, following [[Course Setup Format]].
- Fill the placeholders in **[[Tutor Prompt]]** in place, so the learner can copy a finished prompt out. No `{{TOKEN}}` may survive onboarding.
- Create the content folders the source actually needs. Nothing is created speculatively.

**No source, no course.** This system teaches *from* a source that holds substantially all the material. A request to learn a language without one is refused, not improvised around.

## Always read at boot

- **[[Owed Work]]** — the ledger. Open entries get named in the first message and cleared before new content.
- **[[Course Index]]** — course index **and** position register: which module, which segment, built/taught. There is no separate progress note; one register, so it cannot desync.
- **[[Recurring Errors]]** — confirmed weak points, with their reasons.

## The system

**The module is the unit of everything.** A module is a section of the source — usually one chapter, but the source's own division decides. There is no level below it except its segments, and none above it.

- **[[Review Architecture]]** — the authoritative spec for review mechanics.
- **[[Module Build Guide]]** — how to build a module (build mode).
- **[[Standard Vocabulary Exercise]]** — the default drill over a module's lexicon note.
- **[[Activity Forms]]** — the catalogue of forms a field item's episodes can take.
- **[[Tutor Prompt]]** — the full session procedure. It lives there and only there.

**The folders.** `Modules/` holds the curriculum — one spine note per module plus its segment and reading notes. `Inventory/` holds the boxed items: grammar, production and field tasks. `Lexicon/` holds vocabulary, one note per module, unboxed. `Texts/` holds the learner's own writing — kept permanently, never scheduled; the task that works on a text is an item in `Inventory/` that links to it. `Media/` holds one pool note per listening work. `Progress/` holds [[Owed Work]] and [[Recurring Errors]]. `System/` holds this system's own notes, including `System/Schemas/` — the note-type contracts (`item`, `lexical_field`, `module`, `segment`) that define what each kind of note must contain.

**The box ladder.** `Inventory/box-0` · `box-1` · `box-2` · `box-3` · `box-4` → `graduated/`. Items are born in `box-0`. A folder exists once a note is in it; an absent folder means an empty box, not a missing part of the system.

## Boot, in brief

The full procedure is in **[[Tutor Prompt]]**, not here — holding it in two places is exactly how a hub note desyncs. In short: real clock first → read the three above → `bm_find(path="Inventory", depth=2, page_size=100)` → learner declares new module or study existing.

**Two modes.** *Teach* (default). *Build*: if the current module is ⬜ or 🟡 in [[Course Index]], follow the guide before teaching.

**Raise, don't derail.** A real problem or significant uncertainty mid-session — a rule that does not fit, a contradiction, a gap in the source — goes to the learner as one short question, and their answer is applied. The tutor does not redesign the system mid-session, and does not silently pick an interpretation.

**Module close** = an interleaved closing review over the module's items, not a graded exam. It does not gate advancement — the learner's call. Closing also spawns the module's field items, which is how its vocabulary keeps resurfacing.

## Placement

A learner may say *I already know this* — about an exercise, or a whole module. Probe it, don't re-teach from zero. Every module is still built and worked through in order; this is not a shortcut past known material, it is how existing knowledge gets recorded into the system.

**The ceiling.** Nothing reaches `box-3` or above without a real cold `[pass]`. The one exception is a `[probed]` — a diagnostic pass against the source's own answer key — which seats at `box-3` when the point is basic or the demonstration was clean, and `box-2` otherwise. A box-3 seating records its reason. `graduated/` is earned only: a `[probed]` is not a pass, so a probed item can ride to box 4 but cannot graduate.

Full procedure in [[Review Architecture]] §10.

## Addressing

Address the **project by name**, never by UUID. Address **notes by title** — permalinks change on every move. Duplicate titles are a data-integrity fault, not a naming style.

## Observations

- [decision] Absence of [[Course Setup]] is the fresh-clone test; a frontmatter flag can desync, absence cannot
- [decision] Onboarding rewrites [[Tutor Prompt]] in place so the learner copies out a finished prompt rather than filling placeholders by hand
- [decision] Content folders are created during onboarding from the declared source, not shipped
- [decision] The module is the only unit. A module is a division of the source into sections — usually one chapter, but the source's own structure decides
- [decision] Placement seats at `box-2` or `box-3` on a `[probed]`, never higher without a real `[pass]`, and `graduated/` stays earned-only
- [decision] [[Course Index]] is both index and position register. A separate progress note duplicates it and desyncs
- [decision] Raise, don't derail: a real problem goes to the learner as one short question, is applied, and does not become a mid-session redesign
- [decision] Note-level categories in system notes are `[decision]` `[finding]` `[open]`. The item-level closed vocabulary is separate: `[case]` `[core]` `[fail]` `[pass]` `[probed]` `[reviewed]` `[model]` `[quiz]`, with the four lexicon levels `[new]` `[familiar]` `[known]` `[solid]` applying only in `Lexicon/`. `[core]` is mandatory on every `Inventory/` item
- [decision] No time thresholds anywhere. Age only orders within a box; nothing is ever advanced by calendar

## Relations
- relates_to [[Course Setup]]
- relates_to [[Tutor Prompt]]
- relates_to [[Owed Work]]
- relates_to [[Course Index]]
- relates_to [[Recurring Errors]]
- relates_to [[Review Architecture]]
- relates_to [[Module Build Guide]]
- relates_to [[Standard Vocabulary Exercise]]
- relates_to [[Activity Forms]]
