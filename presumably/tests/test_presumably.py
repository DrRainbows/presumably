"""Run from the repository root:  python -m unittest discover -s tests -v"""
import contextlib
import io
import json
import os
import sys
import tempfile
import unittest

sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), ".."))
import presumably  # noqa: E402

XMI = """<?xml version="1.0" encoding="UTF-8"?>
<xmi:XMI xmi:version="20131001" xmlns:xmi="http://www.omg.org/spec/XMI/20131001"
 xmlns:uml="http://www.eclipse.org/uml2/5.0.0/UML"
 xmlns:Requirements="http://www.eclipse.org/papyrus/sysml/1.6/SysML/Requirements"
 xmlns:Blocks="http://www.eclipse.org/papyrus/sysml/1.6/SysML/Blocks">
 <uml:Model xmi:id="m" name="Demo">
  <packagedElement xmi:type="uml:Class" xmi:id="r1" name="Carry load"/>
  <packagedElement xmi:type="uml:Class" xmi:id="r2" name="Survive heat"/>
  <packagedElement xmi:type="uml:Class" xmi:id="b1" name="Bracket"/>
  <packagedElement xmi:type="uml:Activity" xmi:id="t1" name="Pull test"/>
  <packagedElement xmi:type="uml:Abstraction" xmi:id="a1" client="b1" supplier="r1"/>
  <packagedElement xmi:type="uml:Abstraction" xmi:id="a2" client="t1" supplier="r1"/>
 </uml:Model>
 <Requirements:Requirement xmi:id="s1" base_Class="r1" id="REQ-1" text="The bracket shall carry 2 kN."/>
 <Requirements:Requirement xmi:id="s2" base_Class="r2" id="REQ-2" text="HEAT_TEXT"/>
 <Blocks:Block xmi:id="s3" base_Class="b1"/>
 <Requirements:Satisfy xmi:id="s4" base_Abstraction="a1"/>
 <Requirements:Verify xmi:id="s5" base_Abstraction="a2"/>
</xmi:XMI>
"""


def run(d, *args):
    buf = io.StringIO()
    with contextlib.redirect_stdout(buf):
        presumably.main(["--dir", d] + list(args))
    return buf.getvalue()


