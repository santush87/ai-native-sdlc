"""Follow-up checks from review of predecessor and child cleanup paths."""
import json
from unittest import TestCase
from unittest.mock import patch

import operator_session as op
import test_operator_session as contract


class InterruptedLaunch(TestCase):
    def setUp(self):
        self.slot = contract.SlotContract()
        self.slot.setUp()
        self.addCleanup(self.slot.doCleanups)

    def test_predecessor_timeout_blocks_next_even_with_zero_exit(self):
        for name in ("T1", "T1-replacement"):
            (self.slot.results / name / "elapsed.json").write_text('{"exit": 0, "timeout": true}')
        with self.assertRaises(RuntimeError):
            op.run_slot("T2")
        self.slot.spawn.assert_not_called()

    def test_communication_interrupt_reaps_child_and_preserves_partial_events(self):
        def interrupt(args, **kw):
            self.child = self.slot.fake_child(args, **kw)
            self.child.pid = 123
            self.child.communicate.side_effect = KeyboardInterrupt
            return self.child
        self.slot.spawn.side_effect = interrupt
        with patch.object(op.os, "killpg"), self.assertRaises(KeyboardInterrupt):
            op.run_slot("T2")
        self.child.wait.assert_called()
        self.assertTrue((self.slot.out / "events.jsonl").is_file())
