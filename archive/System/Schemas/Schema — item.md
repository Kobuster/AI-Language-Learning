---
title: Schema — item
type: schema
permalink: language-learning-template/system/schemas/schema-item
entity: item
schema:
  case?: string[], a case, application or variation of the rule — the atom
  core: string, what the note must demonstrate cold to move up a box. One per note.
  derives_from: string, the source material this item came from
  fail?: string[], dated failure, produced → correct
  model?: string[], the rule in the learner's own words, elicited
  pass?: string[], a cold success, dated
  probed?: string[], dated diagnostic pass against the source's answer key, before
    teaching — weaker than pass
  quiz: string[], how to test this item
  reviewed: string[], date of each draw in which the note was worked
settings:
  validation: warn
version: 2
tags:
- system
- schema
---

Validates the notes in `Inventory/` — grammar, production and field items, the ones with a box. Schema fields are **observation categories in the note body**, not frontmatter keys.

Texts the learner writes are **not** items. They live in `Texts/`, carry no box and are never drawn; the task that works on a text is the item, and it links to the text.

## Why it exists

A note's box follows its declared `[core]`, not the sum of its atoms. Without a written core, the note cannot be judged at all. This schema turns that rule into something checkable: `bm_schema(command="validate", note_type="item")` says in one call which notes have one and which do not.

## The contract

- `core` — **required**, exactly one. What the note must demonstrate cold to move up a box.
- `quiz` — **required**. How to test this item. A note with no quiz cannot be drawn.
- `reviewed` — **required**. The date of each draw in which the note was worked. Without it nothing can be dated.
- `case` — optional. A case, application or variation of the rule. The atom.
- `fail` — optional. Dated: what was produced → what it should have been.
- `pass` — optional. A cold success, dated.
- `probed` — optional. A diagnostic pass, dated: correct against the source's own answer key before the material was taught. Weaker than `pass`. A note seated at box 3 on a `probed` records its reason in the observation.
- `model` — optional. The rule in the learner's own words, elicited. Never written by the tutor.

Every item note also carries `derives_from` to the source material it came from. Requiring it as a relation means one call finds every orphan — anything taught that lost its link back to the source.

## What the schema cannot check

- That the `[core]` is a *good* core. It sees presence, not quality.
- That every `[case]` has been exercised. A case with no `[fail]` and no `[pass]` is by definition untested, but the schema cannot weigh that against the note's box.
- That the note is in the right box. Box is folder, and the schema does not see folders.

These stay human checks. The schema is for shape and for the one-call question, not for judgement.

## How it is used

`validation: warn` — permanently, not as a concession. Incomplete is a normal state here: a note written today has a core and a quiz but no `[pass]` yet, and that is correct. Blocking writes would stop work at the moment the note is being created.

`bm_schema(command="validate", note_type="item")` **is** the list of incomplete items. No second list is kept beside it — a maintained list of what needs fixing goes stale, which is the failure this system has already had with note indexes.

`bm_schema(command="diff", note_type="item")` at module close reports where notes have drifted from this contract — fields in use that the schema does not define, or fields the schema requires that nothing uses.

## Observations

- [decision] `core`, `quiz` and `reviewed` are required; `case`, `fail`, `pass` and `model` are optional
- [decision] `validation: warn` permanently — incomplete is a normal state in this system, not an error
- [decision] `bm_schema(command="validate")` is the live query of what is incomplete; no separate list of pending notes is maintained
- [decision] `derives_from` is required as a relation, so orphaned items are findable in one call
- [decision] Schema fields are observation categories in the body. The only frontmatter key a validated note carries is `type`
- [decision] Texts the learner writes are not items. They are material in `Texts/` with no box, kept permanently; the task that works on a text is the item and links to it
- [finding] Basic Memory normalises a hyphen to an underscore in `note_type`, so a type declared with a hyphen matches nothing. Custom frontmatter keys are not normalised
- [finding] A misspelled optional field is invisible: validation passes and silently stops checking it
- [finding] Schemas resolve from `System/Schemas/`; the `schema/` path in the bundled skill is a convention, not a requirement

## Relations
- part_of [[Review Architecture]]
- relates_to [[Schema — lexical_field]]
- relates_to [[Module Build Guide]]
