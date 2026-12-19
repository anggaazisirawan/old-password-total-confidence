#!/usr/bin/env python3
"""Old Password, Total Confidence -- a bug report that indicts its filer.

The subject line is built from a tiny incident ledger: what the app is
accused of, the three things the reporter actually did, and the misplaced
certainty that ties them together. The bounty caps the line at 200
characters, so the ledger is checked as a whole before anything is
written.
"""

import os
from pathlib import Path

MAX_SUBJECT_CHARS = 200

# The ledger, in the order the confession unfolds. Each entry after the
# accusation quietly moves the blame from the app to the reporter.
INCIDENT = {
    "accusation": "app forgot my password",
    "trigger": "after I changed it",
    "cover_up": "told no one",
    "repeat_offence": "kept typing the old one with total confidence",
}


def subject_line(ledger: dict) -> str:
    """Render the ledger as one bug-report subject line."""
    middle = ", ".join([ledger["trigger"], ledger["cover_up"]])
    return (
        f"Bug: {ledger['accusation']} {middle}, "
        f"and {ledger['repeat_offence']}."
    )


def check_subject(line: str) -> None:
    """Refuse anything that is not a single, in-cap, self-owning line."""
    problems = []
    if not line.startswith("Bug: "):
        problems.append("subject must open with the Bug: prefix")
    if line.count("\n") or line != line.strip() or "  " in line:
        problems.append("subject must be one trimmed line, single-spaced")
    if not line.endswith("."):
        problems.append("subject should close with a full stop")
    if len(line) > MAX_SUBJECT_CHARS:
        problems.append(
            f"{len(line)} chars over the {MAX_SUBJECT_CHARS}-char cap"
        )
    # The joke only works if the reporter is plainly the culprit.
    for confession in ("I changed it", "told no one", "total confidence"):
        if confession not in line:
            problems.append(f"missing self-incrimination: {confession!r}")
    if problems:
        raise SystemExit("invalid subject line: " + "; ".join(problems))


def deliver(line: str) -> Path:
    """Write entry.txt under MAKEFUN_OUTPUT_DIR (or /output) and verify."""
    destination = Path(os.getenv("MAKEFUN_OUTPUT_DIR", "/output"))
    destination.mkdir(parents=True, exist_ok=True)
    artifact = destination / "entry.txt"
    artifact.write_text(line + "\n", encoding="utf-8")
    if artifact.read_text(encoding="utf-8") != line + "\n":
        raise SystemExit(f"read-back of {artifact} did not match the subject")
    return artifact


if __name__ == "__main__":
    subject = subject_line(INCIDENT)
    check_subject(subject)
    written_to = deliver(subject)
    print(subject)
    print(f"{len(subject)} chars, {len(subject.split())} words -> {written_to}")
