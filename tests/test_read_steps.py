"""Run from the skill directory with python -m unittest discover -s tests."""
import hashlib
import json
from pathlib import Path
import subprocess
import sys
import tempfile
import unittest

from scripts.read_steps import snapshot, verify


ROOT = Path(__file__).resolve().parents[1]
FIRST = """## P001 — private passage summary
### Step 1 — P001-S001 — Edit — First
**Revision** 2 · **Review state** `pending` · **Reading status** `read`
**After** One.
#### P001-S001-R001 — Remark
**Applies to revision** 1
**Reader** Why?
**AI** Earlier explanation.
"""
REST = """<a name="p001-s002"></a>
### Step 2 — P001-S002 — Edit — private heading
**Review state** `accepted`
**Reading status** `unread`
private body
#### P001-S002-R001 — Remark
**Reading status** `read`
**AI** private reply
## P002 — private introduction
### Step 3 — P002-S001 — Lemma — Third
**Reading status** `read`
**Before** private history
**After** Three.
<details>
<summary>Before</summary>
private original
**Reading status** `unread`
</details>
### Step 4 — P002-S002 — Edit — private unmarked step
**Review state** `accepted`
## Review checks
private footer
"""


class SelectionTests(unittest.TestCase):
    def test_nonconsecutive_and_historical_qa(self):
        raw = (FIRST + REST).encode()
        selection = snapshot(raw)
        self.assertEqual(selection["sha256"], hashlib.sha256(raw).hexdigest())
        first, third = selection["steps"]
        self.assertEqual([first["number"], third["number"]], [1, 3])
        self.assertEqual(first["remarks"][0]["id"], "P001-S001-R001")
        self.assertIn("**Applies to revision** 1", first["remarks"][0]["text"])
        self.assertIn("Earlier explanation.", first["remarks"][0]["text"])
        self.assertIn("Three.", third["text"])
        self.assertNotIn("private", json.dumps(selection))
        self.assertNotIn("p001-s002", json.dumps(selection).lower())

    def test_no_status_inferred_from_examples_or_remarks(self):
        guide = (ROOT / "assets/guides.md").read_text(encoding="utf-8")
        fake = """## P003 — Passage
### P003-S001 — Edit — No marker
> **Reading status** `read`
<!-- **Reading status** `read` -->
~~~markdown
**Reading status** `read`
### Step 4 — P003-S002 — Example
**Reading status** `read`
~~~
**Before**
**Reading status** `read`
**After** No progress yet.
#### P003-S001-R001 — Remark
**AI** Example field
**Reading status** `read`
"""
        self.assertEqual(snapshot((guide + "\n" + fake).encode())["steps"], [])

    def test_status_reset_excludes_existing_remarks(self):
        raw = FIRST.replace("`read`", "`unread`").encode()
        self.assertEqual(snapshot(raw)["steps"], [])

    def test_output_check_rejects_leaks_omissions_and_stale_source(self):
        data = snapshot((FIRST + REST).encode())
        digest = data["sha256"]
        article = "P001-S001, P001-S001-R001, P002-S001"
        verify(data, digest, {"tex": article, "text": article})
        for bad in [article + " P001-S002", article + " P001-S001-R002",
                    article + " p002-s002-r001", "P001-S001"]:
            with self.subTest(bad=bad), self.assertRaises(ValueError):
                verify(data, digest, {"tex": article, "text": bad})
        with self.assertRaises(ValueError):
            verify(data, "old hash", {"tex": article})

    def test_rejects_ambiguous_input(self):
        cases = [FIRST + FIRST, FIRST.replace("**After**", "**Reading status** `unread`\n"),
                 FIRST.replace("P001-S001-R001", "P001-S002-R001"),
                 FIRST + "<details>\n", FIRST + "```\n",
                 FIRST.replace("**After**", "**Before**") + REST]
        for case in cases:
            with self.subTest(case=case), self.assertRaises(ValueError):
                snapshot(case.encode())

    def test_cli_never_edits_the_note(self):
        with tempfile.TemporaryDirectory() as folder:
            note = Path(folder, "reading note.md")
            for content, success in [(FIRST + REST, True), (FIRST + FIRST, False),
                                     (FIRST.replace("`read`", "`unread`"), True)]:
                raw = content.replace("\n", "\r\n").encode("utf-8-sig")
                note.write_bytes(raw)
                result = subprocess.run([sys.executable, str(ROOT / "scripts/read_steps.py"),
                                         str(note)], capture_output=True)
                self.assertEqual(result.returncode == 0, success)
                self.assertEqual(note.read_bytes(), raw)
                self.assertEqual(list(note.parent.iterdir()), [note])
                if success:
                    self.assertEqual(json.loads(result.stdout), snapshot(raw))
                else:
                    self.assertEqual(result.stdout, b"")
