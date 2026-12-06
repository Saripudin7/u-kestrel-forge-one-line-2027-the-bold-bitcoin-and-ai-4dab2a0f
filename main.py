# SPDX-License-Identifier: MIT
"""One Line, 2027: The Bold Bitcoin and AI Call.

Writes a single bold, checkable prediction about Bitcoin and AI in 2027
to entry.txt in the output directory ($MAKEFUN_OUTPUT, default /output).
Python standard library only; fully deterministic.
"""
import os

ENTRY = (
    "In 2027, Bitcoin crosses $250,000 because AI agents, not humans, "
    "become its biggest net buyers \u2014 the first asset whose largest "
    "owner class is software, not people."
)

MAX_CHARS = 180


def main():
    text = ENTRY.strip()
    if text != ENTRY:
        raise SystemExit("entry must not have leading/trailing whitespace")
    if not text:
        raise SystemExit("entry is empty")
    if "\n" in text or "\r" in text:
        raise SystemExit("entry must be a single line")
    if "  " in text:
        raise SystemExit("entry must not contain double spaces")
    if len(text) > MAX_CHARS:
        raise SystemExit(
            "entry is %d characters, over the %d limit" % (len(text), MAX_CHARS)
        )
    out_dir = os.environ.get("MAKEFUN_OUTPUT", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(text)
    # Guard: verify what was written is exactly the validated entry.
    with open(path, encoding="utf-8") as f:
        written = f.read()
    if written != text:
        raise SystemExit("entry.txt content does not match the validated entry")


if __name__ == "__main__":
    main()
