"""Compatibility inputs for the original isolated preview.1 to preview.2 commands."""

import json
from pathlib import Path
import subprocess

from preview import CORE, ENTRY, LOCK, candidate, digest, require

SOURCE = Path(__file__).resolve().parents[1]
REVISION = "0ac2ec08c3511711ec250c44ec87339ad36b5438"
OLD_CORE = "35534f364b695900333c12bfac8e7bb78d2634da02058ec82ce6d35614bfd49b"
OLD_MANIFEST = "57f05ebd6779c67a08048ee6dcb6cd52bbc0bec772633e4dc53b57ed80ef5a62"
NEW_MANIFEST = "8a153de33ec5c02fb57f9e22e9dfbfdf24949e87beb7fea17358c179fe9043d1"


def original_pair():
    files = candidate()
    new = json.loads(files[LOCK])
    require(new["manifest_sha256"] == NEW_MANIFEST, "Expected the preview.2 kit")
    old_core = subprocess.check_output(
        ["git", "--no-optional-locks", "--no-lazy-fetch", "cat-file", "blob",
         REVISION + ":core/engineering.md"], cwd=SOURCE)
    require(digest(old_core) == OLD_CORE, "Original core unavailable")

    old = dict(new, version="0.1.0-preview.1", revision=REVISION,
               manifest_sha256=OLD_MANIFEST, managed={CORE: OLD_CORE})
    return (old_core, files[ENTRY], old), (files[CORE], files[ENTRY], new)
