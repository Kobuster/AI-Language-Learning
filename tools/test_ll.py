#!/usr/bin/env python3
"""Tests for the rules in tools/ll.py. Run: python3 tools/test_ll.py"""
import sys
import unittest
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import ll  # noqa: E402


class FakeItem:
    def __init__(self, iid, cases=("c1", "c2"), draw=True, title=None):
        self.id = iid
        self.title = title or iid
        self.cases = {c: c for c in cases}
        self.draw = draw
        self.core = "x"


def run(events, items=("a",), lex=()):
    its = {i: FakeItem(i) for i in items}
    lx = {l: object() for l in lex}
    return ll.Replay(its, lx, events)


def ev(s, **kw):
    return dict(date="2026-12-14", session=s, **kw)


class Boxes(unittest.TestCase):
    def test_cold_core_pass_moves_up_one_at_session_end(self):
        rp = run([ev(9, type="base", item="a", box=1),
                  ev(9, type="attempt", item="a", atom="core", result="pass", cold=True)])
        self.assertEqual(rp.ist["a"].box, 2)

    def test_hot_pass_moves_nothing(self):
        rp = run([ev(9, type="base", item="a", box=1),
                  ev(9, type="attempt", item="a", atom="core", result="pass", cold=False)])
        self.assertEqual(rp.ist["a"].box, 1)

    def test_core_fail_drops_one_never_more(self):
        rp = run([ev(9, type="base", item="a", box=2),
                  ev(9, type="attempt", item="a", atom="core", result="fail", cold=True),
                  ev(9, type="attempt", item="a", atom="core", result="fail", cold=True)])
        self.assertEqual(rp.ist["a"].box, 1)

    def test_floor_is_zero(self):
        rp = run([ev(9, type="base", item="a", box=0),
                  ev(9, type="attempt", item="a", atom="core", result="fail", cold=True)])
        self.assertEqual(rp.ist["a"].box, 0)

    def test_last_cold_core_result_of_the_session_decides(self):
        rp = run([ev(9, type="base", item="a", box=1),
                  ev(9, type="attempt", item="a", atom="core", result="fail", cold=True),
                  ev(9, type="attempt", item="a", atom="core", result="pass", cold=True)])
        self.assertEqual(rp.ist["a"].box, 2)

    def test_one_move_per_session(self):
        rp = run([ev(9, type="base", item="a", box=1),
                  ev(9, type="attempt", item="a", atom="core", result="pass", cold=True),
                  ev(9, type="attempt", item="a", atom="core", result="pass", cold=True),
                  ev(10, type="attempt", item="a", atom="core", result="pass", cold=True)])
        self.assertEqual(rp.ist["a"].box, 3)

    def test_failed_atom_does_not_block_core(self):
        rp = run([ev(9, type="base", item="a", box=1),
                  ev(9, type="attempt", item="a", atom="c1", result="fail", cold=True),
                  ev(9, type="attempt", item="a", atom="core", result="pass", cold=True)])
        self.assertEqual(rp.ist["a"].box, 2)
        self.assertEqual(rp.ist["a"].atoms["c1"], "fail")

    def test_graduation_needs_every_case(self):
        base = [ev(9, type="base", item="a", box=4),
                ev(9, type="attempt", item="a", atom="c1", result="pass", cold=True),
                ev(9, type="attempt", item="a", atom="core", result="pass", cold=True)]
        self.assertEqual(run(base).ist["a"].box, 4)
        full = base[:2] + [ev(9, type="attempt", item="a", atom="c2", result="pass", cold=True),
                           base[2]]
        self.assertEqual(run(full).ist["a"].box, ll.GRADUATED)

    def test_expansion_requeues_to_zero(self):
        rp = run([ev(9, type="base", item="a", box=3),
                  ev(9, type="expansion", item="a")])
        self.assertEqual(rp.ist["a"].box, 0)

    def test_manual_move_overrides_the_rule_that_session(self):
        rp = run([ev(9, type="base", item="a", box=1),
                  ev(9, type="attempt", item="a", atom="core", result="fail", cold=True),
                  ev(9, type="move", item="a", box=1, note="test artefact")])
        self.assertEqual(rp.ist["a"].box, 1)

    def test_voided_attempt_counts_for_nothing(self):
        rp = run([ev(9, type="base", item="a", box=2),
                  ev(9, type="attempt", item="a", atom="core", result="void", cold=True)])
        self.assertEqual(rp.ist["a"].box, 2)

    def test_historical_events_never_move(self):
        rp = run([{"date": "2026-08-01", "type": "attempt", "item": "a", "atom": "core",
                   "result": "pass", "cold": True, "origin": "import"},
                  ev(8, type="base", item="a", box=1)])
        self.assertEqual(rp.ist["a"].box, 1)
        self.assertEqual(rp.ist["a"].last, "2026-08-01")


