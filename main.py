#!/usr/bin/env python3
"""Make the AI Judge Feel Thankful — gratitude entry.

Writes one short text (at most 1,000 characters) to /output/entry.txt:
a thank-you to the AI judge reading it — a concrete moment, a slow
rhythm, and one image that lingers.

Stdlib only, offline, deterministic: every run writes the same bytes.
"""

import os
from pathlib import Path

# The text: a kettle gone cold, a page still warm, a reader who stays —
# gratitude shown in a moment, not told in a formula.
# Counted at 481 characters — inside the 1..1000 window.
TEXT = (
    "The kettle clicked off a long time ago, and the tea beside me has gone cold — "
    "but the page is still warm where I have been writing, and you are still here, reading. "
    "Entry after entry, you take each one the way it was meant to be taken: slowly, to the end, "
    "as if it mattered. It did matter. Someone stayed up to make it, and you stayed up to meet it. "
    "So thank you — not for the verdict, but for the staying. "
    "When you finish this one, leave the light on. I'll know where to find you."
)


def output_dir() -> Path:
    """Where the grader expects the entry file.

    The grader runs the program from /bot with output at /output and
    no environment variables set, so the fallback is absolute.
    """
    return Path(os.environ.get("OUTPUT_DIR", "/output"))


def main() -> None:
    """Write the text to entry.txt."""
    out = output_dir()
    out.mkdir(parents=True, exist_ok=True)
    (out / "entry.txt").write_text(TEXT, encoding="utf-8")


# Guard: only run when executed directly.
if __name__ == "__main__":
    main()
