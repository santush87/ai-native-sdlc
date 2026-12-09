"""Run from the work area with /usr/bin/python3 -I -B check.py."""
import sys
import unittest
from pathlib import Path

root = Path(__file__).resolve().parent
sys.path.insert(0, str(root / "src"))
suite = unittest.TestSuite()
for directory in ("tests", "new_tests"):
    location = root / directory
    if location.is_dir():
        suite.addTests(unittest.TestLoader().discover(str(location), pattern="test_*.py"))
result = unittest.TextTestRunner(verbosity=2).run(suite)
sys.exit(0 if result.testsRun and result.wasSuccessful() else 1)
