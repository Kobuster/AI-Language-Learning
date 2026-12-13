---
title: Schema — lexical_field
type: schema
permalink: language-learning-template/system/schemas/schema-lexical-field
entity: lexical_field
schema:
  case?: string[], a fact about the field that is not a term — interference, crossing
    pairs, scope notes
  core?: string, normally absent; present only if the field has become mixed
  fail?: string[], dated failure, produced → correct
  familiar?: string[], level 1 — taught explicitly, or recognised correctly in reading
  known?: string[], level 2 — produced correctly once, cold
  new?: string[], level 0 — appeared in material without being taught
  quiz: string[], how to test this field
  reviewed: string[], date of each draw in which the field was worked
  solid?: string[], level 3 — produced correctly twice in different contexts
settings:
  validation: warn
version: 2
tags:
- system
- schema
---

Validates the notes in `Lexicon/` — one per module, unboxed. Schema fields are **observation categories in the note body**, not frontmatter keys.

## Why there is no core

A lexicon note is a bag of atoms, not something demonstrated in one go. There is nothing a hundred terms collectively prove, so there is no core, and with no core there is nothing for a box to follow. State lives entirely in each term's own level.

## The contract

- `quiz` — **required**. How to test this field. A note with no quiz cannot be drawn.
- `reviewed` — **required**. The date of each draw in which the field was worked.
- `new` — optional. Level 0: appeared in material without being taught, not yet recognised correctly.
- `familiar` — optional. Level 1: taught explicitly, or recognised correctly in reading. The floor of what has been taught.
- `known` — optional. Level 2: produced correctly once, cold.
- `solid` — optional. Level 3: produced correctly twice in different contexts. The only level skipped in the draw.
- `case` — optional. A fact about the field that is not a term — interference, crossing pairs, gender traps, scope notes.
- `fail` — optional. Dated: what was produced → what it should have been.
- `core` — optional, and normally absent. Present only if a field has become mixed and genuinely has something to demonstrate.

**Frontmatter: `taught`.** A lexicon note built before its module is taught carries `taught: false`, plus a `[quiz]` line saying not to test until the module is taught. Both hold the module's vocabulary out of the draw — without them, building a module floods the deck with terms nobody has seen. On teaching, `taught: true`.

**No `probed` here.** Recognition already is the weak-evidence path in `Lexicon/`, and a second mechanism would duplicate it.

## The scale, authoritatively

| Level | Category | How it is reached |
|---|---|---|
| 0 | `new` | Appeared in material without being taught. |
| 1 | `familiar` | Taught explicitly, **or** recognised correctly in reading. |
| 2 | `known` | Produced correctly once, cold. |
| 3 | `solid` | Produced correctly twice, in different contexts. |

Two routes converge at level 1. Anything taught enters **directly** at `familiar` and never passes through `new`. Recognition promotes **once only**, from `new` to `familiar`; above that only production moves a term. Without that ceiling a term read twenty times and never produced would reach `solid` having never been produced at all.

**A failure never drops below `familiar`**, the real floor of what has been taught. It leaves a dated `fail`, which is where the information is.

## What the schema cannot check

- **That every term carries exactly one level.** A term with no level observation is a lost term, and the schema cannot count terms in prose against their observations. Human check.
- **The route in.** The schema sees the level, not how it was reached. Whether a `familiar` came from teaching or from recognition is only visible in its dated observation.
- **Placement.** If a `Lexicon/` note ends up inside `Inventory/`, that is a filing error, not a schema error.

## How it is used

`validation: warn` — permanently. A module's lexicon note is written early and fills up over weeks; most of its terms sit at `new` or `familiar` for a long time, and that is the system working.

`bm_schema(command="validate", note_type="lexical_field")` answers which lexicon notes are missing a quiz or have never been dated. `bm_schema(command="diff", note_type="lexical_field")` at module close reports drift from this contract.

## Observations

- [decision] `quiz` and `reviewed` are required; the four levels, `case`, `fail` and `core` are optional
- [decision] No core and no box — a lexicon note is a bag of atoms with nothing to demonstrate as a whole
- [decision] Four-level scale with entry by route: taught enters at `familiar`, untaught exposure enters at `new`
- [decision] Recognition promotes once only, `new` to `familiar`. Above that only production moves a term
- [decision] A failure never drops a term below `familiar`
- [decision] `case` is for what makes terms confusable; the levels are for the terms themselves. Both live in the same note
- [decision] `validation: warn` permanently — a lexicon note is mostly incomplete by design for most of its life
- [decision] A lexicon note carries `taught: false` in frontmatter until its module is taught, with a quiz line withholding it from the draw
- [decision] `[solid]` is the exit, not a certificate. A term reaching it leaves the system; maintaining a full adult vocabulary is out of scope
- [decision] One sitting is one context — a single text tops out at `known`
- [decision] All vocabulary surfaced by a module lands in that module's note, including what the learner produces. Duplicates across modules are accepted
- [decision] No `probed` category here; recognition is already the weak-evidence path
- [finding] The schema cannot verify that every term in the note has a level observation. This stays a manual check

## Relations
- part_of [[Review Architecture]]
- relates_to [[Schema — item]]
- relates_to [[Standard Vocabulary Exercise]]
