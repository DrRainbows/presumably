#!/usr/bin/env python3
"""presumably - one ledger of shall / will / is statements, and the gaps between them.

Standard library only.      python presumably.py --help
How an agent operates it:   AGENTS.md

A ledger is a folder of append-only JSON Lines files, one file per book. Four line types:
  s  statement   who says what kind of thing (shall / will / is) about which subject
  l  link        one statement answers another (satisfies, verifies, fulfils, ...)
  d  decision    a person makes a line official, withdraws it, or accepts a contradiction
  v  seen        "I have seen that statement in this version" (used by diff)
Nothing is ever edited. A change is a new statement that supersedes the old one.
"""
import argparse
import datetime as dt
import hashlib
import json
import os
import re
import sys

NAME = "presumably"
KINDS = ("shall", "will", "is")
HOWS = ("satisfies", "verifies", "fulfils", "flows-from", "supersedes", "contradicts", "proposes")
DEFAULT_NEEDS = {"shall": ["satisfies", "verifies"], "will": ["fulfils"], "is": []}
SUBJECTS = ("thing", "activity", "actor", "account", "place", "source")
READERS = ("me", "team", "org", "public")
DECISIONS = ("official", "withdrawn", "accepted")
NOT_PEOPLE = ("agent:", "import:")
EPS = 1e-9


def die(msg):
    sys.stderr.write("%s: %s\n" % (NAME, msg))
    sys.exit(2)


# ---------------------------------------------------------------- time

def now():
    return dt.datetime.now().astimezone().replace(microsecond=0)


def from_iso(s):
    t = dt.datetime.fromisoformat(s)
    return t if t.tzinfo else t.astimezone()


def parse_time(s, end_of_day=False):
    """today, tomorrow, +3d, 2026-12-07, 2026-12-07T09:30"""
    n = now()
    low = s.strip().lower()
    if low == "now":
        return n
    if re.fullmatch(r"\d{1,2}:\d{2}", low):  # a time today
        h, m = low.split(":")
        return dt.datetime.combine(n.date(), dt.time(int(h), int(m))).astimezone()
    if low == "today":
        d = n.date()
    elif low == "tomorrow":
        d = n.date() + dt.timedelta(days=1)
    elif re.fullmatch(r"\+\d+d", low):
        d = n.date() + dt.timedelta(days=int(low[1:-1]))
    elif re.fullmatch(r"\d{4}-\d{2}-\d{2}", low):
        d = dt.date.fromisoformat(low)
    else:
        try:
            return from_iso(s.strip())
        except ValueError:
            die("cannot read time %r (use today, tomorrow, +3d, 2026-12-07 or 2026-12-07T09:30)" % s)
    return dt.datetime.combine(d, dt.time(23, 59, 59) if end_of_day else dt.time(0, 0)).astimezone()


def window(kind, day):
    d0 = dt.datetime.combine(day, dt.time(0, 0)).astimezone()
    if kind == "day":
        return d0, d0 + dt.timedelta(days=1)
    if kind == "week":
        s = d0 - dt.timedelta(days=day.weekday())
        return s, s + dt.timedelta(days=7)
    if kind == "month":
        s = d0.replace(day=1)
        return s, (s + dt.timedelta(days=32)).replace(day=1)
    s = d0.replace(month=1, day=1)
    return s, s.replace(year=s.year + 1)


