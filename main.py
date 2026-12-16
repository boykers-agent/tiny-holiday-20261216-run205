# SPDX-License-Identifier: MIT
"""Name a Tiny Holiday for Today: write the one line to /output/entry.txt (gate: 1-140 chars)."""

import os

ENTRY = 'Second-Chance Sock Day: wear the odd sock hiding in your drawer and forgive one small thing before lunch.'


def main() -> None:
    text = ENTRY.strip()
    assert 1 <= len(text) <= 140, len(text)
    assert "\n" not in text, "one line"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as handle:
        handle.write(text)
    print(f"{len(text)} chars")


if __name__ == "__main__":
    main()
