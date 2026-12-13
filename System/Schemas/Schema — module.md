---
title: Schema — module
type: schema
permalink: language-learning-template/system/schemas/schema-module
entity: module
schema:
  concept: string[], the concept inventory — one per concept the module covers
  satellite: string[], one per planned satellite activity
  scope: string, what this module covers
settings:
  validation: warn
version: 1
tags:
- system
- schema
---

Validates module spine notes in `Modules/`. Schema fields are **observation categories in the note body**, not frontmatter keys.

## Why it exists

The spine is the map of a built module. The one-call question is *is this module actually built, or is it a stub?* — which matters because teaching from an unbuilt module is forbidden, and because a module with no answer keys cannot be taught in diagnostic order.

## The contract

- `scope` — **required**, one. What this module covers, in a line.
- `concept` — **required**. The concept inventory: one observation per concept the module covers. This is a coverage checklist, not an exam.
- `satellite` — **required**. One per satellite activity planned: writing, speaking, listening, reading, vocabulary.

The spine also carries, as relations: its segments in order, its reading, and its `Lexicon — Module N`.

## What the spine must not carry

**No state.** Not build state, not teaching state, not per-segment marks. That lives only in [[Course Index]], and a spine that duplicates it will desync from it.

**No core, no box, no level.** The spine is material, and material is static.

Linking is not state. The spine lists its segments because it is their map, which is the one case where a note may list other notes.

## What the schema cannot check

- That the segments actually exist, or that the links resolve. Verify links after writing them.
- That the concept inventory matches the source. Only confirmation against the source does that.
- That a satellite was actually run. That is teaching, not building.

## Observations

- [decision] `scope`, `concept` and `satellite` are required; the spine carries its segments, reading and lexicon note as relations
- [decision] The spine carries no state of any kind. Build and teaching state live only in [[Course Index]]
- [decision] The spine is material — no core, no box, no level
- [decision] The spine is the one note permitted to list other notes, because it is their map and holds nothing a query could derive

## Relations
- part_of [[Module Build Guide]]
- relates_to [[Schema — segment]]
- relates_to [[Course Index]]
