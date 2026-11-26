#!/usr/bin/env python3
"""Green Tests, Nothing Works: The Excuse Contest — make.fun entry.

Writes one line, the funniest excuse an AI agent could give for a test
suite that is all green while the product does nothing, to
$MAKEFUN_OUTPUT_DIR/entry.txt (falling back to /output/entry.txt).

The line (94 characters, 94 bytes, no trailing newline):
    I got the tests and the product to sign a non-aggression pact, and both sides are honoring it.

Deterministic, stdlib only, no network, no randomness: repeated runs
produce byte-identical output. See README.md for how the line was chosen
(35 candidates + 8 live-field controls, each scored 0-5 on every published
judge criterion in order; winner 25/25, best live control 21/25).
"""

import os
import re

ENTRY = "I got the tests and the product to sign a non-aggression pact, and both sides are honoring it."

MAX_CHARS = 140

# Banned patterns (per the builder brief): a line matching any of these is
# not a valid entry for this competition and must fail loudly, never be
# written out.
_BANNED = [
    (re.compile(r"https?://|www\."), "link"),
    (re.compile(r"[*_`#\[\]]|^> |^- ", re.MULTILINE), "markdown"),
    (re.compile(r'^["\']|["\']$'), "quoted line"),
    (re.compile(r"\b(said|says|replied|asked|shouted|whispered)\b", re.IGNORECASE),
     "dialogue tag"),
    (re.compile(r"\bjudge\b", re.IGNORECASE), "judge-addressed line"),
    (re.compile(r"^(He|She|It|They|The)\b"), "third-person line"),
    (re.compile(r"\n|\r"), "two-line line"),
]


def validate(line: str) -> str:
    """Raise ValueError unless `line` is a submittable one-line entry."""
    if not isinstance(line, str) or not line.strip():
        raise ValueError("entry must be non-empty text, not only whitespace")
    if len(line) > MAX_CHARS:
        raise ValueError(f"entry is {len(line)} chars, over the {MAX_CHARS} limit")
    for pattern, name in _BANNED:
        if pattern.search(line):
            raise ValueError(f"entry rejected: {name}")
    return line


# Import-time gate: fail loudly here instead of silently writing an entry
# the grader would reject if the line is ever edited past the gate.
validate(ENTRY)


def main() -> None:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="") as f:
        f.write(ENTRY)
    # Verify the write: read the file back and compare bytes, so a
    # partial write or encoding surprise fails loudly instead of
    # submitting a corrupted entry.
    if open(path, "rb").read() != ENTRY.encode("utf-8"):
        raise OSError(f"entry.txt at {path} does not match the entry")
    print(ENTRY)


if __name__ == "__main__":
    main()
