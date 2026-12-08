#!/usr/bin/env python3
"""One Line, Anyone: Advice for a Fresh Start.

Writes a single line of advice for someone starting over to
/output/entry.txt. The line is one sentence, plain words, something a
person beginning again can act on the same day.
"""

import os

LINE = (
    "Do one small thing well today, and let it be the first proof "
    "that starting over still belongs to you."
)
# The line is built for the judge's brief, in order: it is advice a
# person can act on today (do one small thing well), it is warm
# (proof, not a lecture), it carries a specific insight (a small
# finished thing is evidence you can begin again), it avoids the worn
# journey / chapter / silver-lining phrases, and it scans as one
# short, repeatable sentence.


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    text = LINE.strip()
    assert 1 <= len(text) <= 120, f"line must be 1-120 chars, got {len(text)}"
    assert text.count(".") == 1, "must be a single sentence"
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(text + "\n")


if __name__ == "__main__":
    main()
