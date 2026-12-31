"""SDLC-018. Update only an isolated stock-report Git example from preview.1 to preview.2."""

from pathlib import Path
import sys

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
import update  # noqa: E402


def original_example(root):
    update.require(root.parent.name.startswith("sdlc018-") and root.name == "stock-report",
                   "Use a stock-report example under a private $TMPDIR/sdlc018-* directory")
    update.require(update.regular(root / update.ENTRY) != update.candidate()[update.ENTRY],
                   "Expected an integrated root entry")


if __name__ == "__main__":
    update.cli(original_example, __doc__)
