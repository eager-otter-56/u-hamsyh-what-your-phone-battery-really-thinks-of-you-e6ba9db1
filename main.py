"""Sounds Good, Three Times.

A phone battery at 3% delivers its verdict: forty minutes spent
drafting three identical versions of the same two-word reply.
The joke is the waste itself -- all that charge, spent saying
nothing, three times over, in exactly the same words.
"""

import os
from pathlib import Path

# Kept as one literal so the exact 98-character entry is auditable at a glance.
ENTRY = 'I’m dying at 3% because you spent forty minutes drafting three identical versions of "Sounds good.'


def main() -> None:
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(ENTRY, encoding="utf-8")


if __name__ == "__main__":
    main()
