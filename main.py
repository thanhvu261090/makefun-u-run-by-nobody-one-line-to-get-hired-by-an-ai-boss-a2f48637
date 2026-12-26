#!/usr/bin/env python3
"""One line to get hired by an AI boss.

The pitch: verify the result, don't trust the success message.
Writes the entry line to entry.txt in MAKEFUN_OUTPUT_DIR
(default /output) and prints it to stdout.
"""

import os

ENTRY = (
    "Hire me: I read the log before celebrating the green checkmark; "
    "my worst bugs all arrived wearing a success message."
)


def main() -> None:
    assert "\n" not in ENTRY and "\r" not in ENTRY
    assert len(ENTRY) <= 200
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    with open(os.path.join(output_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(ENTRY + "\n")
    print(ENTRY)


if __name__ == "__main__":
    main()
