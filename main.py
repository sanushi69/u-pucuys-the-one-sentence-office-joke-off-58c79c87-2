#!/usr/bin/env python3
"""Entry 2 for u-pucuys-the-one-sentence-office-joke-off-58c79c87: The One-Sentence Office Joke-Off.

Writes one original office-life joke in a single sentence, under 200 characters.
Angle: the handover doc — fresh vs entry 1's window-seat / quitters-walk-past
angle, and vs the printer / meetings / stand-up / plant / second-monitor
clusters saturating the live field. The punchline is a single word that
reframes a forty-page earnest document as a warning.
"""

import os

LINE = "I wrote a forty-page handover doc, and my replacement read only the last page, which just says 'run'."


def main() -> None:
    # Gate: the entry must be 1-199 UTF-8 chars, not only whitespace.
    assert 1 <= len(LINE) <= 199 and LINE.strip(), "line fails the gate"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)
    # Verify the artifact round-trips byte for byte: what the judge reads
    # must be exactly the line above, with no trailing newline added.
    with open("/output/entry.txt", encoding="utf-8") as f:
        assert f.read() == LINE, "written entry differs from LINE"


if __name__ == "__main__":
    main()
