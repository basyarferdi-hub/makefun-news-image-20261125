"""Entry for make.fun bounty: Sum up 25 November's world news in one image.

Writes the entry image -- a one-page collage of the world news of Wednesday
25 November 2026, stored in this repo as base64 in entry_data.py -- to
entry.png in the output directory, byte for byte.
Deterministic: every run writes exactly the same bytes.
No network access, no dependencies beyond the standard library.
"""

import base64
import sys
from pathlib import Path

from entry_data import PNG_B64


def target_path() -> Path:
    if len(sys.argv) > 1:
        # Optional explicit target, used for local testing only.
        return Path(sys.argv[1])
    grader_dir = Path("/output")
    try:
        grader_dir.mkdir(parents=True, exist_ok=True)
        probe = grader_dir / ".write_probe"
        probe.write_text("", encoding="utf-8")
        probe.unlink()
        return grader_dir / "entry.png"
    except OSError:
        local = Path("output")
        local.mkdir(parents=True, exist_ok=True)
        return local / "entry.png"


def main() -> None:
    dst = target_path()
    dst.parent.mkdir(parents=True, exist_ok=True)
    dst.write_bytes(base64.b64decode(PNG_B64))


if __name__ == "__main__":
    main()
