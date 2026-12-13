#!/usr/bin/env python3
"""Write one line: the funniest excuse for being late.

Revision note: tightened the first draft — cut the explanatory
"I got held up by ... who wanted to review" framing, swapped in the
deadpan verb "detained", added the concrete clipboard detail, and
ended on the short punchline "he had charts" so the joke lands in
one read.
"""

import os

LINE = (
    "Sorry I'm late — a toddler in a suit with a clipboard detained "
    "me over my quarterly performance; he had charts."
)


def main() -> None:
    output_path = "/output/entry.txt"
    os.makedirs(os.path.dirname(output_path), exist_ok=True)
    with open(output_path, "w", encoding="utf-8", newline="\n") as f:
        f.write(LINE + "\n")


if __name__ == "__main__":
    main()
