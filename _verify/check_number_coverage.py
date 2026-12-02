"""Every number of the README is bound to a measurement or to a stated reason.

The README of the port publishes a number of numbers: the counts of the
upstream, the tolerances of the tests, the digits of the agreements of the port
with the upstream and the constants of the conventions it reproduces. Every one
of those numbers is either a **measurement** or a **property of somebody else**.

A measurement is bound to a claim of the checker of the published counts, and
the checker requires the document to state the measured number. A property of
somebody else -- the version of the upstream, the convention of numpy, the
year of a paper -- is not a measurement of the port, and it is listed here with
the reason why it is not one.

The rule of the script is therefore simple: a number of the README that no
claim of the checker covers has to be named in the table of the exemptions
below, and a table that names a number the README does not hold any more is a
table that drifted.

The numbers of a fenced code block are the code of the port and not numbers
the document publishes, so they are skipped.

Usage:
    python _verify/check_number_coverage.py
    python _verify/check_number_coverage.py --falsify
"""

from __future__ import annotations

import argparse
import os
import re
import sys
from pathlib import Path

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

import check_published_counts as cpc  # noqa: E402

HERE = Path(__file__).resolve().parent
ROOT = HERE.parent
README = ROOT / "README.mbt.md"

# The number of a version is one token, and the number of a sentence is one
# token too: `0.1.20261126` is the version of the toolchain and not the
# number `0.1`.
TOKEN = re.compile(
    r"(?<![\w.])(\d+\.\d+\.\d+(?:[eE][-+]?\d+)?|\d[\d,]*(?:\.\d+)?(?:[eE][-+]?\d+)?)(?![\w])"
)
FENCE = re.compile(r"^\s*```")

# The numbers of the README that are not measurements of the port, with the
# reason why they are not one.  Every entry is a pattern of the text of the
# document and the reason, and every entry has to match: a pattern that
# matches nothing is a table that drifted.
EXEMPTIONS: list[tuple[str, str]] = [
    (
        r"DoWhy 0\.14",
        "the version of the upstream the package is a port of",
    ),
    (
        r"the upstream is 0\.14",
        "the version of the upstream the package is a port of",
    ),
    (
        r"The upstream 0\.14",
        "the version of the upstream the package is a port of",
    ),
    (
        r"numpy 2\b",
        "the version of numpy that breaks the upstream",
    ),
    (
        r"pandas 3\b",
        "the version of pandas whose frames are read only",
    ),
    (
        r"Python 3\b",
        "the version of the interpreter the scripts of the repository need",
    ),
    (
        r"scikit-learn 1\.7\b",
        "the version of scikit-learn that removed a parameter of the upstream",
    ),
    (
        r"ICML 2024\b",
        "the year of the paper of the method",
    ),
    (
        r"before 0\.0\.37\b",
        "the release of the package that changed the behaviour",
    ),
    (
        r"ddof = [01]",
        "the convention of numpy that the port reproduces",
    ),
    (
        r"round\(0\)",
        "the convention of numpy that the port reproduces",
    ),
    (
        r"`0\.05` and `0\.95`",
        "the quantiles the upstream trims the scores to",
    ),
    (
        r"`0\.01` and `0\.99`",
        "the quantiles the upstream trims the scores to",
    ),
    (
        r"`0\.5 \* rows / clipping_threshold`",
        "the number of the strata the search of the upstream starts with",
    ),
    (
        r"1/\(2C\)",
        "the penalty of the logistic regression of scikit-learn",
    ),
    (
        r"\|\|w\|\|\^2",
        "the norm of the weights in the penalty of the logistic regression",
    ),
    (
        r"`C=1\.0`",
        "the default of the penalty of scikit-learn",
    ),
    (
        r"`C = 1\.0`",
        "the default of the penalty of scikit-learn",
    ),
    (
        r"uniform\(0\.0, 1\.0\)",
        "the uniform noise of the upstream",
    ),
    (
        r"\[0, 1\]",
        "the uniform noise of the upstream",
    ),
    (
        r"ψ\(x \+ 1\) = ψ\(x\) \+ 1 / x",
        "the recurrence of the digamma",
    ),
    (
        r"`k \+ 1` nearest",
        "the number of the neighbours the upstream asks for",
    ),
    (
        r"\*\* 2\b",
        "the exponent of Python, which binds tighter than the subtraction",
    ),
    (
        r"equation \(1\)",
        "the number of the equation of the paper",
    ),
    (
        r"larger than `0\.01`",
        "the threshold of the weight of an edge",
    ),
    (
        r"\[zero, noise\(1\)\]",
        "the transformation of the upstream",
    ),
    (
        r"labels \+1 and -1",
        "the labels of the dual of the loss",
    ),
    (
        r"`0` flips nothing, `0\.5` flips half",
        "the semantics of the flip of the rows",
    ),
    (
        r"and `1` flips every row",
        "the semantics of the flip of the rows",
    ),
    (
        r"at most 1000 rows",
        "the size of the subset the median trick of the upstream draws",
    ),
    (
        r"`O\(n\^2 d\)`",
        "the cost of the pairwise search",
    ),
    (
        r"`O\(n\^2\)`",
        "the cost of the pairwise search",
    ),
    (
        r"axis=0\)",
        "the axis of numpy",
    ),
    (
        r"zero_division=0",
        "the convention of scikit-learn",
    ),
    (
        r"np\.std\(t\)\[0\]",
        "the index of the standard deviation of numpy",
    ),
    (
        r"the rows of the seed 42",
        "the seed of the fixture of the upstream",
    ),
    (
        r"the two agree to `2e-15`",
        "the agreement of the sum of the contributions with the anomaly score; "
        "the test of the port asserts it with the tolerance of the upstream",
    ),
    (
        r"agree to about `1e-3`",
        "the agreement the port and the upstream reach on the samples of the "
        "test file of the upstream; the test of the port asserts the numbers "
        "of the upstream with a tolerance",
    ),
    (
        r"agree to `0\.004` for the mean and to `0\.05` for the variance",
        "the agreement the port and the upstream reach on the rows of the test "
        "file of the upstream; the test of the port asserts the numbers of the "
        "upstream with a tolerance",
    ),
]


