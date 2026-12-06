#!/usr/bin/env python3
"""One Line, One Excuse: one line, 200 characters or fewer.

Writes one original excuse for a game studio delaying its biggest game
again to ``$MAKEFUN_OUTPUT_DIR/entry.txt`` (default ``/output``).
Python 3.13 standard library only; no network, no randomness,
deterministic output.

Draft line: the build pipeline only compiles on Tuesdays now, and nobody
on the team knows why — including the pipeline. It worked, but the joke
was passive: the pipeline is a tool, not a character, and "weird build"
is a familiar gag that explains itself.

Revision: give the game's own final boss a grudge and turn the stock
"bugs" excuse inside out — the bug reports are being filed by the boss,
about the developers. The escalation ("4,000 of them, all about us")
pushes the absurdity one step further, the count makes it concrete,
and the closer lands it as a studio statement quietly falling apart:
the team is now being QA'd by its own villain.
"""

import os

LINE = (
    "We're delaying the game because the final boss's AI started "
    "filing its own bug reports, and it has now logged 4,000 of "
    "them, all about us."
)


def main() -> None:
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    text = LINE.strip()
    assert 1 <= len(text) <= 200, f"entry is {len(text)} characters"
    assert "\n" not in text, "entry must be one line"
    with open(os.path.join(output_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(text)


if __name__ == "__main__":
    main()
