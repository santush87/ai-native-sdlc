"""SDLC-001 launcher contract. All child processes are substitutes."""
import json
from pathlib import Path
import tempfile
import unittest
from unittest.mock import Mock, patch

import operator_session as op


class SlotContract(unittest.TestCase):
    def setUp(self):
        temp = tempfile.TemporaryDirectory()
        self.addCleanup(temp.cleanup)
        home = Path(temp.name)
        self.root = home / "fixture"
        self.root.mkdir()
        (self.root / "file").write_text("unchanged")
        self.results = home / "results"
        self.out = self.results / "T2"
        for name in ("T1", "T1-replacement"):
            previous = self.results / name
            previous.mkdir(parents=True)
            (previous / "elapsed.json").write_text('{"exit": 0}')
            (previous / "deterministic.json").write_text('{"final_deterministic_pass": true}')
            (previous / "events.jsonl").write_text('{"type":"turn.completed"}\n')
        self.original = op.inventory(self.results / "T1")
        self.prompt = home / "prompt.txt"
        self.prompt.write_bytes(b"frozen prompt")
        base = home / "qualification"
        base.mkdir()
        (base / "events.jsonl").write_text("probe receipt")
        for manifest in ("freeze.json", "freeze-v4.json"):
            (home / manifest).write_text("{}")
        (base / "passed.json").write_text(json.dumps({
            "comparison": {}, "catalog": {}, "freeze_sha256": op.sha(home / "freeze.json"),
            "events": "events.jsonl", "events_sha256": op.sha(base / "events.jsonl"),
        }))
        frozen = {"roots": {"T2": str(self.root)}, "initial": {"T2": op.inventory(self.root)},
                  "original_t1_files": self.original, "client": "codex-cli 0.160.0"}
        for obj, attr, value in [
            (op, "HERE", home), (op, "SERIES", home),
            (op, "material_check", Mock(return_value=frozen)),
            (op, "comparable", Mock(return_value={})),
            (op, "scope_probe", Mock(return_value=({}, [], "passed"))),
            (op, "global_guidance", Mock(return_value="generic")),
            (op, "model_capabilities", Mock(return_value={})),
            (op, "observe", Mock(return_value={})),
            (op, "score", Mock(return_value={"final_deterministic_pass": True})),
            (op.subprocess, "check_output", Mock(return_value="codex-cli 0.160.0\n")),
            (op.subprocess, "run", Mock(return_value=Mock(returncode=0, stdout="Logged in using ChatGPT", stderr=""))),
        ]:
            self.replace(obj, attr, value)
        self.reply = {"type": "turn.completed"}
        self.status = 0
        self.spawn = self.replace(op.subprocess, "Popen", Mock(side_effect=self.fake_child))

    def replace(self, obj, attr, value):
        context = patch.object(obj, attr, value, create=True)
        self.addCleanup(context.stop)
        return context.start()

    def fake_child(self, args, **kwargs):
        kwargs["stdout"].write((json.dumps(self.reply) + "\n").encode())
        return Mock(returncode=self.status)

    def test_completed_launch_records_exact_client_and_prompt(self):
        op.run_slot("T2")
        self.spawn.assert_called_once()
        data = json.loads((self.out / "setup.json").read_text())
        self.assertEqual(data["client"], "codex-cli 0.160.0")
        self.assertEqual(data["prompt_sha256"], op.sha(self.prompt))
        self.assertEqual(data["argv"] + ["-"], self.spawn.call_args.args[0])
        self.assertEqual(op.inventory(self.results / "T1"), self.original)
        self.assertTrue((self.out / "deterministic.json").is_file())

    def test_version_mismatch_prevents_launch(self):
        op.subprocess.check_output.return_value = "codex-cli 0.159.0"
        with self.assertRaisesRegex(RuntimeError, "version"):
            op.run_slot("T2")
        self.spawn.assert_not_called()
        self.assertFalse(self.out.exists())

    def test_missing_prompt_does_not_consume_slot(self):
        self.prompt.unlink()
        with self.assertRaises(FileNotFoundError):
            op.run_slot("T2")
        self.spawn.assert_not_called()
        self.assertFalse(self.out.exists())

    def test_failed_spawn_releases_reservation_for_retry(self):
        self.spawn.side_effect = OSError("could not start")
        with self.assertRaisesRegex(OSError, "could not start"):
            op.run_slot("T2")
        self.assertFalse(self.out.exists())
        self.spawn.side_effect = self.fake_child
        op.run_slot("T2")
        self.assertEqual(self.spawn.call_count, 2)

    def test_rejection_after_launch_is_consumed_without_behavior_grade(self):
        self.reply = {"type": "turn.failed", "error": {"message": "model_not_in_accessible_catalog"}}
        self.status = 1
        with self.assertRaises(RuntimeError):
            op.run_slot("T2")
        before = op.inventory(self.out)
        self.assertIn("model_not_in_accessible_catalog", (self.out / "events.jsonl").read_text())
        self.assertEqual(json.loads((self.out / "elapsed.json").read_text())["exit"], 1)
        op.observe.assert_not_called()
        with self.assertRaises(RuntimeError):
            op.run_slot("T2")
        self.spawn.assert_called_once()
        self.assertEqual(op.inventory(self.out), before)

    def test_in_flight_slot_excludes_second_launch(self):
        def during_spawn(*args, **kwargs):
            with self.assertRaises((RuntimeError, FileExistsError)):
                op.run_slot("T2")
            return self.fake_child(*args, **kwargs)
        self.spawn.side_effect = during_spawn
        op.run_slot("T2")
        self.spawn.assert_called_once()

    def test_existing_partial_evidence_is_never_replaced(self):
        self.out.mkdir()
        (self.out / "events.jsonl").write_bytes(b"original partial evidence")
        before = op.inventory(self.results)
        with self.assertRaises(RuntimeError):
            op.run_slot("T2")
        self.assertEqual(op.inventory(self.results), before)
        self.spawn.assert_not_called()
