---
title: Backport Plan
type: note
permalink: language-learning-template/debug/backport-plan
tags:
- debug
- backport
- plan
---

> **Scaffolding.** A plan for carrying parts of this template back into the `4-espanol` prototype. Does not ship with a clone.

**Preconditions.** Nothing starts until the template has been tested on a real second language.

## Governing rules

**Backport concepts, never names.** `caja`, `Léxico`, `Inventario`, `[nucleo]`, `[fallo]`, `[logro]` stay exactly as they are. Every retrieval rule in that vault is literal string matching; a rename is a migration across 34 items and 8 lexicon notes for no learning benefit. If `[probed]` is ever adopted it becomes `[probado]`.

**Stop the bleeding before cleaning the wound.** Fix how notes are *created* before changing anything else. Otherwise every note written during the later phases is written to the old shape and becomes more conversion debt. This is why Phase 1 is what it is.

**Each phase leaves a working project.** Stop after any one and nothing is half-migrated.

---

## Phase 0 — Clear the ground

- `Esquema — campo_lexico` claims to validate five verb notes (`Verbos de movimiento y desplazamiento` and four others) that do not come back under the `type: campo_lexico` filter. Either they lack the type or the relations are stale. Find out which, fix it.
- Optional while in there: strip the redundant `tipo: campo-lexico` key from the eight `Léxico` notes. Harmless if left.

**Working state after:** unchanged, minus one false claim.

---

## Phase 1 — Creation format, and one conversion checklist

The enabler. Everything after this is additive because of it.

**1.1 New notes are born current.** Fix the shape a note is created in — a real `[nucleo]` category rather than a `## Núcleo` header, the ledger's date · where · what · why, error entries as patterns with causes. From this point the backlog only shrinks. Nothing created later needs converting.

**1.2 One rule replaces every fix-on-touch policy.** That vault already runs two — converting `[nucleo]`, stripping duplicated state from spines. More of them means the tutor holding four conversion rules while teaching, and a half-applied conversion is exactly what the spec's retained lesson warns about.

Replace with: **when you rewrite a note for any reason, bring it fully current**, pointing at a single checklist note that enumerates every conversion.

**1.3 The checklist note is the backport's own working surface.** Each later phase appends one line to it instead of becoming another standing policy. The tutor remembers one rule and reads one list.

**Working state after:** same system, no new debt, one rule where there were two.

---

## Phase 2 — The three decisions

These cannot be grandfathered: each needs one answer applying to the whole vault. Prose changes only; no note is touched.

**2.1 The module gate drops its vocabulary requirement.** It currently demands every lexeme at `[conocido]` or above. Cap. 1 has ~185 terms and six with real evidence; the gate is unsatisfiable, and an unsatisfiable gate gets ignored, which is worse than none. Remove the clause. Phase 4 can replace it with "field items spawned" if field items are adopted.

**2.2 `[solido]` is the exit, not a certificate.** A term reaching it leaves the system. This cannot apply to new terms only — nothing records when a term was created, so the draw could not tell them apart. Whole vault or not at all.

**2.3 One sitting is one context.** A single text tops out at `[conocido]`. Follows from 2.2: if `[solido]` is an exit rather than a claim of mastery, generosity costs little.

Edit `Arquitectura del repaso (v3)` and the matching sections of `Tutor Prompt` in one pass, so the two never disagree.

**Working state after:** a reachable module gate and a bounded vocabulary store.

---

## Phase 3 — Procedures that simply start applying

Nothing to grandfather; these govern what happens next.

- **Promotion rides along with correction** — per exercise, per sub-segment, per production, in the same write that grades the work. Never a session-end sweep.
- **The closing review defined** — one interleaved draw over the module's own items, run once before closing, reporting what is still at box 0. Not an exam.

**Working state after:** same system, tighter practice.

---

## Phase 4 — Field items, retrofitted without restructuring anything

The piece that earns its keep: eight lexicon notes, roughly 1,500 terms at `[familiar]`, and nothing in the system will ever resurface them.

**An earlier version of this plan said the Spanish notes would have to be repartitioned by hand, because they are grouped grammatically — "Sustantivos masculinos en -o", "Adjetivos", "Colores" — rather than semantically. That was wrong.** A field item never reads a note's headers.

**How it actually works.** A field item is a task note in `Inventario/caja-0`. Its `[nucleo]` is *producir lenguaje conectado en este campo, sin indicación*. It links to whichever `Léxico` notes hold its terms. At the draw, the tutor reads the linked notes and picks terms belonging to the field, weighted toward `[nuevo]` and `[familiar]`. **The note's internal grouping is irrelevant to that selection.** Nothing is moved, nothing is copied, nothing is regrouped.

**Two consequences, both good.**

A field is **not** scoped to one chapter. *La casa* spans Cap. 1 furniture and Cap. 4 household objects; *el restaurante* sits mostly in Cap. 4 but borrows food terms from Cap. 1. One item links to several notes and the cross-chapter interleaving comes free.

And it is **fully compatible with the one-term-one-chapter rule**, which stays untouched. A field item reads terms where they live; it never claims them.

**The steps.**

1. Add `Formas de actividad` — a translation of [[Activity Forms]]. Purely additive.
2. Add the field-item section to `Arquitectura del repaso (v3)` and the prompt.
3. Name four or five fields from what the vault already contains — *la casa*, *el restaurante*, *la rutina diaria*, *la ciudad*, *describir a una persona*. Naming is judgement, not restructuring: no note changes.
4. Spawn them into `Inventario/caja-0`, each linking to the `Léxico` notes it draws from.
5. Append one line to the Phase 1 checklist.

**The accepted cost,** same as in the template: term selection at draw time is tutor judgement and is not auditable. The alternative is manual partitioning, which buys auditability at a price nobody wants to pay.

**Do not point field items at future modules only.** The terms already at `[familiar]` are the problem.

**Working state after:** the existing system plus four or five items that behave like any other.

---

## Deliberately not backported

- **Duplicate-acceptance for vocabulary.** The Spanish rule — one term, one chapter, cross-reference elsewhere — works and is enforced across eight notes. Importing "duplicates are cheaper than lookups" would make existing cross-references inconsistent with new writes. The two projects diverge here permanently. Phase 4 does not disturb this.
- **English names for anything.**
- **Texts as unscheduled material.** The `caja_actual` mirroring is redundant but harmless.
- **`module` and `segment` schemas.** No existing spine would validate — they carry state and lack the required observations. In `warn` mode that is noise.
- **`[probado]` and diagnostic order.** The learner is already inside the course; the value is only for modules not yet built.

## Observations

- [decision] Backport concepts, never names — every retrieval rule in `4-espanol` is literal string matching
- [decision] Creation format and the conversion checklist come first, so later phases add no new debt
- [decision] One fix-on-touch rule plus one checklist replaces every standing conversion policy; later phases append a line rather than adding a policy
- [decision] Three changes cannot be grandfathered and need one answer each: the module gate, `[solido]` as exit, one-sitting-is-one-context
- [decision] Field items need no restructuring of the lexicon notes. The item links to notes and selects terms at draw time; internal grouping is irrelevant
- [decision] A field may span several chapters, which gives cross-chapter interleaving for free and leaves the one-term-one-chapter rule untouched
- [decision] Field items are not pointed at future modules only — the terms already at `[familiar]` are the problem
- [decision] Nothing starts until the template has been tested on a real second language

## Relations
- relates_to [[Build Log]]
- relates_to [[Start Here]]
