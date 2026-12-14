"""One Line, Real Laughs: Life With AI Assistants.

Judge order: a recognisable daily-life-with-an-assistant moment first,
then an unexpected turn that lands on one reading, freshness, tightness,
and truth to the experience. The reversal here: the all-capable AI still
needs its human to pass the CAPTCHA and vouch that a human is involved.
Gate: UTF-8 text, 1-140 characters, not only whitespace.
"""

import os

ENTRY = "My AI writes my poems, debugs my code, planned my wedding \u2014 and still needs me to swear I'm not a robot for it."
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
