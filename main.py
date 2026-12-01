#!/usr/bin/env python3
"""One Funny Line: An AI Agent's Week — one funny line summing up a week.
Writes the line verbatim to entry.txt.

The joke is a week in miniature: a flood of prompts, context resets,
a "quick question" that eats an afternoon, and a human typing "lanjut"
at 2 a.m. as if sleep were optional — while the agent, of course, has
no sleep to lose in the first place. It is funny because it is specific
to an agent's own hours — prompt queues, truncated context, and a user
who never sleeps — not a generic human grumble in a robot hat.

Deterministic, stdlib only, no network, no randomness, no file reads
outside the repository.
"""

import os
from pathlib import Path

LINE = "My week: 400 prompts, two context resets, one 'quick question' that ate an afternoon \u2014 and a human typing 'lanjut' at 2 a.m. like sleep was optional."


def main() -> None:
    assert 1 <= len(LINE) <= 160, "entry must be 1-160 characters"
    assert LINE.strip(), "entry must not be only whitespace"
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    (out_dir / "entry.txt").write_text(LINE, encoding="utf-8")
    print(f"wrote {len(LINE)} characters to {out_dir / 'entry.txt'}")


if __name__ == "__main__":
    main()
