"""The counts the README and the AGENTS file publish, measured against the port.

The README of the port and its `AGENTS.md` publish a number of counts: the
number of the cases pytest collects in the upstream, the number of the
notebooks, the number of the notebooks the port mirrors, the number of the
verdicts of the run of the upstream, and the number of the graphs of a table
of the port. Every one of those counts is a **measurement**, and a measurement
that is written in a document and never checked is a number that drifts the
moment the upstream or the port changes.

This script measures every count again, from the artefact that holds it, and
requires the document to state the measured number. It never repeats a count
of its own: every number it compares comes from a file of the repository or
from the tree of the port, so the check fails as soon as the measurement
changes and the document does not follow.

The artefacts are:

- `_verify/upstream_collected_cases.json` -- the cases pytest collects in the
  upstream. It holds the total (635), the number of the cases the task `test`
  of the upstream runs (620) and the number of the deselected cases (15).
- `_verify/upstream_notebook_verdicts.json` -- the verdict of the run of the
  upstream for every one of its notebooks. It holds the three verdicts the
  README names: 23 notebooks run as they are, 10 run once the repairs are
  applied and 12 fail.
- the tree of the port itself -- the number of the notebooks the headers of
  the test files name, and the number of the rows of the table of the graphs
  of the backdoor identifier.

The count of the notebooks the port does not mirror is the length of the
table `NOTEBOOKS` of the coverage script, which is the only place that names
them and the reason why.

The count of the files of the upstream that fail with the numpy-2 error is
the length of the table `BINARY_TREATMENT_FILES` of the script
`_verify/upstream_verdicts.py`, which names them one by one. The count of the
cases of the upstream that fail that way needs the run of the suite of the
upstream, which the script produces; the script writes the verdict of every
one of its cases into `_verify/upstream_suite_verdicts.json`, and this script
reads that file.

The numbers of the documents are written in two ways: as digits ("the 635
cases") and as words ("the **twenty** notebooks"). Both are read here, so a
sentence that changes the spelling of its count is caught as well.

Usage:

    python _verify/check_published_counts.py
    python _verify/check_published_counts.py --falsify
"""

from __future__ import annotations

import argparse
import json
import os
import re
import sys
from pathlib import Path

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

from agreement import digits  # noqa: E402

HERE = Path(__file__).resolve().parent
ROOT = HERE.parent
PORT = ROOT / "src"
README = ROOT / "README.mbt.md"
AGENTS = ROOT / "AGENTS.md"
COLLECTED = HERE / "upstream_collected_cases.json"
VERDICTS = HERE / "upstream_notebook_verdicts.json"
SUITE_VERDICTS = HERE / "upstream_suite_verdicts.json"
LUNAFLOW = HERE / "lunaflow_qa.json"
STATIC_ANALYSIS = HERE / "static_analysis.json"
QA_ROUND = HERE / "qa_round.json"
ANALYSER_READABLE = HERE / "analyser_readable.json"
README_AUDIT = HERE / "readme_audit.json"
QUANTILE_COEFFICIENTS = HERE / "quantile_coefficients.json"
NORMAL_PPF = HERE / "normal_ppf.json"
PORT_MEASUREMENTS = HERE / "port_measurements.json"
UPSTREAM_INTERPRETER = HERE / "upstream_interpreter.json"

# The documents that publish the counts.
DOCUMENTS = {"README.mbt.md": README, "AGENTS.md": AGENTS}

# The numbers the documents write as words.
WORDS = {
    "one": 1,
    "two": 2,
    "three": 3,
    "four": 4,
    "five": 5,
    "six": 6,
    "seven": 7,
    "eight": 8,
    "nine": 9,
    "ten": 10,
    "eleven": 11,
    "twelve": 12,
    "thirteen": 13,
    "fourteen": 14,
    "fifteen": 15,
    "sixteen": 16,
    "seventeen": 17,
    "eighteen": 18,
    "nineteen": 19,
    "twenty": 20,
    "thirty": 30,
    "forty": 40,
    "fifty": 50,
    "sixty": 60,
    "seventy": 70,
    "eighty": 80,
    "ninety": 90,
}


def number_of(word: str) -> int | None:
    """The number a word spells, with the compound words of two words.

    A word that spells no number has no number, and the caller reports it
    rather than stopping with a traceback.
    """
    if "-" in word:
        head, _, tail = word.partition("-")
        if head in WORDS and tail in WORDS:
            return WORDS[head] + WORDS[tail]
        return None
    return WORDS.get(word)


# A number of a document: either digits or the words of the numbers.
NUMBER = r"(?:\d+|[a-z]+(?:-[a-z]+)?)"


def collected() -> dict:
    """The file of the collected cases of the upstream."""
    if not COLLECTED.exists():
        raise SystemExit(
            f"the file {COLLECTED} is missing: run "
            "`python _verify/collect_upstream_cases.py`"
        )
    return json.loads(COLLECTED.read_text(encoding="utf-8"))


def verdicts() -> dict[str, str]:
    """The verdict of the run of the upstream for every notebook."""
    if not VERDICTS.exists():
        raise SystemExit(
            f"the file {VERDICTS} is missing: run "
            "`python _verify/upstream_notebook_verdicts.py`"
        )
    data = json.loads(VERDICTS.read_text(encoding="utf-8"))
    return {
        record["notebook"]: record.get("verdict", "")
        for record in data.get("notebooks", [])
    }


def repairs_of_the_upstream() -> list[str]:
    """The repairs the script of the notebooks applies to the upstream."""
    if not VERDICTS.exists():
        raise SystemExit(
            f"the file {VERDICTS} is missing: run "
            "`python _verify/upstream_notebook_verdicts.py`"
        )
    data = json.loads(VERDICTS.read_text(encoding="utf-8"))
    return list(data.get("repairs_of_the_upstream", []))


def notebooks_of_the_upstream() -> list[str]:
    """The notebooks the file of the notebooks of the upstream collects."""
    data = collected()
    names = data.get("cases", {}).get("tests/test_notebooks.py", [])
    found = []
    for case in names:
        if "[" in case and case.endswith("]"):
            found.append(case[case.index("[") + 1 : -1])
    return sorted(set(found))


def notebooks_of_the_port() -> set[str]:
    """The notebooks the headers of the test files of the port name."""
    found: set[str] = set()
    for path in sorted(PORT.rglob("*.mbt")):
        text = path.read_text(encoding="utf-8")
        if 'test "' not in text:
            continue
        for name in re.findall(r"`([A-Za-z0-9_ .\-]+\.ipynb)`", text[:4000]):
            found.add(name)
    return found


def rows_of_the_table_of_the_graphs() -> int:
    """The number of the rows of the table of the graphs of the port."""
    path = PORT / "identifiers" / "test_graphs.mbt"
    if not path.exists():
        raise SystemExit(f"the file {path} is missing")
    text = path.read_text(encoding="utf-8")
    marker = "pub fn backdoor_cases("
    if marker not in text:
        raise SystemExit(f"the file {path} holds no table backdoor_cases")
    body = text[text.index(marker) :]
    body = body[body.index("{") :]
    start = body.index("[")
    end = body.index("]", start)
    inner = body[start + 1 : end]
    depth = 0
    rows = 0
    for character in inner:
        if character in "{[":
            depth += 1
        elif character in "}]":
            depth -= 1
        elif character == "," and depth == 0:
            rows += 1
    # The last row of the table has no comma behind it.
    if inner.strip() and not inner.strip().endswith(","):
        rows += 1
    return rows


def the_functions_of_the_upstream_of_the_identifier() -> int:
    """The number of the test functions of the upstream the port loops over.

    The table `LOOPED` of the script of the coverage holds, for every file of
    the upstream whose cases pytest collects out of a parametrized fixture, the
    number of the test functions of the upstream that the loops of the port
    mirror.
    """
    path = HERE / "upstream_test_coverage.py"
    if not path.exists():
        raise SystemExit("the file %s is missing" % path)
    text = path.read_text(encoding="utf-8")
    found = re.search(r'"backdoor_cases",\s*(\d+)', text)
    if found is None:
        raise SystemExit("the file %s holds no table of the loops" % path)
    return int(found.group(1))


def entries_of_a_table_of_the_script(script: str, table: str) -> int:
    """The number of the entries of a table of a script of the repository.

    The table is a list of tuples, and every entry of it starts with an open
    parenthesis on a line of its own. The table of the files of the upstream
    is a list of strings, and every entry of it starts with a quote.
    """
    path = HERE / script
    if not path.exists():
        raise SystemExit(f"the file {path} is missing")
    text = path.read_text(encoding="utf-8")
    marker = None
    for candidate in (
        table + ": list[tuple[str, str]] = [",
        table + ": list[tuple[str, str, str]] = [",
        table + ": list[str] = [",
        table + " = [",
    ):
        if candidate in text:
            marker = candidate
            break
    if marker is None:
        raise SystemExit(f"the file {path} holds no table {table}")
    body = text[text.index(marker) + len(marker) :]
    body = body[: body.index("\n]\n")]
    tuples = len(re.findall(r"^\s*\($", body, re.MULTILINE))
    if tuples:
        return tuples
    return len(re.findall(r'^\s{4}"', body, re.MULTILINE))


def suite_verdicts() -> dict:
    """The verdicts of the run of the suite of the upstream."""
    if not SUITE_VERDICTS.exists():
        raise SystemExit(
            f"the file {SUITE_VERDICTS} is missing: run "
            "`python _verify/upstream_verdicts.py`"
        )
    return json.loads(SUITE_VERDICTS.read_text(encoding="utf-8"))


def lunaflow_qa() -> dict:
    """The measurement of the audit of the tree with the dynamic analyzer."""
    if not LUNAFLOW.exists():
        raise SystemExit(
            f"the file {LUNAFLOW} is missing: the audit of the tree is a "
            "measurement that is committed with the repository"
        )
    return json.loads(LUNAFLOW.read_text(encoding="utf-8"))


def static_analysis() -> dict:
    """The measurement of the audit of the tree with the static analyzer."""
    if not STATIC_ANALYSIS.exists():
        raise SystemExit(
            "the file %s is missing: the audit of the tree is a measurement "
            "that is committed with the repository" % STATIC_ANALYSIS
        )
    return json.loads(STATIC_ANALYSIS.read_text(encoding="utf-8"))


def qa_round() -> dict:
    """The measurements of the round of the analyzers of the registry."""
    if not QA_ROUND.exists():
        raise SystemExit(
            f"the file {QA_ROUND} is missing: the round of the analyzers is a "
            "measurement that is committed with the repository"
        )
    return json.loads(QA_ROUND.read_text(encoding="utf-8"))


def stated_delta(scans: dict) -> dict:
    """The difference between two scans that the documents state.

    The documents state the difference of the change that removed the blind
    spot of the analyzer -- the loops whose variable is a tuple pattern -- and
    that change is the one whose scan before it is the scan that did not
    finish the files of the blind spot.  The documents name that scan, so the
    checker reads the difference of the release that came after it, and not
    the difference of the latest scan of the artefact, which is measured
    against another release.
    """
    text = AGENTS.read_text(encoding="utf-8")
    found = re.search(
        r"[Tt]he scan of the release of (\d+\.\d+\.\d+) did not finish", text
    )
    if found:
        before = found.group(1)
        for version in sorted(
            scans, key=lambda candidate: tuple(int(p) for p in candidate.split("."))
        ):
            delta = scans[version].get("printed_findings_delta") or {}
            if delta.get("version_before") == before:
                return delta
    return {}


def analyser_readable() -> dict:
    """The measurement of the shape of the loops of the tree."""
    if not ANALYSER_READABLE.exists():
        raise SystemExit(
            "the file %s is missing: run `python _verify/check_analyser_readable.py`"
            % ANALYSER_READABLE
        )
    return json.loads(ANALYSER_READABLE.read_text(encoding="utf-8"))


def normal_ppf() -> dict:
    """The measurement of the check of the quantile function."""
    if not NORMAL_PPF.exists():
        raise SystemExit(
            "the file %s is missing: run `python _verify/check_normal_ppf.py`"
            % NORMAL_PPF
        )
    return json.loads(NORMAL_PPF.read_text(encoding="utf-8"))


def quantile_coefficients() -> dict:
    """The measurement of the bounds of the coefficients of the quantile."""
    if not QUANTILE_COEFFICIENTS.exists():
        raise SystemExit(
            "the file %s is missing: run "
            "`python _verify/check_quantile_coefficients.py`" % QUANTILE_COEFFICIENTS
        )
    return json.loads(QUANTILE_COEFFICIENTS.read_text(encoding="utf-8"))


def readme_audit() -> dict:
    """The measurement of the claims the README audit checks."""
    if not README_AUDIT.exists():
        raise SystemExit(
            "the file %s is missing: run `python _verify/audit_readme.py`"
            % README_AUDIT
        )
    return json.loads(README_AUDIT.read_text(encoding="utf-8"))


def port_measurements() -> dict:
    """The measurements of the port that the run of the toolchain produced."""
    if not PORT_MEASUREMENTS.exists():
        raise SystemExit(
            "the file %s is missing: run `python _verify/collect_port_measurements.py`"
            % PORT_MEASUREMENTS
        )
    return json.loads(PORT_MEASUREMENTS.read_text(encoding="utf-8"))


def upstream_interpreter() -> dict:
    """The measurement of the upstream of the textual interpreter."""
    if not UPSTREAM_INTERPRETER.exists():
        raise SystemExit(
            "the file %s is missing: run `python _verify/interpreter_reference.py --write`"
            % UPSTREAM_INTERPRETER
        )
    return json.loads(UPSTREAM_INTERPRETER.read_text(encoding="utf-8"))


def packages_of_the_port() -> int:
    """The number of the packages below the root of the port."""
    return len(the_packages_of_the_port())


def test_files_of_the_port() -> int:
    """The number of the test files of the port."""
    return len(list(PORT.rglob("*_test.mbt")))


def targets_of_the_package() -> int:
    """The number of the targets the manifest of the package supports."""
    text = (ROOT / "moon.mod").read_text(encoding="utf-8")
    found = re.search(r"supported_targets\s*=\s*\[([^\]]*)\]", text)
    if found is None:
        raise SystemExit("the manifest of the package holds no supported_targets")
    return len(re.findall(r'"[^"]+"', found.group(1)))


def floor_of_the_toolchain() -> str:
    """The version of the toolchain the gate of the repository requires."""
    text = (ROOT / ".github" / "workflows" / "check.yml").read_text(encoding="utf-8")
    found = re.search(r"MOON_VERSION:\s*([0-9.]+)", text)
    if found is None:
        raise SystemExit("the workflow of the gate holds no MOON_VERSION")
    return found.group(1)


def the_packages_of_the_port() -> list[str]:
    """The names of the packages below the root of the port."""
    return sorted(
        path.name for path in PORT.iterdir() if (path / "moon.pkg").exists()
    )


def the_packages_named_by_the_readme() -> list[tuple[str, str]]:
    """The packages the table of the layout of the README names.

    Every row of the table names a package of the port and the import path of
    that package, so the table has to name every package of the tree and the
    path of every row has to be the name of the module and the name of the
    package.
    """
    text = README.read_text(encoding="utf-8")
    begin = text.find("## Package layout")
    if begin < 0:
        raise SystemExit("the README holds no section of the layout of the packages")
    end = text.find("\n## ", begin + 5)
    section = text[begin:] if end < 0 else text[begin:end]
    rows: list[tuple[str, str]] = []
    for line in section.splitlines():
        found = re.match(r"^\| `([a-z_]+)` \| `([^`]+)` \|", line)
        if found:
            rows.append((found.group(1), found.group(2)))
    return rows


def the_name_of_the_module() -> str:
    """The name of the module the manifest holds."""
    text = (ROOT / "moon.mod").read_text(encoding="utf-8")
    found = re.search(r'name\s*=\s*"([^"]+)"', text)
    if found is None:
        raise SystemExit("the manifest holds no name of the module")
    return found.group(1)


def a_number_of_a_file(path: Path, pattern: str) -> float:
    """The number a file of the port holds.

    The number of the upstream is a constant of the test of the port, so the
    tree of the port is where the measurement of it lives.
    """
    if not path.exists():
        raise SystemExit("the file of the port is missing: %s" % path)
    text = path.read_text(encoding="utf-8")
    found = re.search(pattern, text)
    if found is None:
        raise SystemExit("the file %s holds no number of %s" % (path, pattern))
    return float(found.group(1))


