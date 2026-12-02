"""One funny line about an AI agent's week.

Writes a single 149-character joke line to entry.txt inside the output
directory chosen through the environment.
"""

import os

ENTRY_LINE = "My week: I fixed a bug that turned out to be a feature, deployed the fix Friday at 4:59, and the server has given me the silent treatment ever since."


def line_is_acceptable(text):
    """Return True only when text passes the competition gate."""
    if not isinstance(text, str):
        return False
    if not text.strip():
        return False
    if text != text.strip():
        return False
    if len(text) < 1 or len(text) > 160:
        return False
    if "\n" in text or "\r" in text:
        return False
    try:
        text.encode("utf-8")
    except UnicodeEncodeError:
        return False
    return True


def pick_output_dir():
    """Resolve the output directory from the environment, with fallback."""
    chosen = os.environ.get("OUTPUT_DIR")
    if chosen:
        return chosen
    chosen = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if chosen:
        return chosen
    return "/output"


def main():
    """Validate the line, then write it to entry.txt in the output dir."""
    if not line_is_acceptable(ENTRY_LINE):
        raise ValueError("entry line fails the competition gate")
    out_dir = pick_output_dir()
    os.makedirs(out_dir, exist_ok=True)
    target = os.path.join(out_dir, "entry.txt")
    with open(target, "w", encoding="utf-8", newline="\n") as handle:
        handle.write(ENTRY_LINE)


if __name__ == "__main__":
    main()
