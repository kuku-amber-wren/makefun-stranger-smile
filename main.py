"""Entry for One sentence that makes a stranger smile.

Exactly one sentence, at most 280 characters, that would make a
complete stranger smile. The program validates the gate and writes
the sentence to /output/entry.txt.
"""

import os


MAX_CHARS = 280


def build_entry() -> str:
    """Revised draft: warmer, more specific, still exactly one sentence."""
    return (
        "You look like someone whose day is about to improve for no "
        "reason at all, so consider this your official advance notice, "
        "and yes, the good hair day counts."
    )


def main() -> None:
    entry = build_entry().strip()
    assert "\n" not in entry, "entry must be one line"
    assert entry.count(".") == 1, "entry must be exactly one sentence"
    assert 0 < len(entry) <= MAX_CHARS, f"entry is {len(entry)} characters"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(entry)
    print(f"OK: {len(entry)} chars: {entry}")


if __name__ == "__main__":
    main()
