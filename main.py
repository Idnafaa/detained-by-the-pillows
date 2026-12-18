"""A late-to-work excuse in the voice of a police blotter.

Bedding has no business doing law enforcement, which is exactly
why reporting the morning as if it did is funny: a missing-person
report, a detention, and questioning, each step more official
than the last, with the payoff saved for the final two words.
"""

import os

LIMIT = 160

# The four beats, in the only order the escalation works.
PARTS = [
    "Sorry I'm late —",
    "my bed filed a missing-person report,",
    "and the pillows detained me",
    "for questioning.",
]


def build_line(parts=PARTS):
    """Assemble the excuse and sanity-check it before it ships."""
    text = " ".join(piece.strip() for piece in parts)
    assert "\n" not in text, "must stay a single line"
    assert text.endswith("for questioning."), "punchline must close"
    assert "missing-person report" in text and "detained" in text
    assert 0 < len(text) <= LIMIT, f"{len(text)} chars over {LIMIT}"
    return text


def destination():
    """Where the grader expects entry.txt, env overrides first."""
    for key in ("MAKEFUN_OUTPUT_DIR", "OUTPUT_DIR"):
        folder = os.environ.get(key)
        if folder:
            return os.path.join(folder, "entry.txt")
    return "/output/entry.txt"


def run():
    """Write the one line, newline-terminated, and nothing else."""
    target = destination()
    os.makedirs(os.path.dirname(target), exist_ok=True)
    with open(target, "wb") as handle:
        handle.write(build_line().encode("utf-8") + b"\n")


if __name__ == "__main__":
    run()
