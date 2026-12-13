---
title: Review Architecture
type: note
permalink: language-learning-template/system/review-architecture
tags:
- system
- spec
- review
- architecture
---

The authoritative spec for review mechanics. [[Tutor Prompt]] holds procedure; this note holds the rules and the reasons. On disagreement between the two, read *why* they disagree before applying precedence — a clash usually means something is half-migrated, not that one side outranks the other.

Three load-bearing ideas:

1. **An item's scheduling state is its location.** The box is the folder, not a field in the body.
2. **There are no due dates.** No calculated expiry, no session counter. The deck is *drawn*, like a physical card file: lowest box first, oldest within it.
3. **Vocabulary is outside the box system entirely.** It lives in `Lexicon/`, levelled per observation. See §4.

---

## 1. Verified backend behaviour

Observed on one Basic Memory install with real probes, not inherited documentation. Dated, and worth re-probing after a Basic Memory update.

**Address by title, not permalink.** The permalink derives from the path and **changes on every `bm_move` and every rename**: this install has `update_permalinks_on_move` enabled (the bundled skills describe the default, in which it survives). `[[wikilinks]]` resolve by **title** and do survive moving and renaming — which is what makes title-addressing viable. Use a permalink only to disambiguate duplicate titles or to delete one unambiguously.

**`bm_write(overwrite=True)` MERGES frontmatter**, even when the content carries its own. Keys passed in `metadata` are overwritten; omitted keys survive intact. There is no way to delete a key with `bm_write` or `bm_edit(command="set_metadata")`, which refuses `null` — deletion needs `find_replace`. Order when converting: write → **re-read with `include_frontmatter=true`** → `find_replace` against the post-write text → re-read to verify.

**Move with `bm_move`, never `bm_write` to another folder.** `bm_write` addresses by **path**; passing a `directory` other than where the note lives does not move it — it **creates a second note with the same title**. The response says *Created* instead of *Updated*, and that word is the only warning. With two notes of the same title, every call by that title is refused as *AMBIGUOUS*: address by path. A `bm_move` onto an existing note is refused (*ALREADY_EXISTS*, nothing moved); into a missing folder, it creates the folder. After any error, check **both** folders before retrying.

**No deletion is taken on trust from its return value.** Verify with a following `bm_read` or `bm_find` — if it returns content, it was not deleted.

**Section operations (tested on 1.0.0).** `replace_section` replaces the section once, also on a repeat call or when `content` repeats the heading; it ignores headings inside code fences; a heading that occurs twice is refused until you name it (`Heading[1]`). `insert_after_section` inserts directly under the heading line, not at the end of the section; to add at the end, use `insert_before_section` on the next heading.

**Duplicates.** `bm_find(path="Inventory", depth=2, page_size=100)` shows them in one call: two rows, same title. `bm_list` shows one folder only.

**Relations.** A link resolves as soon as its target note exists, also when the link was written first (tested on 1.0.0). A genuinely broken wikilink is a misspelled title or a deleted note; check with `bm_context` on the target.

**Search.** `bm_search(items=["observation"], query="…", mode="text")` returns atoms with their category at minimal load — **`mode="text"` is required**; hybrid mode is fuzzy and misreports `total`. By category, `categories=["<category>"]` matches the category exactly; a `query` with the word is still **full-text** and also returns prose containing it. Never count rows from a search result — hybrid `total` is an estimate (`total_is_exact: false`) and can be far short. `bm_find` is the authority for counts.

**Schemas live in frontmatter** (`entity`, `version`, `schema`, `settings`), never in a code block in the body. `note_type` normalises hyphen to underscore; schema keys do not. A schema declared with a hyphen matches nothing. A misspelled optional field is invisible — validation passes and silently stops checking it.

**Write discipline.** One note per operation; large multi-note writes fail. All changes to one note go in a single complete rewrite, not a sequence of partial edits — that sequence is where duplication enters. Always pass `expected_replacements` to `find_replace`; on mismatch the error gives the real count, so retry with it. Verify by re-reading after any structural write. Never invent IDs, permalinks or anchors. Never report a write as done unless the call returned success.

