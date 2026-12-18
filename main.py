"""One excuse, told like a police report about a bed.

The joke runs on misplaced authority: furniture should not file
paperwork, and pillows should not detain anyone. Telling it in
flat official language ("filed", "detained", "for questioning")
makes the absurdity land harder than any winking version, and
the escalation report -> detention -> questioning puts the
punchline in the final words. The line is built from labelled
beats so that escalation order is verified before writing.
"""

from dataclasses import dataclass
from os import environ
from pathlib import Path

CHAR_BUDGET = 160


@dataclass(frozen=True)
class Beat:
    """One step in the morning's unlikely legal process."""

    label: str
    words: str


BEATS = (
    Beat("apology", "Sorry I'm late —"),
    Beat("report", "my bed filed a missing-person report,"),
    Beat("detention", "and the pillows detained me"),
    Beat("punchline", "for questioning."),
)

EXPECTED = ("apology", "report", "detention", "punchline")


def compose(beats=BEATS):
    """Join the beats, checking the excuse still escalates in order."""
    if tuple(b.label for b in beats) != EXPECTED:
        raise ValueError("beats out of order: report first, detention after")
    line = " ".join(b.words.strip() for b in beats)
    problems = []
    if "\n" in line:
        problems.append("excuse spilled onto a second line")
    if "missing-person report" not in line or "detained" not in line:
        problems.append("the furniture's authority went missing")
    if not line.endswith("for questioning."):
        problems.append("the questioning punchline is no longer last")
    if not 1 <= len(line) <= CHAR_BUDGET:
        problems.append(f"line runs {len(line)} chars, budget {CHAR_BUDGET}")
    if problems:
        raise ValueError("; ".join(problems))
    return line


def output_path():
    """Resolve the harness output file, honouring env overrides."""
    for variable in ("MAKEFUN_OUTPUT_DIR", "OUTPUT_DIR"):
        if environ.get(variable):
            return Path(environ[variable]) / "entry.txt"
    return Path("/output/entry.txt")


def main():
    """Write exactly one line, newline-terminated, nothing else."""
    path = output_path()
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_bytes(compose().encode("utf-8") + b"\n")


if __name__ == "__main__":
    main()
