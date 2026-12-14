# Building modules

## 1. When

When the position (`ll.py briefing`) reaches a module whose `build` issue is still open. Then: stop teaching, ask for the complete content of the chapter, build, verify, and only then teach. **Never teach from an empty or half-built module. Never pretend it is complete.**

## 2. The branch

`git checkout -b build/MN`. The whole build lives there until the learner confirms it against the source. What isn't merged into `main` isn't verified — the rule is in the structure, not in a marker.

## 3. What it produces

A folder `course/MN/` with:
- **The spine** (frontmatter `spine: yes`, title = the module's): scope, the **ordered sequence of segments** as a numbered list of `[[wikilinks]]`, the reading, satellites, the concept inventory. **No state**: no ✅, no gates of its own. `ll.py teach-issues MN` reads this list.
- **One segment per concept** (`MN x.y Concept`): self-contained — source text, scaffolding, its exercises, the key, previous/next.
- **One segment per reading.**
- **The chapter's vocabulary**: `notes/lexicon/Lexicon — Chapter N.md` (contrasts as `- [contrast] …`, traps, quiz) and the terms via `ll.py enrol lex --ch N --level new --topic …`.

Why segments and not one big note: a huge note gets loaded half-way and truncated when reproduced; chained segments load and reproduce whole.

## 4. How to cut the chapter

One segment per concept, in the source's order, each exercise with its concept, numbered as the source numbers them (`9.1`, `9.2`…). The material is **static**: no core, box or level. Items are born **during teaching**, in the learner's voice, and don't map one-to-one onto segments.

Scaffolding per segment: **Goals** (1–3) · **A. Read and analyse** · **B. Check** — a question that forces applying the rule, not recalling it · per exercise, **Complete** (every item) and **Review**. No checkboxes or counters: progress lives in the segment's issue.

## 5. Satellites

Writing · Speaking · Listening (songs) · Reading · Vocabulary. If one is deferred, an `owed` issue in the same turn. **No graded exam.** The module gate doesn't block.

## 6. Vocabulary

**The build extracts the vocabulary: it's the only time the source is in hand.** Everything enters as `new`, with its topic. The three sources are required:
1. the chapter's designated lists;
2. the vocabulary of the readings, glossed and unglossed;
3. what the grammar exercises expose.

Skipping the readings caused the first course's coverage failure (about 44 terms missing in one chapter).

A term lives in one chapter only; `enrol lex` refuses one that already lives in another. There, a cross-reference in the contrast note.

## 7. Content

Songs and other copyrighted material: one note per song with **no lyrics reproduced**, only a map of which grammar it illustrates, described, not quoted.

**Content policy.** The tutor produces; the learner provides the material. Only use material the learner has the right to use in their own private course.

## 8. Conventions

- Frontmatter `title` (and `tags` if useful); the H1 matches. **No colons in titles.**
- `[[Wikilinks]]` only to titles that exist or that the same build creates. `ll.py check` verifies them all.
- **OCR:** reconstruct only what the grammar makes unambiguous; keep every item; mark damage `⚠️ verify`. Reconstructing with marked uncertainty is not fabricating.

## 9. The loop

1. The next `build` issue (milestone order).
2. Ask for the complete content of the chapter.
3. **Discuss the conversion with the learner before writing**: cuts, segments, satellites.
4. Branch `build/MN`. Write: spine → segments with keys → readings → vocabulary. One commit per piece.
5. `ll.py check` clean.
6. Pull request to `main` with `Closes #<build issue>`; in the description, the list of segments.
7. **Confirm the module against the source, with the learner.** Then merge and `ll.py teach-issues MN`.
