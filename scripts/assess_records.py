"""Ask the same questions of any record of statements, through a small mapping. It only reads.

It began as a check for the theory record: could counts first made by hand, on the records of three
projects, be made by one script, whatever shape each record has? They could (theory/theory.md,
"Assessing a situation and contributing to it"). Python 3.8 or newer and nothing else.

    python scripts/assess_records.py MAPPING.json [--out REPORT.md]

MAPPING.json names one or more situations. It belongs with the situation, never in this
repository (out/ is ignored by git):

    {"person": ["sam"],
     "situations": [{
        "name": "...", "root": "C:/path/to/project", "git": true,
        "own_words": ["conversations/transcripts/*_user.md"],
        "records": [{
            "name": "ledger", "path": "ledger/statements.jsonl", "format": "jsonl",
            "statement_if": {"record_type": "statement"},
            "decision_if": {"record_type": "decision"}, "link_if": {"record_type": "link"},
            "fields": {"kind": "kind", "by": "by", "standing": "standing", "when": "when",
                       "basis": "basis", "fingerprint": "basis_sha256", "text": "text"}}]}]}

In "fields" a value that starts with "=" is a constant ("kind": "=shall"). "kind_map" renames
a table's own words to shall, will or is. "own_words" lists the files that hold the person's
own words; a statement filed under the person's name is checked against the file it cites.
"""
import csv, glob, hashlib, json, os, re, statistics, subprocess, sys
from collections import Counter
from datetime import datetime

KIND = {"shall": "ask", "will": "promise", "is": "report", "did": "report"}
WORD = re.compile(r"[a-z0-9][a-z0-9\-.]{5,}")
PATH = re.compile(r"[\w\-./\\]+\.(?:md|txt|csv|jsonl?|py|cs|gd|rs|sdoc|sysml)\b")


def rows_of(path, fmt):
    if fmt == "jsonl":
        with open(path, encoding="utf-8-sig") as f:
            return [json.loads(line) for line in f if line.strip()]
    with open(path, encoding="utf-8-sig", newline="") as f:
        return list(csv.DictReader(f))


def matches(row, cond):
    return cond is not None and all(str(row.get(k)) == str(v) for k, v in cond.items())


def get(row, spec):
    if spec is None:
        return None
    return spec[1:] if spec.startswith("=") else row.get(spec)


def basis_files(basis):
    """A basis is a string, or a list of {"ref": ..., "sha": ...}. Return [(relative path, stored print)]."""
    items = basis if isinstance(basis, list) else [basis]
    out = []
    for it in items:
        ref, sha = (it.get("ref"), it.get("sha")) if isinstance(it, dict) else (it, None)
        if isinstance(ref, str) and ref.startswith("file:"):
            out.append((ref[5:].split("#")[0], sha))
        elif isinstance(ref, str):  # prose that names a file, as a table's "source" column does
            out.extend((p, sha) for p in PATH.findall(ref))
    return out


def fingerprint_ok(path, stored):
    data = open(path, "rb").read()
    return any(h(data).hexdigest().startswith(stored) for h in (hashlib.sha256, hashlib.sha1))


def share_of_words(text, source):
    words = set(WORD.findall(re.sub(r"^\[[^\]]+\]\s*", "", text).lower()))
    return (sum(w in source for w in words) / len(words)) if words else None


