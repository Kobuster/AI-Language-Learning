---
title: Build Log
type: note
permalink: language-learning-template/debug/build-log
tags:
- debug
- scaffolding
- build
---

> **Scaffolding.** The record of building this template. A cloned project does not need it and should not inherit it — delete this folder after cloning, or leave it in the template and strip it from each clone.

Source for all generalisation: the `4-espanol` vault as of 2026-10, read directly.

## Phase 1 — Hub
- [done] [[Start Here]]: §0 onboarding, boot reads, folder map, box ladder, placement ceiling, addressing
- [done] Names fixed: `Modules/` `Inventory/box-N` `graduated/` `Lexicon/` `Texts/` `Media/` `System/` `System/Schemas/` `Progress/` `Course Index` `Course Setup` `Owed Work` `Recurring Errors`

## Phase 2 — Review Architecture
- [done] Written at `System/Review Architecture`. Triage applied: rules and backend findings carried; migration archaeology dropped
- [done] A.M./P.M. generalised to "a notation that repeatedly measures the teaching language rather than the target is withdrawn permanently"
- [done] Token set fixed: `[case]` `[core]` `[fail]` `[pass]` `[probed]` `[reviewed]` `[model]` `[quiz]`; lexicon levels `[new]` `[familiar]` `[known]` `[solid]`
- [done] Single frontmatter key settled: `type: lexical_field`. Verified that `filters` works on `type`, so the Spanish vault's second key `tipo: campo-lexico` was redundant. Corrected in `4-espanol`; the stale key still sits in eight `Léxico` notes, harmless, pending cleanup
- [done] `[case]` inside lexicon notes documented in both projects — levels are for terms, `[case]` for what makes them confusable
- [open] `Esquema — campo_lexico` in `4-espanol` claims to validate five verb notes that do not come back under the `type: campo_lexico` filter. Either they lack the type, or the relations are stale. Needs checking there

## Phase 3 — Schemas
- [done] Location verified: `bm_schema(command="validate")` resolves schemas held in `System/Schemas/`. The `schema/` path in the bundled skill is a convention, not a requirement
- [done] Field style settled: schema fields are observation categories in the body, not frontmatter keys. The bundled skill advises duplicating fields into frontmatter — that advice does not apply here and should not be "fixed" toward it later
- [done] Four schemas written: `item`, `lexical_field`, `module`, `segment`
- [done] Fix-on-touch dropped — right for the Spanish vault's legacy, dead weight in a fresh clone. What survives: `bm_schema(command="validate")` **is** the list of what is incomplete, and no second list is maintained beside it
- [open] The `segment` schema is deliberately minimal. The only check worth having is whether an answer key exists, since the build gate and diagnostic order both depend on it. It is the one schema where the structure may not earn its keep
- [open] `type: text` for `Texts/` was chosen over plain `note`. No schema either way

## Phase 4 — Build, index, field items
- [done] [[Module Build Guide]] written. Songs generalised to listening material in `Media/`; content-policy prose dropped; build loop hands off to the order choice
- [done] [[Course Index]] written. Onboarding writes every module at once. Position is **not** stored — the current segment is the first not marked ✅
- [done] Anecdote sweep across spec and build guide: specific incidents replaced by sharper rules. Keep doing this — the system is token-heavy and failure stories have no debug value
- [done] Field items designed, in `Review Architecture` §11 with the catalogue in [[Activity Forms]]. Vocabulary resurfaces by scheduling tasks over a semantic field, since a task has a core and a bag of terms does not
- [done] Precedent found in `4-espanol`: `Textos/Mi rutina diaria` already ran a box-transforming deliverable with a verbatim artefact and a self-correction pass. Field items generalise it from a grammar point to a semantic field
- [done] Texts separated from items: material, no box, never drawn, kept permanently
- [done] [[Owed Work]], [[Recurring Errors]], [[Standard Vocabulary Exercise]] written
- [open] Carry field items back to `4-espanol`? The precedent is there and that vault has eight lexicon notes with thousands of terms at `[familiar]` that nothing will ever resurface. Not a full backport — this is the piece that would earn its keep
- [open] `Textos/` has no documented vocabulary path in the Spanish system. Resolved here by folding a text into the module its subject came from. Worth carrying back

## Phase 5 — Onboarding and prompt
- [done] [[Course Setup Format]] written. The format ships; `Course Setup` itself must never exist in the template, or the fresh-clone test can never fire
- [done] [[Tutor Prompt]] generalised from the Spanish v3.5. Tokens `{{PROJECT}}` `{{LANGUAGE}}` `{{VARIETY}}` `{{TEACHING_LANGUAGE}}` `{{SOURCE}}`, filled in place at onboarding; no token may survive it
- [done] New beyond translation: §4.10 diagnostic order · §4.11 field items · gloss-never-a-cognate · learner-side conduct in §10 · vocabulary destination and `[solid]`-as-exit · texts as unscheduled material
- [done] The prompt's permalink carried the Spanish project's prefix from the clone; corrected to `language-learning-template/tutor-prompt` (2026-11-05), file and index verified

## Phase 6 — Clean and ship
- [done] Module gate no longer asks for a vocabulary level; field items replace it
- [done] Field items perpetuate — spawned once at close, each graduation spawning a successor chosen afresh. Ends when the learner says the field is done or everything sits at the top
- [done] Satellites linked in the module spine, status tracked in [[Course Index]], since the spine carries no state
- [done] The closing review defined: one interleaved draw over the module's items, run before closing, reporting what is still at box 0
- [done] A source outline is required. If the source has none, one is agreed with the learner first
- [done] No session records. A session log is a maintained list, which this system is against
- [done] Spanish content stripped: 132 notes across nine folders, verified by listing. Originals intact in `4-espanol`
- [open] **What the learner pastes to start a session.** Short initiation prompt, filled by hand. Agreed in conversation, not yet written into a note
- [open] `Media/` is in the folder map and the build guide but has no format note — a pool note's shape is described only in prose
- [step] Dry run onboarding against a real second language before any clone ships

## Carried findings about the prototype

- [finding] `4-espanol` reached only `caja-0`–`caja-2`; nothing had reached box 3
- [finding] `bm_move` into a missing folder creates it (tested on 1.0.0)
- [finding] `Planes de clase básicos/` in that vault is the live curriculum — five module spines, forty-five segment notes, five readings. It is the `Modules/` tree
- [finding] Its `Vocabulario/` is a historical extraction list, not live state — an artefact of converting mid-course. A fresh project never creates one
- [open] Seeding `box-3`, `box-4` and `graduated/` would require a note in each, since Basic Memory creates notes and not directories. Any marker would appear in the deck draw and need a permanent exclusion rule. Left unseeded; the ladder is documented in [[Start Here]] either way

## Observations

- [decision] Duplication across projects is cheap and accepted: each clone is a complete, self-contained unit, and backend findings travel with it rather than living once elsewhere
- [decision] This folder is scaffolding and does not ship with a clone

## Relations
- relates_to [[Start Here]]
