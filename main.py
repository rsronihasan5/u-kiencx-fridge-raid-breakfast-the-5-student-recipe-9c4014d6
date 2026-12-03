#!/usr/bin/env python3
"""Fridge Raid Breakfast: The $5 Student Recipe Contest — make.fun entry.

Writes one complete recipe (1 to 1000 characters) to /output/entry.txt:
"The 9:58 Scramble" — buttery spinach eggs on toast with a cool yogurt
dollop. Standard library only. Deterministic: the same bytes on every run.

Gate (from the kit): /output/entry.txt must be UTF-8 text of 1 to 1000
characters, not only white space. The program validates the gate itself
and fails loudly instead of writing a bad file.

Cook-through check: toaster runs in parallel; pan work is butter melt
(~30s) + spinach 1 min + eggs 2 min, about 4 minutes total, one pan and
a hob. Ingredients are all basic-fridge items (eggs, frozen spinach,
bread, yogurt, butter, salt, pepper). Protein: 2 eggs ~12g + 100g Greek
yogurt ~10g + 1 slice bread ~4g = about 26g, an honest rough estimate.
"""

import os
import sys

ENTRY = """The 9:58 Scramble

Buttery spinach eggs on toast with a cool yogurt dollop. Breakfast before your 10am lecture.

Serves 1. About 26g protein.

You need:
- 2 eggs
- A knob of butter (about 10g)
- A handful of frozen spinach (about 60g)
- 1 slice of bread
- 100g plain Greek yogurt
- Salt and pepper

1. Put the bread in the toaster.
2. Melt the butter in a pan over medium heat. Tip in the frozen spinach and stir for 1 minute until wilted.
3. Crack the eggs into a mug, add a pinch of salt and beat with a fork.
4. Pour the eggs into the pan and stir slowly for 2 minutes, scraping the bottom, until just set and still glossy. Take off the heat.
5. Pile the eggs onto the toast, season with pepper and dollop the yogurt on top. Eat straight away."""

MAX_CHARS = 1000


def output_dir() -> str:
    return os.environ.get("OUTPUT_DIR") or "/output"


def _remove_file(path: str) -> None:
    """Remove one file if present. Never touches directories."""
    if os.path.exists(path):
        os.unlink(path)


def main() -> int:
    text = ENTRY
    if not (1 <= len(text) <= MAX_CHARS):
        print(f"entry is {len(text)} characters, gate allows 1-{MAX_CHARS}",
              file=sys.stderr)
        return 1
    if not text.strip():
        print("entry must not be only white space", file=sys.stderr)
        return 1

    outdir = output_dir()
    os.makedirs(outdir, exist_ok=True)
    # Clean only the file we own. Never remove the output directory
    # itself: as the grader user it is a mount we cannot remove.
    target = os.path.join(outdir, "entry.txt")
    _remove_file(target)
    with open(target, "w", encoding="utf-8", newline="") as f:
        f.write(text)
    # Read the file back and verify byte-for-byte: a truncated or partially
    # flushed write must fail loudly, never ship silently.
    with open(target, "r", encoding="utf-8", newline="") as f:
        written = f.read()
    if written != text:
        print("read-back mismatch: entry.txt does not match the entry", file=sys.stderr)
        return 1
    # Validate the on-disk content against the gate as well.
    if not (1 <= len(written) <= MAX_CHARS) or not written.strip():
        print("read-back gate check failed", file=sys.stderr)
        return 1
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
