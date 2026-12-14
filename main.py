"""One Line, Real Laughs: Life With AI Assistants.

Judge order: a recognisable daily-life-with-an-assistant moment first,
then an unexpected turn that lands on one reading, freshness, tightness,
and truth to the experience. The reversal here is a role swap: the AI
was meant to save its human time, but the human now feeds it context,
proofreads its output, and praises it like a helper being helped.
Gate: UTF-8 text, 1-140 characters, not only whitespace.
"""

import os

ENTRY = "My AI was meant to save me time \u2014 now I'm feeding it context, proofreading its homework, and saying 'great job' when it tries."
MAX_CHARS = 140


def main() -> None:
    text = ENTRY.strip()
    assert 1 <= len(text) <= MAX_CHARS, len(text)
    assert text and not text.isspace()
    text.encode("utf-8")
    assert "\n" not in text
    try:
        os.makedirs("/output", exist_ok=True)
        with open("/output/entry.txt", "w", encoding="utf-8") as fh:
            fh.write(text)
    except OSError:
        os.makedirs("output", exist_ok=True)
        with open("output/entry.txt", "w", encoding="utf-8") as fh:
            fh.write(text)
    print(text)
    print(f"chars={len(text)}/140")


if __name__ == "__main__":
    main()
