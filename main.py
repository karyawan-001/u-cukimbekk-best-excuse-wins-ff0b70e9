"""Best Excuse Wins — a one-line excuse writer.

The program assembles a single-sentence excuse for a missed deadline
from three beats (done, polished, late) and writes it to entry.txt in
the output directory the harness provides.
"""

import os
import sys

# The three beats of the excuse, in the order they are spoken.
BEATS = [
    "I finished it",
    "then spent three hours making it perfect",
    "and now it is perfectly late",
]

MIN_CHARS = 1
MAX_CHARS = 140


def build_excuse() -> str:
    """Join the beats into one sentence ending with a full stop."""
    line = ", ".join(BEATS) + "."
    if not line.strip():
        raise ValueError("excuse must not be blank")
    return line


def main() -> int:
    excuse = build_excuse()
    if not MIN_CHARS <= len(excuse) <= MAX_CHARS:
        print(
            f"excuse is {len(excuse)} characters, "
            f"outside the {MIN_CHARS}-{MAX_CHARS} gate",
            file=sys.stderr,
        )
        return 1
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as handle:
        handle.write(excuse)
    print(f"wrote {len(excuse)} characters to {path}")
    print(excuse)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
