---
title: Course Setup Format
type: note
permalink: language-learning-template/system/course-setup-format
tags:
- system
- setup
- onboarding
---

What onboarding writes into `Course Setup` at the project root. **This note is the format. It is not the thing.**

`Course Setup` must not exist in the template — its absence is how a fresh clone is detected ([[Start Here]] §0). If it shipped pre-written, onboarding would never fire.

---

## The format

```markdown
# Course Setup

## Course
- [course] Project — <name, exactly as the learner named the Basic Memory project>
- [course] Language — <target language> · <variety or dialect, if the source commits to one>
- [course] Teaching language — <language of instruction and glosses>
- [course] Source — <title> · <kind> · <how material reaches the tutor>

## Learner
- [learner] Mother tongue — <language>
- [learner] Also speaks — <languages, well enough to reason from>
- [learner] Stated proficiency at start — <what they said>
- [learner] Default teaching order — normal | diagnostic

## Activity preferences
- [preference] <form ruled out, and why, if they said>
- [preference] <form they want more of>

## Working preferences
- [preference] <session length, how much to offer at once, offline-work appetite>
```

---

## Why each part is there

**Project name.** Everything addresses the project by name, never by UUID. It has to be recorded verbatim.

**The learner's other languages.** A learner cannot self-check a contrast that none of their languages mark. Feeding them a sentence in the target language and asking what changes works; asking whether a teaching-language sentence is "correct" does not. The tutor needs to know which contrasts those are, and that depends on which languages they already have.

**Default teaching order.** A default only. The order for each module is set after that module is built, by the learner ([[Review Architecture]] §10).

**Activity preferences.** Forms from [[Activity Forms]] the learner has ruled out, and anything they want more of. Recorded here rather than against one item, because a preference about roleplay is a preference everywhere. A declined form is never a failure and nothing is logged against the item — but an item declined every time it surfaces is signal, and the pile-up watch says so.

Preferences are added over time, not only at onboarding. Most of them will not be known on day one.

## Observations

- [decision] `Course Setup` is created by onboarding, never shipped — its absence is the fresh-clone test, and a shipped copy would break it
- [decision] Activity preferences live in `Course Setup`, not on individual items, because a preference about a form applies to every field item
- [decision] The learner's other languages are recorded because they determine which contrasts the learner cannot self-check
- [decision] The teaching order recorded at onboarding is a default; the per-module order is set after each build

## Relations
- part_of [[Start Here]]
- relates_to [[Activity Forms]]
- relates_to [[Review Architecture]]
