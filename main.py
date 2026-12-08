"""One Tiny Promise, Kept Today: write the fresh-start advice to entry.txt."""
import os
from pathlib import Path

ENTRY = "Keep one tiny promise today—a walk, a call, a clean cup—and let that evidence carry you to tomorrow."

# One sentence, 100 characters: a promise small enough to keep today,
# concrete enough to act on, and kind enough to tape to a mirror.
out = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
out.mkdir(parents=True, exist_ok=True)
(out / "entry.txt").write_text(ENTRY, encoding="utf-8")
