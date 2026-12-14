#!/usr/bin/env python3
"""ll — the course engine.

State is computed, never hand-kept. The tutor writes one thing: evidence,
appended to data/events.jsonl. Boxes, lexeme levels, the draw, the vocabulary
queue, the module gate and the generated views under state/ all come from
replaying that log through the rules in docs/system.md.

Standard library only. Run from anywhere: python3 tools/ll.py <command>.
Licensed under the PolyForm Noncommercial License 1.0.0 (LICENSES/).
"""
from __future__ import annotations

import argparse
import datetime as dt
import json
import re
import subprocess
import sys
import unicodedata
from collections import defaultdict
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
CONFIG = ROOT / "config.json"
LANGUAGE = ROOT / "LANGUAGE.md"
NOTES = ROOT / "notes"
LEXNOTES = NOTES / "lexicon"
LEXICON = ROOT / "data" / "lexicon"
EVENTS = ROOT / "data" / "events.jsonl"
STATE = ROOT / "state"
COURSE = ROOT / "course"
PLAN = COURSE / "plan.md"
DEFAULT_TEMPLATE = "Kobuster/AI-Language-Learning"
# What `update` takes from the template. Never learner data, never LANGUAGE.md.
ENGINE_PATHS = ["tools", "docs", "CLAUDE.md", ".githooks", ".gitattributes",
                "LICENSE.md", "LICENSES"]

BOXES = ["box-0", "box-1", "box-2", "box-3", "box-4"]
GRADUATED = 5
PLACEMENT_MAX_BOX = 3          # placement never seats higher: the rest is earned
LEVELS = ["new", "familiar", "known", "solid"]
PLACEMENT_MAX_LEVEL = "known"
EVENT_TYPES = {"session", "base", "enrol", "attempt", "reviewed", "expansion",
               "move", "note", "closing_review", "element"}
RESULTS = {"pass", "fail", "void"}
RECOGNITION_FORMS = {"read"}
DATE_RE = re.compile(r"\d{4}-\d{2}-\d{2}")
WIKILINK_RE = re.compile(r"\[\[([^\]]+)\]\]")
CASE_RE = re.compile(r"^- (c\d+) · (.*)$")
LIVE_DIRS = ["notes", "course", "texts", "docs", "state"]
ARCHIVE_DIRS = ["archive"]
LABELS = {
    "teach": ("1d76db", "Segment to teach; closed when the learner confirms it"),
    "build": ("5319e7", "Module to build or complete from the source"),
    "owed": ("d93f0b", "Owed work: deferred, not forgotten"),
    "weakness": ("b60205", "Cross-cutting error pattern; open while it recurs"),
    "system": ("0e8a16", "Rules, engine or procedure"),
    "source": ("fbca04", "Error in the source material"),
}


# --------------------------------------------------------------------------
# config and small helpers

def config() -> dict:
    cfg = {"timezone": "UTC", "template": DEFAULT_TEMPLATE, "articles": [],
           "gloss_stopwords": ["a", "an", "the", "to", "of", "and", "or", "in", "on"]}
    if CONFIG.exists():
        cfg.update(json.loads(CONFIG.read_text(encoding="utf-8")))
    return cfg


CFG = config()


def today() -> str:
    try:
        from zoneinfo import ZoneInfo
        return dt.datetime.now(ZoneInfo(CFG["timezone"])).date().isoformat()
    except Exception:
        return dt.date.today().isoformat()


def slug(text: str) -> str:
    text = unicodedata.normalize("NFKD", text)
    text = "".join(c for c in text if not unicodedata.combining(c))
    return re.sub(r"[^a-zA-Z0-9]+", "-", text.lower()).strip("-")


def box_name(n) -> str:
    return "graduated" if n == GRADUATED else BOXES[n]


def rel(p: Path) -> str:
    try:
        return str(p.relative_to(ROOT))
    except ValueError:
        return str(p)


def parse_frontmatter(text: str):
    """Minimal YAML subset: `key: value` and `key:` + `- item` lists."""
    if not text.startswith("---\n"):
        return {}, text
    end = text.find("\n---", 4)
    if end == -1:
        return {}, text
    block, body = text[4:end], text[end + 4:].lstrip("\n")
    fm, key = {}, None
    for line in block.splitlines():
        if not line.strip():
            continue
        m = re.match(r"^([A-Za-z_][\w-]*):\s*(.*)$", line)
        if m:
            key, val = m.group(1), m.group(2).strip()
            fm[key] = _unquote(val) if val else []
        elif line.lstrip().startswith("- ") and key is not None:
            if not isinstance(fm.get(key), list):
                fm[key] = []
            fm[key].append(_unquote(line.lstrip()[2:].strip()))
    return fm, body


def _unquote(v: str) -> str:
    if len(v) >= 2 and v[0] == v[-1] and v[0] in "'\"":
        return v[1:-1]
    return v


def sections(body: str) -> dict:
    out, cur = {}, None
    for line in body.splitlines():
        if line.startswith("## "):
            cur = line[3:].strip()
            out.setdefault(cur, [])
        elif cur is not None:
            out[cur].append(line)
    return out


# --------------------------------------------------------------------------
# loading

class Item:
    def __init__(self, path: Path, fm: dict, body: str):
        self.path = path
        self.id = fm.get("id", "")
        self.title = fm.get("title", "")
        self.kind = fm.get("kind", "")
        self.sources = fm.get("sources") or []
        self.draw = str(fm.get("draw", "yes")).lower() not in ("no", "false")
        secs = sections(body)
        self.core = "\n".join(l for l in secs.get("Core", []) if l.strip()).strip()
        self.cases = {}
        for line in secs.get("Cases", []):
            m = CASE_RE.match(line)
            if m:
                self.cases[m.group(1)] = m.group(2)


class Lexeme:
    def __init__(self, ch: int, row: dict, lineno: int):
        self.ch = ch
        self.id = row.get("id", "")
        self.lemma = row.get("lemma", "")
        self.gloss = row.get("gloss", "")
        self.group = row.get("group", "")
        self.topic = row.get("topic", "")
        self.note = row.get("note", "")
        self.lineno = lineno


LEX_COLUMNS = ["id", "lemma", "gloss", "group", "topic", "note"]


def load_items():
    items, problems = {}, []
    for p in sorted(NOTES.glob("*.md")) if NOTES.exists() else []:
        fm, body = parse_frontmatter(p.read_text(encoding="utf-8"))
        it = Item(p, fm, body)
        if not it.id:
            problems.append(f"{rel(p)}: no `id` in frontmatter")
            continue
        if it.id in items:
            problems.append(f"{rel(p)}: duplicate item id `{it.id}` (also {rel(items[it.id].path)})")
            continue
        items[it.id] = it
    return items, problems


def load_lexicon():
    lex, problems = {}, []
    for p in sorted(LEXICON.glob("ch-*.tsv")) if LEXICON.exists() else []:
        ch = int(re.search(r"ch-(\d+)", p.name).group(1))
        lines = p.read_text(encoding="utf-8").splitlines()
        if not lines:
            continue
        header = lines[0].split("\t")
        for n, line in enumerate(lines[1:], start=2):
            if not line.strip():
                continue
            cells = line.split("\t")
            row = dict(zip(header, cells + [""] * (len(header) - len(cells))))
            lx = Lexeme(ch, row, n)
            if not lx.id:
                problems.append(f"{rel(p)}:{n}: row without id")
                continue
            if lx.id in lex:
                o = lex[lx.id]
                problems.append(f"{rel(p)}:{n}: lexeme id `{lx.id}` also in ch-{o.ch:02d}.tsv:{o.lineno}")
                continue
            lex[lx.id] = lx
    return lex, problems