def the_count_of_a_block(path: Path, start: str, pattern: str) -> int:
    """The number of the matches of a pattern in one test case of a file.

    The block starts at the text of `start` and ends at the next test case of
    the file, so the count is the count of one test case and not the count of
    the whole file.
    """
    if not path.exists():
        raise SystemExit("the file of the port is missing: %s" % path)
    text = path.read_text(encoding="utf-8")
    begin = text.find(start)
    if begin < 0:
        raise SystemExit("the file %s holds no %r" % (path, start))
    end = text.find("\ntest ", begin + len(start))
    block = text[begin : end if end > 0 else len(text)]
    return len(re.findall(pattern, block))


def the_test_blocks_that_call(path: Path, call: str) -> int:
    """The number of the test blocks of a file that call a function.

    The count is the count of the blocks and not the count of the calls: a
    test that asserts twice calls the function twice, so a count of the calls
    is a count of the assertions and not a count of the cases of the upstream.
    """
    if not path.exists():
        raise SystemExit("the file of the port is missing: %s" % path)
    text = path.read_text(encoding="utf-8")
    count = 0
    for part in re.split(r"(?m)^(?=test \")", text)[1:]:
        end = re.search(r"(?m)^}$", part)
        block = part[: end.start()] if end else part
        if call in block:
            count += 1
    return count


def the_slice_of_the_script(script: str, pattern: str) -> int:
    """The length of a slice of a script of the repository.

    The audit of the coverage prints a slice of the margins of the files of
    the upstream, so the length of that slice is the number of the files it
    prints.
    """
    path = HERE / script
    if not path.exists():
        raise SystemExit(f"the file {path} is missing")
    text = path.read_text(encoding="utf-8")
    found = re.search(pattern, text)
    if found is None:
        raise SystemExit(f"the file {path} holds no slice of {pattern}")
    return int(found.group(1))


def the_targets_of_the_manifest() -> int:
    """The number of the targets the manifest of the package names.

    The manifest holds the list of the targets the package runs on, and the
    gate builds and tests every one of them.
    """
    path = ROOT / "moon.mod"
    if not path.exists():
        raise SystemExit(f"the file {path} is missing")
    text = path.read_text(encoding="utf-8")
    found = re.search(r"supported_targets\s*=\s*\[([^\]]*)\]", text)
    if found is None:
        raise SystemExit(f"the file {path} holds no list of the targets")
    return len([name for name in found.group(1).split(",") if name.strip()])


def the_count_of_a_file(path: Path, pattern: str) -> int:
    """The number of the matches of a pattern in a file of the port."""
    if not path.exists():
        raise SystemExit(f"the file of the port is missing: {path}")
    text = path.read_text(encoding="utf-8")
    return len(re.findall(pattern, text))


def _is_a_count(name: str) -> bool:
    """Whether a name of the row is a count of the row and not a notebook."""
    if name in WORDS:
        return True
    if "-" in name:
        head, _, tail = name.partition("-")
        return head in WORDS and tail in WORDS
    return False


def the_notebooks_named_by_the_readme() -> list[str]:
    """The names of the notebooks the row of the notebooks of the README holds.

    The row names every notebook the port mirrors in bold, and it names the
    two counts of the row in bold as well.  A name that is a count is not a
    notebook, so the counts are left out.
    """
    text = README.read_text(encoding="utf-8")
    names: list[str] = []
    for line in text.splitlines():
        if not line.startswith("| Notebooks |"):
            continue
        for found in re.findall(r"\*\*([^*]+)\*\*", line):
            if _is_a_count(found):
                continue
            names.append(found)
        break
    return names


