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
        r"a `0\.0\.x` release",
        "the series of the releases of the package, which the changelog records",
    ),
    (
        r"The upstream 0\.14",
        "the version of the upstream the package is a port of",
    ),
    (
        r"the upstream 0\.14",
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
]


# The counts of the README that are spelled as a word.  The token of the
# numbers above reads the digits, so a count that the document spells is
# invisible to it: a spelled count is a word of a number and a noun that it
# counts.
SPELLED_TOKEN = re.compile(
    r"\b(%s)\b\s+([a-z]+s)\b" % "|".join(sorted(cpc.WORDS, key=len, reverse=True))
)

# The words that end with an s and that count nothing: the verb of a sentence
# and the word that joins two of them.
NOT_A_COUNT = ("as", "asks", "builds", "is", "leaves", "versus")

# The spelled counts of the README that are not a measurement of the port, with
# the reason why they are not one.  Every entry is a pattern of the text of the
# document and the reason, and every entry has to match: a pattern that
# matches nothing is a table that drifted.
SPELLED_EXEMPTIONS: list[tuple[str, str]] = [
    (
        r"the two backends of the upstream",
        "the two backends of the plotting of the upstream: Graphviz and matplotlib",
    ),
    (
        r"the confounders of its two stages",
        "the two stages of the mediation estimand of the upstream",
    ),
    (
        r"the two stages of the frontdoor and of the mediation estimand",
        "the two stages of the two stage regression estimator of the upstream",
    ),
    (
        r"and its two branches",
        "the two branches of the refuter of the port: the estimator branch and "
        "the whole data branch",
    ),
    (
        r"maps the two lists",
        "the two lists the script of the coverage maps: the files of the "
        "upstream and the files of the port",
    ),
    (
        r"runs its cases with two tasks",
        "the two tasks of the upstream: the task `test` and the task `test_advanced`",
    ),
    (
        r"checks that the two numbers are the same",
        "the two numbers the script compares: the rows of the table of the port "
        "and the parameters of the fixture of the upstream",
    ),
    (
        r"because two pairs of the upstream cases share one port case each",
        "the two pairs of the upstream cases that share one port case each in "
        "the file of the unit change",
    ),
    (
        r"two notebooks group a table or fit a propensity score",
        "the two notebooks of the upstream that group a table or fit a propensity "
        "score with a decision tree",
    ),
    (
        r"three places of the upstream are broken by them",
        "the three places of the upstream that numpy 2 and pandas 3 break",
    ),
    (
        r"the two functions of `dowhy\.datasets` that return",
        "the two functions of `dowhy.datasets` that numpy 2 breaks",
    ),
    (
        r"those four things need",
        "the four things of the upstream that the repairs of the runner fix",
    ),
    (
        r"the cases of the two sides of",
        "the two sides of the comparison of the coverage: the cases of the "
        "upstream and the cases of the port",
    ),
    (
        r"takes the two blocks above out of this file",
        "the two blocks of the quick start of the README",
    ),
    (
        r"rounded to five decimals",
        "the rounding of the p-value of the upstream: five decimals",
    ),
    (
        r"the columns of the two variables",
        "the two variables of the conditional mutual information of the upstream",
    ),
    (
        r"the difference between the two arms",
        "the two arms of the intervention: the treated one and the control one",
    ),
    (
        r"estimates the two shapes",
        "the two shapes of the beta distribution of the upstream",
    ),
    (
        r"the four parameters with the maximum likelihood",
        "the four parameters of the beta distribution of the upstream: the "
        "location, the scale and the two shapes",
    ),
    (
        r"the two conventions spread the same fit",
        "the two conventions of the fit: the centring of the design and the intercept",
    ),
    (
        r"the two implementations",
        "the two implementations of the port and of the upstream",
    ),
    (
        r"the fifth root of four thirds",
        "the constant of the bandwidth of Silverman: the fifth root of four thirds",
    ),
    (
        r"the two mechanisms",
        "the two mechanisms of the change of a mechanism: the old one and the new one",
    ),
    (
        r"walks the two sides of every value",
        "the two sides of a value of a column: the rows below it and the rows above it",
    ),
    (
        r"The two tests are public",
        "the two tests of the significance: the bootstrap one and the normal one",
    ),
    (
        r"a cross fitting of two folds",
        "the two folds of the cross fitting of the port",
    ),
    (
        r"The two models find the same overlap region",
        "the two models of the overlap region: the one of the port and the one of "
        "the upstream",
    ),
    (
        r"the cell where the two features are zero",
        "the two features of the fixture of the upstream",
    ),
    (
        r"about twenty times smaller",
        "an approximation of the ratio of the two quantities and not a count",
    ),
    (
        r"four conventions of the upstream decide",
        "the four conventions of the sales data set of the upstream",
    ),
    (
        r"the three processes of `dowhy\.utils\.dgps`",
        "the three processes of the upstream: the linear one, the quadratic one "
        "and the cubic one",
    ),
    (
        r"the same on the two sides",
        "the two sides of the comparison of the frontdoor identifier: the upstream "
        "and the port",
    ),
    (
        r"the two sides return the same set",
        "the two sides of the comparison of the sets of the identifiers",
    ),
    (
        r"so the two orders agree",
        "the two orders of the nodes: the order of the upstream and the order of "
        "the port",
    ),
    (
        r"two neighbours at the same distance",
        "the two neighbours at the same distance of the tie of the distance matching",
    ),
    (
        r"no two candidates are at the same distance",
        "the two candidates at the same distance of the tie of the tree search",
    ),
    (
        r"a binary treatment has two buckets",
        "the two buckets of a boolean treatment of the upstream: the false one "
        "and the true one",
    ),
    (
        r"two variables are updated at a time",
        "the two variables of the dual of the epsilon insensitive loss",
    ),
    (
        r"two solvers of the same tolerance",
        "the two solvers of the tolerance: the one of the port and the one of libsvm",
    ),
    (
        r"returns the two predictions",
        "the two predictions of the estimator of the port: the one of the "
        "treatment and the one of the control",
    ),
    (
        r"The two kinds of effect are enumerations",
        "the two kinds of effect of the refuter: the confounder on the treatment "
        "and the confounder on the outcome",
    ),
    (
        r"infers the two strengths from the observed common causes",
        "the two strengths of the upstream: the one of the treatment and the one "
        "of the outcome",
    ),
    (
        r"the strengths are the two arguments of the port",
        "the two arguments of the port that carry the strengths",
    ),
    (
        r"the two settings of `dowhy\.gcm\.config`",
        "the two settings of the upstream: the progress bars and the number of "
        "the jobs",
    ),
    (
        r"more than seven categories",
        "the threshold of the CatBoost encoder of the upstream",
    ),
    (
        r"the two models of the F-test",
        "the two models of the F-test of the upstream: the one with the parents "
        "and the one without",
    ),
    (
        r"in one pass over the subsets",
        "the one pass of the upstream over the subsets of the background",
    ),
    (
        r"the two tests of the upstream that use a classifier",
        "the two tests of the upstream whose classifier predicts a probability "
        "per class",
    ),
    (
        r"The two cases of the upstream test file `tests/gcm/test_stats\.py`",
        "the two cases of the upstream that fit a histogram gradient boost model",
    ),
    (
        r"more than two classes",
        "the number of the classes above which the port fits one binary logistic "
        "regression per class",
    ),
    (
        r"Upstream takes two callables there",
        "the two callables of the falsification of the upstream: the marginal "
        "test and the conditional test",
    ),
    (
        r"writes them with two decimals and with one decimal",
        "the rounding of the upstream: two decimals for the p-value and one "
        "decimal for the share of the permutations",
    ),
    (
        r"the Kullback-Leibler divergence of two samples",
        "the two samples of the divergence: the one of the port and the one of "
        "the upstream",
    ),
    (
        r"the nearer of the two sides of the value first",
        "the two sides of a value of a column",
    ),
    (
        r"The two estimates therefore differ",
        "the two estimates of the divergence: the one of the port and the one of "
        "the upstream",
    ),
    (
        r"two rows that hold the same numbers are the same row",
        "the two rows of the sample that hold the same values",
    ),
    (
        r"clones the two models",
        "the two models of the change: the old one and the new one",
    ),
    (
        r"the change of every mechanism and the two models",
        "the two models that the layer of the change returns",
    ),
    (
        r"the rows of the two samples of the test of the change",
        "the two samples of the test of the change of a mechanism",
    ),
    (
        r"the difference of two distributions as a function of two samples",
        "the two distributions and the two samples of the divergence",
    ),
    (
        r"the variances of the two distributions of the target",
        "the two distributions of the target: the one of the treatment and the "
        "one of the control",
    ),
    (
        r"The two cases of a continuous treatment raise",
        "the two cases of the permutation of the rows of the outcome: the "
        "continuous one and the discrete one",
    ),
    (
        r"the two cases of the upstream that use a discrete cause",
        "the two cases of the upstream that use a discrete cause",
    ),
    (
        r"takes the three values as arguments",
        "the three values of the estimator of the port: the treatment, the "
        "outcome and the estimator",
    ),
    (
        r"The two splits differ",
        "the two splits of the rows: the one of the port and the one of the upstream",
    ),
    (
        r"a cross validation of five folds",
        "the five folds of the cross validation of the model selection",
    ),
    (
        r"holds two kinds of keys",
        "the two kinds of keys of the map of the port: the nodes and the edges",
    ),
    (
        r"the two frames of the intervention",
        "the two frames of the intervention of the upstream: the original one and "
        "the one of the intervention",
    ),
    (
        r"the text of the two variables",
        "the two variables of the result of the conditional independence test",
    ),
    (
        r"the numbers of the two figures",
        "the two figures of the visual interpreters of the upstream",
    ),
    (
        r"the difference of the two means of a common cause",
        "the two means of a common cause: the largest one and the smallest one",
    ),
    (
        r"the two numbers of a random pair of nodes|the two numbers are the numbers of numpy",
        "the two numbers of a random pair of nodes of the upstream",
    ),
    (
        r"the two numbers to it",
        "the two numbers the bound holds: the one of the port and the one of the "
        "upstream",
    ),
    (
        r"one of two things",
        "the two kinds of number of the document: a measurement and a property of "
        "somebody else",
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


def exempt_spans(
    flat: str, table: list[tuple[str, str]] | None = None
) -> tuple[list[tuple[int, int]], list[str]]:
    """The spans of the flat text that an exemption covers, and the
    exemptions that match nothing."""
    if table is None:
        table = EXEMPTIONS
    spans: list[tuple[int, int]] = []
    unused: list[str] = []
    for pattern, _reason in table:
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
    spelled_exempt, spelled_unused = exempt_spans(flat, SPELLED_EXEMPTIONS)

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
    # The counts that the document spells as a word are counts as well, and a
    # count that no claim covers and no exemption names is a count that drifts.
    for match in SPELLED_TOKEN.finditer(flat):
        start, end = match.start(), match.end()
        line = line_of[start]
        if line in code:
            continue
        if match.group(2) in NOT_A_COUNT:
            continue
        if inside(covered, start, end):
            continue
        if inside(spelled_exempt, start, end):
            continue
        found.append(
            "README.mbt.md:%d: the count %s is neither a measurement nor named"
            % (line, match.group(0))
        )
    for pattern in unused:
        found.append("the exemption %s names nothing of the README any more" % pattern)
    for pattern in spelled_unused:
        found.append(
            "the exemption of a spelled count %s names nothing of the README any more"
            % pattern
        )
    return found


def falsify(text: str) -> int:
    """Prove that the check of the coverage is live.

    Two trees are run against the check: one that holds a number that no claim
    covers and no exemption names, and one whose table of the exemptions no
    longer names a number of the document. The check has to report a problem
    every time.

    The counts that the document spells as a word are counts as well, so the
    same two trees are run against them: one that holds a spelled count that
    no claim covers and no exemption names, and one whose table of the spelled
    exemptions no longer names a count of the document.
    """
    green = []
    added = text + "\n\nThe port holds 1234 cases of its own.\n"
    if problems(added):
        print("RED  a number that no claim covers and no exemption names")
    else:
        green.append("a number that no claim covers and no exemption names")
        print("GREEN a number that no claim covers and no exemption names")
    spelled = text + "\n\nThe port holds seven marmalades of its own.\n"
    if problems(spelled):
        print("RED  a spelled count that no claim covers and no exemption names")
    else:
        green.append("a spelled count that no claim covers and no exemption names")
        print("GREEN a spelled count that no claim covers and no exemption names")
    # A spelled count whose number drifts is a count that is neither a
    # measurement nor named any more: the exemption names the count of the
    # document and not the one of the drifted tree.
    drifted = text.replace(
        "the two backends of the upstream", "the three backends of the upstream"
    )
    if drifted == text:
        green.append("a spelled count whose number drifts")
        print("GREEN a spelled count whose number drifts")
    elif problems(drifted):
        print("RED  a spelled count whose number drifts")
    else:
        green.append("a spelled count whose number drifts")
        print("GREEN a spelled count whose number drifts")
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
    spelled_without = SPELLED_EXEMPTIONS[1:]
    saved_spelled = SPELLED_EXEMPTIONS[:]
    try:
        SPELLED_EXEMPTIONS[:] = spelled_without
        if problems(text):
            print("RED  a spelled exemption that is removed from the table")
        else:
            green.append("a spelled exemption that is removed from the table")
            print("GREEN a spelled exemption that is removed from the table")
    finally:
        SPELLED_EXEMPTIONS[:] = saved_spelled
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
