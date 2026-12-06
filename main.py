# SPDX-License-Identifier: MIT
"""One Line, 2027: The Bold Bitcoin and AI Call.

Writes a single bold, checkable prediction about Bitcoin and AI in 2027
to entry.txt in the output directory ($MAKEFUN_OUTPUT, default /output).

The call: in 2027 Bitcoin crosses $250,000 because AI agents, not humans,
become its biggest net buyers — the first asset whose largest owner class
is software, not people. One line, no hedge, checkable in 2027.

Python standard library only; fully deterministic. The entry is validated
before it is written and verified again after the write, so the file the
judge reads is byte for byte the validated line.
"""
import hashlib
import os
import sys

ENTRY = (
    "In 2027, Bitcoin crosses $250,000 because AI agents, not humans, "
    "become its biggest net buyers \u2014 the first asset whose largest "
    "owner class is software, not people."
)

MIN_CHARS = 1
MAX_CHARS = 180
# Words the call must carry so the line stays on the brief: the asset, the
# actor and the year, all three, in one line.
REQUIRED_WORDS = ("Bitcoin", "AI", "2027")
OUTPUT_FILENAME = "entry.txt"


class EntryError(ValueError):
    """Raised when the entry line fails any gate check."""


def fail(message):
    raise EntryError(message)


def validate_entry(text):
    """Check the entry line against every gate rule, in order.

    Returns the validated line unchanged. Raises EntryError with a
    specific message on the first rule that fails, so a bad line can
    never reach the output file silently.
    """
    if text != text.strip():
        fail("entry must not have leading or trailing whitespace")
    if not text:
        fail("entry is empty")
    if len(text) < MIN_CHARS:
        fail(
            "entry is %d characters, below the %d minimum"
            % (len(text), MIN_CHARS)
        )
    if len(text) > MAX_CHARS:
        fail(
            "entry is %d characters, over the %d limit"
            % (len(text), MAX_CHARS)
        )
    if "\n" in text or "\r" in text:
        fail("entry must be a single line")
    if "\t" in text:
        fail("entry must not contain tabs")
    if any(ord(ch) < 0x20 for ch in text):
        fail("entry must not contain control characters")
    if "  " in text:
        fail("entry must not contain double spaces")
    for word in REQUIRED_WORDS:
        if word not in text:
            fail("entry must name %r" % word)
    return text


def resolve_output_dir():
    """Return the output directory, honouring $MAKEFUN_OUTPUT."""
    out_dir = os.environ.get("MAKEFUN_OUTPUT", "/output")
    if not out_dir:
        fail("MAKEFUN_OUTPUT is set but empty")
    return out_dir


def entry_digest(text):
    """SHA-256 hex digest of the entry, for the run report."""
    return hashlib.sha256(text.encode("utf-8")).hexdigest()


def write_entry(text, out_dir):
    """Write the validated entry and verify the file byte for byte.

    Returns the path written. Raises EntryError when the read-back
    content or its digest differs from the validated line, so a
    truncated or mangled write can never pass as a good entry.
    """
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, OUTPUT_FILENAME)
    with open(path, "w", encoding="utf-8", newline="") as f:
        f.write(text)
    with open(path, encoding="utf-8", newline="") as f:
        written = f.read()
    if written != text:
        fail("entry.txt content does not match the validated entry")
    if entry_digest(written) != entry_digest(text):
        fail("entry.txt digest does not match the validated entry")
    return path


def check_claim_parts(text):
    """Check the call itself stays bold and checkable, not just in gate.

    The line must stake a dollar threshold a reader in 2027 can check,
    name the actor that does the buying, and carry the contrast that
    makes the claim falsifiable (software owners vs people).
    """
    if "$" not in text or "250,000" not in text:
        fail("entry must stake a checkable dollar threshold")
    if "AI agents" not in text:
        fail("entry must name the AI actor doing the buying")
    if "not humans" not in text or "not people" not in text:
        fail("entry must carry the software-vs-people contrast")
    return text


def summarise_claim(text):
    """One-line summary of the checkable parts of the call, for the log."""
    return (
        "claim: Bitcoin crosses $250,000 in 2027; "
        "biggest net buyers are AI agents, not humans; "
        "largest owner class is software, not people "
        "(%d characters)" % len(text)
    )


def main():
    try:
        text = validate_entry(ENTRY)
        check_claim_parts(text)
        path = write_entry(text, resolve_output_dir())
    except EntryError as exc:
        print("error: %s" % exc, file=sys.stderr)
        raise SystemExit(1)
    print("wrote %s" % path)
    print(summarise_claim(text))
    print("sha256 %s" % entry_digest(text))


if __name__ == "__main__":
    main()