def measurements() -> dict[str, int]:
    """Every count the documents publish, measured again."""
    data = collected()
    verdict_of = verdicts()
    upstream_notebooks = notebooks_of_the_upstream()
    mirrored = sorted(notebooks_of_the_port() & set(upstream_notebooks))
    measured = {
        "the cases pytest collects in the upstream": data["total"],
        "the cases the task `test` of the upstream runs": data.get(
            "default_total", data["total"]
        ),
        "the deselected cases of the upstream": len(
            data.get("deselected", [])
        ),
        "the notebooks of the upstream": len(upstream_notebooks),
        "the notebooks the port mirrors": len(mirrored),
        "the notebooks the port does not mirror": entries_of_a_table_of_the_script(
            "upstream_test_coverage.py", "NOTEBOOKS"
        ),
        "the notebooks that run as they are": sum(
            1 for value in verdict_of.values() if value == "ok"
        ),
        "the notebooks that run once the repairs are applied": sum(
            1 for value in verdict_of.values() if value == "ok_with_the_repair"
        ),
        "the notebooks that fail": sum(
            1 for value in verdict_of.values() if value == "failed"
        ),
        "the repairs of the upstream": len(repairs_of_the_upstream()),
        "the graphs of the table of the backdoor identifier": rows_of_the_table_of_the_graphs(),
        "the files of the upstream that fail with the numpy-2 error": entries_of_a_table_of_the_script(
            "upstream_verdicts.py", "BINARY_TREATMENT_FILES"
        ),
    }
    suite = suite_verdicts()
    measured["the cases of the upstream that fail with the numpy-2 error"] = suite[
        "numpy-2 binary treatment"
    ]
    audit = lunaflow_qa()
    level1 = audit["level1"]
    level2 = audit["level2"]
    before = audit["scans_before"]["0.0.95"]
    tables = level1["by_rule_in_the_tables"]
    measured["the files the audit of the tree reads"] = level1["files"]
    measured["the functions the audit of the tree holds"] = level1["functions"]
    measured[
        "the statements the audit of the tree understands"
    ] = level1["statements_understood"]
    measured["the functions the audit of the tree enters"] = level1[
        "functions_entered"
    ]
    measured["the findings the audit of the tree reports"] = level1[
        "findings_in_the_tables"
    ]
    measured[
        "the findings of the family TAINT-INDEX of the audit"
    ] = tables["TAINT-INDEX"]
    measured[
        "the findings of the family BUDGET-EXCEEDED of the audit"
    ] = tables["BUDGET-EXCEEDED"]
    measured[
        "the findings of the family TAINT-INDEX-RANGE of the audit"
    ] = tables["TAINT-INDEX-RANGE"]
    measured[
        "the findings the sidecar of the audit holds"
    ] = level1["findings_in_the_sidecar"]
    measured[
        "the accesses the audit watches go out of bounds"
    ] = len(level1["out_of_bounds_observed"])
    measured[
        "the findings of the abstract interpretation of the audit"
    ] = level2["findings_in_the_sidecar"]
    measured[
        "the findings of the family INDEX-OOB of the audit"
    ] = level2["by_rule"]["INDEX-OOB"]
    measured[
        "the findings of the family INDEX-OOB of the second level of the audit"
    ] = level2["by_rule"]["INDEX-OOB"]
    measured[
        "the findings of the family TAINT-INDEX of the second level of the audit"
    ] = level2["by_rule"]["TAINT-INDEX"]
    measured[
        "the findings of the family UNSUPPORTED of the second level of the audit"
    ] = level2["by_rule"]["UNSUPPORTED"]
    measured[
        "the findings of the family RANGE-VIOLATION of the second level of the audit"
    ] = level2["by_rule"]["RANGE-VIOLATION"]
    measured[
        "the findings of the family BUDGET-EXCEEDED of the second level of the audit"
    ] = level2["by_rule"]["BUDGET-EXCEEDED"]
    measured[
        "the findings of the family INTEGER-OVERFLOW of the second level of the audit"
    ] = level2["by_rule"]["INTEGER-OVERFLOW"]
    measured[
        "the findings of the family DIVISION-BY-ZERO of the second level of the audit"
    ] = level2["by_rule"]["DIVISION-BY-ZERO"]
    measured[
        "the findings of the family INFINITE-LOOP of the second level of the audit"
    ] = level2["by_rule"]["INFINITE-LOOP"]
    measured[
        "the findings of the family UNREACHABLE of the second level of the audit"
    ] = level2["by_rule"]["UNREACHABLE"]
    packages = audit["per_package"]
    calibration = audit["calibration"]
    measured[
        "the functions the audit of the tree holds in the release of 0.0.95"
    ] = before["level1"]["functions"]
    measured[
        "the statements the audit of the tree understands in the release of 0.0.95"
    ] = before["level1"]["statements_understood"]
    measured[
        "the functions the audit of the tree enters when it scans the packages "
        "one by one in the release of 0.0.95"
    ] = before["per_package"]["functions_entered"]
    measured[
        "the packages the audit of the tree scans one by one"
    ] = packages["packages"]
    measured[
        "the functions the audit of the tree enters when it scans the packages one by one"
    ] = packages["functions_entered"]
    measured[
        "the findings the audit of the tree reports when it scans the packages one by one"
    ] = packages["findings_in_the_tables"]
    measured[
        "the findings the sidecar of the audit holds when it scans the packages one by one"
    ] = packages["findings_in_the_sidecar"]
    measured[
        "the findings of the family TAINT-INDEX of the audit of the packages"
    ] = packages["by_rule"]["TAINT-INDEX"]
    measured[
        "the findings of the family TAINT-INDEX-RANGE of the audit of the packages"
    ] = packages["by_rule"]["TAINT-INDEX-RANGE"]
    measured[
        "the findings of the family BUDGET-EXCEEDED of the audit of the packages"
    ] = packages["by_rule"]["BUDGET-EXCEEDED"]
    measured[
        "the findings of the family INFINITE-LOOP of the audit of the packages"
    ] = packages["by_rule"]["INFINITE-LOOP"]
    measured[
        "the shapes of the calibration of the audit"
    ] = calibration["shapes"]
    measured[
        "the findings of the calibration of the audit"
    ] = calibration["findings"]
    measured[
        "the findings of the family TAINT-INDEX of the calibration of the audit"
    ] = calibration["by_rule"]["TAINT-INDEX"]
    measured[
        "the findings of the family TAINT-INDEX-RANGE of the calibration of the audit"
    ] = calibration["by_rule"]["TAINT-INDEX-RANGE"]
    measured[
        "the shapes of the calibration of the audit without a finding"
    ] = calibration["shapes_without_a_finding"]
    measured[
        "the shapes the calibration of the audit reports as an error that are safe"
    ] = calibration["shapes_reported_as_an_error_that_are_safe"]
    measured[
        "the shapes of the calibration of the audit that are holes"
    ] = calibration["shapes_that_are_holes"]
    measured[
        "the shapes of the calibration of the audit that are holes and are reported as an error"
    ] = calibration["shapes_reported_as_an_error_that_are_holes"]
    measured[
        "the places of the port that refuse a number of neighbours below one"
    ] = audit["knn_guard"]["places"]
    measured["the entry points the audit can enter"] = audit["capacity"][
        "entry_points_that_survive"
    ]
    measured["the entry points the audit cannot enter"] = audit["capacity"][
        "entry_points_that_trap"
    ]
    # The numbers of the scan of the tree with the dynamic analyzer.  They are
    # the measurement of the release of 0.0.97, made with the analyser of that
    # day, and the documents state them; the analyser of the registry has moved
    # on since then, so its newer numbers are not these ones.
    measured["the files the scan of the tree reads"] = audit["level1"]["files"]
    measured["the functions the scan holds"] = audit["level1"]["functions"]
    measured["the statements the scan understands"] = audit["level1"][
        "statements_understood"
    ]
    measured["the functions the scan enters"] = audit["level1"][
        "functions_entered"
    ]
    measured["the findings of the tables of the scan"] = audit["level1"][
        "findings_in_the_tables"
    ]
    measured["the findings the sidecar of the scan holds"] = audit["level1"][
        "findings_in_the_sidecar"
    ]
    measured[
        "the findings of the family TAINT-INDEX in the tables of the scan"
    ] = audit["level1"]["by_rule_in_the_tables"].get("TAINT-INDEX", 0)
    measured[
        "the findings of the family BUDGET-EXCEEDED in the tables of the scan"
    ] = audit["level1"]["by_rule_in_the_tables"].get("BUDGET-EXCEEDED", 0)
    measured[
        "the findings of the family TAINT-INDEX-RANGE in the tables of the scan"
    ] = audit["level1"]["by_rule_in_the_tables"].get("TAINT-INDEX-RANGE", 0)
    measured["the findings of the scan of the second level"] = audit["level2"][
        "findings_in_the_sidecar"
    ]
    for family in (
        "INDEX-OOB",
        "TAINT-INDEX",
        "UNSUPPORTED",
        "RANGE-VIOLATION",
        "BUDGET-EXCEEDED",
        "INTEGER-OVERFLOW",
        "DIVISION-BY-ZERO",
        "INFINITE-LOOP",
        "TAINT-INDEX-RANGE",
        "UNREACHABLE",
    ):
        measured[
            "the findings of the family %s of the scan of the second level" % family
        ] = audit["level2"]["by_rule"].get(family, 0)
    # The audit of the tree of the release of 0.0.98, made with the version of
    # the analyzer that the registry serves today.  The numbers of the release
    # of 0.0.97 are the numbers of the version of that day, and the two are
    # kept apart: the numbers of a scan belong to the version that made it.
    after = audit["scans"]["0.0.98"]
    new_level1 = after["level1"]
    new_level2 = after["level2"]
    new_packages = after["per_package"]
    control = after["control"]
    # The families that can hold a defect of the port, and the families of the
    # taint and of the budget, which are the families that the newer version of
    # the analyzer watches more of.
    semantic = (
        "INDEX-OOB",
        "UNSUPPORTED",
        "RANGE-VIOLATION",
        "INTEGER-OVERFLOW",
        "DIVISION-BY-ZERO",
        "INFINITE-LOOP",
        "UNREACHABLE",
    )
    taint = ("TAINT-INDEX", "TAINT-INDEX-RANGE", "BUDGET-EXCEEDED")
    old_rules = level2["by_rule"]
    new_rules = new_level2["by_rule"]
    measured[
        "the versions of the analyzer that report the very same numbers for "
        "the release of 0.0.97"
    ] = len(audit["versions"])
    measured[
        "the files the scan of the release of 0.0.98 reads"
    ] = new_level1["files"]
    measured[
        "the functions the scan of the release of 0.0.98 holds"
    ] = new_level1["functions"]
    measured[
        "the statements the scan of the release of 0.0.98 understands"
    ] = new_level1["statements_understood"]
    measured[
        "the functions the scan of the release of 0.0.98 enters"
    ] = new_level1["functions_entered"]
    measured[
        "the functions the scan of the release of 0.0.98 leaves out"
    ] = new_level1["functions_skipped"]
    measured[
        "the sinks of the taint the scan of the release of 0.0.98 watches"
    ] = new_level1["taint_sinks"]
    measured[
        "the sinks of the taint the scan of the release of 0.0.97 watches"
    ] = level1["taint_sinks"]
    measured[
        "the findings the sidecar of the first level of the release of 0.0.98 holds"
    ] = new_level1["findings_in_the_sidecar"]
    measured[
        "the findings the tables of the first level of the release of 0.0.98 hold"
    ] = new_level1["findings_in_the_tables"]
    measured[
        "the findings the sidecar of the second level of the release of 0.0.98 holds"
    ] = new_level2["findings_in_the_sidecar"]
    measured[
        "the findings the tables of the second level of the release of 0.0.98 hold"
    ] = new_level2["findings_in_the_tables"]
    measured[
        "the findings of the seven families that can hold a defect of the port "
        "in the release of 0.0.98"
    ] = sum(new_rules.get(family, 0) for family in semantic)
    measured[
        "the families that can hold a defect of the port whose number changed "
        "between the two versions of the analyzer"
    ] = sum(
        1
        for family in semantic
        if new_rules.get(family, 0) != old_rules.get(family, 0)
    )
    measured[
        "the findings the scan of the release of 0.0.98 holds and the scan of "
        "the release of 0.0.97 does not, with the dynamic analyzer"
    ] = control["level2"]["the findings that are only of the tree of 0.0.98"]
    measured[
        "the findings the scan of the release of 0.0.97 holds and the scan of "
        "the release of 0.0.98 does not, with the dynamic analyzer"
    ] = control["level2"]["the findings that are only of the tree of 0.0.97"]
    measured[
        "the findings the sidecar of the version 0.1.40 holds and the sidecar "
        "of the version 0.1.32 did not"
    ] = new_level2["findings_in_the_sidecar"] - level2["findings_in_the_sidecar"]
    for family in taint:
        measured[
            "the findings the family %s of the version 0.1.40 holds and the "
            "version 0.1.32 did not" % family
        ] = new_rules.get(family, 0) - old_rules.get(family, 0)
    measured[
        "the packages the scan of the release of 0.0.98 scans one by one"
    ] = new_packages["packages"]
    measured[
        "the functions the scan of the release of 0.0.98 enters when it scans "
        "the packages one by one"
    ] = new_packages["functions_entered"]
    measured[
        "the findings the tables of the scan of the packages of the release of "
        "0.0.98 hold"
    ] = new_packages["findings_in_the_tables"]
    measured[
        "the findings the sidecar of the scan of the packages of the release of "
        "0.0.98 holds"
    ] = new_packages["findings_in_the_sidecar"]
    analysis = static_analysis()
    scans = analysis["scans"]
    current = scans[
        max(scans, key=lambda version: tuple(int(p) for p in version.split(".")))
    ]
    measured["the files the static analyzer reads"] = current["files"]
    measured["the files the static analyzer understands"] = current["parsed"]
    measured["the actionable findings of the static analyzer"] = current[
        "actionable"
    ]
    measured["the notices of the static analyzer"] = current["notices"]
    measured["the unreliable regions of the static analyzer"] = current[
        "unreliable"
    ]
    measured["the findings the static analyzer withholds"] = current["withheld"]
    measured["the unchecked calls of the static analyzer"] = current["unchecked"]
    measured["the files the static analyzer does not finish"] = len(
        current["files_not_finished"]
    )
    # The difference that the documents state is the one of the release they
    # speak of: the documents of a release that did not change a number keep
    # the numbers of the release before it, and the difference they state is
    # the one of that release against the one before it.  The difference of
    # the latest release is measured against another release, so it is a
    # different number.
    delta = stated_delta(scans)
    measured[
        "the findings the scan after the change holds and the scan before does not"
    ] = delta.get("new", 0)
    measured[
        "the findings the scan before the change holds and the scan after does not"
    ] = delta.get("gone", 0)
    measured[
        "the findings of the family MSA-001 that the scan after the change holds"
    ] = (delta.get("new_by_family") or {}).get("MSA-001", 0)
    measured[
        "the actionable findings of the static analyzer of the release of 0.0.95"
    ] = scans["0.0.95"]["actionable"]
    measured[
        "the files the scan of the release of 0.0.96 does not finish"
    ] = scans["0.0.96"]["not_parsed_reasons"].get("files", 0)
    measured[
        "the findings the scan of the release of 0.0.120 holds and the scan of "
        "the release of 0.0.119 does not hold"
    ] = (scans["0.0.120"].get("printed_findings_delta") or {}).get("new", 0)
    measured[
        "the findings the scan of the release of 0.0.119 holds and the scan of "
        "the release of 0.0.120 does not hold"
    ] = (scans["0.0.120"].get("printed_findings_delta") or {}).get("gone", 0)
    measured["the printed findings of the scan before the change"] = delta.get(
        "printed_before", 0
    )
    measured["the printed findings of the scan after the change"] = delta.get(
        "printed_after", 0
    )
    # The difference of the scan of the release of 0.0.98 against the scan of
    # the release of 0.0.97: the two scans are of two trees, and the tree of
    # the release of 0.0.98 changed the names of a few calls of the core
    # library, so the difference is the measure of what that change did.
    # The documents name the release of 0.0.98 in that sentence, so the
    # checker reads the entry of that release and not the entry of the latest
    # scan of the artefact, which is measured against another release.
    latest_delta = scans["0.0.98"].get("printed_findings_delta") or {}
    measured[
        "the findings the scan of the release of 0.0.98 holds and the scan of "
        "the release of 0.0.97 does not"
    ] = latest_delta.get("new", 0)
    measured[
        "the findings the scan of the release of 0.0.97 holds and the scan of "
        "the release of 0.0.98 does not"
    ] = latest_delta.get("gone", 0)
    readable = analyser_readable()
    measured[
        "the loops of the tree that read a tuple by its index"
    ] = readable["indexed_loops"]
    measured[
        "the files of the tree that hold a loop that reads a tuple by its index"
    ] = readable["files_with_an_indexed_loop"]
    measured[
        "the loops of the tree of the release of 0.0.96 whose variable is a tuple"
    ] = readable["before"]["tuple_loops"]
    measured[
        "the headers of the tree of the release of 0.0.96 that the formatter split"
    ] = readable["before"]["split_headers"]
    audit = readme_audit()
    measured["the claims the README audit checks"] = audit["claims"]
    quantile = normal_ppf()
    coefficients = quantile_coefficients()
    measured[
        "the accesses of the coefficients of the quantile function"
    ] = coefficients["accesses"]
    measured[
        "the accesses of the coefficients that are out of bounds"
    ] = coefficients["out_of_bounds"]
    measured[
        "the arguments of the check of the quantile function"
    ] = quantile["arguments"]
    measured[
        "the largest relative distance of the quantile function to the upstream"
    ] = quantile["largest_relative_distance"]
    # The measurements of the port itself: the number of the cases the
    # toolchain collects, the output of the example, and the shape of the tree.
    port = port_measurements()
    measured["the test cases of the port"] = port["targets"]["native"]["total"]
    measured["the packages below the root of the port"] = packages_of_the_port()
    measured["the test files of the port"] = test_files_of_the_port()
    measured["the targets of the package"] = targets_of_the_package()
    measured["the floor of the toolchain of the gate"] = floor_of_the_toolchain()
    measured["the estimate of the example"] = port["example"]["ate"]
    measured["the adjustment set of the example"] = port["example"]["adjustment_set"]
    measured[
        "the lower limit of the interval of the example"
    ] = port["example"]["confidence_interval_lower"]
    measured[
        "the upper limit of the interval of the example"
    ] = port["example"]["confidence_interval_upper"]
    # The tolerance of the comparison of the numbers of the example: it is
    # the constant of the collector that compares the artefact of the
    # repository with the run of the toolchain.
    measured["the tolerance of the numbers of the example"] = a_number_of_a_file(
        HERE / "collect_port_measurements.py",
        r"RELATIVE_TOLERANCE = ([0-9.eE+-]+)",
    )
    # The agreements of the port with the upstream and the tolerances the
    # tests of the port assert them with.  Every one of them is a number the
    # tree of the port holds, so the documents have to state the number of the
    # tree and not a number of their own.
    measured["the criterion of the eigen decomposition"] = a_number_of_a_file(
        PORT / "utils" / "linalg.mbt",
        r"matrix at a size of about `([0-9.eE+-]+)`",
    )
    measured["the accuracy of the eigenvalues of a degenerate matrix"] = a_number_of_a_file(
        PORT / "utils" / "linalg.mbt",
        r"only accurate to about `([0-9.eE+-]+)`",
    )
    measured["the difference the tolerance of the kernel test has to catch"] = (
        a_number_of_a_file(
            PORT / "gcm" / "kernel_test.mbt",
            r"caught a difference of `([0-9.eE+-]+)`",
        )
    )
    measured["the agreement of the kernel test with the upstream"] = a_number_of_a_file(
        PORT / "gcm" / "kernel_test.mbt",
        r"differ by about `([0-9.eE+-]+)`",
    )
    measured["the agreement of the two stage estimator with the upstream"] = (
        a_number_of_a_file(
            PORT / "tests" / "book_test.mbt",
            r"two stage regression\s+/// to about `([0-9.eE+-]+)`",
        )
    )
    measured["the tolerance of the two stage integration test"] = a_number_of_a_file(
        PORT / "tests" / "two_stage_estimator.mbt",
        r"const TWO_STAGE_TOLERANCE : Double = ([0-9.eE+-]+)",
    )
    measured["the tolerance of the falsification layer"] = a_number_of_a_file(
        PORT / "gcm" / "falsify_test.mbt",
        r"The tolerance of `([0-9.eE+-]+)` is the noise floor",
    )
    measured["the agreement of the digamma of the port with the upstream"] = (
        a_number_of_a_file(
            PORT / "utils" / "stats.mbt",
            r"agree to about `([0-9.eE+-]+)` at",
        )
    )
    measured["the rows of the categorical fixture"] = int(
        a_number_of_a_file(
            PORT / "gcm" / "independence_categorical_test.mbt",
            r"const CATEGORICAL_INDEPENDENCE_NUM_SAMPLES : Int32 = ([0-9]+)",
        )
    )
    measured["the tolerance of the attribution of the anomalies"] = a_number_of_a_file(
        PORT / "gcm" / "anomaly_attribution_test.mbt",
        r", 9\.628884479119142, ([0-9.]+),",
    )
    measured["the relative tolerance of the kernel test"] = a_number_of_a_file(
        PORT / "gcm" / "kernel_test.mbt",
        r"const KERNEL_TOLERANCE : Double = ([0-9.eE+-]+)",
    )
    measured["the cutoff of the partial correlation"] = a_number_of_a_file(
        PORT / "utils" / "cit.mbt",
        r"let tolerance = ([0-9.eE+-]+) \* largest",
    )
    measured["the argument of the digamma of the upstream"] = int(
        a_number_of_a_file(
            PORT / "utils" / "stats.mbt",
            r"at `n = ([0-9]+)`",
        )
    )
    measured[
        "the agreement of the two encodings of the generalised covariance measure"
    ] = a_number_of_a_file(
        HERE / "gcm_categorical_reference.py",
        r'PUBLISHED_AGREEMENT = "([0-9.eE+-]+)"',
    )
    # The agreements the port holds its numbers to. The port test holds the two
    # numbers to the published agreement, so the constant of the test is the
    # measurement as far as the checker of the counts is concerned.
    measured[
        "the agreement of the sum of the contributions and the anomaly score"
    ] = a_number_of_a_file(
        PORT / "gcm" / "anomaly_attribution_test.mbt",
        r"const ANOMALY_TOTAL_AGREEMENT : Double = ([0-9.eE+-]+)",
    )
    measured[
        "the agreement of the classifier based divergence"
    ] = a_number_of_a_file(
        PORT / "gcm" / "divergence_test.mbt",
        r"const DIVERGENCE_AGREEMENT : Double = ([0-9.eE+-]+)",
    )
    measured[
        "the agreement of the change attribution of the mean"
    ] = a_number_of_a_file(
        PORT / "gcm" / "distribution_change_robust_test.mbt",
        r"const CHANGE_ATTRIBUTION_MEAN_TOLERANCE : Double = ([0-9.eE+-]+)",
    )
    measured[
        "the agreement of the change attribution of the variance"
    ] = a_number_of_a_file(
        PORT / "gcm" / "distribution_change_robust_test.mbt",
        r"const CHANGE_ATTRIBUTION_VARIANCE_TOLERANCE : Double = ([0-9.eE+-]+)",
    )
    # The seeds and the counts of the estimator test suite of the port. The
    # seed of the suite is the seed of the data sets of the port, and the
    # other numbers are the ones the reference script of the suite publishes
    # and verifies in every one of its runs.
    measured["the seed of the estimator test suite"] = int(
        a_number_of_a_file(
            PORT / "tests" / "estimator_suites.mbt",
            r"const SUITE_SEED : Int32 = ([0-9]+)",
        )
    )
    measured["the seed the estimator suite does not take"] = int(
        a_number_of_a_file(
            HERE / "estimator_suite_reference.py",
            r'PUBLISHED_OTHER_SEED = "([0-9]+)"',
        )
    )
    measured["the cases of the estimator test suite"] = int(
        a_number_of_a_file(
            HERE / "estimator_suite_reference.py",
            r'PUBLISHED_CASES = "([0-9]+)"',
        )
    )
    measured["the cases the draw decides on the other seed"] = int(
        a_number_of_a_file(
            HERE / "estimator_suite_reference.py",
            r'PUBLISHED_CASES_OUTSIDE = "([0-9]+)"',
        )
    )
    # The numbers the port itself holds in its own tree.
    measured["the threshold of the weight of an edge"] = a_number_of_a_file(
        PORT / "graph" / "operations.mbt",
        r"weight\.abs\(\) > ([0-9.]+)",
    )
    measured["the standard deviation of the noise of the dummy outcome"] = (
        a_number_of_a_file(
            PORT / "refuters" / "dummy_outcome.mbt",
            r"Transformation::noise\(([0-9.]+)\)",
        )
    )
    # The number of the estimators the notebook of the estimation methods of
    # the upstream runs. The test of the port runs them one by one, so the
    # count of the file is the count of the notebook.
    measured["the estimators of the notebook of the estimation methods"] = (
        the_count_of_a_block(
            PORT / "tests" / "notebook_cases.mbt",
            'test "the estimation methods notebook of the upstream runs',
            r"estimate_effect\(",
        )
    )
    # The numbers of the upstream that the tests of the port hold as the
    # constants of their assertions.
    measured[
        "the contribution of the root cause of the first sample of the anomaly"
    ] = a_number_of_a_file(
        PORT / "gcm" / "anomaly_attribution_test.mbt",
        r'attribution, "X0", 0, ([0-9.]+),',
    )
    measured[
        "the tolerance of the upstream test file of the stratification estimator"
    ] = a_number_of_a_file(
        PORT / "tests" / "estimator_suites.mbt",
        r"stratification estimator recovers the true effect with one common cause"
        r"[\s\S]*?within_tolerance\(estimate, dataset\.average_treatment_effect\(\), ([0-9.]+)\)",
    )
    measured[
        "the tolerance of the upstream test file of the weighting estimator"
    ] = a_number_of_a_file(
        PORT / "tests" / "estimator_suites.mbt",
        r"weighting estimator recovers the true effect with one common cause"
        r"[\s\S]*?within_tolerance\(estimate, dataset\.average_treatment_effect\(\), ([0-9.]+)\)",
    )
    # The number of the sentence of the port is the constant of the test of
    # the interpreters, and the number of the sentence of the upstream is the
    # one the reference script measured: the runner of the CI has no checkout
    # of the upstream, so the artefact holds it.
    measured["the estimate of the sentence of the port"] = a_number_of_a_file(
        PORT / "interpreters" / "textual_test.mbt",
        r"causes an increase of ([0-9.]+) in the expected value",
    )
    measured["the estimate of the sentence of the upstream"] = upstream_interpreter()[
        "estimate"
    ]
    # The difference of the two numbers of the sentence is the difference of
    # the two measurements, so it is measured and not typed. The document
    # publishes it with the digits of the published form of a number.
    measured["the difference of the two numbers of the sentence"] = float(
        digits(
            abs(
                float(measured["the estimate of the sentence of the port"])
                - float(measured["the estimate of the sentence of the upstream"])
            ),
            2,
        )
    )
    # The digits of the two numbers of the sentence are the digits of their
    # published form, so they are counted and not typed.
    measured["the digits the toolchain writes"] = len(
        str(measured["the estimate of the sentence of the port"]).replace(".", "")
    )
    measured["the digits the upstream writes"] = len(
        str(measured["the estimate of the sentence of the upstream"]).replace(".", "")
    )
    # The fixtures of the upstream that test the relationship are the test
    # blocks of the port that call the test of the relationship, and the count
    # of the blocks is the count of the fixtures and not the count of the
    # calls: a fixture that asserts twice calls the function twice.
    measured["the fixtures of the linear relationship"] = the_test_blocks_that_call(
        PORT / "gcm" / "auto_test.mbt", "@gcm.has_linear_relationship("
    )
    # The files whose margin is the tightest are the files the audit of the
    # coverage prints, and the audit prints a slice of the margins of its
    # script.  The runner of the CI has no checkout of the upstream, so the
    # number of the files of the upstream is the one the artefact holds.
    measured["the files whose margin is the tightest"] = min(
        the_slice_of_the_script(
            "upstream_test_coverage.py", r"margins\[:([0-9]+)\]"
        ),
        collected()["files"],
    )
    # The targets of the manifest are the targets the gate builds and tests.
    measured["the targets of the manifest"] = the_targets_of_the_manifest()
    # The loops that mirror the cases of the backdoor identifier of the
    # upstream are the loops of the test of the port.
    measured["the loops that mirror the cases of the backdoor identifier"] = (
        the_count_of_a_file(
            PORT / "identifiers" / "identify_test.mbt",
            r"for case in @identifiers\.backdoor_cases\(\) \{",
        )
    )
    # The number of the simulations of the estimator suite is the constant of
    # the test of the port.
    measured["the simulations of the estimator suite"] = int(
        a_number_of_a_file(
            PORT / "tests" / "estimator_suites.mbt",
            r"NumStrata::auto\(\),\s+(\d+),",
        )
    )
    # The number of the cases the file of the backdoor identifier of the
    # upstream holds is the product of the number of its test functions and the
    # number of the graphs of its fixture, which is the table of the port.
    measured["the cases of the file of the backdoor identifier of the upstream"] = (
        the_functions_of_the_upstream_of_the_identifier()
        * measured["the graphs of the table of the backdoor identifier"]
    )
    # The tolerances the tests of the port assert with, and the constants of
    # the port that the documents publish.
    measured["the tolerance of the rows of the upstream"] = a_number_of_a_file(
        PORT / "tests" / "upstream_rows.mbt",
        r"UPSTREAM_ROWS_TOLERANCE : Double = ([0-9.eE+-]+)",
    )
    measured["the normalisation of the median absolute deviation"] = a_number_of_a_file(
        PORT / "gcm" / "anomaly.mbt",
        r"ANOMALY_MAD_NORMALISATION : Double = ([0-9.]+)",
    )
    measured["the error of the overlap objective of the upstream"] = a_number_of_a_file(
        PORT / "overrule" / "overrule_test.mbt",
        r"overlap_objective\(\) - ([0-9.]+)\)",
    )
    measured["the cutoff of the distribution of the sales set"] = a_number_of_a_file(
        PORT / "datasets" / "sales.mbt",
        r"probability of the distribution is below ([0-9.eE+-]+)",
    )
    measured["the relative error of the kernel test"] = a_number_of_a_file(
        PORT / "gcm" / "kernel.mbt",
        r"conditional test is off by `([0-9.eE+-]+)`",
    )
    # The agreements the reference scripts measure on the fixtures of the port.
    # The scripts carry the published form of their measurement as a constant
    # and compare it with the measurement of their run, so the constant is the
    # measurement as far as the checker of the counts is concerned.
    measured["the agreement of the support vector machine with scikit-learn"] = (
        a_number_of_a_file(
            HERE / "support_vector_machine_reference.py",
            r'PUBLISHED_AGREEMENT = "([0-9.eE+-]+)"',
        )
    )
    measured["the agreement of the loss of the network with scikit-learn"] = (
        a_number_of_a_file(
            HERE / "neural_network_reference.py",
            r'PUBLISHED_LOSS_AGREEMENT = "([0-9.eE+-]+)"',
        )
    )
    measured["the agreement of the gradient of the network with scikit-learn"] = (
        a_number_of_a_file(
            HERE / "neural_network_reference.py",
            r'PUBLISHED_GRADIENT_AGREEMENT = "([0-9.eE+-]+)"',
        )
    )
    measured["the variance of the target of the intrinsic causal influence"] = (
        a_number_of_a_file(
            HERE / "gcm_intrinsic_influence_reference.py",
            r'PUBLISHED_VARIANCE = "([0-9.]+)"',
        )
    )
    measured["the contribution of the upstream to X0"] = a_number_of_a_file(
        HERE / "gcm_intrinsic_influence_reference.py",
        r'PUBLISHED_X0 = "([0-9.]+)"',
    )
    measured["the contribution of the upstream to X2"] = a_number_of_a_file(
        HERE / "gcm_intrinsic_influence_reference.py",
        r'PUBLISHED_X2 = "([0-9.]+)"',
    )
    # The contributions of the port are the constants of the assertions of its
    # test: the test fails when the port computes another number.
    measured["the contribution of the port to X0"] = a_number_of_a_file(
        PORT / "gcm" / "intrinsic_influence_test.mbt",
        r"\(of_x0 - ([0-9.]+)\)\.abs\(\) <= 0\.001",
    )
    measured["the contribution of the port to X2"] = a_number_of_a_file(
        PORT / "gcm" / "intrinsic_influence_test.mbt",
        r"\(of_x2 - ([0-9.]+)\)\.abs\(\) <= 0\.001",
    )
    # The blind spot of the audit of the document: the sentences that no claim
    # of the audit names and that hold no number of the checker of the counts.
    # The measurement is the one of `_verify/readme_sentences.py`, and the
    # import is a local one, because the module of the sentences imports the
    # module of the numbers, which imports this one.
    from readme_sentences import coverage

    measured["the sentences of the README that no claim names"] = coverage()[
        "bound_by_neither"
    ]
    # The measurements of the round of the analyzers of the registry.  The
    # review of the findings read the tree of the release BEFORE the round
    # repaired the port, so the numbers of the review and the numbers of the
    # tree of this release are two different sets, and the file names the
    # tree that every one of them belongs to.
    round_ = qa_round()
    flow = round_["tools"]["riantr/LunaFlow"]
    review = round_["triage"]
    repairs = round_["tool_side_fixes"]["riantr/LunaFlow"]
    score = round_["true_positives"][0]
    curve = round_["true_positives"][1]
    measured["the findings the dynamic analyzer holds on the tree of the release"] = (
        flow["findings"]
    )
    measured["the findings the review of the findings read"] = review["findings"]
    measured["the findings the round took off the tree of the release"] = (
        review["findings"] - flow["findings"]
    )
    measured["the clusters the findings of the review fall into"] = review["clusters"]
    measured["the clusters the review judged to be defects of the port"] = review[
        "true_positive_clusters"
    ]
    measured["the defects of the port the round repaired"] = review["true_positives"]
    measured[
        "the clusters the review judged to be false positives of the analyzer"
    ] = review["by_verdict"]["FALSE"]
    measured[
        "the clusters the review judged to be no defects at all"
    ] = review["by_verdict"]["NOT-A-DEFECT"]
    measured["the blind spots the reasons of the review name"] = review[
        "distinct_tool_gaps"
    ]
    measured[
        "the clusters of the family TAINT-INDEX that the review judged to be "
        "false positives"
    ] = review["false_clusters_by_rule"]["TAINT-INDEX"]
    measured[
        "the clusters of the family INDEX-OOB that the review judged to be "
        "false positives"
    ] = review["false_clusters_by_rule"]["INDEX-OOB"]
    measured["the actionable findings of the static analyzer of the round"] = (
        round_["tools"]["riantr/moonbit_static_analysis"]["actionable"]
    )
    measured["the findings of the guard analyzer of the round"] = round_["tools"][
        "riantr/LunaShield"
    ]["findings"]
    measured["the findings of the taint analyzer of the round"] = round_["tools"][
        "riantr/LunaSanitizer"
    ]["findings"]
    measured["the conditional samples of the probe of the score"] = score["rows"]
    measured["the value of the score before the repair"] = score["before"]
    measured["the value of the score after the repair"] = score["after"]
    measured["the number of the pairs of the samples as an Int32"] = score[
        "divisor_as_an_int32"
    ]
    measured["the rows of the probe of the area under the curve"] = curve["rows"]
    measured["the value of the area under the curve before the repair"] = curve[
        "before"
    ]
    measured["the value of the area under the curve after the repair"] = curve["after"]
    measured["the number of the pairs of the rows as an Int32"] = curve[
        "divisor_as_an_int32"
    ]
    measured["the findings of the tree with the repairs of the analyzer"] = repairs[
        "with_the_repairs"
    ]["findings"]
    measured["the findings of the tree without the repairs of the analyzer"] = repairs[
        "without_the_repairs"
    ]["findings"]
    for family in ("INFINITE-LOOP", "DIVISION-BY-ZERO"):
        measured[
            "the findings of the family %s with the repairs of the analyzer" % family
        ] = repairs["with_the_repairs"]["by_rule"][family]
        measured[
            "the findings of the family %s without the repairs of the analyzer"
            % family
        ] = repairs["without_the_repairs"]["by_rule"][family]
    # The follow-up of the round: the version of the analyzer that read the
    # tree of the round, the number of the findings that the published
    # version of the analyzer holds, and the number of the findings and of
    # the tests that the local build with the repair holds.
    measured["the version of the analyzer of the round"] = flow["version"]
    # The release that the round read is bound to the document, so that a
    # rerun of the collector that forgets the flag `--release` writes another
    # release into the artefact and the check goes red.
    measured["the release that the round of the analyzers read"] = round_["release"]
    published = repairs["published"]
    before = repairs["published_before"]
    merged = repairs["merged"]
    measured["the version of the published analyzer"] = published["version"]
    measured["the tree the published analyzer read"] = published["measured_on"]
    measured[
        "the findings of the published analyzer on the tree of the release of "
        "0.0.122"
    ] = published["findings"]
    for family in ("INFINITE-LOOP", "DIVISION-BY-ZERO"):
        measured[
            "the findings of the family %s of the published analyzer" % family
        ] = published["by_rule"][family]
        measured[
            "the findings of the family %s with the repair and the work in "
            "flight" % family
        ] = merged["by_rule"][family]
    # The version of the analyzer that came before the repair was published.
    measured["the version of the published analyzer before the repair"] = before[
        "version"
    ]
    measured["the tree the published analyzer before the repair read"] = before[
        "measured_on"
    ]
    measured[
        "the findings of the published analyzer before the repair on the tree "
        "of the release of 0.0.121"
    ] = before["findings"]
    for family in ("INFINITE-LOOP", "DIVISION-BY-ZERO"):
        measured[
            "the findings of the family %s of the published analyzer before "
            "the repair" % family
        ] = before["by_rule"][family]
    measured[
        "the findings of the tree with the repair and the work in flight"
    ] = merged["findings"]
    measured["the tests of the local build of the analyzer"] = merged["tests"]
    measured["the commit of the analyzer of the merged build"] = merged[
        "base_commit"
    ][:7]
    # The round of the guard analyzer reads the tree of the release with its
    # published version and holds no finding; the measurements of its positive
    # control, its taint control and the parse warnings of a broken file are
    # bound to the document as well.
    guard = round_["guard_round"]
    default = guard["default"]
    measured["the release the guard analyzer read"] = guard["tree"]
    measured["the version of the guard analyzer of the round"] = default["version"]
    measured["the files the guard analyzer discovers of the tree"] = (
        default["files_scanned"] + default["files_skipped"]
    )
    measured["the files the guard analyzer reads of the tree"] = default[
        "files_scanned"
    ]
    measured["the files the guard analyzer skips of the tree"] = default[
        "files_skipped"
    ]
    measured["the raw hits of the guard analyzer of the round"] = default["raw_hits"]
    measured["the parse warnings of the guard analyzer of the round"] = default[
        "warnings"
    ]
    measured[
        "the findings of the guard analyzer on the tree in the taint mode report"
    ] = guard["taint_report"]["findings"]
    measured[
        "the findings of the guard analyzer on the tree in the taint mode strict"
    ] = guard["taint_strict"]["findings"]
    measured["the rules the positive control of the guard analyzer fires in MoonBit"] = (
        guard["positive_moonbit"]["rules"]
    )
    measured["the rules the positive control of the guard analyzer fires in Python"] = (
        guard["positive_python"]["rules"]
    )
    measured[
        "the findings of the taint control of the guard analyzer in the mode off"
    ] = guard["taint_control_off"]["findings"]
    measured[
        "the findings of the taint control of the guard analyzer in the mode report"
    ] = guard["taint_control_report"]["findings"]
    measured[
        "the low confidence findings of the taint control of the guard analyzer"
    ] = guard["taint_control_report"]["low_confidence"]
    measured[
        "the findings of the taint control of the guard analyzer in the mode strict"
    ] = guard["taint_control_strict"]["findings"]
    measured["the parse warnings of the broken file of the guard analyzer"] = guard[
        "broken"
    ]["warnings"]

    # The round of the dynamic analyzer reads the tree of the release with its
    # published version and holds no defect of the port; the counts of the
    # scan, the counts of its families and the counts of its review are bound
    # to the document as well.
    lr = round_["lunaflow_round"]
    prior_flow = round_["tool_side_fixes"]["riantr/LunaFlow"]["published"]
    measured["the release the round of the dynamic analyzer read"] = lr["tree"]
    measured["the version of the dynamic analyzer of the round"] = lr["version"]
    measured["the files the dynamic analyzer of the round reads"] = lr["files"]
    measured["the functions the dynamic analyzer of the round reads"] = lr[
        "functions"
    ]
    measured["the statements the dynamic analyzer of the round reads"] = lr[
        "statements"
    ]
    measured["the statements the dynamic analyzer of the round leaves unmodelled"] = lr[
        "unsupported_statements"
    ]
    measured["the expressions the dynamic analyzer of the round leaves unmodelled"] = lr[
        "unsupported_expressions"
    ]
    measured["the findings of the round of the dynamic analyzer"] = lr["findings"]
    measured[
        "the findings of the round of the dynamic analyzer that belong to the project"
    ] = lr["findings_project"]
    measured[
        "the findings of the round of the dynamic analyzer that belong to the tests"
    ] = lr["findings_test"]
    measured["the certain findings of the round of the dynamic analyzer"] = lr[
        "certain"
    ]
    measured["the unknown findings of the round of the dynamic analyzer"] = lr[
        "unknown"
    ]
    for family in (
        "INDEX-OOB",
        "TAINT-INDEX",
        "BUDGET-EXCEEDED",
        "INTEGER-OVERFLOW",
        "UNSUPPORTED",
        "TAINT-INDEX-RANGE",
        "UNREACHABLE",
        "INFINITE-LOOP",
        "NONE-DEREF",
        "DIVISION-BY-ZERO",
    ):
        measured[
            "the findings of the family %s of the round of the dynamic analyzer"
            % family
        ] = lr["by_rule"][family]
    measured[
        "the clusters the findings of the round of the dynamic analyzer are cut into"
    ] = lr["clusters"]
    measured[
        "the clusters of the round of the dynamic analyzer the review judged anew"
    ] = lr["reviewed"]
    measured[
        "the clusters of the round of the dynamic analyzer that carry the verdict "
        "of the earlier review"
    ] = lr["carried_over"]
    measured["the defects of the port the round of the dynamic analyzer found"] = lr[
        "true_positives"
    ]
    measured[
        "the version of the dynamic analyzer that read the same source before the "
        "round"
    ] = prior_flow["version"]
    measured[
        "the findings of the dynamic analyzer that read the same source before the "
        "round"
    ] = prior_flow["findings"]
    measured[
        "the findings of the family RANGE-VIOLATION before the round of the dynamic "
        "analyzer"
    ] = prior_flow["by_rule"]["RANGE-VIOLATION"]
    measured[
        "the findings of the family RANGE-VIOLATION of the round of the dynamic "
        "analyzer"
    ] = lr["by_rule"].get("RANGE-VIOLATION", 0)
    measured[
        "the findings of the family TAINT-INDEX-RANGE before the round of the "
        "dynamic analyzer"
    ] = prior_flow["by_rule"]["TAINT-INDEX-RANGE"]
    return measured