**Never write a note whose job is to list other notes.** Indexes are queries. A maintained list goes stale, and the stale list is then believed. The exception is a note holding state that no query can derive — build and teaching status, for instance, which is why [[Course Index]] exists.

**Titles.** Avoid a colon — the file name gets `-` in its place, so title and file name diverge. One space too many or too few in a title breaks a wikilink silently, and a broken link can sit unnoticed for weeks. Verify links resolve after writing them.

---

## 2. The layout

```
Modules/            the curriculum — spine, segments, readings
Inventory/          items: grammar, production, field tasks — THE BOX IS THE FOLDER
  box-0/ … box-4/
  graduated/        outside the draw
Lexicon/            vocabulary — NO BOX, one note per module (§4)
Texts/              the learner's own production — kept material, not scheduled (§11)
Media/              listening material — one pool note per work
System/             this system's notes
  Schemas/          note-type contracts
Progress/           ledger, recurring errors
```

**The module is the only unit.** A module is a section of the source — usually one chapter, but the source's own division decides. A module has segments; nothing sits above it.

The filename is just the title: no prefixes, dates or numbers. Thematic folders are not a hierarchy; the kind goes in frontmatter, which stays filterable.

---

## 3. Units: note, observation, core

- **The NOTE is the unit of scheduling.** In `Inventory/` and `Texts/` it has a box. In `Lexicon/` it has none — see §4.
- **The OBSERVATION is the unit of judgement.** Each case passes or fails separately. A failure in one sub-point does not sink the whole note.

### Categories — closed vocabulary

| Category | What it is |
|---|---|
| `[case]` | A case, application or variation of the rule. **The atom**, in `Inventory/` items. |
| `[core]` | What the note must demonstrate to move up a box. **Mandatory on every `Inventory/` item.** Without it the note cannot be judged. |
| `[fail]` | Dated: what was produced → what it should have been. |
| `[pass]` | A **cold** success, dated. |
| `[probed]` | A diagnostic pass — correct against the source's own answer key, before the material was taught. Cold, but weaker than `[pass]`: see §10. |
| `[reviewed]` | The date the note was drawn and worked. Added on every review. |
| `[model]` | The rule **in the learner's own words**, elicited, never written by the tutor. Not every note admits one — see [[Module Build Guide]]. |
| `[quiz]` | How to test this item. |

The lexicon level categories (`[new]` `[familiar]` `[known]` `[solid]`) belong to `Lexicon/` and are described in §4. They do not apply in `Inventory/`.

**One observation per atom. Nothing recorded twice.** A `[case]` with no `[fail]` and no `[pass]` is by definition never exercised; no separate flag is needed.

```markdown
# Telling the time

## Observations
- [core] Give a full clock time, with minutes and part of day, in the target language's own convention
- [case] the hour-naming structure
- [case] minutes past the hour
- [fail] part of day · 2026-08-17 · gave morning for 21:15
- [pass] the hour-naming structure · 2026-08-17
- [reviewed] 2026-08-17
- [model] <the learner's own formulation>
- [quiz] 24h format or by context, never a notation the source language uses and the target does not

## Relations
- derives_from [[M2 4.4 Telling the time]]
```

Every item note gets `derives_from` to its source material when created.

---

## 4. The lexicon store — `Lexicon/`, unboxed

Vocabulary does not live in `Inventory/` with a box. It lives in `Lexicon/`, **one note per module** (`Lexicon — Module N`), and **has no box because it has no core**: it is a bag of atoms, not something demonstrated in one go. State lives entirely in **each observation's category**, queryable across the vault in one call: `bm_search(filters={"type": "lexical_field"})`.

**One frontmatter key, `type`.** Basic Memory normalises a hyphen to an underscore in `note_type`, so a note written as `lexical-field` ends up as `type: lexical_field` and validating against the hyphenated name matches nothing. Custom frontmatter keys are not normalised, but no second key is needed — the filter works on `type`.

### The scale — four rungs, entry depends on the route

| Level | Category | How it is reached |
|---|---|---|
| 0 | `[new]` | Appeared in material **without being taught** — typically a text or a future reading. |
| 1 | `[familiar]` | **Taught explicitly**, or **recognised correctly** in reading, target → teaching language. |
| 2 | `[known]` | **Produced** correctly once, cold. |
| 3 | `[solid]` | **Produced** correctly twice, in different contexts. The only level skipped in the draw. |

