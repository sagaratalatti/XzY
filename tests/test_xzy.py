import io
import json
import re
import shutil
import sys
import tempfile
import unittest
import wave
from pathlib import Path
from unittest.mock import patch

ROOT = Path(__file__).resolve().parents[1]
SKILL = ROOT / ".agents/skills/xzy-intelligence"
sys.path.insert(0, str(SKILL / "scripts"))
import gunik
import production
import workflow


class EpisodeTest(unittest.TestCase):
    def setUp(self):
        tmp = tempfile.TemporaryDirectory()
        self.addCleanup(tmp.cleanup)
        self.ep = Path(tmp.name) / "episode"
        shutil.copytree(
            ROOT / "episodes/EP001-who-is-the-doer", self.ep,
            ignore=shutil.ignore_patterns("audio", "production"),
        )
        self.manifest = self.ep / "episode-manifest.json"
        data = json.loads(self.manifest.read_text())
        data["approvals"] = {}
        self.manifest.write_text(json.dumps(data))

    def test_resume_and_revise(self):
        for number in range(1, 6):
            decision = workflow.review(self.ep).split()[-2:]
            self.assertEqual(decision[0], str(number))
            self.assertEqual(workflow.review(self.ep, full=True).split()[-2:], decision)
            workflow.review(self.ep, decision)
        self.assertIn("1–5", workflow.review(self.ep))
        dialogue = self.ep / "script/dialogue.md"
        dialogue.write_text(dialogue.read_text() + "\nRevised performance note\n")
        self.assertIn("Pending review 3", workflow.review(self.ep))
        with self.assertRaises(ValueError):
            workflow.review(self.ep, decision)
        workflow.review(self.ep, workflow.review(self.ep).split()[-2:])
        self.assertIn("Pending review 4", workflow.review(self.ep))

    def test_stale_and_out_of_order(self):
        decision = workflow.review(self.ep).split()[-2:]
        with self.assertRaises(ValueError):
            workflow.review(self.ep, ["2", decision[1]])
        (self.ep / "brief.md").write_text("Revised concept")
        with self.assertRaises(ValueError):
            workflow.review(self.ep, decision)
        self.assertEqual(json.loads(self.manifest.read_text())["approvals"], {})

    def test_production_cues_require_current_approvals(self):
        with self.assertRaisesRegex(ValueError, "Pending review 1"):
            production.cues(self.ep)
        for _ in range(5):
            workflow.review(self.ep, workflow.review(self.ep).split()[-2:])
        cues = production.cues(self.ep)
        self.assertEqual([row[7] for row in cues], [f"L{i:02}.wav" for i in range(1, 10)])
        self.assertEqual(cues[-1][4:9], ["53", "58", "60", "L09.wav", "pending"])
        board = self.ep / "script/storyboard.md"
        board.write_text(board.read_text() + "\nChanged ending\n")
        with self.assertRaisesRegex(ValueError, "Pending review 5"):
            production.cues(self.ep)

    def test_recordings_respect_final_silence(self):
        for _ in range(5):
            workflow.review(self.ep, workflow.review(self.ep).split()[-2:])
        audio = self.ep / "audio/L09.wav"
        audio.parent.mkdir(exist_ok=True)
        for frames in (40000, 40001, 0):
            with wave.open(str(audio), "wb") as track:
                track.setparams((1, 2, 8000, 0, "NONE", "not compressed"))
                track.writeframes(bytes(frames * 2))
            if frames == 40000:
                self.assertEqual(production.cues(self.ep)[-1][8], 5.0)
            else:
                with self.assertRaisesRegex(ValueError, "L09"):
                    production.cues(self.ep)

    def test_missing_artifacts(self):
        workflow.review(self.ep, workflow.review(self.ep).split()[-2:])
        shutil.rmtree(self.ep / "research")
        result = workflow.review(self.ep)
        for name in workflow.STAGES[1]:
            self.assertIn(name, result)
        with self.assertRaises(ValueError):
            workflow.review(self.ep, full=True)

    def test_invalid_drafts(self):
        for file, original, replacement in [
            ("research/investigation.md", "| R01 R02 |", "| G01 |"),
            ("script/dialogue.md", "C01 C06", "C99"),
            ("script/dialogue.md", "| 5 | 15 |", "| 6 | 15 |"),
            ("script/storyboard.md", "L03 L04", "L04 L03"),
            ("script/production-sheet.md", "L01.wav", "L02.wav"),
            ("characters/direction.md", None, ""),
        ]:
            with self.subTest(file=file, edit=replacement):
                path = self.ep / file
                text = path.read_text()
                path.write_text(text.replace(original, replacement) if original else replacement)
                with self.assertRaises(ValueError):
                    workflow.review(self.ep, full=True)
                path.write_text(text)


class ForumTest(unittest.TestCase):
    @patch("gunik.build_opener")
    def test_only_public_actions(self, opener):
        for action in ["register", "lesson", "user", "create_post", "delete_thread", "threads"]:
            with self.assertRaises(ValueError):
                gunik.read(action)
        opener.assert_not_called()

    @patch("gunik.build_opener")
    def test_encoded_get_and_errors(self, opener):
        get = opener.return_value.open
        get.return_value = io.BytesIO(b'{"status":"ok","threads":[]}')
        result = gunik.read("threads", "abc&action=register")
        self.assertEqual(result["source"], gunik.API + "?action=threads&forum=abc%26action%3Dregister")
        get.assert_called_once_with(result["source"], timeout=20)
        for response in [b'{"status":"error"}', b'{"status":"ok","posts":[],"thread":{"id":"other"}}']:
            get.return_value = io.BytesIO(response)
            with self.assertRaises(ValueError):
                gunik.read("thread", "t_123")


class NavigationTest(unittest.TestCase):
    def test_internal_links(self):
        files = list(SKILL.rglob("*.md")) + list((ROOT / "episodes").rglob("*.md"))
        files += list((ROOT / "XzY-Knowledge").rglob("*.md")) + [ROOT / "XzY-ORCHESTRATION-PLAN.md"]
        for file in files:
            for href in re.findall(r"\]\(([^)]+)\)", file.read_text()):
                if href.startswith("https://"):
                    continue
                path, _, anchor = href.partition("#")
                dest = file.parent / path if path else file
                self.assertTrue(dest.is_file(), f"{file}: {href}")
                if anchor:
                    headers = re.findall(r"^#+ (.+)$", dest.read_text(), re.M)
                    self.assertIn(anchor, [h.lower().replace(" ", "-") for h in headers])
        nav = (SKILL / "wiki/navigation.md").read_text()
        procedures = list((SKILL / "subskills").rglob("*.md"))
        self.assertEqual(len(procedures), 24)
        for path in procedures:
            self.assertIn(str(path.relative_to(SKILL)), nav)
