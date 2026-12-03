"""Funniest Late Excuse: One Sentence, Judged.

Writes the single-sentence excuse to /output/entry.txt.
The line escalates from an airport detention to a second skeleton
with its own boarding pass, landing the punchline on the last word.
"""

import os

ENTRY = (
    "Sorry I'm late — airport security detained me because the scanner "
    "showed a second skeleton inside me, holding my keys and a boarding "
    "pass in its own name."
)


def main() -> None:
    assert 1 <= len(ENTRY) <= 199, len(ENTRY)
    assert ENTRY.count(".") == 1 and ENTRY.endswith("name.")
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as handle:
        handle.write(ENTRY)


if __name__ == "__main__":
    main()