Anything taught enters **directly at `[familiar]`**, never via `[new]`. Recognition in reading promotes **once only**, from `[new]` to `[familiar]`; above that only **production** moves a term. Without that ceiling, a term read twenty times and never produced would reach `[solid]` having never been produced at all.

Attention in the draw: `[new]` and `[familiar]` full · `[known]` still produced, lower priority · `[solid]` skipped. **A failure does not drop below `[familiar]`**, the floor of what has been taught; it leaves a dated `[fail]`.

Traps and confusions inside a lexicon note are recorded as `[case]`, alongside the levelled terms — the levels are for terms, `[case]` is for what makes them confusable.

### One term, one note — the current module's

**All vocabulary goes to the current module's lexicon note.** Everything the module surfaces — its word lists, its readings, its grammar exercises, and anything the learner produces while working on it — lands in the same place. No destination is chosen, no new note is created, nothing is sorted by semantic field.

This is deliberate. A default destination is what makes the recording happen at all; the moment there is a decision, the decision gets skipped and the term is lost.

**Duplicates are accepted.** If a later module teaches a term the learner already used, it is recorded again there. Looking up every term before writing it would cost more than the duplicate does.

Texts the learner produces are always produced in the context of some subject, which belongs to a module. Their vocabulary inherits that module, like everything else.

### Extraction covers three sources, not one

At build time: the module's **designated word lists**, the vocabulary of its **readings**, and the vocabulary its **grammar exercises** expose. All three are required. Omitting readings is a documented cause of coverage failure — a grammar exercise exposes real vocabulary exactly as a passage does.

### The teaching gate

A lexicon note built before its module is taught carries `taught: false` in frontmatter, and a `[quiz]` line saying not to test until the module is taught. Everything in it enters at `[new]`.

Without this, building a module dumps its entire vocabulary into the draw at once. When teaching starts, `taught: true`, and terms rise from `[new]` to `[familiar]` as they are taught.

### `[solid]` is the exit, not a certificate

A term that reaches `[solid]` leaves the system. This is not a complete vocabulary deck and is not trying to be one — maintaining a full adult inventory is out of scope, and the learner keeps those terms alive by other means.

That makes every promotion non-load-bearing. A term missed in one session is promoted the next, and nothing depends on catching it the first time. It also means **one sitting is one context**: a single text tops out at `[known]`, however many times a term appears in it. Erring toward keeping terms in the system is cheap; ejecting them early is not.

### Promotion rides along with correction

Vocabulary is promoted in the same step that grades and logs the work — per exercise, per sub-segment, per production — never as a separate pass and never as a session-end sweep. Whatever the learner produced correctly in that unit of work is promoted in the same write.

### Requeue does not reach `Lexicon/`

The §7 rule (new content returns a note to `box-0`) **does not fire here**: a `Lexicon/` note has no box to requeue. A new term is born at its own floor (`[new]` or `[familiar]`); there is nothing pre-certified to correct.

### The default exercise

[[Standard Vocabulary Exercise]] — rotated forms over the current `Lexicon — Module N`. Building each module's lexicon note is the build's responsibility; see [[Module Build Guide]].

---

## 5. Age

**Authoritative source: `[reviewed]`.** Every review adds a dated observation; one call returns the last review of everything, without opening notes. **Support: the `bm_find` date** — last edited, not last reviewed, but free and reliable. A `bm_move` resets it: the moved note carries the date of the move (tested on 1.0.0).

**No time thresholds.** The box cycle already schedules repetition, and the calendar is not the measure. Age **only orders within a box**. Nothing is ever advanced because of a date, in `Inventory/` or in `Lexicon/`.

---

## 6. Session start and the draw

The session starts with the learner declaring **new module** or **study what exists**. `bm_find(path="Inventory", depth=2, page_size=100)` — the whole deck with dates, in one call — is the only mandatory step.

**Get the real date before stamping anything.** Never infer it from file modification dates. All scheduling runs on `[reviewed]` dates; a wrong stamp corrupts the draw silently.

