"""One Tiny Promise, Kept Today.

Entry for the make.fun bounty "One Line, Anyone: Advice for a Fresh
Start". The program writes a single sentence of advice for someone
starting over to entry.txt in the output directory.
"""

import os
from pathlib import Path

# One sentence, 100 characters. The advice is deliberately small: a
# fresh start rarely needs a grand plan, it needs one kept promise
# today that becomes evidence tomorrow.
ENTRY = (
    "Keep one tiny promise today—a walk, a call, a clean cup—"
    "and let that evidence carry you to tomorrow."
)


def main() -> None:
    # The bounty asks for one line of at most 120 characters; fail
    # loudly rather than write an entry that breaks the rule.
    assert len(ENTRY) <= 120, len(ENTRY)
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(ENTRY, encoding="utf-8")


if __name__ == "__main__":
    main()
