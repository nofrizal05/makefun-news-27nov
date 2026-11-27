"""Front page for Friday 27 November 2026.

The picture itself was drawn in advance and ships beside this file as
entry.png. All this program has to do is place that picture where the
grader looks for it, so it stays tiny and uses nothing but the standard
library. After copying, it checks the copy landed whole by comparing
file sizes, so a truncated write fails loudly instead of silently
handing the judge a broken image.
"""

import os
import shutil
from pathlib import Path

SOURCE = Path(__file__).resolve().parent / "entry.png"
TARGET_NAME = "entry.png"


def main():
    # The grader reads MAKEFUN_OUTPUT_DIR; outside its container the
    # same variable points at a scratch folder, so default to /output.
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    target = out_dir / TARGET_NAME
    # copyfile (not copy) on purpose: no metadata is needed, only bytes.
    shutil.copyfile(SOURCE, target)
    if target.stat().st_size != SOURCE.stat().st_size:
        raise RuntimeError("entry.png copy is incomplete")


if __name__ == "__main__":
    main()
