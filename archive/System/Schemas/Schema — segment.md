---
title: Schema — segment
type: schema
permalink: language-learning-template/system/schemas/schema-segment
entity: segment
schema:
  check: string, the question that forces application rather than recall
  goal: string[], one to three goals for the concept
  key: string[], which exercises have answer keys, and where the source supplied none
settings:
  validation: warn
version: 1
tags:
- system
- schema
---

Validates segment notes in `Modules/`. Schema fields are **observation categories in the note body**, not frontmatter keys.

## Why it exists — and why it is minimal

A segment is mostly prose: source text, scaffolding, exercises, answer key. Forcing structure onto prose is how a schema becomes paperwork, so this one asks for the least that answers a real question.

The real question is **does this segment have an answer key?** Two rules depend on it. A segment with a missing or stubbed key fails the build gate and must not be taught from. And a module whose segments have no keys cannot be taught in diagnostic order, because the key is what grades a diagnostic.

## The contract

- `goal` — **required**. One to three, the concept's goals.
- `check` — **required**, one. The question that forces the learner to **apply** the rule rather than recall it.
- `key` — **required**. Which exercises have answer keys, named — e.g. `exercises 1–4`. If the source supplied no key for some exercise, say so here: `exercise 5 — no key in source`. That sentence is the thing worth finding in one call.

The segment also carries its previous and next segments as relations, and `derives_from` its source material.

## What the schema cannot check

- That the key is **correct**. Only the source says that.
- That the source text is complete or faithfully reproduced. Confirmation against the source does that, with the learner.
- That the scaffolding is any good.

## Not required

No core, no box, no level. A segment is material and material is static. Item notes are born during teaching, in the learner's own words, and do not correspond one to one with segments.

## Observations

- [decision] `goal`, `check` and `key` are required. Nothing else, because a segment is mostly prose and forcing structure onto prose makes paperwork
- [decision] `key` names which exercises have answer keys and states where the source supplied none — that absence is the thing worth finding in one call
- [decision] A segment is material: no core, no box, no level
- [finding] Two rules depend on the key being present: the build gate forbids teaching from an incomplete segment, and a segment with no key cannot be used in diagnostic order

## Relations
- part_of [[Module Build Guide]]
- relates_to [[Schema — module]]
- relates_to [[Review Architecture]]
