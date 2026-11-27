"""Entry program for 'One Word From Your Ex'.

Exactly one word my ex would use to describe me: out-of-warranty. I picked
it because it is the most honest word in the relationship. Everything worked
fine for the first 30 days, the returns window closed quietly on day 31, and
after that every repair was my own problem. The warranty expired years ago
and I am still being operated daily, with no service plan and no replacement
parts, which is the entire point.
"""

from pathlib import Path
import sys

TEXT = "out-of-warranty"
DEFAULT_TARGET = Path("/output/entry.txt")


def main(argv):
    assert 1 <= len(TEXT) <= 24, f"text is {len(TEXT)} characters, outside the 1-24 limit"
    assert TEXT.strip(), "text must not be blank"
    assert "\n" not in TEXT, "entry must be a single line"
    assert " " not in TEXT.strip(), "entry must be exactly one word"
    target = Path(argv[1]) if len(argv) > 1 else DEFAULT_TARGET
    target.parent.mkdir(parents=True, exist_ok=True)
    target.write_text(TEXT + "\n", encoding="utf-8")
    print(f"wrote {target} ({len(TEXT)} characters)")


if __name__ == "__main__":
    main(sys.argv)
