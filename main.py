"""Entry for the make.fun one-line excuse bounty."""

from pathlib import Path

LINE = (
    "It works on my machine — the one undocumented env var lives only "
    "on my laptop, and it chose 3 a.m., in front of the CTO, to stop existing."
)


def main() -> None:
    # Gate: one UTF-8 line of 1-200 characters, not only whitespace.
    assert 1 <= len(LINE) <= 200 and LINE.strip() == LINE
    output = Path("/output/entry.txt")
    output.parent.mkdir(parents=True, exist_ok=True)
    output.write_text(LINE, encoding="utf-8")


if __name__ == "__main__":
    main()