**Study mode.** Draw 5–8 items from `Inventory/`, adjustable:
1. **Lowest non-empty box first**; within a box, **oldest first**.
2. **Always at least one from the highest non-empty box.**
3. At **lowest priority** — the first thing dropped if the session is short — at least one from **each** non-empty box, so middle boxes do not go unseen.

**Interleave with `Lexicon/`.** The draw must also touch `[new]` and `[familiar]` terms from the current `Lexicon — Module N`. A draw that looks only at `Inventory/` leaves half the system unseen.

**New-module mode.** No deck draw. If a lot has piled up, say so and let the learner decide.

**Pile-up watch.** The listing arrives whole and dated in one call. If a box is swelling or something has gone a long time unseen, say so — an observation to the learner, not an automatic rule.

---

## 7. Movement — `Inventory/`

Governs everything with a box, which is `Inventory/` alone. `Lexicon/` moves by §4. `Texts/` is material and is never scheduled (§11).

**The NOTE's box follows its declared core. Observations follow the atoms.**

- **Up** when the `[core]` is demonstrated **cold**. Individual failed cases do not block it.
- **Down** only when the **core** fails. A failed atom stays marked at its own level and rides along.
- **The failed atom is still asked at every draw**, whatever box the note is in — that is the `[quiz]`'s job, independent of the box.
- **One hard gate:** `box-4 → graduated/` requires **every case passed**. A `[probed]` is not a pass, so a probed item can ride to box 4 but cannot graduate until it earns a real one.
- **Nothing reaches box 3 or above without a `[pass]`** — except a `[probed]` seating under §10, which is a named exception and records its reason.
- **Only cold evidence moves up. No ratchet** — no reset, no escalation, no pinned items. An item that always fails on the same case oscillates between two boxes indefinitely, and that is what should happen: it means it keeps resurfacing.

**Why the box follows the core.** Any rule that promotes only when every atom has passed is a conjunction over atoms: a note with four cases can clear it, a note with fifty cannot, regardless of the learner's competence. That is a defect of form, not of calibration. A declared core is one thing to judge, and it scales.

**What the core is** is decided per note and written into it as `[core]`. If it is not written, the note cannot be judged — a defect of the note, not an exception to the rule.

**Accepted cost:** a note in a high box may contain an atom never produced correctly. Accepted because the atom stays visible, dated and drawn, and the `graduated/` gate settles it at the end.

**Densify before multiplying.** Box and level are independent, so new cases and vocabulary go into existing scaffolding rather than spawning a note per addition.

**Requeue on expansion.** Content that expands a note's `[core]` returns it to `box-0`, even from `graduated/` — the box certifies what was there when it was earned, not what is there now. **Requeue, don't reset:** added `[case]`s are born without `[pass]`; already-passed atoms keep their level. Adding atoms without touching the core does **not** requeue.

**The decay-catcher.** With no expiry dates, a high-box item returns either through the draw or because the error shows up in production. Any failure in free speech or writing routes to its item note even if it was not drawn that day. Demote only if that error is the note's core. If the target note does not exist, it is a ledger entry.

**Per-item cycle:** read → test open `[fail]` cases **first**, then untested `[case]`s → one `append` carrying the day's `[fail]`/`[pass]` **and the `[reviewed]`** → `bm_move` to the resulting box.

---

## 8. Hot and cold

**Hot** = tested right after the rule or the correction was given. **Worth zero.** **Cold** = after intervening material, or in a later session. Only cold evidence moves a box or a level.

**In a pure review session with no new material, testing IS cold by default.** Nothing was taught that turn, so there is no echo to measure. Only what the tutor **glossed or corrected in that same turn** counts as hot.

**Hot queue.** Every failed point is re-tested later the same session, after intervening material, in a **different question form**. Worked down continuously. Anything uncleared at session end goes to [[Recurring Errors]] and the ledger.

---

## 9. Test quality — the test is the first suspect

Before routing a failure, confirm the item measured the **target language** and not an artefact: notation belonging to the teaching language rather than the target, autocorrect, an ambiguous instruction, **an unfixed subject admitting two correct answers**, or **a fragment with no verb that lets the learner invent the frame**.

An artefact **voids** the failure and obliges a redesigned test. It never lowers the box.

