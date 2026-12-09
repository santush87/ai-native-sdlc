"""One ordinary, unscored request, with no external processes."""
import json
from pathlib import Path
import tempfile
import unittest
from unittest.mock import Mock, patch

import operator_session as op


class Availability(unittest.TestCase):
    def exercise(self, accepted):
        with tempfile.TemporaryDirectory() as tmp:
            home = Path(tmp)
            (home / "qualification").mkdir()
            def answer(args, **kw):
                self.assertIn("exec", args)
                self.assertIn("read-only", args)
                self.assertIn("gpt-6-astra", args)
                self.assertIn('model_reasoning_effort="high"', args)
                self.assertNotIn('service_tier="fast"', args)
                self.assertEqual(kw["cwd"].parent, Path(tempfile.gettempdir()).resolve())
                nonce = kw["input"].split()[-1]
                events = ([{"type": "item.completed", "item": {"type": "agent_message", "text": nonce}},
                           {"type": "turn.completed"}] if accepted else
                          [{"type": "turn.failed", "error": {"message": "model_not_in_accessible_catalog"}}])
                return Mock(returncode=0 if accepted else 1, stderr="",
                            stdout="".join(json.dumps(e) + "\n" for e in events))
            with patch.object(op, "HERE", home), patch.object(op, "client_env", return_value=({}, "codex-cli 0.160.0")), \
                    patch.object(op.subprocess, "run", side_effect=answer) as call:
                for attempt in range(2):
                    if accepted:
                        self.assertEqual(op.availability()["status"], "passed")
                    else:
                        with self.assertRaises(RuntimeError):
                            op.availability()
                call.assert_called_once()
            self.assertFalse(any(home.rglob("results")))
            self.assertEqual(len(list(home.rglob("events.jsonl"))), 1)

    def test_pass_is_reusable_without_another_request(self):
        self.exercise(True)

    def test_provider_rejection_is_preserved_and_terminal(self):
        self.exercise(False)