def load_events(path: Path = EVENTS):
    events, problems = [], []
    if not path.exists():
        return events, problems
    for n, line in enumerate(path.read_text(encoding="utf-8").splitlines(), 1):
        if not line.strip():
            continue
        try:
            ev = json.loads(line)
        except json.JSONDecodeError as e:
            problems.append(f"events.jsonl:{n}: not JSON ({e.msg})")
            continue
        ev["_n"] = n
        events.append(ev)
    return events, problems


# --------------------------------------------------------------------------
# replay: the rules live here

class ItemState:
    def __init__(self):
        self.box = None
        self.last = None
        self.atoms = {}           # atom -> last COLD result (pass|fail)
        self.history = []         # (date, session, from, to, why)


class LexState:
    def __init__(self):
        self.level = None
        self.last = None
        self.open_fail = False
        self.prod_sessions = []   # sessions of cold production passes
        self.needs_cold = False   # taught or met hot since its last cold test
        self.last_form = None


class Replay:
    """Replays the event log. Deterministic: same log, same state."""

    def __init__(self, items: dict, lex: dict, events: list):
        self.items, self.lex = items, lex
        self.ist = defaultdict(ItemState)
        self.lst = defaultdict(LexState)
        self.session = 0
        self.session_start = {}
        self.hot = []             # hot failures: (session, kind, id, atom, ev)
        self.cold = []            # cold attempts: (session, kind, id, atom)
        self._pending = {}        # (item, session) -> last cold core result
        self._manual = set()      # (item, session) moved by hand
        self.element = None       # the open element's event
        self.element_lex = []     # lexemes touched since it opened
        for ev in events:
            self._apply(ev)
        self._settle(None)

    def _settle(self, upto):
        """Apply the box move of every session older than `upto`."""
        for (iid, s), res in sorted(self._pending.items(), key=lambda kv: kv[0][1]):
            if upto is not None and s >= upto:
                continue
            del self._pending[(iid, s)]
            if (iid, s) in self._manual:
                continue
            st = self.ist[iid]
            if st.box is None or st.box == GRADUATED:
                continue
            old = st.box
            if res == "pass":
                if old == 4:
                    cases = self.items[iid].cases if iid in self.items else {}
                    if cases and all(st.atoms.get(c) == "pass" for c in cases):
                        st.box = GRADUATED
                else:
                    st.box = old + 1
            elif res == "fail":
                st.box = max(0, old - 1)
            if st.box != old:
                st.history.append((None, s, old, st.box, f"core {res}, cold"))

    def _apply(self, ev):
        typ = ev.get("type")
        s = ev.get("session")
        historical = bool(ev.get("origin"))
        if isinstance(s, int) and s > self.session:
            self._settle(s)
            self.session = s
        if typ == "session":
            self.session_start[s] = ev.get("date")
            return
        if typ == "element":
            self.element = ev
            self.element_lex = []
            return
        iid, lid, date = ev.get("item"), ev.get("lex"), ev.get("date")
        if lid and typ in ("enrol", "attempt") and self.element is not None \
                and lid not in self.element_lex:
            self.element_lex.append(lid)

        if typ == "base":
            if iid:
                b = ev.get("box")
                self.ist[iid].box = GRADUATED if b == "graduated" else int(b)
            if lid:
                self.lst[lid].level = ev.get("level")
            return
        if typ == "enrol":
            if iid and self.ist[iid].box is None:
                self.ist[iid].box = 0
            if lid and self.lst[lid].level is None:
                self.lst[lid].level = ev.get("level", "familiar")
                self.lst[lid].needs_cold = True
            return
        if typ == "expansion" and iid:
            st = self.ist[iid]
            if st.box not in (None, 0):
                st.history.append((date, s, st.box, 0, "core expanded"))
            st.box = 0
            self._manual.add((iid, s))
            return
        if typ == "move" and iid:
            st = self.ist[iid]
            b = ev.get("box")
            new = GRADUATED if b == "graduated" else int(b)
            st.history.append((date, s, st.box, new, ev.get("note", "by hand")))
            st.box = new
            self._manual.add((iid, s))
            return
        if typ == "reviewed":
            if iid:
                self._touch(self.ist[iid], date)
            if lid:
                self._touch(self.lst[lid], date)
            return
        if typ != "attempt":
            return

        res = ev.get("result")
        cold = ev.get("cold") is True
        if iid:
            st = self.ist[iid]
            self._touch(st, date)
            if res == "void":
                return
            atom = ev.get("atom")
            if cold and atom:
                st.atoms[atom] = res
            if historical or not isinstance(s, int):
                return
            if cold:
                self.cold.append((s, "item", iid, atom))
                if atom == "core":
                    self._pending[(iid, s)] = res
            elif res == "fail":
                self.hot.append((s, "item", iid, atom, ev))
        if lid:
            st = self.lst[lid]
            self._touch(st, date)
            if res == "void" or st.level is None or historical or not isinstance(s, int):
                return
            if not cold:
                st.needs_cold = True
                if res == "fail":
                    self.hot.append((s, "lex", lid, None, ev))
                return
            st.needs_cold = False
            st.last_form = ev.get("form")
            self.cold.append((s, "lex", lid, None))
            if res == "fail":
                # one level down, never below familiar: a forgotten solid word
                # must come back into review
                st.open_fail = True
                if st.level in ("known", "solid"):
                    st.level = LEVELS[LEVELS.index(st.level) - 1]
                return
            st.open_fail = False
            if ev.get("form") in RECOGNITION_FORMS:
                if st.level == "new":
                    st.level = "familiar"
                return
            # production: one level per cold pass; solid needs a second context
            if st.level == "known":
                if st.prod_sessions and st.prod_sessions[-1] == s:
                    return
                st.level = "solid"
            elif st.level in ("new", "familiar"):
                st.level = LEVELS[LEVELS.index(st.level) + 1]
            st.prod_sessions.append(s)

    @staticmethod
    def _touch(st, date):
        if date and (st.last is None or date > st.last):
            st.last = date

    def open_hot(self, session=None):
        """Hot failures of a session not cleared by a later cold pass."""
        session = self.session if session is None else session
        out = []
        for (s, kind, ident, atom, ev) in self.hot:
            if s != session:
                continue
            cleared = any(cs == s and ck == kind and ci == ident and (kind == "lex" or ca == atom)
                          for (cs, ck, ci, ca) in self.cold)
            if not cleared:
                out.append((kind, ident, atom, ev))
        return out


def replay():
    items, p1 = load_items()
    lex, p2 = load_lexicon()
    events, p3 = load_events()
    return items, lex, events, Replay(items, lex, events), p1 + p2 + p3


# --------------------------------------------------------------------------
# the item draw (docs/system.md)

