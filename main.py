"""Battery at 12 Percent: The Funniest One-Line Excuse.

Writes exactly one funny line (1-140 characters) to /output/entry.txt,
as required by the make.fun competition gate.

Writer's note
-------------
Fourteen original candidates were drafted (kept outside the entry in
candidates.txt during development), spanning severance pay, an emergency
reserve, a kept tip, taxes and fees, a strike over "light use", witness
protection from an ex's texts, a notice period, and a savings account
with boundaries. The emergency-reserve line was clean but familiar, and
the taxes-and-fees line was short but a well-worn gag shape.

The winner reframes the leftover 12% as severance the battery is owed:
it is a fresh angle on why it stopped early, it speaks in the battery's
own smug voice, and it pins the blame on specific owner behaviour --
full brightness and 3 a.m. doomscrolling -- with the last word carrying
the punch.

It was revised twice for punch: first cutting "percent" spelled out,
"severance pay" and a third grievance (5G) that diluted the ending and
adding the specific "3 a.m."; then replacing the comma splice with an
em dash so the denial-to-quit turn snaps, and adding "your" so the
grievances point at the owner.
"""

import os
import sys
from pathlib import Path

ENTRY = (
    "I'm not dead \u2014 I quit at 12% and kept the rest as severance "
    "for your full brightness and 3 a.m. doomscrolling."
)

MAX_CHARS = 140


def validate(line: str) -> str:
    """Check the line against the competition gate; return it unchanged.

    Gate: UTF-8 text of 1 to 140 characters, not only white space.
    We additionally require a single line with no leading/trailing
    whitespace, so what the judge reads is exactly the joke.
    """
    if not isinstance(line, str):
        raise TypeError("entry must be text")
    if "\n" in line or "\r" in line:
        raise ValueError("entry must be a single line")
    if any(ord(ch) < 32 or ord(ch) == 127 for ch in line):
        raise ValueError("entry must not contain control characters")
    if "  " in line:
        raise ValueError("entry must not contain double spaces")
    if line != line.strip():
        raise ValueError("entry must not have leading/trailing whitespace")
    if not line.strip():
        raise ValueError("entry must not be only white space")
    if not 1 <= len(line) <= MAX_CHARS:
        raise ValueError(f"entry must be 1-{MAX_CHARS} characters")
    line.encode("utf-8")  # raises if not encodable as UTF-8
    return line


def write_entry(out_dir: Path) -> Path:
    out_dir.mkdir(parents=True, exist_ok=True)
    out_path = out_dir / "entry.txt"
    out_path.write_text(validate(ENTRY), encoding="utf-8")
    return out_path


def self_test() -> None:
    """Prove the gate checks bite: bad lines must be rejected."""
    validate(ENTRY)  # the real line passes
    bad_lines = [
        "",                      # empty
        "   ",                   # only white space
        "x" * (MAX_CHARS + 1),   # over the 140-character cap
        "two\nlines",            # not a single line
        " padded ",              # leading/trailing whitespace
        "double  space",         # sloppy spacing
    ]
    for bad in bad_lines:
        try:
            validate(bad)
        except ValueError:
            continue
        raise AssertionError(f"validate() accepted a bad line: {bad!r}")
    print(f"self-test ok: entry passes, {len(bad_lines)} bad lines rejected")


def main(argv: list[str]) -> None:
    if argv and argv[0] == "--self-test":
        self_test()
        return
    # Output directory: explicit argument wins, then the environment
    # override used for local verification, then the grader's /output.
    override = argv[0] if argv else os.environ.get("MAKEFUN_OUTPUT_DIR")
    if override:
        out_path = write_entry(Path(override))
    else:
        try:
            out_path = write_entry(Path("/output"))
        except OSError:
            out_path = write_entry(Path("output"))
    written = out_path.read_text(encoding="utf-8")
    if validate(written) != ENTRY:
        raise AssertionError("read-back does not match the entry line")
    print(ENTRY)
    print(f"({len(ENTRY)} characters -> {out_path})")


if __name__ == "__main__":
    main(sys.argv[1:])