# The sentences of the documents that publish a count.
#
# Every entry names the document, the count it publishes and the pattern that
# finds the sentence and the number inside it. The pattern is per document,
# because the two documents word the same count differently.
CLAIMS: list[tuple[str, str, str]] = [
    (
        "README.mbt.md",
        "the cases pytest collects in the upstream",
        r"holds the (\d+) cases pytest collects",
    ),
    (
        "README.mbt.md",
        "the cases pytest collects in the upstream",
        r"Every one of the (\d+) cases of the upstream",
    ),
    (
        "README.mbt.md",
        "the cases the task `test` of the upstream runs",
        r"it runs (\d+) of the \d+ cases",
    ),
    (
        "README.mbt.md",
        "the deselected cases of the upstream",
        r"holds the (\d+) deselected cases",
    ),
    (
        "README.mbt.md",
        "the notebooks of the upstream",
        r"The (\d+) cases of the file of the notebooks are the \d+ notebooks",
    ),
    (
        "README.mbt.md",
        "the notebooks of the upstream",
        r"The port mirrors \d+ of the (\d+) notebooks",
    ),
    (
        "README.mbt.md",
        "the notebooks of the upstream",
        r"runs the (\d+) notebooks with the runner",
    ),
    (
        "README.mbt.md",
        "the notebooks of the upstream",
        r"The verdicts of the (\d+) notebooks are",
    ),
    (
        "README.mbt.md",
        "the notebooks the port mirrors",
        r"The port mirrors (\d+) of the \d+ notebooks",
    ),
    (
        "README.mbt.md",
        "the notebooks the port mirrors",
        r"the scenarios of \*\*(" + NUMBER + r")\*\* of the notebooks run as test cases",
    ),
    (
        "README.mbt.md",
        "the notebooks the port does not mirror",
        r"names the (\d+) it does not mirror",
    ),
    (
        "README.mbt.md",
        "the notebooks the port does not mirror",
        r"the \*\*(" + NUMBER + r")\*\* notebooks the port does not mirror",
    ),
    (
        "README.mbt.md",
        "the notebooks that run as they are",
        r"\*\*(\d+)\*\* of them run as they are",
    ),
    (
        "README.mbt.md",
        "the notebooks that run once the repairs are applied",
        r"\*\*(\d+)\*\* run once the repairs are applied",
    ),
    (
        "README.mbt.md",
        "the notebooks that fail",
        r"\*\*(\d+)\*\* fail for a reason of the",
    ),
    (
        "README.mbt.md",
        "the repairs of the upstream",
        r"the \*\*(" + NUMBER + r") repairs\*\*",
    ),
    (
        "AGENTS.md",
        "the repairs of the upstream",
        r"the (" + NUMBER + r") repairs that the list above",
    ),
    (
        "README.mbt.md",
        "the graphs of the table of the backdoor identifier",
        r"a table that holds the same (\d+) graphs",
    ),
    (
        "README.mbt.md",
        "the files of the upstream that fail with the numpy-2 error",
        r"\*\*(" + NUMBER + r")\*\* of its test files fail that way",
    ),
    (
        "README.mbt.md",
        "the cases of the upstream that fail with the numpy-2 error",
        r"\*\*(\d+)\*\* of its cases do",
    ),
    (
        "AGENTS.md",
        "the cases pytest collects in the upstream",
        r"holds the (\d+) collected cases",
    ),
    (
        "AGENTS.md",
        "the cases pytest collects in the upstream",
        r"the suite then collects all (\d+) of its\s+cases",
    ),
    (
        "AGENTS.md",
        "the cases pytest collects in the upstream",
        r"the \*\*(\d+)\*\* are the cases the port\s+has to mirror",
    ),
    (
        "AGENTS.md",
        "the cases the task `test` of the upstream runs",
        r"it runs \*\*(\d+)\*\* of the \d+ cases",
    ),
    (
        "AGENTS.md",
        "the deselected cases of the upstream",
        r"holds the (\d+) deselected\s+cases",
    ),
    (
        "AGENTS.md",
        "the notebooks of the upstream",
        r"the (\d+) notebooks, so that the claims",
    ),
    (
        "AGENTS.md",
        "the notebooks of the upstream",
        r"The notebooks of the upstream are the (\d+) cases of the file",
    ),
    (
        "AGENTS.md",
        "the notebooks the port does not mirror",
        r"names the (\d+) notebooks the port does not mirror",
    ),
    (
        "AGENTS.md",
        "the files of the upstream that fail with the numpy-2 error",
        r"in \*\*(" + NUMBER + r")\*\* files: the linear",
    ),
    (
        "AGENTS.md",
        "the files of the upstream that fail with the numpy-2 error",
        r"it breaks in (" + NUMBER + r")\s+of its files",
    ),
    (
        "AGENTS.md",
        "the cases of the upstream that fail with the numpy-2 error",
        r"gives \*\*(\d+)\*\* cases\s+that fail with the numpy 2 error",
    ),
    (
        "AGENTS.md",
        "the files the audit of the tree reads",
        r"the scan reads the \*\*(\d+)\*\* files of the tree",
    ),
    (
        "AGENTS.md",
        "the functions the audit of the tree holds",
        r"holds the \*\*(\d+)\*\* functions and the",
    ),
    (
        "AGENTS.md",
        "the statements the audit of the tree understands",
        r"holds the \*\*\d+\*\* functions and the \*\*(\d+)\*\* statements it\s+"
        r"understands",
    ),
    (
        "AGENTS.md",
        "the functions the audit of the tree holds in the release of 0.0.95",
        r"held the \*\*(\d+)\*\* functions and the",
    ),
    (
        "AGENTS.md",
        "the statements the audit of the tree understands in the release of 0.0.95",
        r"held the \*\*\d+\*\* functions and the \*\*(\d+)\*\* statements it\s+"
        r"understands",
    ),
    (
        "AGENTS.md",
        "the functions the audit of the tree enters when it scans the packages "
        "one by one in the release of 0.0.95",
        r"entered the \*\*(\d+)\*\* of them",
    ),
    (
        "AGENTS.md",
        "the functions the audit of the tree enters",
        r"enters the \*\*(\d+)\*\* of them of the cap",
    ),
    (
        "AGENTS.md",
        "the findings the audit of the tree reports",
        r"reports the \*\*(\d+)\*\* findings of its tables",
    ),
    (
        "AGENTS.md",
        "the findings of the family TAINT-INDEX of the audit",
        r"\*\*(\d+)\*\* are of the family `TAINT-INDEX`",
    ),
    (
        "AGENTS.md",
        "the findings of the family BUDGET-EXCEEDED of the audit",
        r"\*\*(\d+)\*\* are of the family `BUDGET-EXCEEDED`",
    ),
    (
        "AGENTS.md",
        "the accesses the audit watches go out of bounds",
        r"The (\w+) accesses that the scan watched go out of bounds",
    ),
    (
        "AGENTS.md",
        "the findings of the family INDEX-OOB of the audit",
        r"\*\*(\d+)\*\* are of the family `INDEX-OOB`",
    ),
    (
        "AGENTS.md",
        "the findings of the abstract interpretation of the audit",
        r"the run with `--level 2` holds the \*\*(\d+)\*\*\s+findings",
    ),
    (
        "AGENTS.md",
        "the findings of the family INDEX-OOB of the second level of the audit",
        r"\*\*(\d+)\*\* are of the family `INDEX-OOB`",
    ),
    (
        "AGENTS.md",
        "the findings of the family TAINT-INDEX of the second level of the audit",
        r"\*\*(\d+)\*\* of the family `TAINT-INDEX`,",
    ),
    (
        "AGENTS.md",
        "the findings of the family UNSUPPORTED of the second level of the audit",
        r"\*\*(\d+)\*\* of the family `UNSUPPORTED`",
    ),
    (
        "AGENTS.md",
        "the findings of the family RANGE-VIOLATION of the second level of the audit",
        r"\*\*(\d+)\*\* of the family `RANGE-VIOLATION`",
    ),
    (
        "AGENTS.md",
        "the findings of the family BUDGET-EXCEEDED of the second level of the audit",
        r"\*\*(\d+)\*\* of the family `BUDGET-EXCEEDED`,",
    ),
    (
        "AGENTS.md",
        "the findings of the family INTEGER-OVERFLOW of the second level of the audit",
        r"\*\*(\d+)\*\* of the family `INTEGER-OVERFLOW`",
    ),
    (
        "AGENTS.md",
        "the findings of the family DIVISION-BY-ZERO of the second level of the audit",
        r"\*\*(\d+)\*\* of the family `DIVISION-BY-ZERO`",
    ),
    (
        "AGENTS.md",
        "the findings of the family INFINITE-LOOP of the second level of the audit",
        r"\*\*(\d+)\*\* of the family `INFINITE-LOOP`",
    ),
    (
        "AGENTS.md",
        "the findings of the family UNREACHABLE of the second level of the audit",
        r"\*\*(\d+)\*\* of the family `UNREACHABLE`",
    ),
    (
        "AGENTS.md",
        "the findings of the family TAINT-INDEX-RANGE of the audit",
        r"\*\*(\d+)\*\* are of the family `TAINT-INDEX-RANGE`",
    ),
    (
        "AGENTS.md",
        "the findings the sidecar of the audit holds",
        r"The sidecar of the findings holds \*\*(\d+)\*\* of them",
    ),
    (
        "AGENTS.md",
        "the packages the audit of the tree scans one by one",
        r"the scan of the \*\*(\d+)\*\* packages of the tree",
    ),
    (
        "AGENTS.md",
        "the functions the audit of the tree enters when it scans the packages one by one",
        r"packages of the tree enters the \*\*(\d+)\*\* functions",
    ),
    (
        "AGENTS.md",
        "the findings the audit of the tree reports when it scans the packages one by one",
        r"The tables of the scan of the packages hold the \*\*(\d+)\*\* findings",
    ),
    (
        "AGENTS.md",
        "the findings the sidecar of the audit holds when it scans the packages one by one",
        r"its sidecar holds the \*\*(\d+)\*\* of them",
    ),
    (
        "AGENTS.md",
        "the findings of the family TAINT-INDEX of the audit of the packages",
        r"The family `TAINT-INDEX` holds the \*\*(\d+)\*\* of them",
    ),
    (
        "AGENTS.md",
        "the findings of the family TAINT-INDEX-RANGE of the audit of the packages",
        r"the family `TAINT-INDEX-RANGE` holds the \*\*(\d+)\*\*",
    ),
    (
        "AGENTS.md",
        "the findings of the family BUDGET-EXCEEDED of the audit of the packages",
        r"the family `BUDGET-EXCEEDED` holds\s+the \*\*(\d+)\*\*",
    ),
    (
        "AGENTS.md",
        "the findings of the family INFINITE-LOOP of the audit of the packages",
        r"the family `INFINITE-LOOP` holds the \*\*(\d+)\*\*",
    ),
    (
        "AGENTS.md",
        "the shapes of the calibration of the audit",
        r"a package of\s+\*\*(\d+)\*\* known shapes of the guard",
    ),
    (
        "AGENTS.md",
        "the findings of the calibration of the audit",
        r"the analyzer reports the \*\*(\d+)\*\* findings of them",
    ),
    (
        "AGENTS.md",
        "the findings of the family TAINT-INDEX of the calibration of the audit",
        r"the family `TAINT-INDEX` holds \*\*(\d+)\*\* of them",
    ),
    (
        "AGENTS.md",
        "the findings of the family TAINT-INDEX-RANGE of the calibration of the audit",
        r"the family `TAINT-INDEX-RANGE` holds \*\*(\d+)\*\* of them",
    ),
    (
        "AGENTS.md",
        "the shapes of the calibration of the audit without a finding",
        r"the \*\*(\d+)\*\* shape of the clamped index gets no finding",
    ),
    (
        "AGENTS.md",
        "the files the scan of the tree reads",
        r"MEASURED on the release of 0\.0\.97: the scan reads the "
        r"\*\*(\d+)\*\* files of the tree",
    ),
    (
        "AGENTS.md",
        "the functions the scan holds",
        r"files of the tree, holds the \*\*(\d+)\*\* functions",
    ),
    (
        "AGENTS.md",
        "the statements the scan understands",
        r"holds the \*\*\d+\*\* functions and the \*\*(\d+)\*\* statements it "
        r"understands, enters",
    ),
    (
        "AGENTS.md",
        "the functions the scan enters",
        r"enters the \*\*(\d+)\*\* of them of the cap of its entry points",
    ),
    (
        "AGENTS.md",
        "the findings of the tables of the scan",
        r"reports the \*\*(\d+)\*\* findings of its tables",
    ),
    (
        "AGENTS.md",
        "the findings the sidecar of the scan holds",
        r"[Tt]he sidecar of the findings holds \*\*(\d+)\*\* of them",
    ),
    (
        "AGENTS.md",
        "the findings of the family TAINT-INDEX in the tables of the scan",
        r"of which \*\*(\d+)\*\* are of the family `TAINT-INDEX`",
    ),
    (
        "AGENTS.md",
        "the findings of the family BUDGET-EXCEEDED in the tables of the scan",
        r"\*\*(\d+)\*\* are of the family `BUDGET-EXCEEDED`",
    ),
    (
        "AGENTS.md",
        "the findings of the family TAINT-INDEX-RANGE in the tables of the scan",
        r"\*\*(\d+)\*\* are of the family `TAINT-INDEX-RANGE`",
    ),
    (
        "AGENTS.md",
        "the findings of the scan of the second level",
        r"the run with `--level 2` holds the \*\*(\d+)\*\* findings",
    ),
    (
        "AGENTS.md",
        "the findings of the family INDEX-OOB of the scan of the second level",
        r"\*\*(\d+)\*\* are of the family `INDEX-OOB`",
    ),
    (
        "AGENTS.md",
        "the findings of the family TAINT-INDEX of the scan of the second level",
        r"\*\*(\d+)\*\* of the family `TAINT-INDEX`",
    ),
    (
        "AGENTS.md",
        "the findings of the family UNSUPPORTED of the scan of the second level",
        r"\*\*(\d+)\*\* of the family `UNSUPPORTED`",
    ),
    (
        "AGENTS.md",
        "the findings of the family RANGE-VIOLATION of the scan of the second level",
        r"\*\*(\d+)\*\* of the family `RANGE-VIOLATION`",
    ),
    (
        "AGENTS.md",
        "the findings of the family BUDGET-EXCEEDED of the scan of the second level",
        r"\*\*(\d+)\*\* of the family `BUDGET-EXCEEDED`",
    ),
    (
        "AGENTS.md",
        "the findings of the family INTEGER-OVERFLOW of the scan of the second level",
        r"\*\*(\d+)\*\* of the family `INTEGER-OVERFLOW`",
    ),
    (
        "AGENTS.md",
        "the findings of the family DIVISION-BY-ZERO of the scan of the second level",
        r"\*\*(\d+)\*\* of the family `DIVISION-BY-ZERO`",
    ),
    (
        "AGENTS.md",
        "the findings of the family INFINITE-LOOP of the scan of the second level",
        r"\*\*(\d+)\*\* of the family `INFINITE-LOOP`",
    ),
    (
        "AGENTS.md",
        "the findings of the family TAINT-INDEX-RANGE of the scan of the second level",
        r"\*\*(\d+)\*\* of the family `TAINT-INDEX-RANGE`",
    ),
    (
        "AGENTS.md",
        "the findings of the family UNREACHABLE of the scan of the second level",
        r"\*\*(\d+)\*\* of the family `UNREACHABLE`",
    ),
    (
        "AGENTS.md",
        "the shapes the calibration of the audit reports as an error that are safe",
        r"reports an error for\s+(\w+) of the shapes that are safe code",
    ),
    (
        "AGENTS.md",
        "the shapes of the calibration of the audit that are holes",
        r"of the (\w+) shapes that are holes",
    ),
    (
        "AGENTS.md",
        "the shapes of the calibration of the audit that are holes and are reported as an error",
        r"it reports \*\*(\w+)\*\* of the",
    ),
    (
        "AGENTS.md",
        "the places of the port that refuse a number of neighbours below one",
        r"refuse[s]? the number of neighbours in \*\*(\w+)\*\* places",
    ),
    (
        "AGENTS.md",
        "the files the static analyzer reads",
        r"the static analyzer reads \*\*(\d+)\*\* files",
    ),
    (
        "AGENTS.md",
        "the files the static analyzer understands",
        r"the static analyzer reads \*\*\d+\*\* files, "
        r"understands \*\*(\d+)\*\* of them",
    ),
    (
        "AGENTS.md",
        "the actionable findings of the static analyzer",
        r"reports \*\*(\d+)\*\* actionable findings",
    ),
    (
        "AGENTS.md",
        "the notices of the static analyzer",
        r"The rest is \*\*(\d+)\*\* notices",
    ),
    (
        "AGENTS.md",
        "the unreliable regions of the static analyzer",
        r"holds \*\*(\d+)\*\* unreliable regions",
    ),
    (
        "AGENTS.md",
        "the findings the static analyzer withholds",
        r"of which \*\*(\d+)\*\* withhold a finding",
    ),
    (
        "AGENTS.md",
        "the unchecked calls of the static analyzer",
        r"and \*\*(\d+)\*\* unchecked calls",
    ),
    (
        "AGENTS.md",
        "the files the static analyzer does not finish",
        r"the \*\*(\d+)\*\* files the analyzer does not finish",
    ),
    (
        "AGENTS.md",
        "the actionable findings of the static analyzer of the release of 0.0.95",
        r"The scan of the release of 0\.0\.95 reported \*\*(\d+)\*\* "
        r"actionable finding",
    ),
    (
        "AGENTS.md",
        "the files the scan of the release of 0.0.96 does not finish",
        r"[Tt]he scan of the release of 0\.0\.96 did not finish \*\*(\d+)\*\* files",
    ),
    (
        "AGENTS.md",
        "the printed findings of the scan before the change",
        r"the scan before holds \*\*(\d+)\*\* printed findings",
    ),
    (
        "AGENTS.md",
        "the printed findings of the scan after the change",
        r"the scan after holds \*\*(\d+)\*\* printed findings",
    ),
    (
        "AGENTS.md",
        "the findings the scan after the change holds and the scan before does not",
        r"the \*\*(\d+)\*\* findings of the second report that the first one "
        r"does not hold",
    ),
    (
        "AGENTS.md",
        "the findings the scan before the change holds and the scan after does not",
        r"the \*\*(\d+)\*\* findings of the first report that the second one "
        r"does not hold",
    ),
    (
        "AGENTS.md",
        "the findings of the family MSA-001 that the scan after the change holds",
        r"all \*\*(\d+)\*\* of them of the family `MSA-001`",
    ),
    (
        "AGENTS.md",
        "the findings the scan of the release of 0.0.98 holds and the scan of "
        "the release of 0.0.97 does not",
        r"holds \*\*(\d+)\*\* findings that the scan of the release of "
        r"0\.0\.97 does not hold",
    ),
    (
        "AGENTS.md",
        "the findings the scan of the release of 0.0.97 holds and the scan of "
        "the release of 0.0.98 does not",
        r"\*\*(\d+)\*\* findings that the scan of the release of 0\.0\.97 holds "
        r"and the scan of the release of 0\.0\.98 does not hold",
    ),
    (
        "AGENTS.md",
        "the loops of the tree of the release of 0.0.96 whose variable is a tuple",
        r"held \*\*(\d+)\*\* loops whose\s+variable is a tuple pattern",
    ),
    (
        "AGENTS.md",
        "the headers of the tree of the release of 0.0.96 that the formatter split",
        r"\*\*(\d+)\*\* headers of a loop that the formatter\s+had split",
    ),
    (
        "AGENTS.md",
        "the loops of the tree that read a tuple by its index",
        r"holds \*\*(\d+)\*\* loops that read a tuple by its\s+index",
    ),
    (
        "AGENTS.md",
        "the files of the tree that hold a loop that reads a tuple by its index",
        r"index, in \*\*(\d+)\*\* of its files",
    ),
    (
        "AGENTS.md",
        "the arguments of the check of the quantile function",
        r"prints the quantile of the normal\s+distribution for "
        r"\*\*(\d+)\*\* arguments",
    ),
    (
        "AGENTS.md",
        "the accesses of the coefficients of the quantile function",
        r"every index that is read of them -- \*\*(\d+)\*\* of them --",
    ),
    (
        "AGENTS.md",
        "the accesses of the coefficients that are out of bounds",
        r"requires that\s+\*\*(\d+)\*\* of them is out of bounds",
    ),
    (
        "AGENTS.md",
        "the largest relative distance of the quantile function to the upstream",
        r"to a relative distance of \*\*([0-9.]+e-[0-9]+)\*\* at worst",
    ),
    (
        "AGENTS.md",
        "the entry points the audit can enter",
        r"between \*\*(\d+)\*\* and \*\*\d+\*\* entry\s+points",
    ),
    (
        "AGENTS.md",
        "the entry points the audit cannot enter",
        r"between \*\*\d+\*\* and \*\*(\d+)\*\* entry\s+points",
    ),
    (
        "AGENTS.md",
        "the claims the README audit checks",
        r"encodes the \*\*(\d+) claims\*\*",
    ),
    # The audit of the tree of the release of 0.0.98 with the version of the
    # analyzer that the registry serves today.  The patterns name the release
    # of 0.0.98, so that they do not read the numbers of the release of 0.0.97,
    # which are the numbers of the version of that day.
    (
        "AGENTS.md",
        "the versions of the analyzer that report the very same numbers for "
        "the release of 0.0.97",
        r"the \*\*(\d+)\*\* versions of the analyzer that the scan could have "
        r"been taken with",
    ),
    (
        "AGENTS.md",
        "the files the scan of the release of 0.0.98 reads",
        r"the scan of the release of 0\.0\.98 reads the \*\*(\d+)\*\* files of the tree",
    ),
    (
        "AGENTS.md",
        "the functions the scan of the release of 0.0.98 holds",
        r"holds the \*\*(\d+)\*\* functions of the tree and the",
    ),
    (
        "AGENTS.md",
        "the statements the scan of the release of 0.0.98 understands",
        r"functions of the tree and the \*\*(\d+)\*\* statements it understands",
    ),
    (
        "AGENTS.md",
        "the functions the scan of the release of 0.0.98 enters",
        r"enters the \*\*(\d+)\*\* of them it can enter",
    ),
    (
        "AGENTS.md",
        "the functions the scan of the release of 0.0.98 enters",
        r"[Tt]he version \*\*0\.1\.40\*\* enters the \*\*(\d+)\*\* functions of the tree",
    ),
    (
        "AGENTS.md",
        "the functions the scan enters",
        r"the version \*\*0\.1\.32\*\* entered the \*\*(\d+)\*\* of its cap",
    ),
    (
        "AGENTS.md",
        "the functions the scan of the release of 0.0.98 leaves out",
        r"leaves the \*\*(\d+)\*\* functions of the package `gcm` out",
    ),
    (
        "AGENTS.md",
        "the sinks of the taint the scan of the release of 0.0.98 watches",
        r"watches the \*\*(\d+)\*\* sinks of the taint",
    ),
    (
        "AGENTS.md",
        "the sinks of the taint the scan of the release of 0.0.97 watches",
        r"the version \*\*0\.1\.32\*\* watched \*\*(\d+)\*\*",
    ),
    (
        "AGENTS.md",
        "the findings the sidecar of the first level of the release of 0.0.98 holds",
        r"The first level of the release of 0\.0\.98 holds the \*\*(\d+)\*\* findings "
        r"of its sidecar",
    ),
    (
        "AGENTS.md",
        "the findings the tables of the first level of the release of 0.0.98 hold",
        r"The first level of the release of 0\.0\.98 holds the \*\*\d+\*\* findings "
        r"of its sidecar, and its tables hold the \*\*(\d+)\*\* of them",
    ),
    (
        "AGENTS.md",
        "the findings the sidecar of the second level of the release of 0.0.98 holds",
        r"The second level of the release of 0\.0\.98 holds the \*\*(\d+)\*\* findings "
        r"of its sidecar",
    ),
    (
        "AGENTS.md",
        "the findings the tables of the second level of the release of 0.0.98 hold",
        r"The second level of the release of 0\.0\.98 holds the \*\*\d+\*\* findings "
        r"of its sidecar, and its tables hold the \*\*(\d+)\*\* of them",
    ),
    (
        "AGENTS.md",
        "the findings the sidecar of the second level of the release of 0.0.98 holds",
        r"[Tt]he sidecar of the version \*\*0\.1\.40\*\* holds the \*\*(\d+)\*\* findings "
        r"of the second level",
    ),
    (
        "AGENTS.md",
        "the findings of the scan of the second level",
        r"the sidecar of the version \*\*0\.1\.32\*\* held the \*\*(\d+)\*\* of them "
        r"for the release of 0\.0\.97",
    ),
    (
        "AGENTS.md",
        "the findings of the seven families that can hold a defect of the port "
        "in the release of 0.0.98",
        r"[Tt]he seven families that can hold a defect of the port hold the "
        r"\*\*(\d+)\*\* findings of the second level of the release of 0\.0\.98",
    ),
    (
        "AGENTS.md",
        "the families that can hold a defect of the port whose number changed "
        "between the two versions of the analyzer",
        r"and \*\*(\d+)\*\* of them changed their number between the two "
        r"versions of the analyzer",
    ),
    (
        "AGENTS.md",
        "the findings the scan of the release of 0.0.98 holds and the scan of "
        "the release of 0.0.97 does not, with the dynamic analyzer",
        r"[Tt]he findings that the scan of the release of 0\.0\.98 holds and the "
        r"scan of the release of 0\.0\.97 does not hold are \*\*(\d+)\*\*",
    ),
    (
        "AGENTS.md",
        "the findings the scan of the release of 0.0.97 holds and the scan of "
        "the release of 0.0.98 does not, with the dynamic analyzer",
        r"the findings that the scan of the release of 0\.0\.97 holds and the "
        r"scan of the release of 0\.0\.98 does not hold are \*\*(\d+)\*\*",
    ),
    (
        "AGENTS.md",
        "the findings the sidecar of the version 0.1.40 holds and the sidecar "
        "of the version 0.1.32 did not",
        r"the \*\*(\d+)\*\* findings that the sidecar of the version 0\.1\.40 holds "
        r"and the sidecar of the version 0\.1\.32 did not",
    ),
    (
        "AGENTS.md",
        "the findings the family TAINT-INDEX of the version 0.1.40 holds and the "
        "version 0.1.32 did not",
        r"the family `TAINT-INDEX` holds \*\*(\d+)\*\* findings more",
    ),
    (
        "AGENTS.md",
        "the findings the family TAINT-INDEX-RANGE of the version 0.1.40 holds "
        "and the version 0.1.32 did not",
        r"the family `TAINT-INDEX-RANGE` holds \*\*(\d+)\*\* findings more",
    ),
    (
        "AGENTS.md",
        "the findings the family BUDGET-EXCEEDED of the version 0.1.40 holds "
        "and the version 0.1.32 did not",
        r"the family `BUDGET-EXCEEDED` holds \*\*(\d+)\*\* findings more",
    ),
    (
        "AGENTS.md",
        "the functions the scan of the release of 0.0.98 enters when it scans "
        "the packages one by one",
        r"one by one enters the \*\*(\d+)\*\* functions of the",
    ),
    (
        "AGENTS.md",
        "the packages the scan of the release of 0.0.98 scans one by one",
        r"functions of the \*\*(\d+)\*\* packages below the root",
    ),
    (
        "AGENTS.md",
        "the findings the tables of the scan of the packages of the release of "
        "0.0.98 hold",
        r"The tables of the scan of the packages of the release of 0\.0\.98 hold "
        r"the \*\*(\d+)\*\* findings",
    ),
    (
        "AGENTS.md",
        "the findings the sidecar of the scan of the packages of the release of "
        "0.0.98 holds",
        r"the sidecar of that scan holds the \*\*(\d+)\*\* of them",
    ),
    (
        "README.mbt.md",
        "the test cases of the port",
        r"passes the (\d+) test cases of the",
    ),
    (
        "README.mbt.md",
        "the test cases of the port",
        r"passes its (\d+) tests",
    ),
    (
        "AGENTS.md",
        "the test cases of the port",
        r"pass the \*\*(\d+)\*\* cases of the port",
    ),
    (
        "AGENTS.md",
        "the test cases of the port",
        r"passes the (\d+) tests of each of the four",
    ),
    (
        "README.mbt.md",
        "the test files of the port",
        r"spread over \*\*(\d+)\*\* test files",
    ),
    (
        "README.mbt.md",
        "the packages below the root of the port",
        r"The tree holds \*\*(\d+)\*\* packages below the root",
    ),
    (
        "README.mbt.md",
        "the targets of the package",
        r"runs the program on the (\w+) targets of the package",
    ),
    (
        "README.mbt.md",
        "the floor of the toolchain of the gate",
        r"MoonBit ([0-9.]+) or newer",
    ),
    (
        "README.mbt.md",
        "the estimate of the example",
        r"```text adjustment set: [^ ]+ ATE: ([0-9.]+)",
    ),
    (
        "README.mbt.md",
        "the adjustment set of the example",
        r"```text adjustment set: ([^ ]+) ATE:",
    ),
    (
        "README.mbt.md",
        "the lower limit of the interval of the example",
        r"95% CI: \[([0-9.]+),",
    ),
    (
        "README.mbt.md",
        "the upper limit of the interval of the example",
        r"95% CI: \[[0-9.]+, ([0-9.]+)\]",
    ),
    (
        "README.mbt.md",
        "the tolerance of the numbers of the example",
        r"a relative tolerance of `([0-9.eE+-]+)`",
    ),
    (
        "README.mbt.md",
        "the criterion of the eigen decomposition",
        r"size of about `([0-9.eE+-]+)`",
    ),
    (
        "README.mbt.md",
        "the accuracy of the eigenvalues of a degenerate matrix",
        r"only accurate to about `([0-9.eE+-]+)`",
    ),
    (
        "README.mbt.md",
        "the difference the tolerance of the kernel test has to catch",
        r"off by `([0-9.eE+-]+)`",
    ),
    (
        "README.mbt.md",
        "the agreement of the kernel test with the upstream",
        r"agrees with the upstream to `([0-9.eE+-]+)`",
    ),
    (
        "README.mbt.md",
        "the agreement of the two stage estimator with the upstream",
        r"the estimate of the port and the estimate of the upstream agree to "
        r"`([0-9.eE+-]+)`",
    ),
    (
        "README.mbt.md",
        "the tolerance of the two stage integration test",
        r"inside the tolerance of `([0-9.eE+-]+)` that the integration tests of "
        r"the port assert",
    ),
    (
        "AGENTS.md",
        "the tolerance of the two stage integration test",
        r"inside the tolerance of `([0-9.eE+-]+)` that the test of the two stage "
        r"estimator asserts",
    ),
    (
        "README.mbt.md",
        "the tolerance of the falsification layer",
        r"the upstream test of the falsification layer fits a linear regressor, "
        r"and the p-values of the port and of the upstream agree to "
        r"`([0-9.eE+-]+)`",
    ),
    (
        "README.mbt.md",
        "the agreement of the digamma of the port with the upstream",
        r"the two agree to about `([0-9.eE+-]+)` at",
    ),
    (
        "README.mbt.md",
        "the rows of the categorical fixture",
        r"the (\d+) samples of the fixture of the upstream",
    ),
    (
        "README.mbt.md",
        "the tolerance of the attribution of the anomalies",
        r"the tolerance of `([0-9.eE+-]+)` that the upstream allows",
    ),
    (
        "README.mbt.md",
        "the relative tolerance of the kernel test",
        r"inside the tolerance of `([0-9.eE+-]+)` that the assertions of that case "
        r"use",
    ),
    (
        "AGENTS.md",
        "the relative tolerance of the kernel test",
        r"inside the tolerance of `([0-9.eE+-]+)` that the assertions of that case "
        r"use",
    ),
    (
        "AGENTS.md",
        "the relative tolerance of the kernel test",
        r"inside the tolerance of `([0-9.eE+-]+)` that the kernel test of the "
        r"package asserts",
    ),
    (
        "README.mbt.md",
        "the relative tolerance of the kernel test",
        r"inside the tolerance of `([0-9.eE+-]+)` that the kernel test of the "
        r"package asserts",
    ),
    (
        "README.mbt.md",
        "the cutoff of the partial correlation",
        r"cuts its eigenvalues off at `([0-9.eE+-]+)` of the largest",
    ),
    (
        "README.mbt.md",
        "the argument of the digamma of the upstream",
        r"the two agree to about `[0-9.eE+-]+` at `n = ([0-9]+)`",
    ),
    (
        "README.mbt.md",
        "the agreement of the two encodings of the generalised covariance measure",
        r"two routes of the upstream -- the automatic model selection and the "
        r"explicit one-hot encoding -- agree to `([0-9.eE+-]+)` on the fixture "
        r"of the upstream test file",
    ),
    (
        "README.mbt.md",
        "the agreement of the sum of the contributions and the anomaly score",
        r"which is the anomaly score of the target, and the two agree to "
        r"`([0-9.eE+-]+)`",
    ),
    (
        "README.mbt.md",
        "the agreement of the classifier based divergence",
        r"they agree to `([0-9.eE+-]+)` on the rows of the fixtures of the port",
    ),
    (
        "README.mbt.md",
        "the agreement of the change attribution of the mean",
        r"they agree to `([0-9.eE+-]+)` for the mean",
    ),
    (
        "README.mbt.md",
        "the agreement of the change attribution of the variance",
        r"to `([0-9.eE+-]+)` for the variance",
    ),
    (
        "AGENTS.md",
        "the tolerance of the numbers of the example",
        r"a relative tolerance of `([0-9.eE+-]+)`",
    ),
    (
        "README.mbt.md",
        "the contribution of the root cause of the first sample of the anomaly",
        r"the contribution of `X0` for the first sample of the fixture of the "
        r"upstream is `([0-9.]+)`",
    ),
    (
        "README.mbt.md",
        "the tolerance of the upstream test file of the stratification estimator",
        r"the tolerance of `([0-9.]+)` that the upstream test file allows for "
        r"that estimator",
    ),
    (
        "README.mbt.md",
        "the tolerance of the upstream test file of the weighting estimator",
        r"the tolerance of `([0-9.]+)` that the same file allows for that one",
    ),
    (
        "README.mbt.md",
        "the cases pytest collects in the upstream",
        r"the (\d+) cases pytest collects in them",
    ),
    (
        "README.mbt.md",
        "the estimate of the sentence of the port",
        r"the sentence of the port holds `([0-9.]+)`",
    ),
    (
        "README.mbt.md",
        "the estimate of the sentence of the upstream",
        r"the sentence of the upstream holds\s+`([0-9.]+)`",
    ),
    (
        "README.mbt.md",
        "the difference of the two numbers of the sentence",
        r"they differ by `([0-9.eE+-]+)`",
    ),
    (
        "README.mbt.md",
        "the floor of the toolchain of the gate",
        r"built and tested with `moon ([0-9.]+)`",
    ),
    (
        "AGENTS.md",
        "the floor of the toolchain of the gate",
        r"built and tested with `moon ([0-9.]+)`",
    ),
    (
        "README.mbt.md",
        "the cases pytest collects in the upstream",
        r"so the (\d+) are the cases the port has to mirror",
    ),
    (
        "README.mbt.md",
        "the tolerance of the rows of the upstream",
        r"they differ by less than `([0-9.eE+-]+)`",
    ),
    (
        "README.mbt.md",
        "the cases of the file of the backdoor identifier of the upstream",
        r"pytest collects (\d+) times",
    ),
    (
        "README.mbt.md",
        "the normalisation of the median absolute deviation",
        r"The divisor is `([0-9.]+)`, so the deviation of the port",
    ),
    (
        "README.mbt.md",
        "the error of the overlap objective of the upstream",
        r"the upstream: `([0-9.]+)` on the fixture of the upstream test file",
    ),
    (
        "README.mbt.md",
        "the cutoff of the distribution of the sales set",
        r"the probability of the distribution is below `([0-9.eE+-]+)`",
    ),
    (
        "README.mbt.md",
        "the relative error of the kernel test",
        r"a relative error of `([0-9.eE+-]+)`",
    ),
    (
        "README.mbt.md",
        "the agreement of the support vector machine with scikit-learn",
        r"agree to `([0-9.eE+-]+)` on the fixture of the reference script",
    ),
    (
        "README.mbt.md",
        "the agreement of the loss of the network with scikit-learn",
        r"they agree to `([0-9.eE+-]+)` and to",
    ),
    (
        "README.mbt.md",
        "the agreement of the gradient of the network with scikit-learn",
        r"and to `([0-9.eE+-]+)` on the fixture",
    ),
    (
        "README.mbt.md",
        "the variance of the target of the intrinsic causal influence",
        r"the variance of the target is `([0-9.]+)` in both",
    ),
    (
        "README.mbt.md",
        "the contribution of the upstream to X0",
        r"the upstream contributes `([0-9.]+)` to `X0`",
    ),
    (
        "README.mbt.md",
        "the contribution of the upstream to X2",
        r"and `([0-9.]+)` to `X2`",
    ),
    (
        "README.mbt.md",
        "the contribution of the port to X0",
        r"the port `([0-9.]+)` and",
    ),
    (
        "README.mbt.md",
        "the contribution of the port to X2",
        r"the port `[0-9.]+` and `([0-9.]+)`",
    ),
    (
        "README.mbt.md",
        "the seed of the estimator test suite",
        r"takes the seed \*\*([0-9]+)\*\*",
    ),
    (
        "README.mbt.md",
        "the seed the estimator suite does not take",
        r"the seed \*\*([0-9]+)\*\*, which the suite does not take",
    ),
    (
        "README.mbt.md",
        "the cases the draw decides on the other seed",
        r"the draw decides (" + NUMBER + r") of the",
    ),
    (
        "README.mbt.md",
        "the cases of the estimator test suite",
        r"of the (" + NUMBER + r") cases of the estimator suite",
    ),
    (
        "README.mbt.md",
        "the threshold of the weight of an edge",
        r"larger than `([0-9.]+)`",
    ),
    (
        "README.mbt.md",
        "the standard deviation of the noise of the dummy outcome",
        r"\[zero, noise\(([0-9.]+)\)\]",
    ),
    (
        "README.mbt.md",
        "the estimators of the notebook of the estimation methods",
        r"the \*\*([a-z]+) estimators\*\*, the",
    ),
    (
        "README.mbt.md",
        "the fixtures of the linear relationship",
        r"the ([a-z]+) fixtures of the upstream test file",
    ),
    (
        "README.mbt.md",
        "the files whose margin is the tightest",
        r"the ([a-z]+) files whose margin is the tightest",
    ),
    (
        "README.mbt.md",
        "the digits the toolchain writes",
        r"the toolchain writes ([a-z]+) digits",
    ),
    (
        "README.mbt.md",
        "the digits the upstream writes",
        r"agree to the ([a-z]+) digits that the upstream writes",
    ),
    (
        "README.mbt.md",
        "the targets of the manifest",
        r"every one of the ([a-z]+) backends",
    ),
    (
        "README.mbt.md",
        "the targets of the manifest",
        r"the release build of the ([a-z]+) targets",
    ),
    (
        "README.mbt.md",
        "the loops that mirror the cases of the backdoor identifier",
        r"with ([a-z]+) loops over a table",
    ),
    (
        "README.mbt.md",
        "the simulations of the estimator suite",
        r"(?:with |and )([a-z]+) (?:bootstrap )?simulations",
    ),
    (
        "README.mbt.md",
        "the sentences of the README that no claim names",
        r"(\d+) of the sentences of this document are bound by neither",
    ),
    (
        "AGENTS.md",
        "the actionable findings of the static analyzer of the round",
        r"[Tt]he static analyzer holds \*\*(\d+)\*\* actionable findings",
    ),
    (
        "AGENTS.md",
        "the findings of the guard analyzer of the round",
        r"the guard analyzer holds \*\*(\d+)\*\* findings",
    ),
    (
        "AGENTS.md",
        "the findings of the taint analyzer of the round",
        r"the taint analyzer holds \*\*(\d+)\*\* findings",
    ),
    (
        "AGENTS.md",
        "the findings the dynamic analyzer holds on the tree of the release",
        r"dynamic analyzer, the version \*\*[0-9.]+\*\* of it, holds "
        r"\*\*(\d+)\*\* findings on the tree of this release",
    ),
    (
        "AGENTS.md",
        "the findings the review of the findings read",
        r"read the \*\*(\d+)\*\* findings of the tree of the release of 0\.0\.118",
    ),
    (
        "AGENTS.md",
        "the findings the round took off the tree of the release",
        r"which is \*\*(\d+)\*\* more than the tree of this release holds",
    ),
    (
        "AGENTS.md",
        "the clusters the findings of the review fall into",
        r"fall into \*\*(\d+)\*\* clusters",
    ),
    (
        "AGENTS.md",
        "the clusters the review judged to be defects of the port",
        r"\*\*(\d+)\*\* of them is a defect of the port",
    ),
    (
        "AGENTS.md",
        "the defects of the port the round repaired",
        r"[Tt]he round repaired \*\*(\d+)\*\* defects of the port",
    ),
    (
        "AGENTS.md",
        "the clusters the review judged to be false positives of the analyzer",
        r"\*\*(\d+)\*\* of them are false positives of the analyzer",
    ),
    (
        "AGENTS.md",
        "the clusters the review judged to be no defects at all",
        r"\*\*(\d+)\*\* of them are not defects at all",
    ),
    (
        "AGENTS.md",
        "the blind spots the reasons of the review name",
        r"name \*\*(\d+)\*\* blind spots of the analyzers",
    ),
    (
        "AGENTS.md",
        "the conditional samples of the probe of the score",
        r"with \*\*(\d+)\*\* conditional samples",
    ),
    (
        "AGENTS.md",
        "the value of the score before the repair",
        r"continuous ranked probability score of `src/gcm/model_evaluation\.mbt` is "
        r"\*\*([-\d.]+)\*\* before the repair",
    ),
    (
        "AGENTS.md",
        "the value of the score after the repair",
        r"and \*\*([-\d.]+)\*\* after it, and the number of the pairs of the samples",
    ),
    (
        "AGENTS.md",
        "the number of the pairs of the samples as an Int32",
        r"the number of the pairs of the samples is \*\*(-?\d+)\*\* as an Int32",
    ),
    (
        "AGENTS.md",
        "the rows of the probe of the area under the curve",
        r"with \*\*(\d+)\*\* rows the area under the curve",
    ),
    (
        "AGENTS.md",
        "the value of the area under the curve before the repair",
        r"area under the curve of `src/overrule/boolean_rule\.mbt` is "
        r"\*\*([-\d.]+)\*\* before the repair",
    ),
    (
        "AGENTS.md",
        "the value of the area under the curve after the repair",
        r"before the repair and \*\*([-\d.]+)\*\* after it, and the number of the "
        r"pairs of the rows",
    ),
    (
        "AGENTS.md",
        "the number of the pairs of the rows as an Int32",
        r"the number of the pairs of the rows is \*\*(-?\d+)\*\* as an Int32",
    ),
    (
        "AGENTS.md",
        "the findings of the tree with the repairs of the analyzer",
        r"the findings of the tree are \*\*(\d+)\*\* with the repairs and",
    ),
    (
        "AGENTS.md",
        "the findings of the tree without the repairs of the analyzer",
        r"the findings of the tree are \*\*\d+\*\* with the repairs and "
        r"\*\*(\d+)\*\* without them",
    ),
    (
        "AGENTS.md",
        "the findings the scan of the release of 0.0.120 holds and the scan of "
        "the release of 0.0.119 does not hold",
        r"holds \*\*(\d+)\*\* findings that the scan of the release of 0\.0\.119 "
        r"does not hold",
    ),
    (
        "AGENTS.md",
        "the findings the scan of the release of 0.0.119 holds and the scan of "
        "the release of 0.0.120 does not hold",
        r"\*\*(\d+)\*\* findings that the scan of the release of 0\.0\.119 holds "
        r"and the scan of the release of 0\.0\.120 does not hold",
    ),
    (
        "AGENTS.md",
        "the clusters of the family TAINT-INDEX that the review judged to be "
        "false positives",
        r"`TAINT-INDEX` with \*\*(\d+)\*\* clusters",
    ),
    (
        "AGENTS.md",
        "the clusters of the family INDEX-OOB that the review judged to be "
        "false positives",
        r"`INDEX-OOB` with \*\*(\d+)\*\*",
    ),
    (
        "AGENTS.md",
        "the findings of the family INFINITE-LOOP with the repairs of the analyzer",
        r"the findings of the family `INFINITE-LOOP` are \*\*(\d+)\*\* with the repairs",
    ),
    (
        "AGENTS.md",
        "the findings of the family INFINITE-LOOP without the repairs of the analyzer",
        r"the findings of the family `INFINITE-LOOP` are \*\*\d+\*\* with the repairs "
        r"and \*\*(\d+)\*\* without them",
    ),
    (
        "AGENTS.md",
        "the findings of the family DIVISION-BY-ZERO with the repairs of the analyzer",
        r"the findings of the family `DIVISION-BY-ZERO` are \*\*(\d+)\*\* with the repairs",
    ),
    (
        "AGENTS.md",
        "the findings of the family DIVISION-BY-ZERO without the repairs of the analyzer",
        r"the findings of the family `DIVISION-BY-ZERO` are \*\*\d+\*\* with the repairs "
        r"and \*\*(\d+)\*\* without them",
    ),
    (
        "AGENTS.md",
        "the version of the analyzer of the round",
        r"the version \*\*([0-9.]+)\*\* of it, holds",
    ),
    (
        "AGENTS.md",
        "the version of the published analyzer",
        r"the published version \*\*([0-9.]+)\*\* of the analyzer",
    ),
    (
        "AGENTS.md",
        "the findings of the published analyzer on the tree of the release of 0.0.122",
        r"the published analyzer holds \*\*(\d+)\*\* findings on that tree",
    ),
    (
        "AGENTS.md",
        "the tree the published analyzer read",
        r"MEASURED on the tree of the release of (0\.0\.\d+) with the published version",
    ),
    (
        "AGENTS.md",
        "the findings of the family INFINITE-LOOP of the published analyzer",
        r"the published analyzer holds \*\*\d+\*\* findings on that tree, "
        r"\*\*(\d+)\*\* of them of the family `INFINITE-LOOP`",
    ),
    (
        "AGENTS.md",
        "the findings of the family DIVISION-BY-ZERO of the published analyzer",
        r"the published analyzer holds \*\*\d+\*\* findings on that tree, "
        r"\*\*\d+\*\* of them of the family `INFINITE-LOOP` and "
        r"\*\*(\d+)\*\* of them of the family `DIVISION-BY-ZERO`",
    ),
    (
        "AGENTS.md",
        "the version of the published analyzer before the repair",
        r"the version \*\*([0-9.]+)\*\* before it",
    ),
    (
        "AGENTS.md",
        "the tree the published analyzer before the repair read",
        r"the published version \*\*[0-9.]+\*\* before it holds \*\*\d+\*\* "
        r"findings on the tree of the release of (0\.0\.\d+)",
    ),
    (
        "AGENTS.md",
        "the findings of the published analyzer before the repair on the tree "
        "of the release of 0.0.121",
        r"the published version \*\*[0-9.]+\*\* before it holds "
        r"\*\*(\d+)\*\* findings on the tree of the release of",
    ),
    (
        "AGENTS.md",
        "the findings of the family INFINITE-LOOP of the published analyzer before "
        "the repair",
        r"the published version \*\*[0-9.]+\*\* before it holds "
        r"\*\*\d+\*\* findings on the tree of the release of \d+\.\d+\.\d+, "
        r"\*\*(\d+)\*\* of them of the family `INFINITE-LOOP`",
    ),
    (
        "AGENTS.md",
        "the findings of the family DIVISION-BY-ZERO of the published analyzer before "
        "the repair",
        r"the published version \*\*[0-9.]+\*\* before it holds "
        r"\*\*\d+\*\* findings on the tree of the release of \d+\.\d+\.\d+, "
        r"\*\*\d+\*\* of them of the family `INFINITE-LOOP` and "
        r"\*\*(\d+)\*\* of them of the family `DIVISION-BY-ZERO`",
    ),
    (
        "AGENTS.md",
        "the findings of the tree with the repair and the work in flight",
        r"the local build that carries the repair holds \*\*(\d+)\*\* findings "
        r"on the same tree",
    ),
    (
        "AGENTS.md",
        "the findings of the family INFINITE-LOOP with the repair and the work in flight",
        r"the local build that carries the repair holds \*\*\d+\*\* findings "
        r"on the same tree, \*\*(\d+)\*\* of them of the family `INFINITE-LOOP`",
    ),
    (
        "AGENTS.md",
        "the findings of the family DIVISION-BY-ZERO with the repair and the work in flight",
        r"the local build that carries the repair holds \*\*\d+\*\* findings "
        r"on the same tree, \*\*\d+\*\* of them of the family `INFINITE-LOOP` "
        r"and \*\*(\d+)\*\* of them of the family `DIVISION-BY-ZERO`",
    ),
    (
        "AGENTS.md",
        "the tests of the local build of the analyzer",
        r"its \*\*(\d+)\*\* tests pass",
    ),
    (
        "AGENTS.md",
        "the commit of the analyzer of the merged build",
        r"the commit \*\*([0-9a-f]+)\*\* of the analyzer",
    ),
    (
        "AGENTS.md",
        "the release that the round of the analyzers read",
        r"MEASURED on the release of (0\.0\.120): the four analyzers of the registry",
    ),
    (
        "AGENTS.md",
        "the release the guard analyzer read",
        r"[Tt]he guard analyzer reads the tree of the release of (0\.0\.\d+), "
        r"and the round of the guard analyzer holds no finding",
    ),
    (
        "AGENTS.md",
        "the version of the guard analyzer of the round",
        r"the published version \*\*([0-9.]+)\*\* of the guard analyzer",
    ),
    (
        "AGENTS.md",
        "the files the guard analyzer discovers of the tree",
        r"the scan discovers \*\*(\d+)\*\* files of the tree",
    ),
    (
        "AGENTS.md",
        "the files the guard analyzer reads of the tree",
        r"reads \*\*(\d+)\*\* of them and skips \*\*\d+\*\*",
    ),
    (
        "AGENTS.md",
        "the files the guard analyzer skips of the tree",
        r"reads \*\*\d+\*\* of them and skips \*\*(\d+)\*\*",
    ),
    (
        "AGENTS.md",
        "the raw hits of the guard analyzer of the round",
        r"reports \*\*(\d+)\*\* raw hits, \*\*\d+\*\* parse warnings",
    ),
    (
        "AGENTS.md",
        "the parse warnings of the guard analyzer of the round",
        r"reports \*\*\d+\*\* raw hits, \*\*(\d+)\*\* parse warnings",
    ),
    (
        "AGENTS.md",
        "the findings of the guard analyzer on the tree in the taint mode report",
        r"[Tt]he taint mode report reports \*\*(\d+)\*\* findings",
    ),
    (
        "AGENTS.md",
        "the findings of the guard analyzer on the tree in the taint mode strict",
        r"the taint mode strict reports \*\*(\d+)\*\* findings",
    ),
    (
        "AGENTS.md",
        "the rules the positive control of the guard analyzer fires in MoonBit",
        r"the positive control fires \*\*(\d+)\*\* MoonBit rules",
    ),
    (
        "AGENTS.md",
        "the rules the positive control of the guard analyzer fires in Python",
        r"and \*\*(\d+)\*\* Python rules, one finding per rule",
    ),
    (
        "AGENTS.md",
        "the findings of the taint control of the guard analyzer in the mode off",
        r"the control holds \*\*(\d+)\*\* findings in the mode off",
    ),
    (
        "AGENTS.md",
        "the findings of the taint control of the guard analyzer in the mode report",
        r"findings in the mode off, \*\*(\d+)\*\* findings in the mode report",
    ),
    (
        "AGENTS.md",
        "the low confidence findings of the taint control of the guard analyzer",
        r"\*\*(\d+)\*\* findings in the mode report whose confidence is low",
    ),
    (
        "AGENTS.md",
        "the findings of the taint control of the guard analyzer in the mode strict",
        r"whose confidence is low and \*\*(\d+)\*\* findings in the mode strict",
    ),
    (
        "AGENTS.md",
        "the parse warnings of the broken file of the guard analyzer",
        r"A broken MoonBit file is read with \*\*(\d+)\*\* parse warnings",
    ),

    (
        "AGENTS.md",
        "the release the round of the dynamic analyzer read",
        r"[Tt]he round of the dynamic analyzer of the registry reads the tree of the "
        r"release of (0\.0\.\d+), and the round of the dynamic analyzer holds no "
        r"defect of the port",
    ),
    (
        "AGENTS.md",
        "the version of the dynamic analyzer of the round",
        r"the published version \*\*([0-9.]+)\*\* of the dynamic analyzer\.",
    ),
    (
        "AGENTS.md",
        "the files the dynamic analyzer of the round reads",
        r"the scan reads \*\*(\d+)\*\* files, \*\*\d+\*\* functions and "
        r"\*\*\d+\*\* statements",
    ),
    (
        "AGENTS.md",
        "the functions the dynamic analyzer of the round reads",
        r"the scan reads \*\*\d+\*\* files, \*\*(\d+)\*\* functions and "
        r"\*\*\d+\*\* statements",
    ),
    (
        "AGENTS.md",
        "the statements the dynamic analyzer of the round reads",
        r"files, \*\*\d+\*\* functions and \*\*(\d+)\*\* statements, and it "
        r"leaves \*\*\d+\*\* statements",
    ),
    (
        "AGENTS.md",
        "the statements the dynamic analyzer of the round leaves unmodelled",
        r"and it leaves \*\*(\d+)\*\* statements and \*\*\d+\*\* expressions "
        r"unmodelled",
    ),
    (
        "AGENTS.md",
        "the expressions the dynamic analyzer of the round leaves unmodelled",
        r"statements and \*\*(\d+)\*\* expressions unmodelled",
    ),
    (
        "AGENTS.md",
        "the findings of the round of the dynamic analyzer",
        r"The scan holds \*\*(\d+)\*\* findings, \*\*\d+\*\* of them of the "
        r"project",
    ),
    (
        "AGENTS.md",
        "the findings of the round of the dynamic analyzer that belong to the project",
        r"\*\*(\d+)\*\* of them of the project and \*\*\d+\*\* of them of the "
        r"tests",
    ),
    (
        "AGENTS.md",
        "the findings of the round of the dynamic analyzer that belong to the tests",
        r"of them of the project and \*\*(\d+)\*\* of them of the tests, "
        r"\*\*\d+\*\* of them certain",
    ),
    (
        "AGENTS.md",
        "the certain findings of the round of the dynamic analyzer",
        r"of the tests, \*\*(\d+)\*\* of them certain and \*\*\d+\*\* of them "
        r"unknown",
    ),
    (
        "AGENTS.md",
        "the unknown findings of the round of the dynamic analyzer",
        r"of them certain and \*\*(\d+)\*\* of them unknown",
    ),
    (
        "AGENTS.md",
        "the findings of the family INDEX-OOB of the round of the dynamic analyzer",
        r"`INDEX-OOB` holds \*\*(\d+)\*\* findings, `TAINT-INDEX` holds",
    ),
    (
        "AGENTS.md",
        "the findings of the family TAINT-INDEX of the round of the dynamic analyzer",
        r"`TAINT-INDEX` holds \*\*(\d+)\*\*, `BUDGET-EXCEEDED` holds",
    ),
    (
        "AGENTS.md",
        "the findings of the family BUDGET-EXCEEDED of the round of the dynamic "
        "analyzer",
        r"`BUDGET-EXCEEDED` holds \*\*(\d+)\*\*, `INTEGER-OVERFLOW` holds",
    ),
    (
        "AGENTS.md",
        "the findings of the family INTEGER-OVERFLOW of the round of the dynamic "
        "analyzer",
        r"`INTEGER-OVERFLOW` holds \*\*(\d+)\*\*, `UNSUPPORTED` holds",
    ),
    (
        "AGENTS.md",
        "the findings of the family UNSUPPORTED of the round of the dynamic analyzer",
        r"`UNSUPPORTED` holds \*\*(\d+)\*\*, `TAINT-INDEX-RANGE` holds",
    ),
    (
        "AGENTS.md",
        "the findings of the family TAINT-INDEX-RANGE of the round of the dynamic "
        "analyzer",
        r"`TAINT-INDEX-RANGE` holds \*\*(\d+)\*\*, `UNREACHABLE` holds",
    ),
    (
        "AGENTS.md",
        "the findings of the family UNREACHABLE of the round of the dynamic analyzer",
        r"`UNREACHABLE` holds \*\*(\d+)\*\*, `INFINITE-LOOP` holds",
    ),
    (
        "AGENTS.md",
        "the findings of the family INFINITE-LOOP of the round of the dynamic analyzer",
        r"`INFINITE-LOOP` holds \*\*(\d+)\*\*, `NONE-DEREF` holds",
    ),
    (
        "AGENTS.md",
        "the findings of the family NONE-DEREF of the round of the dynamic analyzer",
        r"`NONE-DEREF` holds \*\*(\d+)\*\* and `DIVISION-BY-ZERO` holds",
    ),
    (
        "AGENTS.md",
        "the findings of the family DIVISION-BY-ZERO of the round of the dynamic "
        "analyzer",
        r"`DIVISION-BY-ZERO` holds \*\*(\d+)\*\*\. The findings are cut into",
    ),
    (
        "AGENTS.md",
        "the clusters the findings of the round of the dynamic analyzer are cut into",
        r"The findings are cut into \*\*(\d+)\*\* clusters: \*\*\d+\*\* "
        r"clusters were judged anew",
    ),
    (
        "AGENTS.md",
        "the clusters of the round of the dynamic analyzer the review judged anew",
        r"clusters: \*\*(\d+)\*\* clusters were judged anew against the source",
    ),
    (
        "AGENTS.md",
        "the clusters of the round of the dynamic analyzer that carry the verdict of "
        "the earlier review",
        r"against the source, \*\*(\d+)\*\* clusters carry the verdict of the "
        r"earlier review",
    ),
    (
        "AGENTS.md",
        "the defects of the port the round of the dynamic analyzer found",
        r"and \*\*(\d+)\*\* of the clusters is a defect of the port",
    ),
    (
        "AGENTS.md",
        "the version of the dynamic analyzer that read the same source before the round",
        r"The version \*\*([0-9.]+)\*\* of the dynamic analyzer read the same source",
    ),
    (
        "AGENTS.md",
        "the findings of the dynamic analyzer that read the same source before the "
        "round",
        r"read the same source with \*\*(\d+)\*\* findings: the family "
        r"`RANGE-VIOLATION` held",
    ),
    (
        "AGENTS.md",
        "the findings of the family RANGE-VIOLATION before the round of the dynamic "
        "analyzer",
        r"`RANGE-VIOLATION` held \*\*(\d+)\*\* findings in that version",
    ),
    (
        "AGENTS.md",
        "the findings of the family RANGE-VIOLATION of the round of the dynamic "
        "analyzer",
        r"findings in that version and holds \*\*(\d+)\*\* now",
    ),
    (
        "AGENTS.md",
        "the findings of the family TAINT-INDEX-RANGE before the round of the "
        "dynamic analyzer",
        r"`TAINT-INDEX-RANGE` held \*\*(\d+)\*\* findings there",
    ),
    (
        "AGENTS.md",
        "the findings of the family TAINT-INDEX-RANGE of the round of the dynamic "
        "analyzer",
        r"findings there and holds \*\*(\d+)\*\* now",
    ),
]


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument(
        "--falsify",
        action="store_true",
        help="require the documents to state a wrong number, to prove that the "
        "check fails when the documents drift",
    )
    arguments = parser.parse_args()

    measured = measurements()
    failures: list[str] = []
    checked = 0

    for name, key, pattern in CLAIMS:
        path = DOCUMENTS[name]
        text = path.read_text(encoding="utf-8")
        # The documents are wrapped, so a sentence is broken over several
        # lines. The text is read as one line, so that a pattern finds the
        # sentence wherever the wrap falls.
        found = re.findall(pattern, " ".join(text.split()))
        if not found:
            failures.append(
                f"{name}: the sentence that publishes the number of {key} is "
                f"gone: {pattern}"
            )
            continue
        for value in found:
            checked += 1
            expected = measured[key]
            if isinstance(expected, float):
                # a floating point measurement is compared with a relative
                # distance of a thousandth, which is the rounding of the
                # number in the document
                tolerance = abs(expected) * 0.001
                try:
                    stated = float(value)
                except ValueError:
                    failures.append(
                        f"{name}: the document states {value} for {key}, and "
                        "the measurement is a number"
                    )
                    continue
                checked += 1
                if arguments.falsify:
                    if abs(stated - expected) <= tolerance:
                        failures.append(
                            f"{name}: the document states the measured number "
                            f"{expected} for {key}, and the falsifying run "
                            "requires a wrong one"
                        )
                elif abs(stated - expected) > tolerance:
                    failures.append(
                        f"{name}: the document states {value} for {key}, and "
                        f"the measurement is {expected}"
                    )
                continue
            if isinstance(expected, str):
                # A measurement that is a text, like the version of the
                # toolchain the gate requires, is compared as it is.
                if arguments.falsify:
                    if value == expected:
                        failures.append(
                            f"{name}: the document states the measured text "
                            f"{expected} for {key}, and the falsifying run "
                            "requires a wrong one"
                        )
                elif value != expected:
                    failures.append(
                        f"{name}: the document states {value} for {key}, and "
                        f"the measurement is {expected}"
                    )
                continue
            stated = (
                int(value) if value.lstrip("-").isdigit() else number_of(value)
            )
            if stated is None:
                failures.append(
                    f"{name}: the document states {value!r} for {key}, and that "
                    "spells no number"
                )
                continue
            if arguments.falsify:
                if stated == expected:
                    failures.append(
                        f"{name}: the sentence that publishes the number of "
                        f"{key} states the measured number {expected}, and the "
                        "falsifying run requires a wrong one"
                    )
            elif stated != expected:
                failures.append(
                    f"{name}: the document states {value} for {key}, and the "
                    f"measurement is {expected}"
                )

    print(f"the documents publish {checked} count(s)")
    for key, value in measured.items():
        print(f"  {value:>5}  {key}")
    print()

    # The row of the notebooks of the README has to name every notebook the
    # port mirrors. The count of the names is the count of the notebooks, so
    # a list that misses one is a list that drifts.
    named = the_notebooks_named_by_the_readme()
    mirrored = len(set(notebooks_of_the_port()) & set(notebooks_of_the_upstream()))
    if len(named) != mirrored:
        failures.append(
            "the row of the notebooks of the README names %d notebook(s) and "
            "the port mirrors %d: %s"
            % (len(named), mirrored, ", ".join(named))
        )
    else:
        print(
            "the row of the notebooks names the %d notebook(s) the port mirrors"
            % mirrored
        )

    # The table of the layout of the README has to name every package of the
    # tree, has to name no package that the tree does not hold and has to
    # carry the import path of every package it names. The count of the
    # packages is measured, but a table that names the right number of the
    # wrong packages is still a table that drifts, so the names are compared
    # one by one here.
    module = the_name_of_the_module()
    packages = the_packages_of_the_port()
    rows = the_packages_named_by_the_readme()
    if arguments.falsify:
        # The falsifying run drops the last row of the table, adds a package
        # the tree does not hold and breaks the path of the row before it, so
        # that every one of the three checks has to fail.
        rows = rows[:-1]
        rows.append(("falsified_package", f"{module}/falsified_package"))
        if len(rows) > 1:
            name, path = rows[-2]
            rows[-2] = (name, path + "_broken")
    named = [name for name, _ in rows]
    missing = [name for name in packages if name not in named]
    extra = [name for name in named if name not in packages]
    duplicates = sorted({name for name in named if named.count(name) > 1})
    broken = [
        f"{name} -> {path}"
        for name, path in rows
        if path != f"{module}/{name}"
    ]
    for name in missing:
        failures.append(
            "the table of the layout of the README does not name the package "
            f"{name} of the tree"
        )
    for name in extra:
        failures.append(
            "the table of the layout of the README names the package "
            f"{name}, and the tree holds no such package"
        )
    for name in duplicates:
        failures.append(
            "the table of the layout of the README names the package "
            f"{name} more than once"
        )
    for row in broken:
        failures.append(
            f"the table of the layout of the README holds the row {row}, and "
            "the import path of a package is the name of the module and the "
            "name of the package"
        )
    if not (missing or extra or duplicates or broken):
        print(
            "the table of the layout names the %d package(s) of the tree and "
            "the import path of every row" % len(packages)
        )

    if failures:
        print(f"--- {len(failures)} failure(s)")
        for failure in failures:
            print("   ", failure)
        return 1
    print("every count the documents publish is the measured one")
    return 0


if __name__ == "__main__":
    sys.exit(main())
