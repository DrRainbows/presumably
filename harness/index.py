"""List the harness files and compare them with the registry.

Usage (from the project folder):

    python harness/index.py             write harness/INDEX.md, print the counts,
                                                            and list links to files that do not exist
    python harness/index.py family 3    print the registry's names for family 3;
                                                            + marks a name that already has a file,
                                                            [7,16] the other families that list it

A product file is named after the product: lower case, a note in brackets
dropped, and every run of other characters turned into one hyphen
("Jama Connect" is jama-connect.md).
"""
import posixpath
import re
import sys
import unicodedata
from datetime import date
from pathlib import Path

HERE = Path(__file__).resolve().parent
PRODUCTS = HERE / "products"
FAMILIES = HERE / "families"
REGISTRY = HERE / "REGISTRY.md"


def slug(name):
    name = re.sub(r"\(.*?\)", " ", name).replace("&", " and ")
    name = unicodedata.normalize("NFKD", name)
    name = "".join(ch for ch in name if not unicodedata.combining(ch))
    return re.sub(r"[^a-z0-9]+", "-", name.lower()).strip("-")


def split_names(text):
    parts, depth, current = [], 0, ""
    for ch in text:
        if ch == "(":
            depth += 1
        elif ch == ")":
            depth -= 1
        if ch in ",;" and depth == 0:
            parts.append(current)
            current = ""
        else:
            current += ch
    parts.append(current)
    return [p.strip().rstrip(".") for p in parts if p.strip()]


def registry():
    """Return {family number: (title, [(group, [names])])} from the registry's family sections."""
    families, number = {}, None
    for line in REGISTRY.read_text(encoding="utf-8").splitlines():
        head = re.match(r"^### (\d+)\. (.+)$", line)
        if head:
            number = int(head.group(1))
            families[number] = (head.group(2).strip(), [])
            continue
        if line.startswith("## ") and families:
            number = None
        item = re.match(r"^- \*\*(.+?):\*\*\s*(.*)$", line)
        if number and item:
            families[number][1].append((item.group(1), split_names(item.group(2))))
    return families


def same(a, b):
    """True if two file names plainly mean the same product (equal, or one ends with the other)."""
    return a == b or a.endswith("-" + b) or b.endswith("-" + a)


def read_product(path):
    text = path.read_text(encoding="utf-8")
    title = re.search(r"^# (.+)$", text, re.M)
    family = re.search(r"\*\*Family:\*\*\s*(\d+)", text)
    memory = re.search(r"\*\*Memory for:\*\*\s*(.+)$", text, re.M)
    status = re.search(r"^## Status\s+(.+?)(?=^## )", text, re.M | re.S)
    status = status.group(1).strip() if status else ""
    if status.startswith("Checked"):
        how = "checked"
    else:
        found = re.search(r"known (well|in outline|thinly)", status)
        how = found.group(1) if found else "recalled"
    line = memory.group(1).strip() if memory else ""
    line = re.split(r"(?<=[a-z\)])\.\s", line)[0].rstrip(".")
    if len(line) > 150:
        cut = 147
        for link in re.finditer(r"\[[^\]]*\]\([^)]*\)", line):
            if link.start() < cut < link.end():
                cut = link.start()  # never cut a link in two
        line = line[:cut].rstrip() + "..."
    return {
        "file": path.name,
        "title": title.group(1).strip() if title else path.stem,
        "family": int(family.group(1)) if family else 0,
        "how": how,
        "memory": line,
    }


def from_here(line):
    """A product file writes its links from products/. Rewrite them so they work from this folder."""
    def fix(match):
        target = match.group(2)
        if re.match(r"[a-z][a-z0-9+.-]*:", target, re.I) or target.startswith("#"):
            return match.group(0)
        return f"{match.group(1)}({posixpath.normpath(posixpath.join('products', target))})"
    return re.sub(r"(\[[^\]]*\])\(([^)\s]+)\)", fix, line)


def family_titles():
    titles = {number: title for number, (title, _) in registry().items()}
    files = {}
    if FAMILIES.is_dir():
        for path in sorted(FAMILIES.glob("*.md")):
            head = re.match(r"^# (\d+)\. (.+)$", path.read_text(encoding="utf-8").splitlines()[0])
            if head:
                titles[int(head.group(1))] = head.group(2).strip()
                files[int(head.group(1))] = path.name
    return titles, files


def write_index():
    products = [read_product(p) for p in sorted(PRODUCTS.glob("*.md"))]
    titles, files = family_titles()
    counts = {}
    for p in products:
        counts[p["how"]] = counts.get(p["how"], 0) + 1
    order = ["checked", "well", "in outline", "thinly", "recalled"]
    summary = ", ".join(f"{counts[k]} {k}" for k in order if k in counts)
    out = [
        "# Index of harnesses",
        "",
        f"Written by index.py on {date.today().isoformat()}. Do not edit by hand; run the script again.",
        "",
        f"{len(products)} product files and {len(files)} family files. How well each product is known: {summary}.",
        "\"Checked\" means probes passed against an installed copy. The other words say how well the assistant",
        "knew the product when it wrote the file from memory.",
        "",
    ]
    for number in sorted(set(titles) | {p["family"] for p in products}):
        members = [p for p in products if p["family"] == number]
        if not members and number not in files:
            continue
        title = titles.get(number, "No family given")
        link = f" ([family file](families/{files[number]}))" if number in files else ""
        out += [f"## {number}. {title}{link}", ""]
        for p in sorted(members, key=lambda p: p["title"].lower()):
            tail = f": {from_here(p['memory'])}" if p["memory"] else ""
            out.append(f"- [{p['title']}](products/{p['file']}) ({p['how']}){tail}")
        out.append("")
    (HERE / "INDEX.md").write_text("\n".join(out), encoding="utf-8", newline="\n")
    print(f"{len(products)} product files, {len(files)} family files: {summary}")
    for number in sorted(titles):
        n = sum(1 for p in products if p["family"] == number)
        if n:
            print(f"  {number:>2}. {titles[number]}: {n}")
    broken = broken_links()
    print(f"links to files that do not exist: {len(broken)}")
    for line in broken:
        print("  " + line)


def broken_links():
    """Links from a harness file to a .md or .py file that is not there."""
    found = []
    for path in sorted(HERE.glob("*.md")) + sorted(PRODUCTS.glob("*.md")) + sorted(FAMILIES.glob("*.md")):
        for match in re.finditer(r"\]\(([^)#]+?\.(?:md|py))\)", path.read_text(encoding="utf-8")):
            if not (path.parent / match.group(1)).resolve().exists():
                found.append(f"{path.name} -> {match.group(1)}")
    return found


def show_family(number):
    families = registry()
    have = [p.stem for p in PRODUCTS.glob("*.md")]
    elsewhere = {}
    for other, (_, groups) in families.items():
        if other == number:
            continue
        for _, names in groups:
            for name in names:
                elsewhere.setdefault(slug(name), set()).add(other)
    title, groups = families[number]
    print(f"{number}. {title}")
    for group, names in groups:
        shown = []
        for name in names:
            s = slug(name)
            mark = "+" if any(same(s, h) for h in have) else ""
            also = sorted({n for key, found in elsewhere.items() if same(s, key) for n in found})
            shown.append(mark + name + (str(also).replace(" ", "") if also else ""))
        print(f"  {group}: " + "; ".join(shown))


if __name__ == "__main__":
    sys.stdout.reconfigure(encoding="utf-8", errors="replace")
    if len(sys.argv) == 3 and sys.argv[1] == "family":
        show_family(int(sys.argv[2]))
    else:
        write_index()