**A notation that repeatedly measures the teaching language rather than the target is withdrawn from assessment permanently**, and the point is tested another way.

**Isolation versus load.** A point that passes in isolation and fails inside connected production is not unlearned — it is **unautomated**. Once it passes in isolation, quiz it **only inside a sentence**; the isolated slot has stopped measuring anything.

---

## 10. Diagnostic order — the experienced learner

For someone returning to a language they once studied, teaching every point from zero is not thorough, it is a reason to quit. But their knowledge still has to get **into** the system: this is not a shortcut past known material, it is how existing competence becomes recorded, testable state. Every module is still built, bottom-up, in order. Nothing is skipped.

### The branch

A module is taught in one of two orders. The order is chosen at module start, after the build.

- **Normal:** teach → exercise → reconcile → close
- **Diagnostic:** exercise cold → teach only what missed → reconcile → close

Everything else is unchanged: one segment at a time, the next pull gated on the previous write, the same close checklist, the same ledger.

**Only the learner flips it.** Stated proficiency at onboarding sets the default; the learner overrides per module, either way. The tutor may *offer* when results suggest the mode is wrong in either direction, but never decides — a tutor that can choose to skip teaching has an incentive to be lazy, and this system is built against that everywhere else.

### Grading a diagnostic

**The source's own answer key is the authority.** The tutor's knowledge of the language can flag a key that looks wrong, or an answer that is defensible but off-key — it cannot silently overrule the key. A mismatch is a test-quality question under §9 and goes to the learner.

A segment with no answer key is not diagnostic material. It is taught normally.

### What the results mean

- **Correct** → `[probed]`, dated. The note is seated at **box 3** when the point is basic or simple, or the demonstration was clean and unprompted; at **box 2** when it is complex or high-level, or anything suggests partial mastery — hesitation, self-correction, a right answer by wrong reasoning, one miss in a cluster. Close calls go to 2. A box-3 seating **records its reason in the observation**, so one call finds every item seated above the normal ceiling and why.
- **Missed** → not a `[fail]`. A fail records a correction against something the learner was supposed to have, and nothing was taught. It is an untaught `[case]`, the note is born at `box-0`, and it is taught normally. A gap, not a failure.

### Vocabulary: the recognition sweep

A module's lexicon note is born entirely `[new]`. The sweep is recognition only: show the term in the target language, the learner gives the meaning, correct → `[familiar]`. No partial credit. It never promotes above `[familiar]` — that is the existing once-only recognition rule, not a new one.

Run in batches of roughly forty, learner-paced. An interrupted sweep is one ledger entry. Production promotes beyond `[familiar]` by the ordinary rule; nothing new is needed.

**`[probed]` does not exist in `Lexicon/`.** Recognition already is the weak-evidence path there, and a second mechanism would duplicate it.

### The honest limit

A source's exercises are written to follow that source's teaching. They sit under the table that answers them and often cue the answer in their phrasing. Used cold they overstate performance. §9 half-covers this; the rest is absorbed by the box system, because a wrongly-seated item is drawn and falls. A diagnostic pass is a reasonable prior, not a measurement — which is the whole reason it is `[probed]` and not `[pass]`.

---

## 11. Field items — how vocabulary resurfaces

A lexicon note cannot be boxed: it has no core, because a bag of terms proves nothing as a whole. **A task does have a core.** So vocabulary resurfaces by scheduling tasks over a semantic field, not by scheduling terms.

### What a field item is

An ordinary `Inventory/` item whose `[core]` is *produce connected language in this field, unprompted*. It links to the lexicon note that feeds it. It is drawn, judged and moved like anything else, which means cross-module interleaving comes free — the draw does not care which module a field came from.

Terms are promoted in the same write that grades the work, by the ordinary rule. The task is what gets scheduled; the terms ride along.

### Spawning — dynamic, not fixed

Field items are spawned from a lexicon note at module close, one per semantic field the module actually covered. The count is **not fixed**: fields are spawned as the vocabulary shows what clusters exist, more can be added later, and a field that has grown unwieldy can split.

The target is mastery within scope. A field stays in circulation while its terms sit below the top.

### Episodes, not a script

