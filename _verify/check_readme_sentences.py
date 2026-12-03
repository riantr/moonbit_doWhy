"""The coverage of the sentences of the README is recorded and it is current.

The audit of the document names the sentences it checks, and the checker of the
counts binds the sentences that hold a number.  The sentences that neither of
them holds are the blind spot of the audit: no check of the repository goes
red when the upstream or the tree moves away from them.

The measurement of the blind spot is an artefact of the repository, and this
script is the step of the gate that keeps it honest.  It measures the coverage
of the document again and requires the artefact to hold the measurement, so a
sentence that nobody binds is a diff of the artefact and not a silent change.
The count of the sentences that are bound by neither is a number of the
document as well, and the checker of the published counts binds it to the
measurement of `_verify/readme_sentences.py`, so the blind spot cannot grow
without the document saying so.

Usage:
    python _verify/check_readme_sentences.py
    python _verify/check_readme_sentences.py --write
    python _verify/check_readme_sentences.py --falsify
"""

from __future__ import annotations

import argparse
import json
import os
import sys
from pathlib import Path

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

import readme_sentences as rs  # noqa: E402

HERE = Path(__file__).resolve().parent
ARTEFACT = rs.ARTEFACT

# The keys of the measurement, in the order the report names them.
KEYS = (
    "sentences",
    "named_by_a_claim",
    "bound_by_a_number",
    "bound_by_neither",
    "claims_of_the_audit",
)


def recorded() -> dict[str, int]:
    """The measurement the artefact of the repository holds."""
    if not ARTEFACT.exists():
        return {}
    try:
        data = json.loads(ARTEFACT.read_text(encoding="utf-8"))
    except ValueError:
        return {}
    return {key: int(value) for key, value in data.items() if key in KEYS}


def differences(measured: dict[str, int], recorded_counts: dict[str, int]) -> list[str]:
    """The keys whose measurement and whose record differ."""
    found = []
    for key in KEYS:
        want = measured.get(key)
        have = recorded_counts.get(key)
        if want != have:
            found.append("%s: the measurement is %s and the artefact holds %s" % (key, want, have))
    return found


def falsify() -> int:
    """Prove that the check of the coverage is live.

    Two trees are run against the check: one whose document holds a sentence
    that no claim names and that holds no number, and one whose artefact
    states a number of its own.  The check has to report a difference every
    time.
    """
    measured = rs.coverage()
    green = []

    # A document with a sentence that nobody binds.
    added = rs.readme_text() + "\n\nA sentence that no claim of the audit names.\n"
    moved = rs.coverage(added)
    if differences(moved, measured):
        print("RED  a sentence that no claim names and that holds no number")
    else:
        green.append("a sentence that no claim names and that holds no number")
        print("GREEN a sentence that no claim names and that holds no number")

    # An artefact that states a number of its own.
    wrong = dict(measured)
    wrong["bound_by_neither"] = measured["bound_by_neither"] + 1
    if differences(measured, wrong):
        print("RED  an artefact that states a number of its own")
    else:
        green.append("an artefact that states a number of its own")
        print("GREEN an artefact that states a number of its own")

    if green:
        print("%d case(s) of the check are not live" % len(green))
        return 1
    print("the check of the coverage is live")
    return 0


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument(
        "--write",
        action="store_true",
        help="write the measurement into the artefact of the repository",
    )
    parser.add_argument(
        "--falsify",
        action="store_true",
        help="require the check to fail, to show that it goes red",
    )
    arguments = parser.parse_args()

    if arguments.falsify:
        return falsify()

    measured = rs.coverage()
    for key in KEYS:
        print("%-24s %d" % (key, measured[key]))

    if arguments.write:
        rs.write_artefact(measured)
        print("the measurement of the sentences is written to %s" % ARTEFACT)
        return 0

    recorded_counts = recorded()
    if not recorded_counts:
        print("the artefact %s is gone" % ARTEFACT)
        return 1
    found = differences(measured, recorded_counts)
    for line in found:
        print("the artefact of the coverage is stale: %s" % line)
    if found:
        print("run the script with --write and commit the artefact")
        return 1
    print("the artefact of the coverage holds the measurement of the document")
    return 0


if __name__ == "__main__":
    sys.exit(main())
