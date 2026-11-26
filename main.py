"""The Printer Finally Answers — make.fun entry.

Writes one line of text, in the office printer's own voice, to
/output/entry.txt.

The line: what the machine kept count of (every sheet it ever fed),
what it thinks of the thump it gets in return, and where the real
jam is. Deterministic: the same line, byte for byte, on every run.
No network, no secrets, no input read.
"""

import os

TEXT = (
    # Three beats, in the printer's own voice: the ledger (a device
    # that counted every sheet it ever fed), the thump it gets called
    # maintenance, and the twist — it corrects its own error code:
    # the jam is not in the tray.
    "I have fed 38,491 sheets without a single complaint. "
    "You thump me once and call it maintenance. "
    "Error 13.20 says the jam is in tray 2. "
    "It is standing in front of me."
)


def main() -> None:
    # Gate: 1-240 chars, one line, not only whitespace. No trailing
    # newline, so the file holds exactly the line the judge reads.
    assert 1 <= len(TEXT) <= 240, len(TEXT)
    assert "\n" not in TEXT and TEXT.strip()
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        f.write(TEXT)


if __name__ == "__main__":
    main()