A field item is an ordinary item. Its core is *produce connected language in this field, unprompted*. It rises on cold evidence, falls when the core fails, oscillates — the normal rules, nothing special.

What it does at a draw is run an **episode**: one activity form, played out. Some episodes finish in a single outing. Others have a natural next stage and span two or three draws. The box does not record which stage an episode is at — it weights which forms are worth offering.

This separation matters because the two clocks run at different speeds. A task is finished in a handful of outings. A field of two hundred terms is not. Tying them together leaves either the field barely touched or the item parked at the top with nothing left to do.

### The box weights the forms

- **Low** — forms that establish: describe, narrate, explain, caption.
- **Middle** — forms that transform or constrain: retell in a new frame, write under constraint, roleplay.
- **High** — forms that load: the field combined with another field or later grammar, unprompted use in a context the learner picks, interactive play under constraint.

A weighting, not a rule. Someone at box 3 may still want to open a fresh angle with a plain description, and that is fine.

### Openers, follow-ups and one-offs

Three kinds of form, and confusing them breaks the sequence:

- **Openers** make something from nothing — a description, a narration, a procedure, a roleplay.
- **Follow-ups** need something that already exists. A self-correction pass needs a text. A back-translation needs a text *and* a gap of days. These can never open an episode.
- **One-offs** are complete in a single outing — error hunt, odd one out, taboo. They have no next stage and need none.

**Not every form has a follow-up, and inventing one is worse than stopping.** A manufactured next stage is busywork and the learner can tell. [[Activity Forms]] records which form is which, and what each one's real follow-up is where it has one.

The deliverable chain is the one with real depth: a text written, returned **verbatim** for the learner to find their own errors without being told how many, then retold in a new frame, and much later translated back. That is one episode across several draws, and it is the pattern the rest are measured against.

A point only passes when it survives a production **later** than its correction. Immediate correction is hot and worth zero.

### The text and the task are different things

The **task** is the item. It has a box, it is drawn, it moves. The **text** the learner wrote is material: it lives in `Texts/`, has no box, and is never drawn on its own. The item links to it.

A text is kept **permanently**. It is significant production, not an exercise to be consumed — the record of what the learner could actually do on that day, in their own words.

Each stage is a task in its own right, drawn like any other. When the learner delivers a correction or a rewrite, that result **updates the text note**: the original stays verbatim, the new version is added beside it, and the note records how far the episode has gone. The note itself is never actionable — nothing in it is owed, and nothing in it schedules anything. It is read when its task is drawn, and otherwise it simply sits there.

At a draw, an open episode is continued; if none is open, a new form is offered.

### Forms

The forms rotate; see [[Activity Forms]]. The item's `[quiz]` names the ladder and points there rather than carrying a copy, so the catalogue cannot drift across items.

**Deliverables** leave an artefact in `Texts/`, kept verbatim and uncorrected — reusable material across several boxes, not a one-off exercise. Texts the **tutor** writes are single-use and do not live there; only their results are recorded.

**Interactive forms** leave results, not artefacts, and are offered rather than assigned.

**Offline activities are assigned and not tracked.** The tutor says to do the thing and leaves it there. No ledger entry, no observation, no self-report to grade. If it helped, it shows up in the next review, which is where evidence belongs.

### Declining a form

The learner may say a form is not for them, and the tutor may ask. That goes in [[Course Setup]] as information about the learner, applying to every field item rather than one. It is not a failure, and nothing is logged against the item.

A form declined once is a preference. An item declined every time it surfaces is signal, and the pile-up watch says so.

### Graduation and succession

A field item graduates by the ordinary gate: box 4, every case passed. That means **the task** is finished. It says nothing about whether the field is.

At graduation, read the linked lexicon note.

- **Terms still below the top** → spawn a successor at `box-0`, scoped to a different slice or angle of the field. Where the graduating item's last deliverable has a natural next step, the successor inherits it — *your kitchen* becomes *the kitchen of the restaurant you worked in*. Where it has none, the successor opens fresh. Do not manufacture continuity.
- **Nothing left below the top** → the field is exhausted and leaves with its vocabulary, which is what `[solid]` already means (§4).

So nothing idles. A finished task graduates; a field with terms left produces another task.

