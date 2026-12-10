"""Phone Dies at 1%: write the winning one-line joke to entry.txt."""

import os
from pathlib import Path

JOKE = (
    "My phone hit 1%, so I typed 'I love you' to my mum, hit send, "
    "and watched it die mid-sentence — she now thinks I was kidnapped."
)


def resolve_output_dir():
    return Path(os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output")


def resolve_input_dir():
    return Path(os.environ.get("MAKEFUN_INPUT_DIR") or "/input")


def write_entry(text, target):
    target.parent.mkdir(parents=True, exist_ok=True)
    target.write_text(text, encoding="utf-8")


def main():
    _ = resolve_input_dir()
    write_entry(JOKE, resolve_output_dir() / "entry.txt")


if __name__ == "__main__":
    main()
