"""Run with python3 -B test_exported_plan.py PATH_TO_CHECKPOINT_ZIP."""
import hashlib
from pathlib import Path
import re
import sys
import unittest
from zipfile import ZipFile

archive = Path(sys.argv.pop(1))
approved = '7bcac35454e0a7ce50fd2f0155e1f07688995f51ea44d021a516598c87955f43'
closure = (b'Closed by owner decision. Four matched sessions completed. The experimental fragment remains historical. '
           b'See the [sanitized pilot summary](evidence.md).\n')


class ExportedPlan(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        with ZipFile(archive) as z:
            cls.plan = z.read('docs/tasks/SDLC-001/plan.md')

    def test_exact_approved_prefix_and_sanitized_closure(self):
        headings = list(re.finditer(rb'^## Progress\n', self.plan, re.MULTILINE))
        self.assertEqual(len(headings), 1, 'Expected one real Progress heading')
        pos = headings[0].start()
        self.assertEqual(hashlib.sha256(self.plan[:pos]).hexdigest(), approved)
        self.assertEqual(self.plan[pos:], b'## Progress\n\n' + closure)

    def test_plan_steps_authority_and_recovery(self):
        self.assertEqual(re.findall(rb'^\| ([1-5]) \|', self.plan, re.MULTILINE), list(b'12345'[i:i+1] for i in range(5)))
        for criterion in (b'the line headed `## Progress`', b'Extra sessions beyond the agreed limit require authorization.',
                          b'On collision or unexpected changes, stop affected writes and retain evidence.',
                          b'Release, installation and promotion are separate decisions.'):
            self.assertIn(criterion, self.plan)


if __name__ == '__main__':
    unittest.main()