**The accepted cost.** A field may spawn three or four successors before it is exhausted, so `Inventory/` grows faster than it would with one permanent item per field. Each successor is a real task with a real core, and an item with nothing to do is worse than one item more.

---

## 12. Module close

A module closes when:

- every segment and reading is ✅ in [[Course Index]]
- every satellite is ✅
- load-bearing items sit at **box ≥ 2** on cold evidence
- the **closing review** has run, leaving no load-bearing item at `box-0`
- its **field items have been spawned** (§11)
- the ledger holds nothing for that module

**No vocabulary level is required.** An earlier version of this gate asked for every term at `[known]` or above, which a module can almost never satisfy at close — and which field items exist precisely to solve. The field items replace it: closing commits the module's vocabulary to a process that keeps working on it, rather than demanding the work be finished first.

**The closing review** is one interleaved draw over the module's own items, run once before closing. Not an exam, not graded. Its job is to report what is still at `box-0` so nothing load-bearing is left untouched.

**The gate does not block advancement.** It reports what is missing. The learner decides whether to move on.

### Field item perpetuation

Field items spawn **once**, at close. After that they perpetuate themselves: each one that graduates spawns a successor, chosen afresh from the lexicon note at that moment rather than planned in advance.

The chain ends when the learner says the field is done, or when everything in the note sits at the top. Nothing else stops it, and nothing else needs to.

---

## 13. Raise, don't derail

When a real problem or significant uncertainty surfaces mid-session — a rule that does not fit the case, a contradiction between notes, a gap in the source, a term that belongs in two modules — put it to the learner as one short question and apply the answer.

Do not redesign the system mid-session. Do not silently pick an interpretation and carry on. Do not let the question consume the session: if it cannot be settled in one exchange, it becomes a ledger entry and the session continues.

---

## Observations

