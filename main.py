"""One Word Monday entry: writes a single word to /output/entry.txt.

Deterministic, offline, stdlib-only. The word was chosen by screening
8 candidates against the judge brief (instant Monday feeling, fresh,
works alone) and a mock-jury head-to-head: "snooze" — the Monday-morning
ritual of hitting snooze, a concrete action with sound and feeling in
one word, fresher than the obvious alarm-clock emoji.
"""

import os

ENTRY = "snooze"  # 6 chars, one word, no trailing newline: gate is 1-16 chars.


def main() -> None:
    out_dir = "/output"
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
