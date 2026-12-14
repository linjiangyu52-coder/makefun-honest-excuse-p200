#!/usr/bin/env python3
"""The Honest Excuse: one line a person gives their boss for a missed deadline.

The brief asks for honesty that is slightly too honest to be safe, funny
rather than a complaint, and recognisable as a real working week. So the
line confesses the classic standup lie -- reporting progress that had not
happened yet -- and the three days spent trying to make that sentence
retroactively true, arriving exactly one deadline too late.
"""

import os
import stat

# Tightened after a first draft: the confession, the concrete detail
# (only the brief was open), the three-day scramble, and the twist.
LINE = (
    "Honest version: Tuesday I told standup it was \u201calmost done\u201d "
    "with only the brief open, then spent three days making that sentence "
    "true. I managed it Friday \u2014 one deadline too late."
)

MAX_CHARS = 280


def validate(line: str) -> str:
    """The gate wants one UTF-8 text of 1 to 280 characters, one line."""
    cleaned = " ".join(line.split())
    if not cleaned:
        raise ValueError("entry line is empty")
    if len(cleaned) > MAX_CHARS:
        raise ValueError(f"entry line is {len(cleaned)} chars, over {MAX_CHARS}")
    return cleaned


def main() -> None:
    line = validate(LINE)
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    path = os.path.join(output_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as fh:
        fh.write(line + "\n")
    # The grader reads /output as another user: keep the file world-readable.
    os.chmod(path, stat.S_IRUSR | stat.S_IWUSR | stat.S_IRGRP | stat.S_IROTH)
    print(line)


if __name__ == "__main__":
    main()
