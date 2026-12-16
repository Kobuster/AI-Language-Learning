# The review system — rules and reasons

The rules live in code (`tools/ll.py`) and the tests pin them (`tools/test_ll.py`). This note keeps the **why**; the evidence the rules rest on is in `docs/research.md`. It grew out of a first course (Colombian Spanish) run since mid-2026, first in Basic Memory notes and then in git; where a rule has a history, it comes from there.

## 1. What is written and what is computed

**Only evidence is written.** Every attempt is a line in `data/events.jsonl`. Boxes, levels, the draw, the hot queue, the module gate and the views in `state/` come from replaying that log through the rules.

Why: a system that stores state by hand (the box as a folder, the level as a tag) has to migrate that state by hand every time a rule changes, and hand migrations break — the first course had one run half-way and unrecorded, and an item dropped two boxes by mistake. With evidence as the only record, changing a rule means changing code and replaying: the new state appears by itself, and its difference can be seen before the change is accepted.

**What isn't computed** lives elsewhere: position and owed work in GitHub issues and milestones; content in `notes/` and `course/`; the course's particulars in `LANGUAGE.md`.

## 2. Units

- **The ITEM is the unit of scheduling** (`notes/`): it has a box.
- **The ATTEMPT on an atom is the unit of judgement**: the core or a case (`c1`, `c2`…). A failed case does not undo mastery of the item.
- **The core** is what the item must show to move up. Required: without one the item can't be judged (`check` flags it).
- **Vocabulary has no box**: a chapter is a bag of terms without a core. Each term has a level.

**Densify before multiplying.** New cases and vocabulary go into existing scaffolding rather than spawning an item per addition.

## 3. Boxes — why the box follows the core

An earlier rule moved an item up when *no atom had an open failure*. That is a conjunction over all atoms: an item with four cases could pass; one with fifty-four never could, whatever the learner knew. A defect of form, not of calibration. The box follows the declared core instead.

- Up one box when the core passes cold. Down one (floor box-0) only when the core fails cold; never more than one.
- **Accepted cost:** an item in a high box may hold an atom never produced right. It stays visible and keeps being asked, and the graduation gate compensates at the end: it requires every case.
- **No ratchet.** No reset, no escalation, no pinned items. An item swinging between two boxes on the same case keeps resurfacing, which is the point.
- **Requeue on expansion.** A box certifies what was there when it was earned. If the core grows, back to box-0. Adding cases doesn't requeue: a new case is born without evidence, there is nothing pre-certified to correct.

## 4. Vocabulary — the scale

| Level | How it's reached |
|---|---|
| `new` | met in material **without being taught** |
| `familiar` | **taught** (or glossed by the tutor), or **recognised** in reading |
| `known` | **produced** right once, cold |
| `solid` | **produced** right twice, in different contexts — the only level skipped by the draw |

Recognition moves a term once, from `new` to `familiar`; from there only production moves it. Without that cap, a word read twenty times and never produced would reach `solid`.

A cold failure drops one level, floor `familiar`: since `solid` is never drawn, a forgotten `solid` word would otherwise never come back.

**One term, one chapter**: the first that exposes it. In the first course, `check` found 55 lemmas spread over several chapters (the notes knew of one), and six more hidden behind a different article. So `check` compares the lemma without its article (`config.json` lists the articles) and also requires a shared gloss word, so that two different words with the same form stay two words.

**Topic.** Every term has a topic that crosses chapters. The chapter says where a word entered; the topic says what it is about. Vocabulary is reviewed by topic because a text needs a thread: a story in a kitchen uses the kitchen words; a chapter is a bag without one.

## 5. Age and the draw

Age comes from the date of each item's or term's last attempt or review. **No time thresholds**: the box cycle already schedules repetition; age only orders within a box.

Item draw: lowest box first, oldest within it; always one from the highest box; one from every non-empty box at the lowest priority (the first rule dropped when a session is short), so that middle boxes don't go unseen.

Vocabulary: open fails first; then the first cold check of what was taught or met hot; then the oldest topic. The first course originally drew only the current chapter and "attended the whole chapter": earlier chapters never came back, and a chapter was 60–120 words. Sizes are now the tutor's judgement, not a rule. At every element close, a hot run over its words (`docs/vocabulary-exercise.md`).

## 6. Hot and cold

**Hot** = tested right after the rule or correction: worth zero. **Cold** = after intervening material or in a later session: only cold evidence moves a box or a level. In a pure review session, testing is cold by default.

## 7. Test quality

Before logging a failure, confirm the item measured the target language and not an artefact: notation from another language, autocorrect, an ambiguous prompt, an unfixed subject that admits two answers, a fragment that lets the learner invent the frame. An artefact **voids** the attempt (`result: void`) and forces a redesign of the test; it never moves a box. (The first course withdrew A.M./P.M. notation for good after five failures in three sessions measured English notation, not Spanish.)

**Isolation vs load.** A point that passes isolated and fails in connected production isn't unlearned: it is unautomated. Once it passes isolated, it is tested only inside a sentence.

## 8. Placement

A learner who already knows material is probed, not re-taught. Placement writes a `base` event: an item at most at box-3, a term at most at `known`. Box-4, graduated and `solid` are earned by real cold passes only — placement is a starting point, not a certificate.

## 9. Engine readings

Where the rules above don't say enough, the engine decides:

1. Per item and session, the **last** cold core result decides; at most one move per session.
2. `known → solid` needs a cold production in another session.
3. A `new` term produced cold moves one level, not two.
4. Graduation needs the **last** cold result of every case to be a pass.
5. Events with an `origin` (imported history) give dates and atoms but never move boxes; state starts from their `base` events.
6. An attempt without `help` (history from before the ladder) reads as it did then: a pass was unaided, a fail was corrected (`told`). Old logs replay to the same state under every `judging` setting.
7. `help` as a path counts its last rung.

## 10. Module gate

Non-blocking: it reports, never stops. Items of the module at box-2 or above, every segment closed, the closing review done, nothing owed. The module's vocabulary is **reported, not required**: in the first course a vocabulary clause (every term at `known`) turned out unreachable — one module alone had 155 terms below it.

## 11. Retained lesson

When the prompt and the code clash, precedence doesn't excuse you from reading why they clash. A clash marks something half-changed, not who outranks whom.

## 12. Settings

The learner chooses how the tutor works: `instructions` (teaching · mixed · target language), `explanations` (full · standard · brief), `judging` (lenient · standard · strict), `pace` (gentle · standard · brisk), `tone` (encouraging · plain · blunt), and `updates` (standard · custom · off). Three presets set the first five at once — beginner, intermediate, advanced; intermediate is the default, and "let's figure it out as we go" starts there.

**The prompt is swapped for real.** `CLAUDE.md` is assembled from `prompt/base.md` and one file per chosen value (`ll.py prompt`, run by `set` and `update`). A prompt that held all variants and told the tutor which to follow invites mixing them; a passage printed in a tool's output weighs less than the instructions file. So only the chosen passages exist in `CLAUDE.md`, marked *(setting · …)*. A change mid-chat takes full effect in the next chat; `set` prints the new passage to follow until then and tells the learner so.

**Where they live.** As lines in `LANGUAGE.md` (`- judging: standard`), not JSON: a learner who edits the file in GitHub's web editor can't break a Markdown line the way a missing comma breaks JSON. The preset is **recognised, not stored** — `ll.py settings` says which preset the lines match, or *custom mix* — because a stored preset name and the lines it set can drift apart.

**What code does with them.** `judging` changes the scoring of every attempt, past ones included: the log keeps what happened (the final answer and the help it took) and the engine re-grades it, so changing the setting rescores the history consistently. `pace` sets the draw size (4 · 6 · 8). The rest only swap passages.

**Updates.** `standard`: `update` replaces the engine, docs and prompt parts from the template and rebuilds `CLAUDE.md`. `custom`: for a course that has changed its own engine or prompt parts, `update` is a git merge instead, and every conflict is decided with the learner; the first merge needs `--allow-unrelated-histories`, because a repository made from a template shares no history with it, so every file that differs on both sides comes up once. `CLAUDE.md` never conflicts: it is rebuilt. `off`: no updates and no offers. The template version is recorded in `config.json`; the briefing compares it with the template's latest commit and the tutor offers the update — never runs it unasked.

## 13. Help, mistakes and errors

**The problem.** One misreading cost a box, and the only second chance was talking the tutor into a pass — which made the evidence worthless.

**The ladder.** A wrong cold answer gets help in rungs, least first: `flag` (something is wrong here) · `locate` (where) · `name` (what kind) · `clue` (a pointer to the form) · `told` (the form). The tutor logs the final answer (`result`) and the help it took (`help`, a rung or the path). The rungs condense Aljaafreh & Lantolf's regulatory scale (`docs/research.md`).

**Grading is code.** From `help` and `judging`:

| help → | none | flag | locate | name | clue | told |
|---|---|---|---|---|---|---|
| lenient | pass | pass | mistake | mistake | error | error |
| standard | pass | mistake | error | error | error | error |
| strict | pass | error | error | error | error | error |

A wrong final answer is an error whatever the help. **A mistake holds**: no box or level moves, and the atom (or word) stays open, so it is asked again first. It never counts towards graduation. `told` is always an error because whatever follows it is hot.

**Judgement is the tutor's**, and goes into the rung: on a two-way choice any flag gives the answer away, so a fix after it is logged as `clue`. Code holds the foundation, the tutor the close calls — and the close calls stay visible in the log.

**Gates.** `ev` refuses a cold attempt without `help`, and a cold fail at `none` without `noretry` (the learner had no second chance). This can't stop a tutor from blurting a correction in the same reply — the engine doesn't see the chat — but it makes the ladder impossible to skip silently. At close, the ladder report shows the session's rungs and grades, ladders that started above `flag`, and anything still wrong after `told`, the strongest signal there is.

**`judge` before replying.** For answers with a key, the tutor runs `judge` before it replies: it compares `said` with `correct` (or a list of accepted answers) and names the difference — case only, punctuation only, accents only, word order, one character, or the words that differ — and the next rung. Code is reliable at what a reader skims past: a missing accent, one wrong letter in a long sentence. It decides nothing: one letter is often real grammar, and *accents only* may be a keyboard (`void`). On free production there is no key; the tutor passes its corrected version as `correct`, which makes its own correction explicit. `judge` writes nothing and costs one call per graded step.

**Untaught.** A form the learner reaches for that was never taught (Edge's *attempts*) is logged `untaught`: it counts for nothing and shows what the learner is reaching for.

**Beta.** The ladder and `judge` are new; `docs/beta-test.md` says how they are being tested.