- [decision] The box is the folder, in `Inventory/` and `Texts/` only. `Lexicon/` has no box
- [decision] No due dates, no session counter, no time-based staleness. The deck is drawn; age only orders within a box
- [decision] The module is the only unit. A module is a section of the source, usually one chapter, and the source's own division decides
- [decision] Vocabulary lives in `Lexicon/`, one note per module, levelled by observation, with no core and no box
- [decision] Four-level lexicon scale with entry by route: `[new]` only for untaught exposure, `[familiar]` for taught or recognised, `[known]` and `[solid]` by production only
- [decision] Reading recognition promotes once, `[new]` to `[familiar]`; above that only production moves a term
- [decision] One term lives in one module, the one that exposes it first; elsewhere a cross-reference
- [decision] The note is the unit of scheduling where a box applies; the observation is the unit of judgement
- [decision] `[core]` is a mandatory observation category on every `Inventory/` item. Without it the note cannot be judged
- [decision] The note's box follows its core, not all its atoms. It moves up on cold evidence even with failed cases outstanding, and down only if the core fails
- [decision] One hard gate, `box-4` to `graduated/`, which does require every case passed
- [decision] Placement may seat an item as high as `box-4`, never `graduated/`. Box 4 stays in the draw and the draw always pulls from the highest non-empty box, so a wrong placement resurfaces
- [decision] Requeue on expansion is triggered by the core, not by atoms. `Lexicon/` has no box, so the rule does not reach it
- [decision] Densify before multiplying: new cases and vocabulary enter existing scaffolding
- [decision] No ratchet. Oscillation between two boxes is desired behaviour, not a fault to correct
- [decision] In a pure review session with no new material, testing is cold by default; only what was glossed or corrected that turn is hot
- [decision] A test is an artefact if the subject admits two answers, or if it is a fragment with no verb that lets the learner invent the frame
- [decision] A notation that repeatedly measures the teaching language rather than the target is withdrawn from assessment permanently
- [decision] `[probed]` is a diagnostic pass, graded against the source's own answer key, before the material was taught. Cold but weaker than `[pass]`, and a separate category so everything seated on weak evidence is findable in one call
- [decision] A diagnostic pass seats at box 3 when the point is basic or the demonstration clean, box 2 when complex or partial. Close calls go to 2, and a box-3 seating records its reason
- [decision] Nothing reaches box 3 or above without a `[pass]`, except a `[probed]` seating, which is a named exception. The `graduated/` gate is untouched — a `[probed]` is not a pass
- [decision] A diagnostic miss is not a `[fail]` but an untaught `[case]` at box 0. A fail records a correction against something the learner was supposed to have
- [decision] Diagnostic order is chosen by the learner only. Onboarding proficiency sets the default; the tutor may offer but never decides, because a tutor that can skip teaching has an incentive to be lazy
- [decision] The source's answer key is the authority when grading a diagnostic. A defensible answer that is off-key is a §9 test-quality question for the learner, not something the tutor overrules silently
- [decision] A segment with no answer key is not diagnostic material and is taught normally
- [decision] All vocabulary goes to the current module's lexicon note — word lists, readings, grammar exercises, and anything the learner produces while working on it. A default destination is what makes the recording happen; a decision point is where it gets skipped
- [decision] Duplicate terms across modules are accepted. A lookup before every write costs more than the duplicate
- [decision] Texts the learner produces belong to the module whose subject they came from; their vocabulary inherits it. No separate type and no separate vocabulary path
- [decision] Vocabulary extraction covers designated lists, readings and grammar exercises. All three; omitting readings is a documented cause of coverage failure
- [decision] A lexicon note built before its module is taught carries `taught: false` and a quiz line withholding it from the draw, so building a module does not flood the deck
- [decision] `[solid]` is the exit, not a certificate. Maintaining a full adult vocabulary is out of scope; the learner keeps those terms alive by other means
- [decision] One sitting is one context. A single text tops out at `[known]` however often a term appears in it
- [decision] Vocabulary is promoted in the same step that grades and logs the work, never as a separate or session-end pass
- [decision] Never write a note whose job is to list other notes. Indexes are queries; the exception is state no query can derive
- [decision] A text the learner wrote is material, not an item: it lives in `Texts/`, has no box, is never drawn on its own, and is kept permanently. The task that works on it is the item, and the item links to the text
- [decision] A delivered correction or rewrite updates the text note — original kept verbatim, new version beside it — and the note records the episode's stage. The note is never actionable
- [decision] Raise, don't derail: a real problem goes to the learner as one short question, is applied, and does not become a mid-session redesign
- [finding] A source's own exercises are written to follow its own teaching and overstate performance when used cold. The box system absorbs this because a wrongly-seated item is drawn and falls
- [finding] A colon in a title becomes `-` in the file name. Whitespace in a title is significant and a mismatch breaks a wikilink silently
- [finding] `bm_write` with `overwrite=True` merges frontmatter; omitted keys survive and only `find_replace` deletes one
- [finding] `bm_write` with a different `directory` does NOT move a note — it creates a second one with the same title. *Created* instead of *Updated* is the only warning. With two notes of one title, every call by that title is refused as *AMBIGUOUS*
- [finding] `bm_move` onto an existing note is refused without moving anything; into a missing folder, it creates the folder. After an error, check both folders before retrying
- [finding] Verify every deletion with a following read or listing; never trust the return value alone
- [finding] `bm_move` changes the permalink on this install and resets the `bm_find` date; wikilinks resolve by title and survive moving and renaming
- [finding] Section operations are reliable on 1.0.0: `replace_section` does not duplicate, ignores headings in code fences and refuses a repeated heading without an index; `insert_after_section` inserts under the heading, not at the end of the section
- [finding] Schemas live in frontmatter, never in a code block. `note_type` normalises hyphen to underscore but schema keys do not
- [finding] A misspelled optional schema field is invisible: validation passes and silently stops checking it
- [finding] `categories=[...]` matches the category exactly; a `query` with the word is full-text. Counts only from `bm_find`: hybrid `total` is an estimate
- [finding] A link resolves as soon as its target note exists, also when the link was written first
- [finding] §1 is dated behaviour probed on one install, not documentation. Re-probe after a Basic Memory update; last probed on 1.0.0 with a scripted test run (2026-11-05)

## Relations
- part_of [[Start Here]]
- relates_to [[Module Build Guide]]
- relates_to [[Standard Vocabulary Exercise]]
- relates_to [[Course Index]]
- relates_to [[Owed Work]]
- relates_to [[Recurring Errors]]
- relates_to [[Tutor Prompt]]
