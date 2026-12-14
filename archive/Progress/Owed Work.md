---
title: Owed Work
type: note
permalink: language-learning-template/progress/owed-work
tags:
- system
- ledger
- progress
---

The ledger of what is owed. Read at the start of every session. If there are open entries, name them in the first message and clear them before new content, unless the learner directs otherwise.

## The rule

**Anything deferred is written here in the same turn it is deferred.** If it is not written, it is dropped — there is no other mechanism, and "later" without an entry is how work disappears.

An entry is cleared only when the thing is actually done. Not when it is started, not when it is partly done.

## What goes in

- A satellite activity put off
- A vocabulary batch not extracted
- A drill the learner compressed or skipped
- A failure still uncleared at session end
- A note awaiting rebuild
- A write that failed
- An error routed to an item note that does not exist yet
- A link deferred during a build
- An asynchronous block handed over, logged before the learner leaves

## Entry format

```markdown
- 2026-03-14 · M3 5.2 · listening satellite deferred — ran out of session
- 2026-03-14 · M3 5.4 · vocabulary batch not extracted — segment closed late
- 2026-03-16 · — · "the sink is blocked" has no item yet; create on next household work
```

Four parts: **date · where · what · why**. Where is the module and segment when there is one, and a dash when there is not. The *why* matters — an entry with no reason is impossible to judge later, and tends to get cleared out of impatience rather than completion.

## What does not go here

- **Offline activities.** Assigned and not tracked ([[Activity Forms]]). Saying "do some narrow reading this week" creates no entry.
- **A declined interactive form.** That is a preference for [[Course Setup]], not owed work.
- **Anything a call can answer.** What is incomplete is `bm_schema(command="validate")`. What is in which box is `bm_find`. Indexes are queries.

## Observations

- [decision] Anything deferred is written in the same turn. There is no other mechanism, and "later" without an entry is how work disappears
- [decision] Entry format is date · where · what · why. The reason is required, or the entry cannot be judged later
- [decision] An entry clears only on completion, not on being started
- [decision] Offline activities and declined forms do not enter the ledger
- [decision] Open entries are named in the first message of a session and cleared before new content, unless the learner directs otherwise

## Relations
- part_of [[Start Here]]
- relates_to [[Review Architecture]]
- relates_to [[Course Index]]
- relates_to [[Recurring Errors]]