class PresumablyTest(unittest.TestCase):
    def setUp(self):
        self.tmp = tempfile.TemporaryDirectory()
        self.root = self.tmp.name
        self.d = os.path.join(self.root, ".presumably")
        run(self.d, "init", "--me", "sam")

    def tearDown(self):
        self.tmp.cleanup()

    def gaps(self, *extra):
        return json.loads(run(self.d, "status", "--json", *extra))

    def fails(self, *args):
        with contextlib.redirect_stderr(io.StringIO()), self.assertRaises(SystemExit) as cm:
            run(self.d, *args)
        return cm.exception.code

    def test_init_makes_git_ignore_the_ledger(self):
        with open(os.path.join(self.d, ".gitignore")) as f:
            self.assertEqual(f.read().strip(), "*")

    def test_requirement_closes_only_when_satisfied_and_verified(self):
        run(self.d, "shall", "thing:rig/spine", "The spine shall bend 90 degrees without self-intersection.")
        self.assertEqual(self.gaps()["open"], ["me-0001"])
        run(self.d, "is", "thing:rig/spine", "Spine uses 12 bones with twist correction.", "--answers", "me-0001:satisfies")
        self.assertEqual(self.gaps()["open"], ["me-0001"])
        run(self.d, "is", "activity:bend-test#run-1", "Bent to 90 degrees, no intersection.", "--answers", "me-0001:verifies")
        self.assertEqual(self.gaps()["open"], [])

    def test_a_planned_check_counts_but_is_reported_as_plan_only(self):
        run(self.d, "shall", "thing:rig", "The rig shall export to FBX.", "--needs", "verifies")
        run(self.d, "is", "activity:export-test", "An export test is defined.", "--answers", "me-0001:verifies")
        self.assertEqual(self.gaps()["open"], [])
        self.assertIn("verifies 100% (plan only)", run(self.d, "show", "me-0001"))

    def test_agent_statements_are_assumptions_and_agents_cannot_decide(self):
        run(self.d, "shall", "thing:rig", "The rig shall run at 60 fps.", "--by", "agent:helper")
        self.assertEqual(self.gaps()["assumed"], ["me-0001"])
        self.assertEqual(self.fails("decide", "official", "me-0001", "--by", "agent:helper"), 2)
        run(self.d, "decide", "official", "me-0001", "--by", "sam")
        self.assertEqual(self.gaps()["assumed"], [])

    def test_promise_is_overdue_until_fully_done(self):
        run(self.d, "will", "activity:trade-study", "Compare two skinning methods.", "--due", "2020-01-01")
        g = self.gaps()
        self.assertEqual((g["open"], g["overdue"]), (["me-0001"], ["me-0001"]))
        run(self.d, "did", "activity:trade-study#1", "Tested dual quaternion.", "--mins", "90", "--answers", "me-0001:fulfils:0.5")
        self.assertEqual(self.gaps()["overdue"], ["me-0001"])
        run(self.d, "did", "activity:trade-study#2", "Tested linear blend.", "--mins", "60", "--answers", "me-0001:fulfils:0.5")
        g = self.gaps()
        self.assertEqual((g["open"], g["overdue"]), ([], []))

    def test_contradiction_stays_open_until_a_person_accepts_it(self):
        run(self.d, "shall", "thing:insert", "Insert position shall be within 0.5 mm.", "--needs", "")
        run(self.d, "is", "thing:insert#17", "Measured 0.8 mm off.", "--answers", "me-0001:contradicts")
        self.assertEqual(self.gaps()["contradicted"], [["me-0002", "me-0001"]])
        run(self.d, "decide", "accepted", "me-0002", "--by", "board", "--why", "stress analysis covers 1.0 mm")
        self.assertEqual(self.gaps()["contradicted"], [])

    def test_superseded_and_withdrawn_statements_drop_out(self):
        run(self.d, "shall", "thing:rig", "The rig shall have 40 bones.", "--needs", "")
        run(self.d, "shall", "thing:rig", "The rig shall have 60 bones.", "--needs", "", "--answers", "me-0001:supersedes")
        out = run(self.d, "list")
        self.assertIn("60 bones", out)
        self.assertNotIn("40 bones", out)
        run(self.d, "decide", "withdrawn", "me-0002", "--by", "sam")
        self.assertIn("40 bones", run(self.d, "list"))

    def test_statement_goes_stale_when_its_source_file_changes(self):
        p = os.path.join(self.root, "notes.txt")
        with open(p, "w") as f:
            f.write("limit is 12 kg")
        run(self.d, "is", "thing:rig", "Mass limit is 12 kg.", "--basis", "file:notes.txt")
        self.assertEqual(self.gaps()["stale"], [])
        with open(p, "w") as f:
            f.write("limit is 11 kg")
        self.assertEqual(self.gaps()["stale"], ["me-0001"])

    def test_broken_link_is_reported(self):
        run(self.d, "shall", "thing:rig", "x", "--needs", "")
        with open(os.path.join(self.d, "me.jsonl"), "a") as f:
            f.write(json.dumps({"t": "l", "id": "me-0002", "at": "2026-01-01T00:00:00+00:00", "by": "sam",
                                "from": "me-0001", "to": "obj-9999", "how": "flows-from"}) + "\n")
        self.assertEqual(self.gaps()["broken"], [["me-0001", "obj-9999"]])

    def test_diff_shows_unseen_changed_only_yours_and_contradictions(self):
        run(self.d, "shall", "thing:rig", "Objective A.", "--book", "obj", "--by", "lead", "--needs", "")
        run(self.d, "shall", "thing:rig", "Objective B.", "--book", "obj", "--by", "lead", "--needs", "")
        run(self.d, "saw", "obj-0001")
        d = json.loads(run(self.d, "diff", "me", "obj", "--json"))
        self.assertEqual((d["not_in_yours"], d["changed_since_seen"]), (["obj-0002"], []))
        run(self.d, "shall", "thing:rig", "Objective A, revised.", "--book", "obj", "--by", "lead", "--needs", "",
            "--answers", "obj-0001:supersedes")
        run(self.d, "will", "activity:extra", "Something nobody asked for.")
        run(self.d, "is", "thing:rig#1", "B is not true on unit 1.", "--answers", "obj-0002:contradicts")
        d = json.loads(run(self.d, "diff", "me", "obj", "--json"))
        self.assertEqual(d["changed_since_seen"], [["obj-0001", "obj-0003"]])
        self.assertEqual(d["not_in_yours"], ["obj-0002"])
        self.assertEqual(d["only_in_yours"], ["me-0002"])
        self.assertEqual(d["you_contradict"], [["me-0003", "obj-0002"]])

    def test_horizon_adds_up_minutes_and_lists_promises_due(self):
        run(self.d, "did", "thing:rig/spine#work", "Weight painting.", "--mins", "45")
        run(self.d, "did", "thing:rig/tail#work", "Tail bones.", "--mins", "30")
        run(self.d, "did", "activity:reading#1", "Read a paper.", "--mins", "20")
        run(self.d, "will", "activity:demo", "Show the rig.", "--due", "today")
        h = json.loads(run(self.d, "horizon", "day", "--json"))
        self.assertEqual(h["minutes"], 95)
        self.assertEqual(h["by_subject"], {"thing:rig": 75, "activity:reading": 20})
        self.assertEqual(h["due"], ["me-0004"])

    def test_export_holds_back_what_the_audience_may_not_read(self):
        run(self.d, "is", "thing:rig", "Private note.")
        run(self.d, "is", "thing:rig", "Team note.", "--readers", "team")
        run(self.d, "is", "thing:rig", "Public note.", "--readers", "public")
        out = os.path.join(self.root, "out.jsonl")
        run(self.d, "export", "team", out)
        with open(out) as f:
            text = f.read()
        self.assertIn("Team note", text)
        self.assertIn("Public note", text)
        self.assertNotIn("Private note", text)

    def test_bad_input_is_refused(self):
        self.assertEqual(self.fails("shall", "rig", "no subject type"), 2)
        self.assertEqual(self.fails("is", "thing:rig", "x", "--answers", "me-0099:verifies"), 2)

    def test_uml_import_reproduces_gaps_and_tracks_changes(self):
        p = os.path.join(self.root, "demo.uml")
        with open(p, "w", encoding="utf-8") as f:
            f.write(XMI.replace("HEAT_TEXT", "The bracket shall survive 120 C."))
        self.assertIn("4 new, 0 changed, 0 unchanged statements, 2 new links", run(self.d, "import-uml", p))
        g = self.gaps("--book", "obj")
        self.assertEqual(g["open"], ["obj-0002"])
        self.assertIn("(plan only)", run(self.d, "show", "obj-0001"))
        self.assertIn("0 new, 0 changed, 4 unchanged statements, 0 new links", run(self.d, "import-uml", p))
        run(self.d, "saw", "--all", "obj")
        with open(p, "w", encoding="utf-8") as f:
            f.write(XMI.replace("HEAT_TEXT", "The bracket shall survive 150 C."))
        self.assertIn("0 new, 1 changed, 3 unchanged", run(self.d, "import-uml", p))
        d = json.loads(run(self.d, "diff", "me", "obj", "--json"))
        self.assertEqual(len(d["changed_since_seen"]), 1)
        self.assertEqual(d["changed_since_seen"][0][0], "obj-0002")

    def test_focus_times_the_work_and_notes_attach_to_what_is_in_focus(self):
        run(self.d, "focus", "source:doc/spec", "reviewing section 3", "--title", "System spec rev C",
            "--where", "ref:library doc 123", "--at", "09:00")
        run(self.d, "note", "Leak rate has no check defined.", "--at", "09:20")
        run(self.d, "note", "Tank pressure is 300 psi.", "--about", "thing:tank", "--at", "09:30")
        run(self.d, "focus", "source:email/thermal-question", "answering", "--at", "09:45")
        run(self.d, "focus", "--stop", "--at", "10:05")
        d = json.loads(run(self.d, "day", "--json"))
        self.assertEqual(d["minutes"], 65)
        self.assertEqual(d["by_subject"], {"source:doc": 45, "source:email": 20})
        self.assertEqual(d["entries"][0]["notes"], 2)
        a = json.loads(run(self.d, "about", "source:doc/spec", "--json"))
        self.assertEqual((a["minutes"], a["sittings"]), (45, 1))
        self.assertEqual(len(a["statements"]), 3)  # the title and two notes
        self.assertIn("source:doc/spec", run(self.d, "show", "me-0004"))  # the tank note rests on the spec
        self.assertEqual(json.loads(run(self.d, "horizon", "day", "--json"))["minutes"], 65)

    def test_here_needs_something_in_focus(self):
        self.assertEqual(self.fails("is", "thing:rig", "x", "--here"), 2)
        self.assertEqual(self.fails("note", "x"), 2)

    def test_a_rewording_of_someone_elses_statement_is_a_proposal_not_a_change(self):
        run(self.d, "shall", "thing:tank", "The tank shall not leak.", "--book", "obj", "--by", "lead", "--needs", "")
        run(self.d, "shall", "thing:tank", "The tank shall leak less than 1e-6 sccs.", "--needs", "",
            "--answers", "obj-0001:proposes")
        run(self.d, "shall", "thing:tank", "The same, written as a supersede.", "--needs", "",
            "--answers", "obj-0001:supersedes")
        self.assertIn("shall not leak", run(self.d, "list", "--book", "obj"))
        d = json.loads(run(self.d, "diff", "me", "obj", "--json"))
        self.assertEqual(d["you_propose"], [["me-0001", "obj-0001"], ["me-0002", "obj-0001"]])

    def test_csv_import_and_outside_statements_cannot_be_decided_here(self):
        p = os.path.join(self.root, "reqs.csv")
        with open(p, "w", encoding="utf-8", newline="") as f:
            f.write("ID,Text,Parent\nSYS-1,The vehicle shall reach orbit.,\nSYS-2,The tank shall hold 300 psi.,SYS-1\n")
        self.assertIn("2 new, 0 changed, 0 unchanged statements, 1 new links",
                      run(self.d, "import-csv", p, "--parent-col", "Parent"))
        self.assertEqual(self.fails("decide", "official", "obj-0001", "--by", "sam"), 2)
        with open(p, "w", encoding="utf-8", newline="") as f:
            f.write("ID,Text,Parent\nSYS-1,The vehicle shall reach orbit.,\nSYS-2,The tank shall hold 350 psi.,SYS-1\n")
        self.assertIn("0 new, 1 changed, 1 unchanged statements, 1 new links",
                      run(self.d, "import-csv", p, "--parent-col", "Parent"))
        self.assertIn("350 psi", run(self.d, "list", "--book", "obj"))
        self.assertNotIn("300 psi", run(self.d, "list", "--book", "obj"))


if __name__ == "__main__":
    unittest.main()
