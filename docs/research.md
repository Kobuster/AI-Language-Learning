# What the system rests on

Every rule that decides how the tutor teaches or judges comes from an idea we had, then the research on it: found, weighed, and only then shaped into the implementation. This file records that trail. Each entry says what we took, how it changed the design, and its **status**:

- **established** — a robust finding, replicated;
- **contested** — real evidence on more than one side;
- **our call** — a decision the research doesn't settle, made from the first course's experience;
- **to research** — in use, not yet checked against the literature.

`docs/system.md` keeps the rules and their engineering reasons; this file keeps the evidence. When a rule changes, both change (`CLAUDE.md`, *Research first*).

## Spaced review

**Boxes.** Items move through boxes by what the learner can do, the Leitner system (Leitner 1972), itself an application of the spacing effect: reviews distributed over time beat massed ones for retention (Cepeda et al. 2006, a meta-analysis of 317 experiments). *Established.* The box intervals here are sessions, not days, and the draw orders by box and age; the exact schedule is *our call*.

**Only cold evidence counts.** Testing after a delay is what predicts and builds retention; a test straight after study overstates it (Roediger & Karpicke 2006: restudy won on a five-minute test, testing won after two days and a week). So a test right after the rule or correction is *hot* and worth nothing. *Established finding; the hot/cold line is our operational call.*

## Attempt before being told

The learner always attempts before the tutor explains or corrects. Failed attempts are not wasted: trying and failing before seeing the answer improves later recall of it (Kornell, Hays & Bjork 2009; for prose, the pretesting effect, Richland, Kornell & Kao 2009). *Established in the lab.* One limit shaped the ladder: the benefit disappeared when a short delay separated the failed attempt from the feedback (Grimaldi & Karpicke 2012). So help comes **right after** the attempt, rung by rung, not at the end of an exercise.

## The ladder: graduated help

**Idea.** One misreading cost a whole box with no second chance; the only way out was to talk the tutor into a pass. We wanted a second chance that is still honest evidence.

**Research.** Aljaafreh & Lantolf (1994) ordered tutor help on a *regulatory scale* from implicit to explicit, 13 levels from "find and fix your errors" to "here is the form, the reason and examples". Help should be **graduated** (the least that might work, first) and **contingent** (only when needed, withdrawn once the learner can do it), and the amount of help a learner needs for the same error is itself the measure of their development. Classroom data point the same way: teachers mostly reformulated learners' errors for them, which rarely led learners to repair the error themselves, while prompts that pushed the learner to fix it — elicitation, metalinguistic clues — did (Lyster & Ranta 1997; Lyster 1998; Lyster 2004). A meta-analysis of 15 classroom studies found corrective feedback effective and durable, with larger effects for prompts than for reformulations, clearest in free production (Lyster & Saito 2010).

**Against.** Erlam, Ellis & Batstone (2013) argued for explicit correction for all learners instead of a graduated scale: graduated feedback produced more self-correction, explicit feedback was much faster. Ellis, Loewen & Erlam (2006) found explicit feedback ahead of implicit on later tests. *Contested.*

**Shape.** Five rungs condensed from the 13 levels:

| rung | Aljaafreh & Lantolf levels |
|---|---|
| `flag` — something is wrong here | 2–4 |
| `locate` — where | 5 |
| `name` — what kind of error | 6–8 |
| `clue` — a pointer to the form | 9 |
| `told` — the form, the reason, examples | 10–12 |

Levels 0–1 (the learner working alone, or with the tutor merely present) are `none`; level 2, a prompted second look at the sentence, merges into `flag`. The ladder is the default teaching move for every setting; the contested part — how much a helped answer should count — is a setting (`judging`), so a learner who wants explicit, fast correction gets strict scoring without losing the elicitation.

**Wrong even after `told`** corresponds to the first two of Aljaafreh & Lantolf's five transitional levels (the learner can't correct the error even with help): the strongest signal the system has, reported at every close.

## Mistakes and errors

**Research.** Corder (1967) distinguished *mistakes* — unsystematic slips of performance (memory lapses, fatigue, emotion) that say nothing about the learner's knowledge — from *errors*, which are systematic and show the learner's current "transitional competence". His criterion is **systematicity**; he notes that speakers usually catch their own mistakes, but self-correction is not his defining test. Edge (1989) made the distinction usable in teaching: *slips* are what the learner could correct themselves; *attempts* are what they produce when reaching for a structure they haven't learned yet. *The distinction is established; where the line falls in a given case is not.*

**Shape.** We use Edge's working test, because a single answer can't show systematicity: **a fix after a flag is a mistake**. Code holds the foundation (which rung maps to which grade, per `judging`); the tutor's judgement goes into the rung (on a two-way choice, a flag gives the answer away, so a fix after it is logged as `clue` — *our call*). Systematicity enters over time: the same mistake recurring is what `weakness` issues track.

**Attempts.** Edge's *attempts* are logged `untaught` and count for nothing. Corder (1967) proposed that learners' errors reveal a "built-in syllabus", their own order of learning — an idea he himself left as an open question to test. The engine reports what the learner reaches for, as a pointer, not a rule. *Speculative, used as information only.*