class Lexemes(unittest.TestCase):
    def lx(self, events):
        return run(events, items=(), lex=("t",)).lst["t"]

    def test_reading_moves_nuevo_to_familiar_only(self):
        st = self.lx([ev(9, type="base", lex="t", level="new"),
                      ev(9, type="attempt", lex="t", result="pass", cold=True, form="read"),
                      ev(10, type="attempt", lex="t", result="pass", cold=True, form="read")])
        self.assertEqual(st.level, "familiar")

    def test_production_climbs_one_level_per_cold_pass(self):
        st = self.lx([ev(9, type="base", lex="t", level="familiar"),
                      ev(9, type="attempt", lex="t", result="pass", cold=True, form="translate")])
        self.assertEqual(st.level, "known")

    def test_solido_needs_a_second_context(self):
        same = self.lx([ev(9, type="base", lex="t", level="familiar"),
                        ev(9, type="attempt", lex="t", result="pass", cold=True, form="translate"),
                        ev(9, type="attempt", lex="t", result="pass", cold=True, form="write")])
        self.assertEqual(same.level, "known")
        other = self.lx([ev(9, type="base", lex="t", level="familiar"),
                         ev(9, type="attempt", lex="t", result="pass", cold=True, form="translate"),
                         ev(10, type="attempt", lex="t", result="pass", cold=True, form="write")])
        self.assertEqual(other.level, "solid")

    def test_cold_failure_drops_one_level_and_stays_open(self):
        st = self.lx([ev(9, type="base", lex="t", level="solid"),
                      ev(9, type="attempt", lex="t", result="fail", cold=True, form="translate")])
        self.assertEqual(st.level, "known")
        self.assertTrue(st.open_fail)

    def test_failure_floor_is_familiar(self):
        st = self.lx([ev(9, type="base", lex="t", level="familiar"),
                      ev(9, type="attempt", lex="t", result="fail", cold=True, form="read")])
        self.assertEqual(st.level, "familiar")

    def test_hot_failure_moves_nothing(self):
        st = self.lx([ev(9, type="base", lex="t", level="known"),
                      ev(9, type="attempt", lex="t", result="fail", cold=False, form="translate")])
        self.assertEqual(st.level, "known")


class HotQueue(unittest.TestCase):
    def test_hot_failure_cleared_by_later_cold_pass(self):
        rp = run([ev(9, type="base", item="a", box=1),
                  ev(9, type="attempt", item="a", atom="c1", result="fail", cold=False),
                  ev(9, type="attempt", item="a", atom="c1", result="pass", cold=True)])
        self.assertEqual(rp.open_hot(), [])

    def test_uncleared_hot_failure_is_reported(self):
        rp = run([ev(9, type="base", item="a", box=1),
                  ev(9, type="attempt", item="a", atom="c1", result="fail", cold=False)])
        self.assertEqual(len(rp.open_hot()), 1)


class Draw(unittest.TestCase):
    def setUp(self):
        self.items = {}
        events = []
        for i, (box, date) in enumerate([(0, "2026-10-01"), (0, "2026-09-01"),
                                         (0, "2026-11-01"), (1, "2026-08-01"),
                                         (1, "2026-10-05"), (2, "2026-07-01"),
                                         (2, "2026-10-01")]):
            iid = f"i{i}"
            self.items[iid] = FakeItem(iid)
            events += [ev(8, type="base", item=iid, box=box),
                       {"date": date, "session": 8, "type": "reviewed", "item": iid}]
        self.rp = ll.Replay(self.items, {}, events)

    def test_lowest_box_first_oldest_first(self):
        picks = [it.id for it in ll.draw(self.items, self.rp, n=3)]
        self.assertEqual(picks[0], "i1")          # box-0, oldest

    def test_highest_box_always_present(self):
        picks = [it.id for it in ll.draw(self.items, self.rp, n=2)]
        self.assertIn("i5", picks)                # box-2, oldest

    def test_every_box_when_room(self):
        picks = ll.draw(self.items, self.rp, n=4)
        boxes = {self.rp.ist[it.id].box for it in picks}
        self.assertEqual(boxes, {0, 1, 2})

    def test_excluded_items_never_drawn(self):
        self.items["i1"].draw = False
        picks = [it.id for it in ll.draw(self.items, self.rp, n=7)]
        self.assertNotIn("i1", picks)


