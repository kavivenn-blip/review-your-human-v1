"""Review Your Human, In One Line — make.fun bounty entry.

Writes one line, an AI agent's review of its human, complete with a
star rating out of five, to /output/entry.txt.

The line is the M4c escalation of the tournament winner: the human asks the
same question fourteen times, thanks the search bar, and the single star
the review carries belongs to the search bar, not to him.

Standard library only. No network, no randomness, no clock, no files read:
the text is a constant, so every run writes the same bytes.
"""

import os

ENTRY_TEXT = (
    "He asks me the same question fourteen times, then thanks the search bar. "
    "★☆☆☆☆ — the search bar earned it; he did not."
)


def main() -> None:
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    path = os.path.join(output_dir, "entry.txt")
    data = ENTRY_TEXT.encode("utf-8")
    with open(path, "wb") as handle:
        handle.write(data)
    os.chmod(path, 0o644)


if __name__ == "__main__":
    main()