## Vocabulary

**Recognition moves a word once; only production moves it further.** Producing language, not only understanding it, is what pushes a learner to notice what they can't yet say (Swain 1985, the output hypothesis, as discussed in Lyster 1998). *Established as a position, debated in strength.* The exact levels are *our call*.

**Review by topic.** A practice text built around one scene uses that scene's words. This is *thematic* clustering — words that occur together in a situation — which helped learning in Tinkham (1997), while *semantic* clustering — presenting near-synonyms or members of one category together, like a set of colours — hindered it, through interference between similar meanings (Tinkham 1993, 1997; Waring 1997). Later studies are mixed, and spacing related words apart seems to reduce the interference (Nakata & Suzuki 2019). *Thematic: supported. Semantic: contested.* **Consequence:** when the tutor widens an element run, it widens by scene, not by category, while the words are still new; category sets and contrast drills are for words already known.

**Topics across chapters, one term one chapter, the level scale's details** — *our call*, from the first course.

## Settings

Presets and settings let the learner choose instruction language, depth of explanation, scoring, pace and tone. That help should fit the learner rather than be one-size-fits-all is the core of the graduated-help research above; the particular presets are *our call*, to be revised from use.

## To research

- **Isolation vs load** (a point that passes alone and fails in connected production is unautomated, not unlearned) — likely the implicit/explicit knowledge literature; not yet checked.
- **The box schedule**: sessions as the unit, one move per session.
- **Instruction in the target language vs the teaching language** by level.

## References

- Aljaafreh, A., & Lantolf, J. P. (1994). Negative feedback as regulation and second language learning in the zone of proximal development. *The Modern Language Journal*, 78(4), 465–483.
- Cepeda, N. J., Pashler, H., Vul, E., Wixted, J. T., & Rohrer, D. (2006). Distributed practice in verbal recall tasks: A review and quantitative synthesis. *Psychological Bulletin*, 132(3), 354–380.
- Corder, S. P. (1967). The significance of learner's errors. *International Review of Applied Linguistics*, 5, 161–170.
- Edge, J. (1989). *Mistakes and Correction*. London: Longman.
- Ellis, R., Loewen, S., & Erlam, R. (2006). Implicit and explicit corrective feedback and the acquisition of L2 grammar. *Studies in Second Language Acquisition*, 28(2), 339–368.
- Erlam, R., Ellis, R., & Batstone, R. (2013). Oral corrective feedback on L2 writing: Two approaches compared. *System*, 41(2), 257–268.
- Grimaldi, P. J., & Karpicke, J. D. (2012). When and why do retrieval attempts enhance subsequent encoding? *Memory & Cognition*, 40(4), 505–513.
- Kornell, N., Hays, M. J., & Bjork, R. A. (2009). Unsuccessful retrieval attempts enhance subsequent learning. *Journal of Experimental Psychology: Learning, Memory, and Cognition*, 35(4), 989–998.
- Leitner, S. (1972). *So lernt man lernen*. (18th ed. 2011, Freiburg: Herder.)
- Lyster, R. (1998). Negotiation of form, recasts, and explicit correction in relation to error types and learner repair in immersion classrooms. *Language Learning*, 48(2), 183–218.
- Lyster, R. (2004). Differential effects of prompts and recasts in form-focused instruction. *Studies in Second Language Acquisition*, 26(3), 399–432.
- Lyster, R., & Ranta, L. (1997). Corrective feedback and learner uptake: Negotiation of form in communicative classrooms. *Studies in Second Language Acquisition*, 19(1), 37–66.
- Lyster, R., & Saito, K. (2010). Oral feedback in classroom SLA: A meta-analysis. *Studies in Second Language Acquisition*, 32, 265–302.
- Nakata, T., & Suzuki, Y. (2019). Effects of massing and spacing on the learning of semantically related and unrelated words. *Studies in Second Language Acquisition*, 41, 287–311.
- Richland, L. E., Kornell, N., & Kao, L. S. (2009). The pretesting effect: Do unsuccessful retrieval attempts enhance learning? *Journal of Experimental Psychology: Applied*, 15(3), 243–257.
- Roediger, H. L., & Karpicke, J. D. (2006). Test-enhanced learning: Taking memory tests improves long-term retention. *Psychological Science*, 17(3), 249–255.
- Swain, M. (1985). Communicative competence: Some roles of comprehensible input and comprehensible output in its development. In S. Gass & C. Madden (Eds.), *Input in Second Language Acquisition* (pp. 235–253). Rowley, MA: Newbury House.
- Tinkham, T. (1993) — the earlier semantic-clustering study; cited via Nakata & Suzuki (2019), details not checked.
- Tinkham, T. (1997). The effects of semantic and thematic clustering on the learning of second language vocabulary. *Second Language Research*, 13(2), 138–163.
- Waring, R. (1997) — a semantic-set study; cited via Nakata & Suzuki (2019), details not checked.
