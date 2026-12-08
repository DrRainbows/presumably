"""Third pass, ERPNext half: classify the submittable record types by act and
compute what the source says about links, supersede fields, generic pointers and status words.

Data: ERPNext source, develop branch pulled 2026-11-15 (commit f6c7d5b1db8565799e749d575df799a4eeb6b1a8).
Fetch into a folder of its own, separate from this script:
  curl -sL https://codeload.github.com/frappe/erpnext/tar.gz/f6c7d5b1db8565799e749d575df799a4eeb6b1a8 | tar -xz -C <data folder> --wildcards '*/doctype/*/*.json'
Run:
  python -I third_pass_erp_acts.py <data folder>

The act classification (RAW below) is a hand judgment by one rater (Claude, 2026-11-18), made from the type
names and general knowledge of ERPNext. It needs a second rater. Everything else is computed from the source.
"Submittable" means the record type has a draft / submitted / cancelled lifecycle.
"""
import collections
import json
import os
import sys

root = sys.argv[1]
docs = {}
for dp, dn, fn in os.walk(root):
    base = os.path.basename(dp)
    f = base + ".json"
    if f in fn and os.path.basename(os.path.dirname(dp)) == "doctype":
        try:
            d = json.load(open(os.path.join(dp, f), encoding="utf-8"))
        except Exception:
            continue
        if isinstance(d, dict) and d.get("doctype") == "DocType" and d.get("name"):
            docs[d["name"]] = d

RAW = """
require: Budget; Dunning; Payment Order; Payment Request; Purchase Invoice; Sales Invoice; Request for Quotation; Contract Fulfilment Checklist; BOM; BOM Creator; Product Bundle; Proforma Invoice; Material Request; Pick List
commit: Bank Guarantee; Purchase Order; Supplier Quotation; Contract; Maintenance Schedule; Blanket Order; Production Plan; Work Order; Quotation; Sales Order; Stock Reservation Entry; Subcontracting Inward Order; Subcontracting Order
transform: Asset Capitalization; Asset Repair; Maintenance Visit; Job Card; Installation Note; Stock Entry
transfer: Invoice Discounting; Journal Entry; POS Invoice; Payment Entry; Share Transfer; Asset Movement; Delivery Note; Delivery Trip; Purchase Receipt; Shipment; Subcontracting Receipt
report: Bank Transaction; Cashier Closing; POS Closing Entry; POS Opening Entry; Asset Maintenance Log; Asset Value Adjustment; Supplier Scorecard Period; Sales Forecast; Project Update; Timesheet; Item Standard Cost; Packing Slip; Quality Inspection; Stock Reconciliation
decide: Period Closing Voucher
relate: Cost Center Allocation; Process Payment Reconciliation; Unreconcile Payment; Asset Shift Allocation; Landed Cost Voucher
identify: Asset; Serial and Batch Bundle
derived: Account Closing Balance; Advance Payment Ledger Entry; Exchange Rate Revaluation; GL Entry; POS Invoice Merge Log; Payment Ledger Entry; Process Deferred Accounting; Process Period Closing Voucher; Process Subscription; Repost Accounting Ledger; Repost Payment Ledger; Asset Depreciation Schedule; BOM Update Log; Repost Item Valuation; Stock Closing Entry; Stock Ledger Entry
other: Transaction Deletion Record; Telephony Call Type
"""
ORDER = ["require", "commit", "transform", "transfer", "report", "decide", "relate", "identify", "derived", "other"]
AB = {"require": "req", "commit": "com", "transform": "xfm", "transfer": "xfr", "report": "rep",
      "decide": "dec", "relate": "rel", "identify": "idn", "derived": "der", "other": "oth"}
ACT = {}
for line in RAW.strip().splitlines():
    k, v = line.split(":", 1)
    for nm in v.split(";"):
        ACT[nm.strip()] = k.strip()

TABLES = ("Table", "Table MultiSelect")


def fields(name):
    """Fields of a record type plus the fields of its line-item tables (one level)."""
    out = list(docs[name].get("fields") or [])
    for f in list(out):
        if f.get("fieldtype") in TABLES and f.get("options") in docs:
            out += docs[f["options"]].get("fields") or []
    return out


subs = sorted(n for n, d in docs.items() if d.get("is_submittable"))
N = len(subs)
print("record types loaded:", len(docs), "| submittable:", N,
      "| unmapped:", [n for n in subs if n not in ACT], "| mapped but absent:", [n for n in ACT if n not in subs])
print("by act:", "  ".join("%s %d" % (k, sum(1 for n in subs if ACT.get(n) == k)) for k in ORDER))

ACTOR = {"Customer", "Supplier", "Employee", "User", "Lead", "Prospect", "Shareholder", "Sales Person",
         "Sales Partner", "Driver", "Department"}
