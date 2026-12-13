---
title: Course Index
type: note
permalink: language-learning-template/course-index
tags:
- system
- index
- progress
---

> **Written at onboarding** from the source outline. Until then this note holds only its format.

The course index **and** the position register. There is no separate progress note — one register, so it cannot desync.

This is the single exception to *never write a note whose job is to list other notes*. It earns it by holding state no query can derive: whether a module has been built, and how far teaching has got. Everything here that can be queried, is.

## Written whole, at onboarding

Onboarding writes **every module the source contains**, in order, all marked ⬜. Not the first few, not as they are reached — the complete map, from the start.

This is the only place the shape of the whole course exists. It tells the learner what they have taken on, and it lets the tutor answer what is coming, how far along things are, and which module a given concept belongs to, without opening anything.

An unbuilt module is one row and no segment list. Its segments are written when it is built.

## Position is not stored

**The current segment is the first one not marked ✅.** It is written nowhere, because a stored pointer and a status list drift apart, and then the pointer is believed.

## Status marks

Build, per module: ⬜ unbuilt · 🟡 built but incomplete · ✅ built and confirmed against the source.

Teaching, per segment: ⬜ untaught · 🟡 taught, not closed · ✅ closed.

A segment reaches ✅ only after the learner confirms nothing is missing. A module build reaches ✅ only after the built module has been confirmed against the source.

## Format

```markdown
## Module 3 — <name>
Build: ✅ · Order: diagnostic

- ✅ M3 5.1 <concept>
- ✅ M3 5.2 <concept>
- 🟡 M3 5.3 <concept>
- ⬜ M3 5.4 <concept>
- ⬜ M3 Reading — <title>
- ✅ Satellite: writing
- ⬜ Satellite: speaking
- ⬜ Satellite: listening
- ⬜ Satellite: reading
- ✅ Satellite: vocabulary

## Module 4 — <name>
Build: ⬜

## Module 5 — <name>
Build: ⬜
```

`Order` records whether the module is taught in normal or diagnostic order ([[Review Architecture]] §10). Set once, after the build, by the learner.

The five satellites are planned and linked in the module's **spine** — they belong to the module. Their **status** sits here with the segments, because the spine carries no state and the module gate checks they are ✅.

## What goes elsewhere

- **Which items exist, and in which box** — `bm_find(path="Inventory", depth=2, page_size=100)`
- **What is incomplete** — `bm_schema(command="validate")`
- **What is owed** — [[Owed Work]]
- **What keeps going wrong** — [[Recurring Errors]]

If a call can answer it, it does not belong in this note.

## Observations

- [decision] Course Index is both index and position register. A separate progress note duplicated it and desynced
- [decision] Onboarding writes every module the source contains, all ⬜. The whole course shape exists from the start, for the learner and for the tutor
- [decision] Position is not stored. The current segment is the first not marked ✅
- [decision] Build state is per module; teaching state is per segment. The spine carries neither
- [decision] A segment reaches ✅ only on learner confirmation; a module build reaches ✅ only on confirmation against the source
- [decision] The teaching order is recorded per module, set once after the build by the learner
- [decision] This note is the single exception to "indexes are queries", and only because it holds state no query can derive

## Relations
- part_of [[Start Here]]
- relates_to [[Module Build Guide]]
- relates_to [[Review Architecture]]
- relates_to [[Owed Work]]
