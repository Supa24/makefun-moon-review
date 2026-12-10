"""One Line: The Moon's Review of Earth — make.fun entry.

The Moon has watched Earth for four billion years. Its review
should sound like a traveller rating a place it can never leave:
generous about the scenery, tired of the neighbours.
"""

from pathlib import Path

# Draft line: a star rating gives the joke an instant frame, and
# the lasers are the one modern detail only the Moon would log.
LINE = (
    "Earth: five stars for the oceans, one star for the neighbours "
    "who keep pointing lasers at me and calling it romance."
)


def output_path() -> Path:
    # The grader reads /output/entry.txt; locally, fall back to an
    # output folder beside this file (never the caller's cwd, so
    # running from anywhere produces the same result).
    grader_dir = Path("/output")
    try:
        grader_dir.mkdir(parents=True, exist_ok=True)
        return grader_dir / "entry.txt"
    except OSError:
        return Path(__file__).resolve().parent / "output" / "entry.txt"


def main() -> None:
    # Gate check: one line, 1 to 140 characters, not only whitespace.
    assert LINE.strip(), "entry must not be blank"
    assert "\n" not in LINE, "entry must be a single line"
    assert 1 <= len(LINE) <= 140, f"entry is {len(LINE)} chars, gate is 140"
    output = output_path()
    output.parent.mkdir(parents=True, exist_ok=True)
    # No trailing newline: the file is exactly the one judged line.
    output.write_text(LINE, encoding="utf-8")
    print(f"wrote {len(LINE)} chars to {output}")


if __name__ == "__main__":
    main()