def draw(items, rp, n=6):
    pool = [it for it in items.values() if it.draw
            and rp.ist[it.id].box is not None and rp.ist[it.id].box != GRADUATED]
    key = lambda it: (rp.ist[it.id].box, rp.ist[it.id].last or "0000-00-00", it.title)
    order = sorted(pool, key=key)
    if not order:
        return []
    boxes = sorted({rp.ist[it.id].box for it in order})
    oldest = {b: next(it for it in order if rp.ist[it.id].box == b) for b in boxes}
    picks = [oldest[boxes[-1]]]                       # always one from the highest box
    every_box = [oldest[b] for b in boxes[:-1]]       # every box once, lowest priority
    rest = [it for it in order if it not in picks]
    chosen = rest[: max(0, n - len(picks))]           # lowest box first, oldest first
    for m in every_box:
        if m in chosen:
            continue
        if len(picks) + len(chosen) < n:
            chosen.append(m)
            continue
        count = defaultdict(int)
        for it in chosen:
            count[rp.ist[it.id].box] += 1
        for i in range(len(chosen) - 1, -1, -1):
            if count[rp.ist[chosen[i].id].box] > 1:
                chosen[i] = m
                break
    return sorted(picks + chosen, key=key)


# --------------------------------------------------------------------------
# vocabulary: element run, first cold check, topic rotation, open failures

def bare_lemma(lemma: str) -> str:
    arts = [re.escape(a) for a in CFG.get("articles") or []]
    if arts:
        lemma = re.sub(r"^(" + "|".join(arts) + r") ", "", lemma.lower(), flags=re.I)
    return lemma.lower().strip()


def gloss_words(gloss: str) -> set:
    stop = set(CFG.get("gloss_stopwords") or [])
    return {w for w in re.findall(r"\w+", gloss.lower()) if w not in stop}


def same_term(a, b) -> bool:
    """Same word under another article: same bare lemma and a shared gloss word
    (Spanish el café / café share the lemma, not the meaning: coffee / brown)."""
    return bare_lemma(a.lemma) == bare_lemma(b.lemma) and bool(
        gloss_words(a.gloss) & gloss_words(b.gloss))


def next_form(st) -> str:
    """The kind of exercise a term needs next. The tutor picks the exercise."""
    if st.open_fail:
        return "translate"
    if st.level == "new":
        return "read"
    if st.level == "familiar":
        return "translate"
    return "write"


def contrasts(lex):
    """Terms a contrast line in notes/lexicon sets against each other: a line
    naming two to four lexicon words. More is a list, not a contrast."""
    pats = {}
    for lx in lex.values():
        base = bare_lemma(lx.lemma)
        if len(base) > 2:
            pats.setdefault(base, re.compile(r"(?<!\w)" + re.escape(base) + r"(?!\w)", re.I))
    out = set()
    for p in LEXNOTES.glob("*.md") if LEXNOTES.exists() else []:
        for line in p.read_text(encoding="utf-8").splitlines():
            if not line.startswith("- [contrast]"):
                continue
            hit = {b for b, rx in pats.items() if rx.search(line)}
            if 2 <= len(hit) <= 4:
                out |= hit
    return out


def topics(lex, rp):
    """topic -> [terms still to attend, last date any term was touched]."""
    out = defaultdict(lambda: [[], None])
    for lx in lex.values():
        st = rp.lst[lx.id]
        rec = out[lx.topic or "(no topic)"]
        if st.level not in (None, "solid"):
            rec[0].append(lx)
        if st.last and (rec[1] is None or st.last > rec[1]):
            rec[1] = st.last
    return out


def next_topic(lex, rp):
    cands = [(date or "0000-00-00", t) for t, (active, date) in topics(lex, rp).items() if active]
    return min(cands)[1] if cands else None


def element_words(lex, rp):
    own = [lex[i] for i in rp.element_lex if i in lex]
    tset, ids = {lx.topic for lx in own}, {lx.id for lx in own}
    related = [lx for lx in lex.values() if lx.topic in tset and lx.id not in ids
               and rp.lst[lx.id].level not in (None, "solid")]
    return own, related


def waiting_cold(lex, rp):
    return [lx for lx in lex.values() if rp.lst[lx.id].needs_cold
            and rp.lst[lx.id].level != "solid"]


def open_fails(lex, rp):
    return [lx for lx in lex.values() if rp.lst[lx.id].open_fail]


def lex_line(lx, rp, pairs=frozenset()):
    st = rp.lst[lx.id]
    tags = (["OPEN FAIL"] if st.open_fail else []) + \
           (["contrast"] if bare_lemma(lx.lemma) in pairs else [])
    tail = f"  [{', '.join(tags)}]" if tags else ""
    return f"  {st.level or '?':<8} {lx.lemma} · {lx.gloss}  → {next_form(st)}  ({lx.id}){tail}"


# --------------------------------------------------------------------------
# generated views

def render_deck(items, rp) -> str:
    lines = ["# Deck", "", "> Generated by `tools/ll.py state`. Do not edit: it is rewritten.", ""]
    by_box, none = defaultdict(list), []
    for it in items.values():
        b = rp.ist[it.id].box
        (none if b is None else by_box[b]).append(it)
    for b in list(range(5)) + [GRADUATED]:
        group = sorted(by_box.get(b, []), key=lambda it: (rp.ist[it.id].last or "0000", it.title))
        lines += [f"## {box_name(b)} ({len(group)})", ""]
        for it in group:
            st = rp.ist[it.id]
            extra = []
            fails = sorted(a for a, r in st.atoms.items() if r == "fail")
            if fails:
                extra.append("open fails: " + ", ".join(fails))
            if not it.draw:
                extra.append("out of the draw")
            tail = f" — {'; '.join(extra)}" if extra else ""
            lines.append(f"- [[{it.title}]] · {st.last or 'never'}{tail}")
        lines.append("")
    if none:
        lines += ["## No state (needs a `base` or `enrol` event)", ""]
        lines += [f"- [[{it.title}]]" for it in sorted(none, key=lambda i: i.title)] + [""]
    return "\n".join(lines).rstrip() + "\n"


def render_lexicon(lex, rp) -> str:
    lines = ["# Lexicon — state", "",
             "> Generated by `tools/ll.py state`. Do not edit: it is rewritten.",
             "> Terms live in `data/lexicon/ch-NN.tsv`; contrasts and quiz notes in `notes/lexicon/`.", ""]
    chs = sorted({lx.ch for lx in lex.values()})
    lines += ["| Ch | new | familiar | known | solid | total |", "|---|---|---|---|---|---|"]
    for ch in chs:
        cnt = defaultdict(int)
        for lx in lex.values():
            if lx.ch == ch:
                cnt[rp.lst[lx.id].level] += 1
        lines.append(f"| {ch} | " + " | ".join(str(cnt[l]) for l in LEVELS) + f" | {sum(cnt.values())} |")
    lines += ["", "## By topic", "", "| Topic | to attend | last touched |", "|---|---|---|"]
    for t, (active, date) in sorted(topics(lex, rp).items(), key=lambda kv: (kv[1][1] or "0000", kv[0])):
        lines.append(f"| {t} | {len(active)} | {date or 'never'} |")
    lines.append("")
    for ch in chs:
        lines += [f"## Chapter {ch}", ""]
        terms = sorted((lx for lx in lex.values() if lx.ch == ch),
                       key=lambda lx: (LEVELS.index(rp.lst[lx.id].level)
                                       if rp.lst[lx.id].level in LEVELS else 9, lx.lemma))
        for lx in terms:
            st = rp.lst[lx.id]
            gloss = f" · {lx.gloss}" if lx.gloss else ""
            flag = " · open fail" if st.open_fail else ""
            lines.append(f"- `{st.level or '?'}` {lx.lemma}{gloss}{flag}")
        lines.append("")
    return "\n".join(lines).rstrip() + "\n"


def views(items, lex, rp) -> dict:
    return {STATE / "deck.md": render_deck(items, rp), STATE / "lexicon.md": render_lexicon(lex, rp)}


# --------------------------------------------------------------------------
# check