def assess_record(rec, root, person, own):
    path = os.path.join(root, rec["path"])
    rows, f = rows_of(path, rec["format"]), rec.get("fields", {})
    st = [r for r in rows if "statement_if" not in rec or matches(r, rec["statement_if"])]
    m = {"name": rec["name"], "statements": len(st),
         "decisions": sum(matches(r, rec.get("decision_if")) for r in rows),
         "links": sum(matches(r, rec.get("link_if")) for r in rows)}
    kmap = rec.get("kind_map", {})
    kinds = Counter(KIND.get(kmap.get(k, k), kmap.get(k, k) or "?") for k in (get(r, f.get("kind")) for r in st))
    m["kinds"] = dict(kinds)
    bmap = rec.get("by_map", {})  # a table that has no author column: read the author off another one

    def who(r):
        raw = get(r, f.get("by"))
        return bmap.get(raw, raw)
    by = Counter(who(r) or "(no author field)" for r in st)
    m["by"] = dict(by.most_common(6))
    m["by_person"] = sum(n for who, n in by.items() if who in person)
    m["standing"] = dict(Counter((get(r, f.get("standing")) or "(no standing field)").strip().lower() for r in st))
    if f.get("status"):
        m["status"] = dict(Counter((get(r, f["status"]) or "").strip().lower() for r in st).most_common(6))
    whens = [w for w in (get(r, f.get("when")) for r in rows) if w]
    if whens:
        ts = sorted(datetime.fromisoformat(w) for w in whens)
        m["first"], m["last"] = ts[0].strftime("%m-%d %H:%M"), ts[-1].strftime("%m-%d %H:%M")
        m["hours"] = round((ts[-1] - ts[0]).total_seconds() / 3600, 1)
        m["distinct_times"] = len(set(whens))
    else:
        m["last"] = datetime.fromtimestamp(os.path.getmtime(path)).strftime("%m-%d %H:%M") + " (file)"
    # What each statement rests on: is the file there, and is it still the file that was read?
    cited = exists = printed = current = 0
    filed = own_cited = found = 0
    shares = []
    cache = {}
    for r in st:
        files = basis_files(get(r, f.get("basis")))
        stored = get(r, f.get("fingerprint"))
        if files:
            cited += 1
            rel, sha = files[0][0], files[0][1] or stored
            full = os.path.join(root, rel)
            if os.path.isfile(full):
                exists += 1
                if sha:
                    printed += 1
                    current += fingerprint_ok(full, sha)
        if who(r) in person:
            filed += 1
            if files and os.path.normcase(os.path.normpath(os.path.join(root, files[0][0]))) in own:
                own_cited += 1
                full = os.path.join(root, files[0][0])
                if full not in cache:
                    cache[full] = open(full, encoding="utf-8", errors="replace").read().lower()
                s = share_of_words(get(r, f.get("text")) or "", cache[full])
                if s is not None:
                    shares.append(s)
                    found += s >= 0.8
    m["basis"] = {"cite a file": cited, "file exists": exists, "with a fingerprint": printed, "fingerprint still matches": current}
    m["person"] = {"filed under the person": filed, "citing the person's own words": own_cited,
                   "words found there (80% or more)": found,
                   "median share of words found": round(statistics.median(shares), 2) if shares else None}
    return m


def assess_git(root):
    def git(*a):
        return subprocess.run(["git", "-C", root, *a], capture_output=True, text=True, encoding="utf-8", errors="replace").stdout
    if git("rev-parse", "--is-inside-work-tree").strip() != "true":
        return None
    commits = [c.split("\x1f") for c in git("log", "--format=%an%x1f%aI%x1f%s%x1f%b%x1e").split("\x1e") if c.strip()]
    commits = [[p.strip() for p in c] for c in commits if len(c) == 4]
    days = Counter(c[1][:10] for c in commits)
    subj = [c[2] for c in commits]
    claim = re.compile(r"\d[\d,]*\s*(/\s*\d[\d,]*\s*)?(xunit|unit|tests?|pass|green|fps|ledger|findings|requirements?)", re.I)
    points = re.compile(r"^(Refs|Override-Reason|Verified-By|Run):", re.I | re.M)
    rewrites = sum(bool(re.match(r"(rebase|reset|commit \(amend\))", l)) for l in git("reflog", "--format=%gs").splitlines())
    return {"commits": len(commits), "first": min(c[1] for c in commits)[:16], "last": max(c[1] for c in commits)[:16],
            "days": len(days), "most in one day": max(days.values()), "authors": dict(Counter(c[0] for c in commits)),
            "subjects of two words or fewer": sum(len(s.split()) <= 2 for s in subj),
            "median words in a subject": int(statistics.median(len(s.split()) for s in subj)),
            "subjects that claim a counted result": sum(bool(claim.search(s)) for s in subj),
            "of those, with a line that points at a run or a document": sum(bool(claim.search(c[2])) and bool(points.search(c[3])) for c in commits),
            "local history rewritten (reflog entries)": rewrites}


def main():
    args = sys.argv[1:]
    if not args:
        sys.exit(__doc__)
    mapping = json.load(open(args[0], encoding="utf-8"))
    person = set(mapping.get("person", []))
    out = []
    for s in mapping["situations"]:
        root = s["root"]
        own = {os.path.normcase(os.path.normpath(p)) for pat in s.get("own_words", []) for p in glob.glob(os.path.join(root, pat))}
        out.append({"situation": s["name"], "files of the person's own words": len(own),
                    "records": [assess_record(r, root, person, own) for r in s["records"]],
                    "git": assess_git(root) if s.get("git") else None})
    text = json.dumps(out, indent=1, ensure_ascii=False)
    if "--out" in args:
        open(args[args.index("--out") + 1], "w", encoding="utf-8").write(text + "\n")
    print(text)


if __name__ == "__main__":
    main()