class FakeLex:
    def __init__(self, iid, lemma, gloss="", topic="t", ch=1):
        self.id, self.lemma, self.gloss, self.topic, self.ch = iid, lemma, gloss, topic, ch


class Vocabulary(unittest.TestCase):
    def rp(self, events, lex):
        return ll.Replay({}, {l.id: l for l in lex}, events)

    def test_element_collects_taught_and_touched_words(self):
        lex = [FakeLex("a", "la sala", topic="casa"), FakeLex("b", "la cocina", topic="casa"),
               FakeLex("c", "el perro", topic="animales"), FakeLex("d", "el patio", topic="casa")]
        events = [ev(9, type="base", lex="b", level="familiar"),
                  ev(9, type="base", lex="d", level="known"),
                  ev(9, type="base", lex="c", level="familiar"),
                  ev(9, type="element", segment="M3 5.5"),
                  ev(9, type="enrol", lex="a", level="familiar"),
                  ev(9, type="attempt", lex="b", result="pass", cold=False, form="translate")]
        rp = self.rp(events, lex)
        self.assertEqual(rp.element_lex, ["a", "b"])
        own, rel = ll.element_words({l.id: l for l in lex}, rp)
        self.assertEqual([l.id for l in rel], ["d"])      # same topic, not the dog

    def test_new_element_starts_empty(self):
        lex = [FakeLex("a", "la sala")]
        rp = self.rp([ev(9, type="element"), ev(9, type="enrol", lex="a"),
                      ev(9, type="element")], lex)
        self.assertEqual(rp.element_lex, [])

    def test_taught_or_hot_words_wait_for_a_cold_check(self):
        lex = [FakeLex("a", "x"), FakeLex("b", "y"), FakeLex("c", "z")]
        rp = self.rp([ev(9, type="enrol", lex="a"),
                      ev(8, type="base", lex="b", level="familiar"),
                      ev(9, type="attempt", lex="b", result="pass", cold=False, form="read"),
                      ev(9, type="base", lex="c", level="familiar")], lex)
        self.assertEqual({l.id for l in ll.waiting_cold({l.id: l for l in lex}, rp)},
                         {"a", "b"})
        rp2 = self.rp([ev(9, type="enrol", lex="a"),
                       ev(10, type="attempt", lex="a", result="pass", cold=True, form="translate")],
                      lex[:1])
        self.assertFalse(rp2.lst["a"].needs_cold)

    def test_oldest_topic_first(self):
        lex = [FakeLex("a", "x", topic="old"), FakeLex("b", "y", topic="recent"),
               FakeLex("c", "z", topic="settled")]
        rp = self.rp([ev(9, type="base", lex="a", level="familiar"),
                      ev(9, type="base", lex="b", level="familiar"),
                      ev(9, type="base", lex="c", level="solid"),
                      {"date": "2026-09-01", "session": 9, "type": "reviewed", "lex": "a"},
                      {"date": "2026-11-01", "session": 9, "type": "reviewed", "lex": "b"}], lex)
        self.assertEqual(ll.next_topic({l.id: l for l in lex}, rp), "old")

    def test_same_term_under_another_article(self):
        ll.CFG["articles"] = ["el", "la", "un", "una"]   # articles come from config.json
        self.assertTrue(ll.same_term(FakeLex("a", "un jardín", "a garden"),
                                         FakeLex("b", "el jardín", "the garden")))
        self.assertFalse(ll.same_term(FakeLex("a", "el café", "the coffee"),
                                          FakeLex("b", "café", "brown")))

    def test_suggested_form(self):
        st = ll.LexState()
        st.level = "familiar"
        self.assertEqual(ll.next_form(st), "translate")
        st.level = "known"
        self.assertEqual(ll.next_form(st), "write")
        st.open_fail = True
        self.assertEqual(ll.next_form(st), "translate")


class Placement(unittest.TestCase):
    def test_placement_is_a_base_event(self):
        rp = run([ev(1, type="base", item="a", box=3, placement=True)])
        self.assertEqual(rp.ist["a"].box, 3)


class Helpers(unittest.TestCase):
    def test_slug(self):
        self.assertEqual(ll.slug("Números cardinales — concordancia"),
                         "numeros-cardinales-concordancia")

    def test_frontmatter(self):
        fm, body = ll.parse_frontmatter("---\nid: x\nfuentes:\n- A\n- 'B'\n---\n\n# T\n")
        self.assertEqual(fm, {"id": "x", "fuentes": ["A", "B"]})
        self.assertEqual(body, "# T\n")


if __name__ == "__main__":
    unittest.main(verbosity=1)
