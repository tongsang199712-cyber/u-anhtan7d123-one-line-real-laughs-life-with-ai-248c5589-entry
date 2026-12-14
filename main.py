"""A tiny program for the one-liner contest about life with an AI.

The gag in this entry is the quiet role swap that happens a few weeks
into using an assistant every day. It was bought to be the helper: it
would save time, remember the details, and do the tedious parts. In
practice the human ends up doing the supporting work around it. The
human pastes in the missing background so the model can start, reads
over its draft the way a teacher checks homework, and then offers the
same patient encouragement ("great job") that you would give a keen
junior who is still learning the job.

That inversion is the whole joke: the tool that was meant to serve
has become the one being served. The line keeps it to a single
recognisable scene -- feeding context, proofreading, and praising --
so the reversal lands on the first read without any setup.

The contest gate is deliberately plain: write one line of UTF-8 text
to /output/entry.txt, between 1 and 140 characters long, with no
embedded line break and at least one visible character.
"""

import os

LINE = "My AI was meant to save me time \u2014 now I'm feeding it context, proofreading its homework, and saying 'great job' when it tries."
LIMIT = 140


def check_gate(text: str) -> str:
    """Validate the candidate line and return the trimmed text."""
    cleaned = text.strip()
    if not cleaned:
        raise ValueError("entry must not be empty or only whitespace")
    # The contest gate reads /output/entry.txt as exactly one line:
    # a single embedded "\n" or "\r" would split the joke across
    # lines and fail the one-line rule, so reject them explicitly
    # here instead of letting them slip through to the file.
    if "\n" in cleaned or "\r" in cleaned:
        raise ValueError("entry must stay on a single line")
    # Belt-and-braces: after the checks above the text must still be
    # non-blank and free of line breaks. This guards against future
    # edits that weaken the branches above.
    assert cleaned.strip() == cleaned and cleaned
    assert "\n" not in cleaned and "\r" not in cleaned
    if len(cleaned) > LIMIT:
        raise ValueError(f"entry is {len(cleaned)} chars, limit is {LIMIT}")
    # Encoding eagerly here means a bad string fails before any file
    # is touched, rather than halfway through a write.
    cleaned.encode("utf-8")
    return cleaned


def write_entry(text: str) -> str:
    """Write the line to the gate path, falling back to ./output."""
    for directory in ("/output", "output"):
        try:
            os.makedirs(directory, exist_ok=True)
            path = os.path.join(directory, "entry.txt")
            with open(path, "w", encoding="utf-8", newline="") as handle:
                handle.write(text)
            return path
        except OSError:
            continue
    raise OSError("could not write entry.txt to /output or ./output")


def main() -> None:
    entry = check_gate(LINE)
    written_to = write_entry(entry)
    print(entry)
    print(f"chars={len(entry)}/{LIMIT} path={written_to}")


if __name__ == "__main__":
    main()