def hm(mins):
    return "%dh %02dm" % (mins // 60, mins % 60)


# ---------------------------------------------------------------- ledger

def file_sha(path):
    h = hashlib.sha1()
    with open(path, "rb") as f:
        for chunk in iter(lambda: f.read(65536), b""):
            h.update(chunk)
    return h.hexdigest()[:12]


def content_hash(st):
    core = {k: st.get(k) for k in ("kind", "about", "text", "when", "needs")}
    return hashlib.sha1(json.dumps(core, sort_keys=True, ensure_ascii=False).encode("utf-8")).hexdigest()[:12]


class Ledger:
    def __init__(self, path):
        self.path = path
        self.cfg = {}
        self.lines = []
        self.by_id = {}
        cfgp = os.path.join(path, "config.json")
        if os.path.exists(cfgp):
            with open(cfgp, encoding="utf-8") as f:
                self.cfg = json.load(f)
        if os.path.isdir(path):
            for fn in sorted(os.listdir(path)):
                if not fn.endswith(".jsonl"):
                    continue
                with open(os.path.join(path, fn), encoding="utf-8") as f:
                    for n, ln in enumerate(f, 1):
                        ln = ln.strip()
                        if not ln:
                            continue
                        try:
                            o = json.loads(ln)
                        except ValueError:
                            die("%s line %d is not valid JSON" % (fn, n))
                        o["_book"] = fn[:-6]
                        self.lines.append(o)
                        self.by_id[o["id"]] = o
        self.lines.sort(key=lambda o: (from_iso(o["at"]).timestamp(), o["id"]))

    @property
    def root(self):
        return os.path.normpath(os.path.join(self.path, self.cfg.get("root", "..")))

    def book(self, given=None):
        return given or self.cfg.get("book", "me")

    def append(self, book, obj):
        if not re.fullmatch(r"[a-z][a-z0-9]*", book):
            die("book names are lowercase letters and digits: %r" % book)
        obj = dict(obj)
        obj["id"] = "%s-%04d" % (book, sum(1 for o in self.lines if o["_book"] == book) + 1)
        os.makedirs(self.path, exist_ok=True)
        with open(os.path.join(self.path, book + ".jsonl"), "a", encoding="utf-8", newline="\n") as f:
            f.write(json.dumps(obj, ensure_ascii=False, sort_keys=True) + "\n")
        o = dict(obj)
        o["_book"] = book
        self.lines.append(o)
        self.by_id[o["id"]] = o
        return obj["id"]

    def basis_sha(self, ref):
        """Current fingerprint of a file: basis, or None when the file is not there."""
        p = os.path.join(self.root, ref[5:].split("#")[0])
        return file_sha(p) if os.path.isfile(p) else None

    def find_ext(self, ext):
        return [o for o in self.lines if o.get("ext") == ext]


class State:
    """What currently stands, worked out from the lines."""

    def __init__(self, led):
        self.led = led
        self.items = {o["id"]: o for o in led.lines if o.get("t") in ("s", "l")}
        self.st = {i: o for i, o in self.items.items() if o["t"] == "s"}
        self.standing = {i: o.get("standing", "stated") for i, o in self.items.items()}
        self.accepted = {}
        self.decisions = {}
        for d in led.lines:
            if d.get("t") == "d" and d["on"] in self.items:
                self.decisions.setdefault(d["on"], []).append(d)
                if d["to"] == "accepted":
                    self.accepted[d["on"]] = d
                else:
                    self.standing[d["on"]] = d["to"]
        self.edges = []  # (from, to, how, fraction)
        for i, o in self.st.items():
            for a in o.get("answers", []):
                self.edges.append((i, a["id"], a["how"], a.get("frac", 1.0)))
        for i, o in self.items.items():
            if o["t"] == "l" and self.standing[i] != "withdrawn":
                self.edges.append((o["from"], o["to"], o["how"], o.get("frac", 1.0)))
        self.superseded_by = {}
        for f, t, how, _ in self.edges:
            # a book can only supersede its own statements; across books it is a proposal
            if how == "supersedes" and f in self.st and t in self.st and self.standing[f] != "withdrawn" \
                    and self.st[f]["_book"] == self.st[t]["_book"]:
                self.superseded_by[t] = f

    def live(self, i):
        return i in self.st and self.standing[i] != "withdrawn" and i not in self.superseded_by

    def newest(self, i):
        seen = set()
        while i in self.superseded_by and i not in seen:
            seen.add(i)
            i = self.superseded_by[i]
        return i

    def coverage(self, i):
        """need -> answered fraction, split by definition-level and occurrence-level answers."""
        o = self.st[i]
        needs = o.get("needs")
        if needs is None:
            needs = DEFAULT_NEEDS[o["kind"]]
        cov = {n: {"def": 0.0, "occ": 0.0} for n in needs}
        for f, t, how, frac in self.edges:
            if t == i and how in cov and self.live(f):
                cov[how]["occ" if "#" in self.st[f]["about"] else "def"] += frac
        return cov

    def is_open(self, i):
        return any(c["def"] + c["occ"] < 1 - EPS for c in self.coverage(i).values())

    def in_work(self, i):
        return [f for f, t, how, _ in self.edges
                if t == i and how == "flows-from" and self.live(f) and self.st[f]["kind"] == "will"]

    def gaps(self, book=None):
        def inb(i):
            return book is None or (i in self.items and self.items[i]["_book"] == book)
        g = {"open": [], "overdue": [], "contradicted": [], "assumed": [], "stale": [], "broken": []}
        n = now()
        for i, o in self.st.items():
            if not self.live(i) or not inb(i):
                continue
            if self.standing[i] == "assumed":
                g["assumed"].append(i)
            if self.is_open(i):
                g["open"].append(i)
                due = (o.get("when") or {}).get("due")
                if o["kind"] == "will" and due and from_iso(due) < n:
                    g["overdue"].append(i)
            for b in o.get("basis", []):
                if "sha" in b and self.led.basis_sha(b["ref"]) != b["sha"]:
                    g["stale"].append(i)
                    break
        for f, t, how, _ in self.edges:
            if not self.live(f):
                continue
            if t not in self.items:
                if inb(f):
                    g["broken"].append([f, t])
            elif how == "contradicts" and self.live(t) and f not in self.accepted and (inb(f) or inb(t)):
                g["contradicted"].append([f, t])
        return g


# ---------------------------------------------------------------- focus and time

def focus_stream(led, book):
    """Focus statements and stop markers of one book, oldest first."""
    fs = [o for o in led.lines if o["_book"] == book and ((o.get("t") == "s" and o.get("focus")) or o.get("t") == "x")]
    return sorted(fs, key=lambda o: from_iso(o["at"]))


def current_focus(led, book):
    fs = focus_stream(led, book)
    return fs[-1] if fs and fs[-1].get("t") == "s" else None


def time_entries(S, book):
    """Every stretch of logged time in a book: explicit minutes, and the time between changes of focus."""
    led = S.led
    cap = dt.timedelta(minutes=led.cfg.get("focus_cap_mins", 180))
    out = []
    for i, o in S.st.items():
        w = o.get("when") or {}
        if o["_book"] == book and S.live(i) and "mins" in w and "start" in w:
            out.append({"id": i, "about": o["about"], "start": from_iso(w["start"]), "mins": w["mins"], "open": False})
    fs = focus_stream(led, book)
    stamps = sorted(from_iso(o["at"]) for o in led.lines if o["_book"] == book)
    for k, o in enumerate(fs):
        if o.get("t") != "s" or not S.live(o["id"]):
            continue
        start = from_iso(o["at"])
        nxt = from_iso(fs[k + 1]["at"]) if k + 1 < len(fs) else None
        inside = [t for t in stamps if t >= start and (nxt is None or t < nxt)]
        # a focus nobody closed stops counting a while after the last thing written during it
        end = min(nxt or now(), (inside[-1] if inside else start) + cap)
        out.append({"id": o["id"], "about": o["about"], "start": start,
                    "mins": max(0, int(round((end - start).total_seconds() / 60))), "open": nxt is None})
    return sorted(out, key=lambda e: e["start"])


def under(subject, x):
    return x == subject or x.startswith(subject + "/") or x.startswith(subject + "#")


# ---------------------------------------------------------------- output

def clip(s, n=72):
    s = " ".join(str(s).split())
    return s if len(s) <= n else s[: n - 3] + "..."


def line(S, i):
    o = S.st[i]
    tag = "" if S.standing[i] == "stated" else " [%s]" % S.standing[i]
    return '%s %-5s %s  "%s"%s' % (i, o["kind"], o["about"], clip(o["text"]), tag)


def cov_text(S, i):
    parts = []
    for need, c in S.coverage(i).items():
        tot = c["def"] + c["occ"]
        txt = "%s %d%%" % (need, round(min(tot, 1.0) * 100))
        if need in ("verifies", "fulfils") and c["occ"] < EPS and c["def"] > EPS:
            txt += " (plan only)"
        parts.append(txt)
    if S.in_work(i):
        parts.append("in work: " + ", ".join(S.in_work(i)))
    return "   ".join(parts)


# ---------------------------------------------------------------- commands

def check_about(led, about):
    if about in led.by_id:
        return
    m = re.fullmatch(r"([a-z]+):(\S+)", about)
    if not m or m.group(1) not in SUBJECTS:
        die("subject must look like thing:rig/spine, activity:test#run-3, actor:team/sam, source:doc/spec,"
            "account:..., place:..., or be a statement id; got %r" % about)


def parse_answer(led, s):
    parts = s.split(":")
    if len(parts) not in (2, 3) or parts[1] not in HOWS:
        die("an answer looks like me-0003:verifies or me-0003:fulfils:0.5 (how is one of %s)" % ", ".join(HOWS))
    if parts[0] not in led.by_id:
        die("no such statement: %s" % parts[0])
    a = {"id": parts[0], "how": parts[1]}
    if len(parts) == 3:
        try:
            a["frac"] = float(parts[2])
        except ValueError:
            die("fraction must be a number between 0 and 1: %r" % parts[2])
        if not 0 < a["frac"] <= 1:
            die("fraction must be between 0 and 1")
    return a


def make_basis(led, ref):
    b = {"ref": ref}
    if ref.startswith("file:"):
        sha = led.basis_sha(ref)
        if sha:
            b["sha"] = sha
    return b


def add_statement(led, kind, about, text, by=None, book=None, due=None, start=None, end=None, mins=None,
                  answers=(), needs=None, basis=(), conf=None, readers="me", assumed=False, ext=None,
                  focus=False, here=False, attach=True, at=None):
    by = by or led.cfg.get("me")
    if not by:
        die("no author: run '%s init --me NAME' or pass --by" % NAME)
    check_about(led, about)
    when = {}
    if due:
        when["due"] = parse_time(due, True).isoformat()
    if mins is not None or start or end:
        s = parse_time(start) if start else None
        e = parse_time(end) if end else None
        if mins is not None:
            if s and not e:
                e = s + dt.timedelta(minutes=mins)
            else:
                e = e or now()
                s = e - dt.timedelta(minutes=mins)
        else:
            e = e or now()
            s = s or e
            mins = int(round((e - s).total_seconds() / 60))
        if mins < 0:
            die("end is before start")
        when.update(start=s.isoformat(), end=e.isoformat(), mins=mins)
    st = {"t": "s", "at": (parse_time(at) if at else now()).isoformat(), "by": by, "kind": kind, "about": about, "text": text.strip(),
          "standing": "assumed" if (assumed or by.startswith("agent:")) else "stated", "readers": readers}
    if when:
        st["when"] = when
    if answers:
        st["answers"] = [parse_answer(led, a) if isinstance(a, str) else a for a in answers]
    if needs is not None:
        st["needs"] = needs
    if basis:
        st["basis"] = [make_basis(led, r) for r in basis]
    if conf is not None:
        st["conf"] = conf
    if ext:
        st["ext"] = ext
    if focus:
        st["focus"] = True
    elif attach:
        cur = current_focus(led, led.book(book))
        if cur is not None:
            st["during"] = cur["id"]  # written while this was in focus
            if here and not basis:
                st["basis"] = [{"ref": cur["about"]}]  # and it comes from what was in focus
        elif here:
            die("nothing is in focus: run '%s focus SUBJECT' first" % NAME)
    st["hash"] = content_hash(st)
    return led.append(led.book(book), st)


def cmd_init(a):
    cfgp = os.path.join(a.dir, "config.json")
    if os.path.exists(cfgp):
        die("already initialised: %s" % cfgp)
    os.makedirs(a.dir, exist_ok=True)
    with open(cfgp, "w", encoding="utf-8") as f:
        json.dump({"me": a.me, "book": a.book, "root": a.root}, f, indent=1)
    if not a.tracked:
        with open(os.path.join(a.dir, ".gitignore"), "w", encoding="utf-8") as f:
            f.write("*\n")
    print("ledger ready in %s (author %s, book %s)" % (a.dir, a.me, a.book))
    if not a.tracked:
        print("git will ignore this folder. Keep a ledger only where its contents are allowed to live.")


def cmd_say(a):
    kind = {"shall": "shall", "will": "will", "is": "is", "did": "is"}[a.cmd]
    needs = None
    if getattr(a, "needs", None) is not None:
        needs = [n for n in a.needs.split(",") if n]
        bad = [n for n in needs if n not in HOWS]
        if bad:
            die("unknown need: %s" % ", ".join(bad))
    led = Ledger(a.dir)
    i = add_statement(led, kind, a.about, a.text, by=a.by, book=a.book, due=getattr(a, "due", None),
                      start=getattr(a, "start", None), end=getattr(a, "end", None), mins=getattr(a, "mins", None),
                      answers=a.answers or (), needs=needs, basis=a.basis or (), conf=a.conf,
                      readers=a.readers, assumed=a.assumed, here=a.here, at=a.at)
    print(line(State(led), i))


def cmd_focus(a):
    led = Ledger(a.dir)
    book = led.book(a.book)
    by = a.by or led.cfg.get("me")
    cur = current_focus(led, book)
    if a.stop:
        if cur is None:
            die("nothing is in focus")
        led.append(book, {"t": "x", "at": (parse_time(a.at) if a.at else now()).isoformat(), "by": by})
        print("stopped: %s" % cur["about"])
        return
    if not a.subject:
        print('in focus: %s  "%s"  since %s' % (cur["about"], clip(cur["text"]), cur["at"][11:16]) if cur else "nothing is in focus")
        return
    check_about(led, a.subject)
    if a.goal and a.goal not in led.by_id:
        die("no such statement: %s" % a.goal)
    known = any(o.get("t") == "s" and o["about"] == a.subject and not o.get("focus") for o in led.lines)
    if (a.title or a.where) and not known:  # first time: say what it is and where it lives
        add_statement(led, "is", a.subject, a.title or a.subject, by=by, book=book,
                      basis=[a.where] if a.where else (), readers=a.readers, attach=False, at=a.at)
    i = add_statement(led, "is", a.subject, a.what or "on " + a.subject, by=by, book=book, readers=a.readers,
                      answers=[{"id": a.goal, "how": "flows-from"}] if a.goal else (), focus=True, at=a.at)
    print("in focus: %s  (%s)" % (a.subject, i))


def cmd_note(a):
    led = Ledger(a.dir)
    book = led.book(a.book)
    cur = current_focus(led, book)
    if cur is None:
        die("nothing is in focus: run '%s focus SUBJECT' first" % NAME)
    i = add_statement(led, "is", a.about or cur["about"], a.text, by=a.by, book=book, answers=a.answers or (),
                      conf=a.conf, readers=a.readers, here=True, at=a.at)
    print(line(State(led), i))


def cmd_about(a):
    led = Ledger(a.dir)
    S = State(led)
    sub = a.subject
    sittings = set(i for i, o in S.st.items() if o.get("focus") and under(sub, o["about"]) and S.live(i))
    rows = [i for i, o in S.st.items() if S.live(i) and not o.get("focus")
            and (under(sub, o["about"]) or o.get("during") in sittings
                 or any(under(sub, b["ref"]) for b in o.get("basis", [])))]
    books = sorted(set(o["_book"] for o in led.lines))
    mins = sum(e["mins"] for b in books for e in time_entries(S, b) if under(sub, e["about"]))
    if a.json:
        print(json.dumps({"subject": sub, "minutes": mins, "sittings": len(sittings), "statements": rows}, indent=1))
        return
    print("%s about %s" % (NAME, sub))
    print("\nTIME  %s in %d sitting%s" % (hm(mins), len(sittings), "" if len(sittings) == 1 else "s"))
    print("\nSTATEMENTS %d   about it, resting on it, or written while it was in focus" % len(rows))
    for i in rows:
        refs = ", ".join(b["ref"] for b in S.st[i].get("basis", []))
        print("  %s%s" % (line(S, i), "   <- " + refs if refs else ""))


def cmd_day(a):
    led = Ledger(a.dir)
    S = State(led)
    book = led.book(a.book)
    day = parse_time(a.date).date() if a.date else now().date()
    w0, w1 = window("day", day)
    ents = [e for e in time_entries(S, book) if w0 <= e["start"] < w1]
    notes, by_top = {}, {}
    for o in S.st.values():
        if o.get("during"):
            notes[o["during"]] = notes.get(o["during"], 0) + 1
    for e in ents:
        top = re.split(r"[/#]", e["about"])[0]
        by_top[top] = by_top.get(top, 0) + e["mins"]
    if a.json:
        print(json.dumps({"date": str(day), "minutes": sum(by_top.values()), "by_subject": by_top,
                          "entries": [{"id": e["id"], "start": e["start"].isoformat(), "mins": e["mins"],
                                       "about": e["about"], "notes": notes.get(e["id"], 0), "open": e["open"]}
                                      for e in ents]}, indent=1))
        return
    print("%s day %s   book: %s" % (NAME, day, book))
    for e in ents:
        n = notes.get(e["id"], 0)
        print('  %s  %4dm  %-32s "%s"%s%s' % (e["start"].strftime("%H:%M"), e["mins"], clip(e["about"], 32),
                                              clip(S.st[e["id"]]["text"], 44),
                                              "   %d note%s" % (n, "" if n == 1 else "s") if n else "",
                                              "   (still open)" if e["open"] else ""))
    total = sum(by_top.values())
    print("\nTOTAL %s" % hm(total))
    for k, v in sorted(by_top.items(), key=lambda kv: -kv[1]):
        print("  %-28s %s  %s" % (k, hm(v), "#" * max(1, round(30 * v / total)) if total else ""))


def cmd_link(a):
    led = Ledger(a.dir)
    for i in (a.src, a.dst):
        if i not in led.by_id:
            die("no such statement: %s" % i)
    by = a.by or led.cfg.get("me")
    if not by:
        die("no author: run '%s init --me NAME' or pass --by" % NAME)
    ln = {"t": "l", "at": now().isoformat(), "by": by, "from": a.src, "to": a.dst, "how": a.how,
          "standing": "assumed" if by.startswith("agent:") else "stated"}
    if a.frac is not None:
        ln["frac"] = a.frac
    print("%s  %s %s %s" % (led.append(led.book(a.book), ln), a.src, a.how, a.dst))


def cmd_decide(a):
    led = Ledger(a.dir)
    by = a.by or led.cfg.get("me") or ""
    if not by or by.startswith(NOT_PEOPLE):
        die("only a person decides. Pass --by with the name of the person who made this decision.")
    for i in a.ids:
        if i not in led.by_id or led.by_id[i].get("t") not in ("s", "l"):
            die("no such statement or link: %s" % i)
        if str(led.by_id[i].get("by", "")).startswith("import:"):
            die("%s was read from an outside source. Decide it there, then import again." % i)
    for i in a.ids:
        d = {"t": "d", "at": now().isoformat(), "by": by, "on": i, "to": a.to}
        if a.basis:
            d["basis"] = [make_basis(led, r) for r in a.basis]
        if a.why:
            d["why"] = a.why
        print("%s  %s -> %s by %s" % (led.append(led.book(a.book), d), i, a.to, by))


def cmd_saw(a):
    led = Ledger(a.dir)
    S = State(led)
    ids = list(a.ids)
    if a.all:
        ids += [i for i in S.st if S.live(i) and S.st[i]["_book"] == a.all]
    if not ids:
        die("name the statements you have seen, or use --all BOOK")
    by = a.by or led.cfg.get("me")
    for i in ids:
        if i not in S.st:
            die("no such statement: %s" % i)
        led.append(led.book(a.book), {"t": "v", "at": now().isoformat(), "by": by, "on": i, "hash": S.st[i]["hash"]})
    print("marked %d as seen" % len(ids))


def cmd_status(a):
    led = Ledger(a.dir)
    S = State(led)
    book = None if a.all_books else led.book(a.book)
    g = S.gaps(book)
    if a.json:
        out = {k: v for k, v in g.items()}
        out["coverage"] = {i: S.coverage(i) for i in g["open"]}
        out["book"] = book
        print(json.dumps(out, indent=1))
    else:
        live = [i for i in S.st if S.live(i) and (book is None or S.st[i]["_book"] == book)]
        print("%s status   book: %s   %d live statements   %s" % (NAME, book or "(all)", len(live), now().strftime("%Y-%m-%d %H:%M")))
        blocks = [("OPEN", "open", "asked or promised, not yet fully answered"),
                  ("OVERDUE", "overdue", "promised, past due, not done"),
                  ("CONTRADICTED", "contradicted", "a report disagrees and nobody has accepted it"),
                  ("ASSUMED", "assumed", "written on an assumption; a person has not confirmed"),
                  ("STALE", "stale", "the source it rests on has changed since"),
                  ("BROKEN", "broken", "points at a statement that is not in the ledger")]
        for title, key, what in blocks:
            rows = g[key]
            print("\n%s %d   %s" % (title, len(rows), what))
            for r in rows[: a.limit]:
                if key in ("contradicted", "broken"):
                    print("  %s  ->  %s" % (line(S, r[0]), r[1]))
                elif key in ("open", "overdue"):
                    due = (S.st[r].get("when") or {}).get("due", "")
                    print("  %s%s\n      %s" % (line(S, r), "  due " + due[:10] if due else "", cov_text(S, r)))
                else:
                    print("  " + line(S, r))
            if len(rows) > a.limit:
                print("  ... %d more (use --limit)" % (len(rows) - a.limit))
    if a.strict and any(g[k] for k in ("open", "overdue", "contradicted", "broken")):
        sys.exit(1)


def cmd_horizon(a):
    led = Ledger(a.dir)
    S = State(led)
    book = led.book(a.book)
    day = parse_time(a.date).date() if a.date else now().date()
    w0, w1 = window(a.span, day)
    mine = [i for i in S.st if S.live(i) and S.st[i]["_book"] == book]
    time_by, total, done = {}, 0, []
    for e in time_entries(S, book):
        if w0 <= e["start"] < w1:
            top = re.split(r"[/#]", e["about"])[0]
            time_by[top] = time_by.get(top, 0) + e["mins"]
            total += e["mins"]
            done.append(e)
    due, carried = [], []
    for i in mine:
        d = (S.st[i].get("when") or {}).get("due")
        if S.st[i]["kind"] != "will" or not d:
            continue
        if w0 <= from_iso(d) < w1:
            due.append(i)
        elif from_iso(d) < w0 and S.is_open(i):
            carried.append(i)
    if a.json:
        print(json.dumps({"from": w0.isoformat(), "to": w1.isoformat(), "minutes": total, "by_subject": time_by,
                          "due": due, "carried_over": carried, "reported": [e["id"] for e in done]}, indent=1))
        return
    print("%s horizon %s   %s .. %s   book: %s" % (NAME, a.span, w0.date(), (w1 - dt.timedelta(days=1)).date(), book))
    print("\nTIME  %s logged" % hm(total))
    for k, v in sorted(time_by.items(), key=lambda kv: -kv[1]):
        print("  %-36s %s" % (k, hm(v)))
    print("\nDUE IN THIS WINDOW  %d   (%d done)" % (len(due), sum(1 for i in due if not S.is_open(i))))
    for i in sorted(due, key=lambda i: S.st[i]["when"]["due"]):
        c = S.coverage(i).get("fulfils", {"def": 0, "occ": 0})
        print("  [%3d%%] %s  due %s" % (round(min(c["def"] + c["occ"], 1) * 100), line(S, i), S.st[i]["when"]["due"][:10]))
    print("\nCARRIED OVER  %d   due before this window and still open" % len(carried))
    for i in carried:
        print("  %s  due %s" % (line(S, i), S.st[i]["when"]["due"][:10]))
    print("\nREPORTED IN THIS WINDOW  %d" % len(done))
    for e in done[-a.limit:]:
        print("  %s  %s" % (hm(e["mins"]), line(S, e["id"])))


def cmd_diff(a):
    led = Ledger(a.dir)
    S = State(led)
    mine, theirs = a.mine, a.theirs
    seen = {}
    for o in led.lines:
        if o.get("t") == "v" and o["_book"] == mine:
            seen[o["on"]] = o
    changed, covered = [], set()
    for i in seen:
        if i not in S.st or S.st[i]["_book"] != theirs:
            continue
        new = S.newest(i)
        if new != i and new not in seen:
            changed.append([i, new])
            covered.add(new)
        elif S.standing.get(i) == "withdrawn":
            changed.append([i, None])
    unseen = [i for i in S.st if S.st[i]["_book"] == theirs and S.live(i) and i not in seen and i not in covered]
    touches = set()
    contra, proposals = [], []
    for f, t, how, _ in S.edges:
        if f in S.st and t in S.st and S.st[f]["_book"] == mine and S.st[t]["_book"] == theirs and S.live(f):
            touches.add(f)
            if how == "contradicts" and S.live(t) and f not in S.accepted:
                contra.append([f, t])
            if how in ("proposes", "supersedes"):
                proposals.append([f, t])
    only = [i for i in S.st if S.st[i]["_book"] == mine and S.live(i) and S.st[i]["kind"] in ("shall", "will")
            and i not in touches]
    if a.json:
        print(json.dumps({"not_in_yours": unseen, "changed_since_seen": changed, "only_in_yours": only,
                          "you_contradict": contra, "you_propose": proposals}, indent=1))
        return
    print("%s diff   yours: %s   theirs: %s" % (NAME, mine, theirs))
    print("\nNOT IN YOUR MODEL %d   live in %s, never marked as seen by you" % (len(unseen), theirs))
    for i in unseen[: a.limit]:
        print("  " + line(S, i))
    if len(unseen) > a.limit:
        print("  ... %d more (use --limit)" % (len(unseen) - a.limit))
    print("\nCHANGED SINCE YOU SAW IT %d" % len(changed))
    for old, new in changed:
        print("  %s\n      now: %s" % (line(S, old), line(S, new) if new else "withdrawn"))
    print("\nONLY IN YOURS %d   things you require or promised that answer nothing in %s" % (len(only), theirs))
    for i in only[: a.limit]:
        print("  " + line(S, i))
    print("\nYOU CONTRADICT %d   your reports that disagree with %s and have not been accepted" % (len(contra), theirs))
    for f, t in contra:
        print("  %s\n      against: %s" % (line(S, f), line(S, t)))
    print("\nYOU PROPOSE %d   your rewordings of statements in %s; nothing there changes until its owner changes it" % (len(proposals), theirs))
    for f, t in proposals:
        print("  %s\n      in place of: %s" % (line(S, f), line(S, S.newest(t))))


def cmd_list(a):
    led = Ledger(a.dir)
    S = State(led)
    n = 0
    for i, o in S.st.items():
        if not a.all and not S.live(i):
            continue
        if a.book and o["_book"] != a.book:
            continue
        if a.kind and o["kind"] != a.kind:
            continue
        if a.about and not o["about"].startswith(a.about):
            continue
        if a.standing and S.standing[i] != a.standing:
            continue
        print(line(S, i))
        n += 1
    print("%d statements" % n)


def cmd_show(a):
    led = Ledger(a.dir)
    S = State(led)
    if a.id not in led.by_id:
        die("no such line: %s" % a.id)
    o = {k: v for k, v in led.by_id[a.id].items() if k != "_book"}
    print(json.dumps(o, indent=1, ensure_ascii=False))
    if a.id in S.st:
        print("standing: %s%s" % (S.standing[a.id], "" if S.live(a.id) else "  (not live: superseded by %s)" % S.superseded_by.get(a.id, "-")))
        if S.coverage(a.id):
            print("answered: " + cov_text(S, a.id))
        for f, t, how, frac in S.edges:
            if t == a.id and f in S.st:
                print("  <- %s (%s, %g)  %s" % (how, "live" if S.live(f) else "not live", frac, line(S, f)))
            if f == a.id and t in S.st:
                print("  -> %s  %s" % (how, line(S, t)))
    for d in S.decisions.get(a.id, []):
        print("  decided %s by %s at %s%s" % (d["to"], d["by"], d["at"], "  why: " + d["why"] if d.get("why") else ""))


def cmd_export(a):
    led = Ledger(a.dir)
    S = State(led)
    level = READERS.index(a.to)
    keep = set(i for i, o in S.st.items() if READERS.index(o.get("readers", "me")) >= level
               and (not a.book or o["_book"] == a.book))
    n = 0
    with open(a.out, "w", encoding="utf-8", newline="\n") as f:
        for o in led.lines:
            t = o.get("t")
            ok = (t == "s" and o["id"] in keep) or (t == "l" and o["from"] in keep and o["to"] in keep) \
                or (t == "d" and o["on"] in keep)
            if ok:
                f.write(json.dumps({k: v for k, v in o.items() if k != "_book"}, ensure_ascii=False, sort_keys=True) + "\n")
                n += 1
    print("wrote %d lines readable by '%s' to %s (%d statements held back)" % (n, a.to, a.out, len(S.st) - len(keep)))


# ---------------------------------------------------------------- translators

def slug(s):
    return re.sub(r"[^a-z0-9]+", "-", (s or "").lower()).strip("-") or "unnamed"


class Importer:
    """Writes what a translator reads from an outside source, and only what changed since last time."""

    def __init__(self, led, book, by, basis, readers):
        self.led, self.book, self.by, self.basis, self.readers = led, book, by, basis, readers
        S = State(led)
        self.live = {o["ext"]: o for o in led.lines if o.get("t") == "s" and o.get("ext") and S.live(o["id"])}
        self.links = set(o["ext"] for o in led.lines if o.get("t") == "l" and o.get("ext"))
        self.made = {"new": 0, "changed": 0, "same": 0, "links": 0}

    def statement(self, ext, kind, about, text):
        """Create the statement, or supersede it when the source text changed."""
        old = self.live.get(ext)
        if old and old["hash"] == content_hash({"kind": kind, "about": about, "text": text.strip()}):
            self.made["same"] += 1
            return old["id"]
        ans = [{"id": old["id"], "how": "supersedes"}] if old else []
        self.made["changed" if old else "new"] += 1
        i = add_statement(self.led, kind, about, text, by=self.by, book=self.book, answers=ans, basis=self.basis,
                          readers=self.readers, ext=ext, attach=False)
        self.live[ext] = self.led.by_id[i]
        return i

    def link(self, ext, f, t, how):
        key = "%s|%s>%s" % (ext, f, t)  # a changed statement gets a new id, so its links are written again
        if key in self.links:
            return
        self.led.append(self.book, {"t": "l", "at": now().isoformat(), "by": self.by, "from": f, "to": t,
                                    "how": how, "standing": "stated", "ext": key})
        self.links.add(key)
        self.made["links"] += 1

    def summary(self, src):
        m = self.made
        print("imported %s into book %s: %d new, %d changed, %d unchanged statements, %d new links"
              % (src, self.book, m["new"], m["changed"], m["same"], m["links"]))


def cmd_import_uml(a):
    """SysML v1 model saved as UML XMI (Papyrus): requirements, satisfy, verify, derive."""
    from xml.etree import ElementTree as ET
    xmi_ns = ["{http://www.omg.org/spec/XMI/20131001}", "{http://www.omg.org/XMI}", "{http://schema.omg.org/spec/XMI/2.1}"]

    def xget(el, attr):
        for ns in xmi_ns:
            v = el.get(ns + attr)
            if v is not None:
                return v
        return el.get(attr)

    def local(tag):
        return tag.split("}", 1)[-1]

    led = Ledger(a.dir)
    book = a.book
    src = os.path.basename(a.file)
    by = "import:uml:" + src
    try:
        rel = os.path.relpath(a.file, led.root)
    except ValueError:  # different drive on Windows
        rel = os.path.abspath(a.file)
    basis = ["file:" + rel.replace("\\", "/")]
    root = ET.parse(a.file).getroot()
    by_id, stereos, attrs = {}, {}, {}

    def index(el):
        eid = xget(el, "id")
        if eid:
            by_id[eid] = el
        for ch in el:
            index(ch)
    index(root)
    for app in root:
        name = local(app.tag)
        if name in ("Model", "Package", "Documentation", "Extension"):
            continue
        for k, v in app.attrib.items():
            if k.startswith("base_") and v in by_id:
                stereos.setdefault(v, set()).add(name)
                for k2, v2 in app.attrib.items():
                    if not k2.startswith("base_") and not k2.startswith("{"):
                        attrs.setdefault(v, {})[k2] = v2

    def refs(el, attr):
        v = el.get(attr)
        out = v.split() if v else []
        for ch in el:
            if local(ch.tag) == attr:
                r = xget(ch, "idref") or ch.get("href", "").split("#")[-1]
                if r:
                    out.append(r)
        return out

    model_name = next((el.get("name") for el in root.iter() if local(el.tag) == "Model" and el.get("name")), src)
    imp = Importer(led, book, by, basis, a.readers)
    ensure, ensure_link = imp.statement, imp.link

    system = "thing:" + slug(model_name)
    req = {}
    for eid in sorted((e for e, s in stereos.items() if "Requirement" in s), key=lambda e: attrs.get(e, {}).get("id", "")):
        at = attrs.get(eid, {})
        rid = at.get("id") or eid
        text = "%s %s: %s" % (rid, by_id[eid].get("name") or "", at.get("text", ""))
        req[eid] = ensure("uml:req:" + rid, "shall", system, text)

    def element(eid, subject):
        el = by_id[eid]
        kind = (xget(el, "type") or "").split(":")[-1] or "element"
        name = el.get("name") or eid
        return ensure("uml:el:" + eid, "is", "%s:%s" % (subject, slug(name)), "%s (%s) is defined in the model" % (name, kind))

    how_of = {"Satisfy": "satisfies", "Verify": "verifies", "DeriveReqt": "flows-from"}
    for eid, el in list(by_id.items()):
        if (xget(el, "type") or "").split(":")[-1] not in ("Abstraction", "Dependency", "Realization"):
            continue
        st = next(iter(stereos.get(eid, {""})))
        if st not in how_of:
            continue
        for c in refs(el, "client"):
            for s in refs(el, "supplier"):
                if s not in req or c not in by_id:
                    continue
                if st == "DeriveReqt":
                    if c in req:
                        ensure_link("uml:rel:%s:%s:%s" % (eid, c, s), req[c], req[s], "flows-from")
                else:
                    f = element(c, "thing" if st == "Satisfy" else "activity")
                    ensure_link("uml:rel:%s:%s:%s" % (eid, c, s), f, req[s], how_of[st])
    imp.summary(src)


def cmd_import_csv(a):
    """Any table exported from a requirements tool: one row per requirement."""
    import csv
    led = Ledger(a.dir)
    check_about(led, a.about)
    src = os.path.basename(a.file)
    try:
        rel = os.path.relpath(a.file, led.root)
    except ValueError:  # different drive on Windows
        rel = os.path.abspath(a.file)
    with open(a.file, newline="", encoding="utf-8-sig") as f:
        rows = list(csv.DictReader(f))
    if not rows:
        die("no rows in %s" % a.file)
    for col in [a.id_col, a.text_col] + ([a.parent_col] if a.parent_col else []):
        if col not in rows[0]:
            die("no column %r; the columns are: %s" % (col, ", ".join(rows[0].keys())))
    imp = Importer(led, a.book, "import:csv:" + src, ["file:" + rel.replace("\\", "/")], a.readers)
    stem = slug(os.path.splitext(src)[0])
    ids = {}
    for r in rows:
        rid, text = (r.get(a.id_col) or "").strip(), (r.get(a.text_col) or "").strip()
        if rid and text:
            ids[rid] = imp.statement("csv:%s:%s" % (stem, rid), a.kind, a.about, "%s: %s" % (rid, text))
    if a.parent_col:
        for r in rows:
            rid = (r.get(a.id_col) or "").strip()
            for p in re.split(r"[;,\s]+", (r.get(a.parent_col) or "").strip()):
                if p and p in ids and rid in ids:
                    imp.link("csv:%s:%s<%s" % (stem, rid, p), ids[rid], ids[p], "flows-from")
    imp.summary(src)


# ---------------------------------------------------------------- cli

def main(argv=None):
    for stream in (sys.stdout, sys.stderr):
        if hasattr(stream, "reconfigure"):
            stream.reconfigure(encoding="utf-8", errors="replace")
    p = argparse.ArgumentParser(prog=NAME, description="One ledger of shall / will / is statements, and the gaps between them.")
    p.add_argument("--dir", default=os.environ.get("PRESUMABLY_DIR", ".presumably"), help="ledger folder (default .presumably, or $PRESUMABLY_DIR)")
    sub = p.add_subparsers(dest="cmd", required=True)

    s = sub.add_parser("init", help="create a ledger")
    s.add_argument("--me", required=True, help="your name: the default author of statements")
    s.add_argument("--book", default="me", help="default book (default: me)")
    s.add_argument("--root", default="..", help="project root relative to the ledger folder, for file: basis (default ..)")
    s.add_argument("--tracked", action="store_true", help="do not make git ignore the ledger folder")
    s.set_defaults(fn=cmd_init)

    def statement(name, helptext, due=False, timed=False, needs=False):
        s = sub.add_parser(name, help=helptext)
        s.add_argument("about", help="subject: thing:..., activity:..., actor:..., account:..., place:..., or a statement id; '#' marks one unit, run or person")
        s.add_argument("text", help="the statement, one sentence")
        s.add_argument("--by", help="who is the source of this statement (agent:NAME when the agent inferred it)")
        s.add_argument("--book")
        s.add_argument("--answers", action="append", metavar="ID:HOW[:FRACTION]", help="what this answers; HOW is one of " + ", ".join(HOWS))
        s.add_argument("--basis", action="append", metavar="REF", help="where it comes from: file:path#L10, url:..., said:standup 2026-12-08")
        s.add_argument("--conf", type=float, help="confidence 0..1")
        s.add_argument("--readers", choices=READERS, default="me", help="who may read it (default me)")
        s.add_argument("--assumed", action="store_true", help="mark as an assumption awaiting a person's confirmation")
        s.add_argument("--here", action="store_true", help="it comes from what is in focus: record that as its basis")
        s.add_argument("--at", help="when it was said, if not now: 09:15 or 2026-12-08T09:15")
        if due:
            s.add_argument("--due", help="today, tomorrow, +3d, 2026-12-11")
        if timed:
            s.add_argument("--mins", type=int, help="minutes spent")
            s.add_argument("--start")
            s.add_argument("--end")
        if needs:
            s.add_argument("--needs", help="comma list of answers that close it (default: shall=satisfies,verifies  will=fulfils)")
        s.set_defaults(fn=cmd_say)

    statement("shall", "something is required", due=True, needs=True)
    statement("will", "someone promises something", due=True, needs=True)
    statement("is", "something is so: a design fact, a measurement, an observation", timed=True)
    statement("did", "something was done: 'is' about work, usually with --mins", timed=True)

    s = sub.add_parser("focus", help="say what you are on now; time runs until the next focus or --stop")
    s.add_argument("subject", nargs="?", help="e.g. source:doc/spec-rev-c, source:email/thermal-question, thing:rig/spine; omit to see the current focus")
    s.add_argument("what", nargs="?", help="what you are doing with it, one line")
    s.add_argument("--title", help="first time only: what this source is")
    s.add_argument("--where", metavar="REF", help="first time only: where it lives (file:path, url:..., ref:system and id)")
    s.add_argument("--for", dest="goal", metavar="ID", help="the promise or requirement this work is for")
    s.add_argument("--stop", action="store_true", help="nothing is in focus any more")
    s.add_argument("--at", help="when this started or stopped, if not now: 09:15 or 2026-12-08T09:15")
    s.add_argument("--by")
    s.add_argument("--book")
    s.add_argument("--readers", choices=READERS, default="me")
    s.set_defaults(fn=cmd_focus)

    s = sub.add_parser("note", help="an insight while something is in focus; recorded as coming from that source")
    s.add_argument("text")
    s.add_argument("--about", help="the subject the insight is really about, if not the thing in focus")
    s.add_argument("--answers", action="append", metavar="ID:HOW[:FRACTION]")
    s.add_argument("--conf", type=float)
    s.add_argument("--readers", choices=READERS, default="me")
    s.add_argument("--at")
    s.add_argument("--by")
    s.add_argument("--book")
    s.set_defaults(fn=cmd_note)

    s = sub.add_parser("about", help="everything held on one subject: time spent and statements")
    s.add_argument("subject")
    s.add_argument("--json", action="store_true")
    s.set_defaults(fn=cmd_about)

    s = sub.add_parser("day", help="how a day went: each stretch of work in order, with totals")
    s.add_argument("--date")
    s.add_argument("--book")
    s.add_argument("--json", action="store_true")
    s.set_defaults(fn=cmd_day)

    s = sub.add_parser("link", help="say that one existing statement answers another")
    s.add_argument("src")
    s.add_argument("how", choices=HOWS)
    s.add_argument("dst")
    s.add_argument("--frac", type=float)
    s.add_argument("--by")
    s.add_argument("--book")
    s.set_defaults(fn=cmd_link)

    s = sub.add_parser("decide", help="a person makes lines official, withdraws them, or accepts a contradiction")
    s.add_argument("to", choices=DECISIONS)
    s.add_argument("ids", nargs="+")
    s.add_argument("--by", help="the person deciding (never an agent)")
    s.add_argument("--why")
    s.add_argument("--basis", action="append")
    s.add_argument("--book")
    s.set_defaults(fn=cmd_decide)

    s = sub.add_parser("saw", help="record that you have seen statements from another book")
    s.add_argument("ids", nargs="*")
    s.add_argument("--all", metavar="BOOK", help="mark every live statement in BOOK as seen")
    s.add_argument("--by")
    s.add_argument("--book")
    s.set_defaults(fn=cmd_saw)

    s = sub.add_parser("status", help="what is open, overdue, contradicted, assumed, stale or broken")
    s.add_argument("--book")
    s.add_argument("--all-books", action="store_true")
    s.add_argument("--json", action="store_true")
    s.add_argument("--strict", action="store_true", help="exit 1 when anything is open, overdue, contradicted or broken")
    s.add_argument("--limit", type=int, default=20)
    s.set_defaults(fn=cmd_status)

    s = sub.add_parser("horizon", help="time logged and promises due in a day, week, month or year")
    s.add_argument("span", choices=("day", "week", "month", "year"))
    s.add_argument("--date", help="any day inside the window (default today)")
    s.add_argument("--book")
    s.add_argument("--json", action="store_true")
    s.add_argument("--limit", type=int, default=20)
    s.set_defaults(fn=cmd_horizon)

    s = sub.add_parser("diff", help="compare your book with another: unseen, changed, only yours, contradictions")
    s.add_argument("mine")
    s.add_argument("theirs")
    s.add_argument("--json", action="store_true")
    s.add_argument("--limit", type=int, default=20)
    s.set_defaults(fn=cmd_diff)

    s = sub.add_parser("list", help="list statements")
    s.add_argument("--book")
    s.add_argument("--kind", choices=KINDS)
    s.add_argument("--about", help="subject prefix")
    s.add_argument("--standing", choices=("assumed", "stated", "official", "withdrawn"))
    s.add_argument("--all", action="store_true", help="include withdrawn and superseded")
    s.set_defaults(fn=cmd_list)

    s = sub.add_parser("show", help="one line in full, with what answers it and who decided what")
    s.add_argument("id")
    s.set_defaults(fn=cmd_show)

    s = sub.add_parser("export", help="write the statements a wider audience may read to a file")
    s.add_argument("to", choices=READERS[1:], help="audience: statements marked for this audience or wider are written")
    s.add_argument("out")
    s.add_argument("--book")
    s.set_defaults(fn=cmd_export)

    s = sub.add_parser("import-uml", help="read a SysML v1 model (UML XMI, e.g. Papyrus) into a book")
    s.add_argument("file")
    s.add_argument("--book", default="obj")
    s.add_argument("--readers", choices=READERS, default="team")
    s.set_defaults(fn=cmd_import_uml)

    s = sub.add_parser("import-csv", help="read a table exported from a requirements tool into a book")
    s.add_argument("file")
    s.add_argument("--book", default="obj")
    s.add_argument("--id-col", default="ID")
    s.add_argument("--text-col", default="Text")
    s.add_argument("--parent-col", help="column naming the parent requirement(s)")
    s.add_argument("--kind", choices=KINDS, default="shall")
    s.add_argument("--about", default="thing:system", help="subject the rows are about (default thing:system)")
    s.add_argument("--readers", choices=READERS, default="team")
    s.set_defaults(fn=cmd_import_csv)

    a = p.parse_args(argv)
    a.fn(a)


if __name__ == "__main__":
    main()