def md_files(dirs):
    for d in dirs:
        base = ROOT / d
        if base.exists():
            yield from sorted(base.rglob("*.md"))
    yield from sorted(ROOT.glob("*.md"))


def link_targets():
    targets = set()
    for p in list(md_files(LIVE_DIRS)) + list(md_files(ARCHIVE_DIRS)):
        targets.add(p.stem)
        fm, _ = parse_frontmatter(p.read_text(encoding="utf-8"))
        if fm.get("title"):
            targets.add(fm["title"])
        for a in fm.get("aliases") or []:
            targets.add(a)
    return targets


def check(items, lex, events, rp, load_problems):
    warn = list(load_problems)
    titles = {}
    for it in items.values():
        if not it.title:
            warn.append(f"{rel(it.path)}: no `title`")
        if it.title in titles:
            warn.append(f"duplicate title `{it.title}`: {rel(it.path)}, {rel(titles[it.title])}")
        titles[it.title] = it.path
        if not it.kind:
            warn.append(f"{rel(it.path)}: no `kind`")
        if not it.core:
            warn.append(f"{rel(it.path)}: empty `## Core` — the item can't be judged")
        if not it.cases:
            warn.append(f"{rel(it.path)}: no `## Cases` with ids (`- c1 · …`)")

    by_lemma = defaultdict(list)
    for lx in lex.values():
        by_lemma[bare_lemma(lx.lemma)].append(lx)
        if not lx.topic:
            warn.append(f"ch-{lx.ch:02d}.tsv:{lx.lineno}: `{lx.id}` has no topic")
    for group in by_lemma.values():
        for i, a in enumerate(group):
            for b in group[i + 1:]:
                if same_term(a, b) or a.lemma.lower() == b.lemma.lower():
                    warn.append(f"`{a.lemma}` (ch. {a.ch}) and `{b.lemma}` (ch. {b.ch}) are "
                                f"the same term — one term, one chapter")

    for ev in events:
        where = f"events.jsonl:{ev['_n']}"
        typ = ev.get("type")
        if typ not in EVENT_TYPES:
            warn.append(f"{where}: unknown type `{typ}`")
            continue
        d = ev.get("date")
        if d is not None and not DATE_RE.fullmatch(str(d)):
            warn.append(f"{where}: bad date `{d}`")
        if not ev.get("origin") and "session" not in ev:
            warn.append(f"{where}: no `session`")
        iid, lid = ev.get("item"), ev.get("lex")
        if typ in ("base", "enrol", "attempt", "reviewed", "expansion", "move") and not (iid or lid):
            warn.append(f"{where}: neither `item` nor `lex`")
        if iid and iid not in items:
            warn.append(f"{where}: unknown item `{iid}`")
        if lid and lid not in lex:
            warn.append(f"{where}: unknown lexeme `{lid}`")
        if typ == "attempt":
            if ev.get("result") not in RESULTS:
                warn.append(f"{where}: `result` must be one of {sorted(RESULTS)}")
            if "cold" not in ev and not ev.get("origin"):
                warn.append(f"{where}: `cold` missing (true/false)")
            a = ev.get("atom")
            if iid in items and a and a != "core" and a not in items[iid].cases:
                warn.append(f"{where}: item `{iid}` has no atom `{a}`")
        if typ == "base":
            if lid and ev.get("level") not in LEVELS:
                warn.append(f"{where}: bad level `{ev.get('level')}`")
            if ev.get("placement"):
                if iid and isinstance(ev.get("box"), int) and ev["box"] > PLACEMENT_MAX_BOX:
                    warn.append(f"{where}: placement above {box_name(PLACEMENT_MAX_BOX)}")
                if lid and ev.get("level") == "solid":
                    warn.append(f"{where}: placement at `solid` — solid is earned")

    for it in items.values():
        if rp.ist[it.id].box is None:
            warn.append(f"{rel(it.path)}: no box — needs a `base` or `enrol` event")
    for lx in lex.values():
        if rp.lst[lx.id].level is None:
            warn.append(f"ch-{lx.ch:02d}.tsv:{lx.lineno}: `{lx.id}` has no level — needs `base` or `enrol`")

    targets = link_targets()
    for p in md_files(LIVE_DIRS):
        if p.parent == STATE:
            continue
        text = p.read_text(encoding="utf-8")
        text = re.sub(r"```.*?```", "", text, flags=re.S)   # code is not a link
        text = re.sub(r"`[^`\n]*`", "", text)
        for m in WIKILINK_RE.finditer(text):
            target = m.group(1).split("|")[0].split("#")[0].strip()
            if target and target not in targets:
                warn.append(f"{rel(p)}: broken link [[{target}]]")
    for it in items.values():
        for s in it.sources:
            if s not in targets:
                warn.append(f"{rel(it.path)}: source `{s}` doesn't resolve")

    if items or lex:
        for path, content in views(items, lex, rp).items():
            if not path.exists() or path.read_text(encoding="utf-8") != content:
                warn.append(f"{rel(path)} is stale — run `tools/ll.py state`")
    return warn


# --------------------------------------------------------------------------
# GitHub (through curl, which a Claude session's proxy authenticates)

def repo_slug() -> str:
    url = subprocess.run(["git", "-C", str(ROOT), "remote", "get-url", "origin"],
                         capture_output=True, text=True).stdout.strip()
    m = re.search(r"github\.com[:/]([^/]+/[^/]+?)(?:\.git)?$", url)
    if not m:
        raise RuntimeError(f"origin is not a GitHub repo: {url!r}")
    return m.group(1)


def gh(method: str, path: str, data=None):
    url = path if path.startswith("http") else f"https://api.github.com{path}"
    cmd = ["curl", "-sS", "-X", method, "-H", "Accept: application/vnd.github+json",
           "-w", "\n%{http_code}", url]
    if data is not None:
        cmd += ["-H", "Content-Type: application/json", "--data-binary", "@-"]
    r = subprocess.run(cmd, input=json.dumps(data) if data is not None else None,
                       capture_output=True, text=True)
    if r.returncode != 0:
        raise RuntimeError(f"curl failed: {r.stderr.strip()}")
    body, _, code = r.stdout.rpartition("\n")
    if int(code) >= 400:
        raise RuntimeError(f"GitHub {method} {path} → {code}: {body[:300]}")
    return json.loads(body) if body.strip() else None


def gh_all(path: str):
    out, page = [], 1
    sep = "&" if "?" in path else "?"
    while True:
        chunk = gh("GET", f"{path}{sep}per_page=100&page={page}")
        out += chunk
        if len(chunk) < 100:
            return out
        page += 1


def open_issues():
    return [i for i in gh_all(f"/repos/{repo_slug()}/issues?state=open") if "pull_request" not in i]


def labels_of(issue):
    return {l["name"] for l in issue.get("labels", [])}


def milestone_num(issue):
    mm = re.match(r"M(\d+)", (issue.get("milestone") or {}).get("title", ""))
    return int(mm.group(1)) if mm else 999


def modules() -> dict:
    """Module number -> (chapters, topic, readings), from the table in course/plan.md."""
    out = {}
    if not PLAN.exists():
        return out
    for m in re.finditer(r"^\| M(\d+) \| (\d+)(?:–(\d+))? \| (.*?) \| (.*?) \|$",
                         PLAN.read_text(encoding="utf-8"), re.M):
        a = int(m.group(2))
        out[int(m.group(1))] = (list(range(a, int(m.group(3) or a) + 1)), m.group(4), m.group(5))
    return out