THING = {"Item", "Asset", "Serial No", "Batch", "BOM"}
ACTIVITY = {"Project", "Task", "Operation", "Work Order", "Job Card", "Routing", "Activity Type", "Workstation"}
PLACE = {"Warehouse", "Location", "Address"}
VALUE = {"Account", "Cost Center", "Currency", "Price List", "Finance Book"}

info = {}
for n in subs:
    fs = fields(n)
    own = docs[n].get("fields") or []
    links = set(f.get("options") for f in fs if f.get("fieldtype") == "Link" and f.get("options"))
    dyn = [f for f in fs if f.get("fieldtype") == "Dynamic Link"]
    party = any(f.get("fieldname") == "party" or f.get("options") == "party_type" for f in dyn)
    status = []
    for f in own:
        if f.get("fieldname") == "status" and f.get("fieldtype") == "Select":
            status = [s.strip() for s in (f.get("options") or "").split("\n") if s.strip()]
    info[n] = {
        "links": links,
        "dyn": len(dyn),
        "amended": any(f.get("fieldname") == "amended_from" for f in own),
        "lines": any(f.get("fieldtype") in TABLES for f in own),
        "actor": bool(links & ACTOR) or party,
        "thing": bool(links & THING),
        "activity": bool(links & ACTIVITY),
        "place": bool(links & PLACE),
        "value": bool(links & VALUE),
        "company": "Company" in links,
        "status": status,
        "per": sorted(f.get("fieldname") for f in own if (f.get("fieldname") or "").startswith("per_")),
    }


def count(key):
    return sum(1 for n in subs if info[n][key])


print("supersedes field (amended_from): %d of %d" % (count("amended"), N))
print("generic typed pointer (Dynamic Link) in the record or its line items: %d of %d" % (count("dyn"), N))
print("has line-item tables: %d of %d" % (count("lines"), N))
print("names an actor: %d | a thing: %d | an activity: %d | a place: %d | a value account: %d | the company itself: %d"
      % (count("actor"), count("thing"), count("activity"), count("place"), count("value"), count("company")))
none = [n for n in subs if not (info[n]["actor"] or info[n]["thing"] or info[n]["activity"])]
print("names no actor, thing or activity (%d):" % len(none), "; ".join("%s [%s]" % (n, AB[ACT.get(n, "other")]) for n in none))

sset = set(subs)
edges = sorted((a, b) for a in subs for b in info[a]["links"] if b in sset and b != a)
m = collections.Counter((ACT.get(a, "other"), ACT.get(b, "other")) for a, b in edges)
print("\nlinks between submittable types: %d (row points at column)" % len(edges))
print(" " * 10 + "".join("%5s" % AB[k] for k in ORDER) + "   out")
for r in ORDER:
    print("%-10s" % r + "".join("%5d" % m[(r, k)] for k in ORDER) + "%6d" % sum(m[(r, k)] for k in ORDER))
print("%-10s" % "in" + "".join("%5d" % sum(m[(r, k)] for r in ORDER) for k in ORDER))
linked = set(x for e in edges for x in e)
print("types with no link to or from another submittable type:", N - len(linked))

print("\nchains (record -> the submittable records it points at):")
for n in ["Material Request", "Request for Quotation", "Supplier Quotation", "Purchase Order", "Purchase Receipt",
          "Purchase Invoice", "Payment Entry", "Quotation", "Sales Order", "Delivery Note", "Sales Invoice",
          "Work Order", "Job Card", "Stock Entry", "Quality Inspection"]:
    if n in info:
        print("  %s [%s] -> " % (n, AB[ACT.get(n, "other")])
              + "; ".join("%s [%s]" % (b, AB[ACT.get(b, "other")]) for a, b in edges if a == n))

st = collections.Counter(s for n in subs for s in info[n]["status"])
print("\ntypes with a status list: %d of %d; distinct status words: %d" % (count("status"), N, len(st)))
print("status words (number of types):", "; ".join("%s %d" % (s, k) for s, k in st.most_common(60)))
GAPW = ("To ", "Partly", "Partially", "Partial", "Overdue", "Unpaid", "Pending", "Not ", "Unreconciled", "Open")
gt = [n for n in subs if any(any(w in s for w in GAPW) for s in info[n]["status"])]
print("types whose status list has an open-gap word: %d" % len(gt))
print("percent-complete fields:", "; ".join("%s: %s" % (n, ", ".join(info[n]["per"])) for n in subs if info[n]["per"]))

indeg = collections.Counter(b for a, b in edges)
print("most pointed-at:", "; ".join("%s [%s] %d" % (b, AB[ACT.get(b, "other")], k) for b, k in indeg.most_common(10)))
trees = sorted(n for n, d in docs.items() if d.get("is_tree"))
print("tree-structured types (%d):" % len(trees), "; ".join(trees))
allsub = [n for n in subs if ACT.get(n) in ("require", "commit", "transform", "transfer", "report")]
print("statement types that store an answered-fraction field or an open-gap status word: %d of %d"
      % (sum(1 for n in allsub if info[n]["per"] or n in gt), len(allsub)))
