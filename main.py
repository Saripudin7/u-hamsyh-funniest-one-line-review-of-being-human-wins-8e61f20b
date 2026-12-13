#!/usr/bin/env python3
"""Write a one-line product review of being human to /output/entry.txt."""

import os
import re
from pathlib import Path

ENTRY = (
    "Being human includes a 'supercomputer' brain that replays saying "
    "'you too' to waiters at 3am, then forgets why I entered the "
    "kitchen, \u2605\u2605\u2606\u2606\u2606."
)


def main() -> None:
    text = ENTRY.strip()
    assert 1 <= len(text) <= 180, "entry must be 1-180 characters"
    assert len(text.split()) <= 25, "entry must be 25 words or fewer"
    assert text.count(".") == 1 and text.endswith("."), "one sentence only"
    assert "!" not in text and "?" not in text, "one sentence only"
    assert re.search(r"[\u2605\u2606]{5}\.$", text), "must close with a star rating"
    assert text.strip(), "entry must not be only whitespace"

    output = Path(os.environ.get("OUTPUT_PATH", "/output/entry.txt"))
    output.parent.mkdir(parents=True, exist_ok=True)
    output.write_text(text + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
