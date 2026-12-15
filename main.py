#!/usr/bin/env python3
"""The Honest Excuse — prints exactly one line.
Confess mistaking worrying about the work for doing it, ground it in
recognisable moments, land the Save-button punchline, reassure the boss
the work now exists. Candidates: humour .50, honesty .30, relatability
.20. Deterministic; also writes entry.txt to MAKEFUN_OUTPUT_DIR (/output).
"""
import os
from dataclasses import dataclass

@dataclass(frozen=True)
class Candidate:
    line: str
    humour: float
    honesty: float
    relatability: float
    @property
    def score(self) -> float:
        return 0.50 * self.humour + 0.30 * self.honesty + 0.20 * self.relatability

CANDIDATES = [
    Candidate(
        "Sorry it's late: I rehearsed it in the shower, on the "
        "commute, and at 3 a.m. all week, but none of those "
        "places has a Save button \u2014 it's written now, not "
        "just worried about.", 9.2, 9.4, 9.5),
    Candidate(
        "Sorry it's late \u2014 I starred your email, pinned it, "
        "and set a reminder, and all three systems agreed I'd "
        "remember, so none of us did the work.", 8.8, 8.9, 9.0),
    Candidate(
        "Sorry it's late: I budgeted two hours, spent ninety "
        "minutes choosing a focus playlist, and the work "
        "rudely still took two hours.", 8.7, 9.0, 8.4),
    Candidate(
        "Sorry it's late \u2014 I read the brief and nodded like "
        "someone who had already done it, and my brain filed "
        "the nod as a finished draft.", 8.5, 8.8, 8.6),
]

def best_line() -> str:
    return max(CANDIDATES, key=lambda c: c.score).line

def main() -> None:
    line = best_line()
    print(line)
    try:
        output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
        os.makedirs(output_dir, exist_ok=True)
        path = os.path.join(output_dir, "entry.txt")
        with open(path, "w", encoding="utf-8") as handle:
            handle.write(line + "\n")
        os.chmod(path, 0o644)
    except OSError:
        pass

if __name__ == "__main__":
    main()
