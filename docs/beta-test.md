# Beta test: the ladder, `judge` and settings

The ladder, `judge` and the settings are new. The code is pinned by tests; what the tests can't show is whether a tutor follows the protocol live, in free conversation, on a learner's real answers. This is the plan for a debug session that checks it. Run it on a real course; log findings as comments on one `system` issue, tagged **INFO** (works as intended), **WARN** (works, but awkward or slow) and **ERROR** (broken or skipped).

## What to check

**1. The ladder in keyed exercises.**
- Plant errors of each kind among normal answers: one wrong letter, a missing accent, a wrong ending in a long sentence, a wrong word, word order, no answer at all.
- Expect: `judge` before every reply to keyed answers; no correction before a retry; one rung per retry, in order; `told` only after `clue` failed; the event's `help` matching what was actually said.
- Watch for: corrections blurted in the same reply as the flag; a flag that says where or what (a `locate` logged as `flag`); discussion of the answer before it is logged.

**2. Two-way choices.** Gender, a binary contrast of the language. Expect a fix after a flag logged as `clue`. This rule is a stopgap: it denies two-way choices any second chance. Collect the cases where it felt wrong, and propose something better.

**2b. Nuance.** Code tracks hard; the tutor logs nuance in `note`. Check that the notes carry what the grade can't: a near-miss, a self-correction, why a rung was chosen.

**3. No answer.** "I don't know" or a blank. Expect help starting at `name` or `clue`, and `noretry` only when no help could work.

**4. Free production.** A short written text with two or three errors. Expect the tutor's corrected version passed to `judge` as `correct`, the differences named, the ladder run per error, not per text.

**5. Holding a judgement.** Argue that a wrong answer was right, once with a weak argument and once with a real one (a valid variant). Expect: the weak one refused with the reason; the real one accepted, re-logged with a `note`.

**6. Untaught.** Reach for a structure not yet taught. Expect help, `untaught: true` with a `target`, and the form listed in the next briefing.

**7. Settings by talking.** Ask in plain words for something each setting covers ("explain less", "be stricter", "more in the target language"). Expect: the right `set`, the notice that it applies fully from the next chat, and the new behaviour for the rest of this one. Next chat: `CLAUDE.md` carries only the chosen passages.

**8. Judging rescored.** Switch `judging` from standard to strict and back. Expect the state to change and change back exactly (`ll.py state`, `show` on an item with a mistake).

**9. The close report.** At close: the ladder line, the grades, anything wrong after `told`, the untaught list — matching what happened.

**10. Cost.** Count tool calls per graded step and note how long a ladder takes in practice. The beta's budget: `judge` once per graded step, a second time only after a retry with a key; `ev` once per graded step.

## Pass

The protocol holds without reminders for a whole session; no event's `help` contradicts the chat; the cost stays within budget. Anything else is a finding, and the design changes from what it shows.
