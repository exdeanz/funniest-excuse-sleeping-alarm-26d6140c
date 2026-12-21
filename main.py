"""Funniest excuse for sleeping through your alarm.

Writes one short line — a half-asleep excuse, muttered first thing —
to entry.txt in MAKEFUN_OUTPUT_DIR (or the current directory).
"""

import os

LINE = (
    "My alarm rang at 6:04, I mumbled 'five more minutes' at it in my sleep, "
    "and woke up at eleven still mid-sen\u2014"
)


def main() -> None:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", ".")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
