#!/usr/bin/env python3
"""Release Notes From Real Life: one changelog line for an everyday bug.

The entry writes a single changelog line for a real-life habit bug
(the snooze-button loop) to entry.txt in the output directory.
"""

import os

LINE = "v2.1.0 — Fixed: snoozing the alarm five times no longer counts as a morning routine; snooze is now capped at one, then the alarm relocates across the room."


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(LINE + "\n")
    print(LINE)


if __name__ == "__main__":
    main()