def module_items(items, n):
    pref = f"M{n} "
    return [it for it in items.values() if any(s.startswith(pref) for s in it.sources)]


# --------------------------------------------------------------------------
# commands

def current_session(events):
    s = [e.get("session") for e in events if e.get("type") == "session"]
    return max(s) if s else 0


def append_events(evs):
    EVENTS.parent.mkdir(parents=True, exist_ok=True)
    with EVENTS.open("a", encoding="utf-8") as fh:
        for ev in evs:
            fh.write(json.dumps(ev, ensure_ascii=False, separators=(", ", ": ")) + "\n")


def need_setup():
    if not LANGUAGE.exists():
        sys.exit("No LANGUAGE.md: this is a fresh copy of the template. "
                 "Run onboarding first (docs/onboarding.md).")


def cmd_init(args):
    if LANGUAGE.exists():
        sys.exit("LANGUAGE.md exists: this course is already set up.")
    cfg = {"language": args.language, "variety": args.variety or "",
           "teaching_language": args.teaching, "timezone": args.timezone,
           "template": args.template, "articles": args.articles.split(",") if args.articles else [],
           "gloss_stopwords": config()["gloss_stopwords"]}
    CONFIG.write_text(json.dumps(cfg, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    for d in (NOTES, LEXNOTES, LEXICON, STATE, COURSE, ROOT / "texts"):
        d.mkdir(parents=True, exist_ok=True)
    EVENTS.touch()
    skeleton = (ROOT / "docs" / "LANGUAGE.template.md").read_text(encoding="utf-8")
    for k, v in {"LANGUAGE": args.language, "VARIETY": args.variety or "—",
                 "TEACHING": args.teaching}.items():
        skeleton = skeleton.replace("{{" + k + "}}", v)
    LANGUAGE.write_text(skeleton, encoding="utf-8")
    if not PLAN.exists():
        PLAN.write_text("---\ntitle: plan\n---\n\n# Course plan\n\nSource: \n\n"
                        "The engine reads the table below (column Ch). Keep its shape.\n\n"
                        "| Mod | Ch | Topic | Readings / hub |\n|---|---|---|---|\n", encoding="utf-8")
    append_events([{"date": today(), "session": 1, "type": "session"}])
    print(f"initialised a {args.language} course. Next: fill LANGUAGE.md and course/plan.md "
          f"(docs/onboarding.md), then `ll.py setup-github`.")


def cmd_update(args):
    """Take engine, docs and prompt from the template. Never learner data."""
    url = f"https://github.com/{CFG['template']}"
    r = subprocess.run(["git", "-C", str(ROOT), "fetch", "--depth", "1", url, args.ref],
                       capture_output=True, text=True)
    if r.returncode != 0:
        sys.exit(f"fetch failed: {r.stderr.strip()} — attach {CFG['template']} to the chat (read access)")
    present = [p for p in ENGINE_PATHS if subprocess.run(
        ["git", "-C", str(ROOT), "cat-file", "-e", f"FETCH_HEAD:{p}"],
        capture_output=True).returncode == 0]
    # what differs between the working tree and the template, before replacing it
    changed = subprocess.run(["git", "-C", str(ROOT), "diff", "--name-status", "FETCH_HEAD", "--",
                              *present], capture_output=True, text=True).stdout.strip()
    subprocess.run(["git", "-C", str(ROOT), "checkout", "FETCH_HEAD", "--", *present], check=True)
    if not changed:
        print("already up to date")
        return
    print("replaced from the template (local changes to these files are gone; git has them):")
    print(changed)
    print("Review, run `tools/test_ll.py` and `ll.py check`, then commit "
          "(`Update engine from template`).")


def cmd_state(args):
    items, lex, events, rp, _ = replay()
    STATE.mkdir(exist_ok=True)
    for path, content in views(items, lex, rp).items():
        path.write_text(content, encoding="utf-8")
    print("state/ regenerated")


def cmd_check(args):
    items, lex, events, rp, probs = replay()
    warn = check(items, lex, events, rp, probs)
    if not LANGUAGE.exists():
        print("template copy (no LANGUAGE.md): engine-only checks; run onboarding to start a course")
    print(f"check: {len(warn)} warning(s)" if warn else "check: clean")
    for w in warn:
        print("  ⚠", w)
    if args.strict and warn:
        sys.exit(1)


def cmd_draw(args):
    items, lex, events, rp, _ = replay()
    print(f"Draw — session {rp.session}, {args.n} items")
    for it in draw(items, rp, args.n):
        st = rp.ist[it.id]
        print(f"\n[{box_name(st.box)}] {it.title}  (id {it.id}, last {st.last or 'never'})")
        print(f"  core: {it.core.replace(chr(10), ' ')}")
        if st.atoms.get("core") == "fail":
            print("  ! core failed cold last time")
        for a in [a for a, r in st.atoms.items() if r == "fail" and a != "core"]:
            print(f"  open fail {a}: {it.cases.get(a, '?')}")
        untested = [c for c in it.cases if c not in st.atoms]
        if untested:
            print(f"  untested: {', '.join(untested)}")


def cmd_session(args):
    events, _ = load_events()
    s = current_session(events) + 1
    append_events([{"date": today(), "session": s, "type": "session"}])
    print(f"session {s} opened ({today()})")


def cmd_ev(args):
    """Append events. Missing `date` and `session` are filled in."""
    items, lex, events, rp, _ = replay()
    s = current_session(events)
    raw = (sys.stdin.read() if args.json == "-" else args.json).strip()
    objs = json.loads(raw) if raw.startswith("[") else [json.loads(l) for l in raw.splitlines() if l.strip()]
    out, errors = [], []
    for ev in objs:
        ev.setdefault("date", today())
        ev.setdefault("session", s)
        if ev.get("type") not in EVENT_TYPES:
            errors.append(f"unknown type in {ev}")
        if ev.get("item") and ev["item"] not in items:
            errors.append(f"unknown item `{ev['item']}`")
        if ev.get("lex") and ev["lex"] not in lex:
            errors.append(f"unknown lexeme `{ev['lex']}`")
        if ev.get("type") == "attempt":
            if ev.get("result") not in RESULTS:
                errors.append(f"bad result in {ev}")
            if not isinstance(ev.get("cold"), bool):
                errors.append(f"`cold` must be true/false in {ev}")
            a = ev.get("atom")
            if ev.get("item") in items and a and a != "core" and a not in items[ev["item"]].cases:
                errors.append(f"item `{ev['item']}` has no atom `{a}`")
        ordered = {k: ev[k] for k in ("date", "session", "type", "item", "lex") if k in ev}
        ordered.update({k: v for k, v in ev.items() if k not in ordered})
        out.append(ordered)
    if errors:
        print("nothing written:")
        for e in errors:
            print("  ✗", e)
        sys.exit(1)
    append_events(out)
    print(f"{len(out)} event(s) appended to session {s}")


def _new_lexeme(lex, args):
    if not (args.ch and args.lemma and args.topic):
        sys.exit("lex needs --ch, --lemma, --topic (and --gloss)")
    new = Lexeme(args.ch, {"lemma": args.lemma, "gloss": args.gloss}, 0)
    dup = [lx for lx in lex.values() if same_term(lx, new) or lx.lemma.lower() == args.lemma.lower()]
    if dup and not args.homonym:
        sys.exit(f"`{args.lemma}` already lives in ch. {dup[0].ch} as `{dup[0].lemma}` ({dup[0].id}) "
                 f"— one term, one chapter. A different word with the same form: --homonym")
    known = {lx.topic for lx in lex.values()}
    if args.topic not in known:
        print(f"note: new topic `{args.topic}`")
    lid = slug(args.lemma)
    if lid in lex:
        lid = f"{lid}-ch{args.ch}"
    path = LEXICON / f"ch-{args.ch:02d}.tsv"
    LEXICON.mkdir(parents=True, exist_ok=True)
    if not path.exists():
        path.write_text("\t".join(LEX_COLUMNS) + "\n", encoding="utf-8")
    clean = lambda v: (v or "").replace("\t", " ").replace("\n", " ")
    with path.open("a", encoding="utf-8") as fh:
        fh.write("\t".join(clean(v) for v in (lid, args.lemma, args.gloss, args.group,
                                               args.topic, args.note)) + "\n")
    return lid


def cmd_enrol(args):
    """Enrol a new item (its note must exist in notes/) or a new lexeme."""
    items, lex, events, rp, _ = replay()
    s = current_session(events)
    if args.kind == "item":
        if args.id not in items:
            sys.exit(f"no notes/*.md with `id: {args.id}` — write the note first")
        if rp.ist[args.id].box is not None:
            sys.exit(f"`{args.id}` is already enrolled ({box_name(rp.ist[args.id].box)})")
        append_events([{"date": today(), "session": s, "type": "enrol", "item": args.id}])
        print(f"item {args.id} enrolled in box-0")
        return
    lid = _new_lexeme(lex, args)
    append_events([{"date": today(), "session": s, "type": "enrol", "lex": lid, "level": args.level}])
    print(f"lexeme {lid} enrolled in ch. {args.ch} as {args.level}")


def cmd_place(args):
    """Placement: the learner already knows this. Seats an item at most at
    box-3 and a term at most at `known` — everything above is earned."""
    items, lex, events, rp, _ = replay()
    s = current_session(events)
    if args.kind == "item":
        if args.id not in items:
            sys.exit(f"no notes/*.md with `id: {args.id}`")
        if args.box > PLACEMENT_MAX_BOX:
            sys.exit(f"placement seats at most at {box_name(PLACEMENT_MAX_BOX)}; above that is earned")
        ev = {"date": today(), "session": s, "type": "base", "item": args.id, "box": args.box,
              "placement": True, "note": args.note}
    else:
        if args.level == "solid":
            sys.exit("placement seats a term at most at `known`; `solid` is earned")
        if args.id and args.id in lex:
            lid = args.id
        else:
            lid = _new_lexeme(lex, args)
        ev = {"date": today(), "session": s, "type": "base", "lex": lid, "level": args.level,
              "placement": True, "note": args.note}
    append_events([ev])
    print(f"placed {ev.get('item') or ev.get('lex')}")


def cmd_element(args):
    events, _ = load_events()
    ev = {"date": today(), "session": current_session(events), "type": "element"}
    if args.issue.isdigit():
        ev["issue"] = int(args.issue)
        try:
            ev["segment"] = gh("GET", f"/repos/{repo_slug()}/issues/{args.issue}")["title"]
        except Exception:
            pass
    else:
        ev["segment"] = args.issue
    append_events([ev])
    print(f"element open: {ev.get('segment', '')} (#{ev.get('issue', '-')})")


def cmd_vocab(args):
    items, lex, events, rp, _ = replay()
    pairs = contrasts(lex)
    if args.mode == "element":
        if rp.element is None:
            sys.exit("no element open — `ll.py element <issue>` at its start")
        own, related = element_words(lex, rp)
        el = rp.element
        print(f"Element: {el.get('segment', '')} (#{el.get('issue', '-')}) since {el.get('date')}")
        print(f"\nIts words ({len(own)}) — planned and the ones that came up:")
        for lx in sorted(own, key=lambda lx: (lx.topic, lx.lemma)):
            print(lex_line(lx, rp, pairs))
        by_topic = defaultdict(list)
        for lx in related:
            by_topic[lx.topic].append(lx)
        print(f"\nRelated, at your discretion ({len(related)}):")
        for t in sorted(by_topic):
            print(f" {t}:")
            for lx in sorted(by_topic[t], key=lambda lx: (rp.lst[lx.id].level != "new",
                                                          rp.lst[lx.id].last or "", lx.lemma)):
                print(lex_line(lx, rp, pairs))
        print("\nThe run is hot: it consolidates and catches gaps; levels move at the next cold check.")
        return
    if args.mode == "topic":
        name = " ".join(args.name) or next_topic(lex, rp)
        tt = topics(lex, rp)
        if name not in tt:
            print("topics (oldest first):")
            for t, (active, date) in sorted(tt.items(), key=lambda kv: (kv[1][1] or "0", kv[0])):
                print(f"  {date or 'never':<10} {len(active):>3}  {t}")
            return
        active, date = tt[name]
        print(f"Topic: {name} — {len(active)} to attend, last touched {date or 'never'}")
        for lx in sorted(active, key=lambda lx: (not rp.lst[lx.id].open_fail,
                                                 LEVELS.index(rp.lst[lx.id].level), lx.lemma)):
            print(lex_line(lx, rp, pairs))
        return
    if args.mode == "fails":
        for lx in sorted(open_fails(lex, rp), key=lambda lx: (lx.topic, lx.lemma)):
            print(lex_line(lx, rp, pairs))
        return
    fails, waiting, topic = open_fails(lex, rp), waiting_cold(lex, rp), next_topic(lex, rp)
    print(f"Open fails ({len(fails)}) — first, from any chapter:")
    for lx in sorted(fails, key=lambda lx: (lx.topic, lx.lemma)):
        print(lex_line(lx, rp, pairs))
    print(f"\nFirst cold check ({len(waiting)}) — taught or met hot since their last cold test:")
    for lx in sorted(waiting, key=lambda lx: (lx.topic, lx.lemma)):
        print(lex_line(lx, rp, pairs))
    if topic:
        print(f"\nToday's topic: {topic} ({len(topics(lex, rp)[topic][0])}) — "
              f"`ll.py vocab topic` lists it; another: `ll.py vocab topic <name>`")


def cmd_show(args):
    items, lex, events, rp, _ = replay()
    ident = args.id
    if ident in items:
        it, st = items[ident], rp.ist[ident]
        print(f"{it.title} — {box_name(st.box) if st.box is not None else '?'}, last {st.last or 'never'}")
        print(f"core: {it.core}")
        for c, txt in it.cases.items():
            print(f"  {c} [{st.atoms.get(c, '—')}] {txt}")
        for e in events:
            if e.get("item") == ident:
                print("  ev", {k: v for k, v in e.items() if k != "_n"})
    elif ident in lex:
        lx, st = lex[ident], rp.lst[ident]
        print(f"{lx.lemma} · {lx.gloss} — ch {lx.ch}, topic {lx.topic or '?'}, {st.level}, "
              f"last {st.last}, next form: {next_form(st)}")
        for e in events:
            if e.get("lex") == ident:
                print("  ev", {k: v for k, v in e.items() if k != "_n"})
    else:
        hits = [i for i in list(items) + list(lex) if args.id in i]
        print("no such id. close:", ", ".join(hits[:20]) or "none")


def cmd_briefing(args):
    need_setup()
    items, lex, events, rp, probs = replay()
    print(f"# Briefing — {today()} · current session: {rp.session}")
    print(f"(session {rp.session} opened {rp.session_start.get(rp.session, '?')}; "
          f"`ll.py session` opens the next)")
    try:
        issues = open_issues()
    except Exception as e:
        issues = None
        print(f"\n(GitHub unreachable: {e})")
    if issues is not None:
        teach = sorted((i for i in issues if "teach" in labels_of(i)),
                       key=lambda i: (milestone_num(i), i["number"]))
        print("\n## Position")
        if teach:
            print(f"Next segment: #{teach[0]['number']} {teach[0]['title']}")
            for i in teach[1:4]:
                print(f"  then #{i['number']} {i['title']}")
        else:
            print("No open teach issue: build the next module (`build` issues) or finish onboarding.")
        for label, name in (("owed", "Owed work"), ("weakness", "Open weaknesses"),
                            ("build", "To build (next)")):
            grp = sorted((i for i in issues if label in labels_of(i)),
                         key=lambda i: (milestone_num(i), i["number"]))
            if label == "build":
                grp = grp[:3]
            print(f"\n## {name} ({len(grp)})")
            for i in grp:
                print(f"- #{i['number']} {i['title']}")
    print("\n## Draw")
    for it in draw(items, rp, args.n):
        st = rp.ist[it.id]
        print(f"- [{box_name(st.box)}] {it.title} ({it.id}) · {st.last or 'never'}")
    print("\n## Vocabulary")
    print(f"Open fails: {len(open_fails(lex, rp))} · first cold check: {len(waiting_cold(lex, rp))} · "
          f"oldest topic: {next_topic(lex, rp)} (`ll.py vocab`)")
    if rp.element is not None:
        print(f"Open element: {rp.element.get('segment', '')} — {len(rp.element_lex)} word(s) "
              f"(`ll.py vocab element`)")
    hot = rp.open_hot()
    if hot:
        print(f"\n## Hot queue not cleared (session {rp.session})")
        for kind, ident, atom, ev in hot:
            print(f"- {kind} {ident} {atom or ''}: {ev.get('said', '')} → {ev.get('correct', '')}")
    warn = check(items, lex, events, rp, probs)
    print(f"\n## Check: {len(warn)} warning(s)")
    for w in warn[:15]:
        print("  ⚠", w)
    if len(warn) > 15:
        print(f"  … and {len(warn) - 15} more (`ll.py check`)")
    log = subprocess.run(["git", "-C", str(ROOT), "log", "-8", "--format=%h %ad %s", "--date=short"],
                         capture_output=True, text=True).stdout
    print("\n## Recent commits\n" + log)


def cmd_close(args):
    items, lex, events, rp, probs = replay()
    cmd_state(args)
    hot = rp.open_hot()
    print(f"\nClosing session {rp.session}")
    if not hot:
        print("Hot queue: empty.")
    for kind, ident, atom, ev in hot:
        title = items[ident].title if kind == "item" and ident in items else \
            lex[ident].lemma if ident in lex else ident
        print(f"- Not cleared cold: {title}{' ' + atom if atom else ''} "
              f"({ev.get('said', '')} → {ev.get('correct', '')})")
        if args.issues:
            body = (f"Hot failure in session {rp.session}, not recovered cold before the close.\n\n"
                    f"- {kind}: `{ident}`{' · atom ' + atom if atom else ''}\n"
                    f"- said: {ev.get('said', '')}\n- correct: {ev.get('correct', '')}\n"
                    f"- note: {ev.get('note', '')}\n\nCloses with the cold test.")
            r = gh("POST", f"/repos/{repo_slug()}/issues",
                   {"title": f"Cold test: {title}", "body": body, "labels": ["owed"]})
            print(f"  → issue #{r['number']}")
    warn = check(items, lex, events, rp, probs)
    print(f"\ncheck: {len(warn)} warning(s)")
    print(f"\nNext: commit with the trailer `Session: {rp.session}`, then push.")


def cmd_gate(args):
    """The module gate (docs/system.md). Never blocks; reports what is missing."""
    items, lex, events, rp, _ = replay()
    n = int(args.module.upper().lstrip("M"))
    mods = modules()
    if n not in mods:
        sys.exit(f"M{n} is not in course/plan.md")
    chapters = mods[n][0]
    missing = []
    its = module_items(items, n)
    low = [it for it in its if (rp.ist[it.id].box or 0) < 2]
    print(f"Gate M{n} (ch. {', '.join(map(str, chapters))})")
    print(f"\nItems: {len(its)}; below box-2: {len(low)}")
    for it in low:
        print(f"  {box_name(rp.ist[it.id].box or 0)}  {it.title}")
    if low:
        missing.append(f"{len(low)} item(s) below box-2")
    cnt = defaultdict(int)
    for lx in lex.values():
        if lx.ch in chapters:
            cnt[rp.lst[lx.id].level] += 1
    print("\nLexicon: " + ", ".join(f"{k} {cnt[k]}" for k in LEVELS))
    review = [e for e in events if e.get("type") == "closing_review"
              and str(e.get("module", "")).upper() == f"M{n}"]
    print(f"\nClosing review: {'done ' + review[-1].get('date', '') if review else 'no'}")
    if not review:
        missing.append("no closing review")
    try:
        mine = [i for i in open_issues() if milestone_num(i) == n]
        seg = [i for i in mine if "teach" in labels_of(i)]
        owed = [i for i in mine if "owed" in labels_of(i)]
        print(f"\nOpen segments: {len(seg)} · owed in the module: {len(owed)}")
        for i in seg + owed:
            print(f"  #{i['number']} {i['title']}")
        if seg:
            missing.append(f"{len(seg)} segment(s) open")
        if owed:
            missing.append(f"{len(owed)} owed item(s) open")
    except Exception as e:
        print(f"\n(GitHub unreachable, segments not checked: {e})")
    print("\n" + ("Gate: PASSES — close the milestone." if not missing
                  else "Gate: not yet — " + "; ".join(missing) + "."))


def cmd_setup_github(args):
    """Labels, one milestone per module of course/plan.md, one build issue each.
    Skips whatever already exists, so it is safe to run again."""
    need_setup()
    repo = repo_slug()
    have = {l["name"] for l in gh_all(f"/repos/{repo}/labels")}
    for name, (color, desc) in LABELS.items():
        if name not in have:
            gh("POST", f"/repos/{repo}/labels", {"name": name, "color": color, "description": desc})
    ms = {m["title"].split(" ")[0]: m["number"] for m in gh_all(f"/repos/{repo}/milestones?state=all")}
    titles = {i["title"] for i in gh_all(f"/repos/{repo}/issues?state=all")}
    for n, (chapters, topic, readings) in sorted(modules().items()):
        key = f"M{n}"
        if key not in ms:
            span = f"{chapters[0]}–{chapters[-1]}" if len(chapters) > 1 else str(chapters[0])
            ms[key] = gh("POST", f"/repos/{repo}/milestones",
                         {"title": f"{key} · Ch. {span}",
                          "description": f"{topic}. Readings: {readings}"})["number"]
        title = f"Build M{n}"
        if title not in titles and not (COURSE / key).exists():
            gh("POST", f"/repos/{repo}/issues",
               {"title": title, "labels": ["build"], "milestone": ms[key],
                "body": f"From the complete source of ch. {', '.join(map(str, chapters))}, on a branch "
                        f"`build/{key}`, with a pull request that closes this issue. docs/building.md."})
            print(f"opened: {title}")
    print("GitHub set up.")


def cmd_teach_issues(args):
    """One teach issue per segment of a built module, from its spine
    (the course/MN/ note with `spine: yes`): its numbered [[links]], in order."""
    repo = repo_slug()
    key = args.module.upper()
    folder = COURSE / key
    spine = next((p for p in folder.glob("*.md")
                  if parse_frontmatter(p.read_text(encoding="utf-8"))[0].get("spine")), None)
    if spine is None:
        sys.exit(f"no spine in {rel(folder)} (frontmatter `spine: yes`)")
    segs = []
    for line in spine.read_text(encoding="utf-8").splitlines():
        m = re.match(r"^(?:\d+\.|-) \[\[([^\]|]+)", line)
        if m and m.group(1).startswith(key + " ") and m.group(1) not in segs:
            segs.append(m.group(1))
    ms = {m["title"].split(" ")[0]: m["number"] for m in gh_all(f"/repos/{repo}/milestones?state=all")}
    titles = {i["title"] for i in gh_all(f"/repos/{repo}/issues?state=all")}
    for seg in segs:
        if seg in titles:
            continue
        gh("POST", f"/repos/{repo}/issues",
           {"title": seg, "labels": ["teach"], "milestone": ms.get(key),
            "body": f"Segment of [[{spine.stem}]]. Closed when the learner confirms nothing is "
                    f"missing (CLAUDE.md §4.8)."})
        print(f"opened: {seg}")


def cmd_gh(args):
    repo = repo_slug()
    if args.action == "list":
        q = f"/repos/{repo}/issues?state={args.state}" + (f"&labels={args.label}" if args.label else "")
        for i in gh_all(q):
            if "pull_request" in i:
                continue
            ms = (i.get("milestone") or {}).get("title", "")
            print(f"#{i['number']} [{','.join(sorted(labels_of(i)))}] {i['title']}{'  · ' + ms if ms else ''}")
    elif args.action == "show":
        i = gh("GET", f"/repos/{repo}/issues/{args.number}")
        print(f"#{i['number']} {i['title']} ({i['state']})\n\n{i.get('body') or ''}")
        for c in gh_all(f"/repos/{repo}/issues/{args.number}/comments"):
            print(f"\n--- {c['created_at'][:10]}\n{c['body']}")
    elif args.action == "new":
        data = {"title": args.title, "body": args.body or "",
                "labels": args.label.split(",") if args.label else []}
        if args.milestone:
            ms = {m["title"].split()[0]: m["number"] for m in gh_all(f"/repos/{repo}/milestones?state=all")}
            data["milestone"] = ms[args.milestone]
        r = gh("POST", f"/repos/{repo}/issues", data)
        print(f"#{r['number']} {r['html_url']}")
    elif args.action == "close":
        if args.body:
            gh("POST", f"/repos/{repo}/issues/{args.number}/comments", {"body": args.body})
        gh("PATCH", f"/repos/{repo}/issues/{args.number}", {"state": "closed", "state_reason": "completed"})
        print(f"#{args.number} closed")
    elif args.action == "comment":
        gh("POST", f"/repos/{repo}/issues/{args.number}/comments", {"body": args.body})
        print("ok")


def main(argv=None):
    ap = argparse.ArgumentParser(prog="ll", description=__doc__,
                                 formatter_class=argparse.RawDescriptionHelpFormatter)
    sub = ap.add_subparsers(dest="cmd", required=True)

    p = sub.add_parser("init", help="onboarding: set up a fresh copy of the template")
    p.add_argument("--language", required=True)
    p.add_argument("--variety", default="")
    p.add_argument("--teaching", default="English")
    p.add_argument("--timezone", default="UTC")
    p.add_argument("--template", default=DEFAULT_TEMPLATE)
    p.add_argument("--articles", default="", help="comma-separated, e.g. el,la,los,las,un,una")
    p.set_defaults(fn=cmd_init)

    p = sub.add_parser("update", help="take engine, docs and prompt from the template")
    p.add_argument("--ref", default="main")
    p.set_defaults(fn=cmd_update)

    p = sub.add_parser("setup-github", help="labels, milestones and build issues from course/plan.md")
    p.set_defaults(fn=cmd_setup_github)

    p = sub.add_parser("teach-issues", help="one teach issue per segment of a built module")
    p.add_argument("module")
    p.set_defaults(fn=cmd_teach_issues)

    p = sub.add_parser("briefing", help="session start: position, owed work, draw, vocabulary, checks")
    p.add_argument("-n", type=int, default=6)
    p.set_defaults(fn=cmd_briefing)

    p = sub.add_parser("session", help="open the next session")
    p.set_defaults(fn=cmd_session)

    p = sub.add_parser("draw", help="the item draw")
    p.add_argument("-n", type=int, default=6)
    p.set_defaults(fn=cmd_draw)

    p = sub.add_parser("vocab", help="vocabulary: session view, `element`, `topic [name]`, `fails`")
    p.add_argument("mode", nargs="?", default="session", choices=["session", "element", "topic", "fails"])
    p.add_argument("name", nargs="*")
    p.set_defaults(fn=cmd_vocab)

    p = sub.add_parser("element", help="mark the start of an element: `element <issue>`")
    p.add_argument("issue")
    p.set_defaults(fn=cmd_element)

    p = sub.add_parser("ev", help="append events (JSON object(s), or - for stdin)")
    p.add_argument("json")
    p.set_defaults(fn=cmd_ev)

    for name, fn, hlp in (("enrol", cmd_enrol, "enrol an item or a lexeme"),
                          ("place", cmd_place, "placement: the learner already knows this")):
        p = sub.add_parser(name, help=hlp)
        p.add_argument("kind", choices=["item", "lex"])
        p.add_argument("id", nargs="?")
        p.add_argument("--ch", type=int)
        p.add_argument("--lemma")
        p.add_argument("--gloss", default="")
        p.add_argument("--group", default="")
        p.add_argument("--topic")
        p.add_argument("--note", default="")
        p.add_argument("--homonym", action="store_true",
                       help="same form, different word (Spanish café: coffee / brown)")
        if name == "enrol":
            p.add_argument("--level", default="familiar", choices=["new", "familiar"])
        else:
            p.add_argument("--box", type=int, default=2)
            p.add_argument("--level", default="familiar", choices=["familiar", "known", "solid"])
        p.set_defaults(fn=fn)

    p = sub.add_parser("show", help="one item or lexeme with its evidence")
    p.add_argument("id")
    p.set_defaults(fn=cmd_show)

    p = sub.add_parser("state", help="regenerate state/")
    p.set_defaults(fn=cmd_state)

    p = sub.add_parser("check", help="warn about anything inconsistent")
    p.add_argument("--strict", action="store_true")
    p.set_defaults(fn=cmd_check)

    p = sub.add_parser("close", help="session close: views, hot queue, checks")
    p.add_argument("--issues", action="store_true", help="open an `owed` issue per uncleared hot failure")
    p.set_defaults(fn=cmd_close)

    p = sub.add_parser("gate", help="module gate, e.g. `gate M3`")
    p.add_argument("module")
    p.set_defaults(fn=cmd_gate)

    p = sub.add_parser("gh", help="GitHub issues")
    p.add_argument("action", choices=["list", "show", "new", "close", "comment"])
    p.add_argument("number", nargs="?", type=int)
    p.add_argument("--state", default="open")
    p.add_argument("--label")
    p.add_argument("--title")
    p.add_argument("--body")
    p.add_argument("--milestone", help="e.g. M6")
    p.set_defaults(fn=cmd_gh)

    args = ap.parse_args(argv)
    args.fn(args)


if __name__ == "__main__":
    main()
