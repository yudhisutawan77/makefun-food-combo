#!/usr/bin/env python3
"""Write the one-line food-combo defense to the grader output file."""

import os

ENTRY_TEXT = (
    "Soy sauce on vanilla ice cream sounds like a dare, but the salt "
    "pulls out caramel notes and the umami makes plain vanilla taste "
    "expensive — one spoonful and you'll stop laughing."
)

OUTPUT_NAME = "entry.txt"


def resolve_output_path():
    """Pick where entry.txt goes.

    ENTRY_OUT wins (it may name a file or a directory), then
    MAKEFUN_OUTPUT_DIR, then /output/entry.txt, then ./entry.txt
    as a last resort.
    """
    entry_out = os.environ.get("ENTRY_OUT", "").strip()
    if entry_out:
        if os.path.isdir(entry_out) or entry_out.endswith(os.sep):
            return os.path.join(entry_out, OUTPUT_NAME)
        return entry_out

    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "").strip()
    if output_dir:
        return os.path.join(output_dir, OUTPUT_NAME)
    return os.path.join("/output", OUTPUT_NAME)


def write_entry(path):
    """Write the entry text with no trailing newline."""
    directory = os.path.dirname(path)
    if directory:
        os.makedirs(directory, exist_ok=True)
    with open(path, "w", encoding="utf-8", newline="") as handle:
        handle.write(ENTRY_TEXT)


def main():
    path = resolve_output_path()
    try:
        write_entry(path)
    except OSError:
        # Last resort: the current directory is always writable to us.
        write_entry(os.path.join(os.getcwd(), OUTPUT_NAME))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
