# SPDX-License-Identifier: MIT
"""Name a Tiny Holiday for Today.

Gate: /output/entry.txt, UTF-8, 1-140 characters, one line.
The line names the holiday, gives one tiny ritual anyone can do today,
and ends on a small act of forgiveness - specific beats grand.
"""

import os

ENTRY = (
    "Second-Chance Sock Day: wear the odd sock hiding in your drawer "
    "and forgive one small thing before lunch."
)


def entry_text() -> str:
    text = ENTRY.strip()
    assert 1 <= len(text) <= 140, len(text)
    assert "\n" not in text, "one line"
    return text


def main() -> None:
    text = entry_text()
    out = os.environ.get("OUTPUT_PATH", "/output/entry.txt")
    os.makedirs(os.path.dirname(out), exist_ok=True)
    with open(out, "w", encoding="utf-8") as handle:
        handle.write(text)
    print(f"tiny-holiday entry: {len(text)} chars")
    print(text)


if __name__ == "__main__":
    main()