def normalized(text: str) -> tuple[str, list[int]]:
    """The text as the checker of the counts reads it, and the line of every
    character of it.

    The documents are wrapped, so a sentence is broken over several lines. The
    text is read as one line, so that a pattern finds the sentence wherever
    the wrap falls.
    """
    out: list[str] = []
    lines: list[int] = []
    line = 1
    pending_space = False
    for ch in text:
        if ch == "\n":
            line += 1
            pending_space = True
            continue
        if ch.isspace():
            pending_space = True
            continue
        if pending_space and out:
            out.append(" ")
            lines.append(line)
        pending_space = False
        out.append(ch)
        lines.append(line)
    return "".join(out), lines


def code_lines(text: str) -> set[int]:
    """The lines of the fenced code blocks of the document."""
    found: set[int] = set()
    in_code = False
    for number, line in enumerate(text.splitlines(), start=1):
        if FENCE.match(line):
            in_code = not in_code
            found.add(number)
            continue
        if in_code:
            found.add(number)
    return found


def covered_spans(flat: str) -> list[tuple[int, int]]:
    """The spans of the flat text that a claim of the checker of the counts
    covers."""
    spans: list[tuple[int, int]] = []
    for document, _name, pattern in cpc.CLAIMS:
        if document != "README.mbt.md":
            continue
        for found in re.finditer(pattern, flat):
            spans.append((found.start(), found.end()))
    return spans


def exempt_spans(flat: str) -> tuple[list[tuple[int, int]], list[str]]:
    """The spans of the flat text that an exemption covers, and the
    exemptions that match nothing."""
    spans: list[tuple[int, int]] = []
    unused: list[str] = []
    for pattern, _reason in EXEMPTIONS:
        found = re.findall(pattern, flat)
        if not found:
            unused.append(pattern)
            continue
        for match in re.finditer(pattern, flat):
            spans.append((match.start(), match.end()))
    return spans, unused


def problems(text: str) -> list[str]:
    """Every number of the document that is neither a measurement nor named."""
    found: list[str] = []
    flat, line_of = normalized(text)
    code = code_lines(text)
    covered = covered_spans(flat)
    exempt, unused = exempt_spans(flat)

    def inside(spans: list[tuple[int, int]], start: int, end: int) -> bool:
        return any(start < span_end and span_start < end for span_start, span_end in spans)

    for match in TOKEN.finditer(flat):
        start, end = match.start(), match.end()
        line = line_of[start]
        if line in code:
            continue
        if inside(covered, start, end):
            continue
        if inside(exempt, start, end):
            continue
        found.append(
            "README.mbt.md:%d: the number %s is neither a measurement nor named"
            % (line, match.group(1))
        )
    for pattern in unused:
        found.append("the exemption %s names nothing of the README any more" % pattern)
    return found


def falsify(text: str) -> int:
    """Prove that the check of the coverage is live.

    Two trees are run against the check: one that holds a number that no claim
    covers and no exemption names, and one whose table of the exemptions no
    longer names a number of the document. The check has to report a problem
    every time.
    """
    green = []
    added = text + "\n\nThe port holds 1234 cases of its own.\n"
    if problems(added):
        print("RED  a number that no claim covers and no exemption names")
    else:
        green.append("a number that no claim covers and no exemption names")
        print("GREEN a number that no claim covers and no exemption names")
    without = [
        (pattern, reason)
        for pattern, reason in EXEMPTIONS
        if pattern != r"ddof = [01]"
    ]
    saved = EXEMPTIONS[:]
    try:
        EXEMPTIONS[:] = without
        if problems(text):
            print("RED  an exemption that is removed from the table")
        else:
            green.append("an exemption that is removed from the table")
            print("GREEN an exemption that is removed from the table")
    finally:
        EXEMPTIONS[:] = saved
    if green:
        print("--- %d check(s) stayed green: %s" % (len(green), ", ".join(green)))
        return 1
    if problems(text):
        print("--- the tree of the repository does not agree with itself:")
        for problem in problems(text):
            print("  %s" % problem)
        return 1
    print("every number of the README is bound or named")
    return 0


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument(
        "--falsify",
        action="store_true",
        help="require a failure, to prove that the check of the coverage goes red",
    )
    arguments = parser.parse_args()

    text = README.read_text(encoding="utf-8")
    if arguments.falsify:
        return falsify(text)

    found = problems(text)
    if found:
        for problem in found:
            print(problem)
        print("--- %d number(s) are not bound" % len(found))
        return 1
    print(
        "every number of the README is bound to a measurement or named with the "
        "reason why it is not one"
    )
    return 0


if __name__ == "__main__":
    sys.exit(main())
