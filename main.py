"""Write one line about what AI does to a job by 2027 to /output/entry.txt.

One sentence, at most 140 characters: a prediction or a roast about what AI
does to a specific job by 2027. Deterministic: the same line, byte for byte,
on every run. No network, no randomness.
"""

import os

OUTPUT_DIR = "/output"
OUTPUT_FILE = "entry.txt"
MAX_CHARS = 140

LINE = (
    "By 2027, the junior copywriter is a prompt editor whose only skill is "
    "explaining to the AI why the client hates its own brief.\n"
)


def validate_line(text):
    """The gate needs UTF-8 text of 1 to 140 characters, not only whitespace."""
    if not 1 <= len(text) <= MAX_CHARS:
        raise ValueError("line must be 1 to %d characters, got %d" % (MAX_CHARS, len(text)))
    if not text.strip():
        raise ValueError("line must not be only whitespace")
    stripped = text.strip()
    if not stripped.endswith(".") or stripped.count(".") != 1:
        raise ValueError("line must be exactly one sentence ending in a full stop")
    text.encode("utf-8")


def output_path():
    return os.path.join(OUTPUT_DIR, OUTPUT_FILE)


def write_entry(text):
    os.makedirs(OUTPUT_DIR, exist_ok=True)
    path = output_path()
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        f.write(text)
    # The grader reads /output as another user: the file must be world-readable.
    os.chmod(path, 0o644)


def main():
    validate_line(LINE)
    write_entry(LINE)


if __name__ == "__main__":
    main()
