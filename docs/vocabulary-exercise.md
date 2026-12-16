# The default vocabulary exercise

The default exercise over the vocabulary in play. For more variety: `docs/activity-forms.md`.

## The three forms

**Rotated** across sessions; they don't do the same work.

| | Direction | What it measures | What it moves (`form`) |
|---|---|---|---|
| **Read** | target → teaching language | Recognition | `new` → `familiar`, nothing more (`read`) |
| **Translate** | teaching → target language | **Directed** production: the tutor chooses what is tested | one level per cold pass (`translate`) |
| **Write** | free | **Demanded** production: the tutor doesn't control what comes out | one level per correct use; **reveals what's missing** (`write`) |

**Read and translate consolidate what is there. Write creates demand**: it is the only form that finds gaps (the learner reaches for a word because their text needs it). Read and translate go in the same turn when used together.

## Which words

`ll.py vocab` gives the selection; the session decides the size, not a quota.

1. **Open fails**, from any chapter: first.
2. **First cold check** of what was taught or met hot since its last cold test. This is where levels move for the first time.
3. **The oldest topic.** Every term has a topic that crosses chapters. The text is built around the topic.

**At every element close** (segment, reading, satellite), a **vocabulary run**: `ll.py vocab element` gives the element's words — planned and the ones that actually came up, old ones included — and related words of the same topic, at the tutor's discretion — widened **by scene, not by category** while they are new (the kitchen came up: what's on the stove, not every utensil), because words from one category learned together interfere (`docs/research.md`, *Vocabulary*). Category sets and contrast drills are for words already known. A quick drill and a short text. It is **hot**: it logs failures and gaps, moves no levels; the cold check comes in the next session.

**The engine suggests the form**: `new` → read · `familiar` → directed production (translate, rapid-fire drill) · `known` → free writing · open fail → directed production again · `contrast` tag → minimal-pair drill against its partner.

## What the text must be

1. **Original**, built from the learner's inventory.
2. **What wasn't taught is left out or glossed**, and marked as tutor-supplied.
3. **Interesting**: narrative, with people, places and something happening.
4. **At the real level**: what was tested, not what was taught (`state/lexicon.md`, `ll.py vocab`).
5. **It may grow the chapter's vocabulary**, and is expected to.

## Procedure for the text

1. Load it from what `vocab` lists: `new` and `familiar` first, `known` as reinforcement, `solid` only as glue.
2. **Hide the open failed atoms of the linked items inside the text** (`ll.py show <id>`): it is the only place they are tested under load, which is where they fall.
3. Write the reading text first: it fixes characters and situation.
4. The translation text, numbered by sentence, each with a target: a grammar point, a lexical group, a trap.
5. **RE-READ before handing it over**, against real usage and against the inventory. Not optional: the first course's tutor once used verbs of speaking to introduce direct speech where the language uses others, and left two terms unglossed. The learner caught it.
6. List the new words separately with their glosses.
7. Give every register expression its conditions of use.
8. Correct sentence by sentence; then judge the whole.

## How the evidence counts

- **Reading is recognition**: it moves `new` → `familiar` and stops there.
- **Translating and writing are production**: one level per cold pass.
- **Incidental use counts**: a term used correctly in passing earns its pass.
- **What the tutor glosses counts as taught** → `enrol` as `familiar`, and **isn't judged in the text that introduces it**.
- **A term that slips in unglossed by accident enters as `new`**, and what the learner does with it is evidence.
- **Grammar failures go to their item**, not to the lexicon. The text is a vehicle, not the judge of everything it touches.
- **One destination**: every new term goes to the current chapter.

## The production-text cycle

The tutor's translation texts are single-use: not kept, only their events. The **learner's** texts are reusable material and live in `texts/`, verbatim and uncorrected.

- The prompt is an item: its core is connected production.
- Once written, the text is returned verbatim and **the learner finds and corrects their own errors**, without being told how many there are.
- Then: the vocabulary that was missing, a repeat of the points that fell, the corrective grammar it revealed.

**A point passes only when it survives a production after its correction.** The immediate correction is hot and worth zero.

**The levels are a rough instrument.** Where they and what the learner actually knows disagree, the evidence in front of you wins: log it, and that is how they get corrected.
