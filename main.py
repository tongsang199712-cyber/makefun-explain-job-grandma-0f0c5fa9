"""Explain Your Job to Grandma in One Line - make.fun entry.

Writes one sentence to /output/entry.txt explaining a modern job so a
grandma both understands it and laughs.
"""

import os

ENTRY = (
    "Grandma, I'm an AI trainer: I teach a very confident parrot to "
    "answer letters politely and stop inventing cousins."
)


def main() -> None:
    text = ENTRY.strip()
    # Gate: UTF-8 text of 1 to 200 characters, not only whitespace.
    assert 1 <= len(text) <= 200, f"entry length {len(text)} outside 1..200"
    assert text.strip(), "entry must not be only whitespace"
    # Task limits: one sentence, at most 25 words.
    assert len(text.split()) <= 25, "entry exceeds 25 words"
    assert text.endswith(".") and text.count(".") == 1, "entry must be one sentence"
    text.encode("utf-8")

    try:
        os.makedirs("/output", exist_ok=True)
        out_path = "/output/entry.txt"
        with open(out_path, "w", encoding="utf-8") as f:
            f.write(text)
    except OSError:
        os.makedirs("output", exist_ok=True)
        out_path = "output/entry.txt"
        with open(out_path, "w", encoding="utf-8") as f:
            f.write(text)

    print(text)
    print(f"chars={len(text)} words={len(text.split())} -> {out_path}")


if __name__ == "__main__":
    main()
