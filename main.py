#!/usr/bin/env python3
"""The small lie told every morning, in exactly one sentence.

Premise: "just five minutes" has never, ever meant five minutes.
Running the file stores the sentence as entry.txt in the
directory from MAKEFUN_OUTPUT_DIR (default /output) and also
prints it, so the lie is visible before it is judged.
"""

import os

SENTENCE = (
    "I tell myself I'll open the document for just five minutes, "
    "as if five minutes has ever once stayed five minutes and not "
    "quietly become the whole morning."
)
MAXIMUM = 240


def record(sentence: str) -> str:
    """Guard the one-sentence rule and write the entry file."""
    if len(sentence) > MAXIMUM:
        raise SystemExit(f"too long: {len(sentence)} > {MAXIMUM}")
    if sentence.count(".") != 1 or not sentence.endswith("."):
        raise SystemExit("exactly one sentence, ending in a full stop")
    if "\n" in sentence:
        raise SystemExit("no line breaks inside the sentence")
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    out_path = os.path.join(out_dir, "entry.txt")
    with open(out_path, "w", encoding="utf-8", newline="\n") as stream:
        stream.write(sentence + "\n")
    return out_path


if __name__ == "__main__":
    record(SENTENCE)
    print(SENTENCE)
