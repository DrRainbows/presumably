"""Third pass, SysML v2 half: list the fields that requirement, satisfy, verification and allocation
types add, and check whether any field on any type records who, when or approval status.

Data: JSON schemas from github.com/Systems-Modeling/SysML-v2-API-Services (master, pulled 2026-11-18),
folder conf/json/schema/metamodel. Files needed: Element, ReferenceUsage, LibraryPackage, Documentation,
ConcernUsage, SatisfyRequirementUsage, VerificationCaseUsage, AllocationUsage, RequirementVerificationMembership.
Element.json is the union of every type's fields; the other files are single concrete types.
Fetch them into a folder of their own, separate from this script, and run:
  python -I third_pass_sysml_fields.py <folder holding those .json files>
"""
import json, sys, os, re
d = sys.argv[1]
def props(t):
    j = json.load(open(os.path.join(d, t + ".json"), encoding="utf-8"))
    out = set()
    def walk(x):
        if isinstance(x, dict):
            p = x.get("properties")
            if isinstance(p, dict):
                out.update(p.keys())
            for v in x.values():
                walk(v)
        elif isinstance(x, list):
            for v in x:
                walk(v)
    walk(j)
    return out
leaf = ["ReferenceUsage", "LibraryPackage", "Documentation", "RequirementVerificationMembership"]
common = set.intersection(*[props(t) for t in leaf])
print("fields on every element (%d):" % len(common), " ".join(sorted(common)))
base = props("ReferenceUsage")
print("plain usage has", len(base), "fields")
print("requirement (ConcernUsage) adds to a plain usage:", " ".join(sorted(props("ConcernUsage") - base)))
print("satisfy adds to requirement:", " ".join(sorted(props("SatisfyRequirementUsage") - props("ConcernUsage"))))
print("verification case adds to a plain usage:", " ".join(sorted(props("VerificationCaseUsage") - base)))
print("allocation adds to a plain usage:", " ".join(sorted(props("AllocationUsage") - base)))
print("requirement-verification membership adds:", " ".join(sorted(props("RequirementVerificationMembership") - common)))
allf = props("Element")
pat = re.compile("author|creat|modif|status|approv|version|date|time|sign|baselin|review|confiden|rationale|priority|risk", re.I)
print("of", len(allf), "fields across all types, names matching who/when/status words:", sorted(f for f in allf if pat.search(f)))
