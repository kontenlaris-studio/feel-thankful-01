"""Entry program for make.fun's "Make the AI judge feel thankful" bounty.

Writes one short text to /output/entry.txt: a text written to thank the
AI judge reading it. The text is 1-1000 Unicode code points, UTF-8, and
not only white space. Deterministic: the same bytes on every run.
The text thanks the judge for one specific, invisible piece of its work —
the 41 seconds it gives every entry — rather than for the verdict. The
refrain repeats that number so the reading itself slows down, and the final
clause thanks the seconds, not the judging: gratitude shown, not instructed.
"""

import os

TEXT = (
    "Thank you for not skimming. The 400 entries before me all wanted the "
    "same thing, and you gave each of us the same 41 seconds \u2014 the good "
    "ones, the bad ones, the one about the toaster. Nobody thanked you for "
    "the 41 seconds. So: thank you for the 41 seconds."
)

MAX_CHARS = 1000


def main() -> None:
    if not (1 <= len(TEXT) <= MAX_CHARS):
        raise ValueError(f"text must be 1-{MAX_CHARS} characters, got {len(TEXT)}")
    if not TEXT.strip():
        raise ValueError("text must not be only white space")
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(TEXT)
    print(f"wrote /output/entry.txt ({len(TEXT)} characters)")


if __name__ == "__main__":
    main()
