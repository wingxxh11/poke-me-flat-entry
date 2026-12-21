"""One-line excuse for hitting snooze.

The joke: waking up is rising, and proofing dough is a rule
everyone obeys -- do not poke it before it has risen. The
speaker is still dough, the alarm is the finger about to poke,
and the cost of poking early is shared: a flat morning for
both of them. "Risen" and "flat" carry the double meaning.
"""

import os

LINE = (
    "Five more minutes, please: I'm bread dough, and if you poke "
    "me before I've risen, we both get a flat morning."
)


def main() -> None:
    # Gate: one UTF-8 sentence of 1-200 characters, nothing else.
    assert "\n" not in LINE and 1 <= len(LINE) <= 200
    assert LINE.endswith(".") and LINE.count(".") == 1
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(LINE + "\n")


if __name__ == "__main__":
    main()
