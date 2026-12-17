"""The measurements of a round of the analyzers of the registry.

The four analyzers of the registry read the tree without touching it:

    moonx riantr/moonbit_static_analysis@latest <the path of the tree>
    moonx riantr/LunaFlow@latest --funnel --metrics <the path of the tree>
    moonx riantr/LunaShield@latest --format json,markdown <the path of the tree>
    moonx riantr/LunaSanitizer@latest --json <the path of the tree>

The exit code of the guard analyzer is a gate and not a count: it exits 0 when
the scan is clean, 1 when a finding is at or above the threshold of `--fail-on`
(high by default), and 2 on a usage error.  The static analyzer and the dynamic
analyzer cannot exit non-zero, so a caller has to read the report and not the
exit code.  The script reads the four reports and the verdicts of the review
of the findings, and writes the measurements into the file
`_verify/qa_round.json`.  The checker `_verify/check_published_counts.py`
requires the documents to state the measured numbers, so a count that drifts
away from its measurement fails the check.

The verdicts are the answer of a review of the findings: every cluster of the
findings -- a cluster is the set of the findings of one rule at one place --
is judged TRUE, FALSE or NOT-A-DEFECT, and the reason of every one of them
names the blind spot of the analyzer that the judgment rests on.

The review reads the findings of the tree of the release BEFORE the round
repaired the port, so the file names that tree: the count of the clusters and
the count of the findings belong to that tree and not to the tree of the
release.  The file says so in the key `triage.measured_on`.

The false positives of the review are blind spots of the analyzers, and the
repairs of this round are in the analyzers themselves.  The script reads the
scan of the local build of the dynamic analyzer WITH the repairs of the round
and the scan of the same build WITHOUT them, and writes the difference, so
that the number of the false positives that the repairs removed is a
measurement and not a claim.

The script has a `--falsify` mode that proves that every reader of it
refuses a report that it cannot read: each reader is run against a tree that
holds no report, and the reader has to refuse it with the message it names.
A reader that measured a report that is not there would write numbers that
are not the numbers of the round, and the artefact would carry them.

The follow-up of the round measures the same tree with the PUBLISHED version
of the dynamic analyser and with the LOCAL build that carries the repair of
the round and the work that the analyser has in flight, and the script writes
both of them into the artefact, so that a reader of the documents knows
which version of the analyser holds which number of the findings.

The round of the guard analyzer reads the tree of one release with the
published guard analyzer in its default mode and in its two taint modes, and
it measures a positive control of every rule of the two languages of the port,
a taint control whose sink argument is bound to no source, and the parse
warnings of a broken file.  The flag `--guard-run` is the directory of those
nine reports, and the script writes them under the key `guard_round`.  The
taint mode of a scan is read from its markdown report, because the JSON
report of a scan without a finding is the same bytes in every mode.

The round of the dynamic analyzer reads the tree of one release with the
published dynamic analyzer -- `riantr/LunaFlow` -- and records the counts of
the scan: the files, the functions and the statements that it reads, the
findings by scope and by verdict, and the findings of every family.  The
findings are cut into clusters the way the review of the earlier round cut
them -- a cluster is the findings of one rule in one file with the same shape
of message -- and the summary of the review of the round names the clusters
that were judged anew and the clusters that carry the verdict of the earlier
review.  The flag `--lunaflow-round` is the directory of the scan, the flags
`--lunaflow-round-tree` and `--lunaflow-round-version` pin the release the
scan read and the version of the analyzer that read it, and the flag
`--lunaflow-triage` names the summary of the review, and the script writes
them under the key `lunaflow_round`.

Usage:
    python _verify/qa_round_report.py --run <the directory of the reports> \
        --verdicts <the directory of the verdicts> \
        --local-lunaflow <the scan of the local build with the repairs> \
        --local-lunaflow-base <the scan of the local build without them> \
        --release <the release whose tree the round read> \
        --lunaflow-version <the version of the dynamic analyser of the round> \
        --guard-run <the directory of the reports of the guard round> \
        --guard-tree <the release whose tree the guard round read> \
        --lunaflow-round <the directory of the scan of the round> \
        --lunaflow-round-tree <the release whose tree the scan read> \
        --lunaflow-round-version <the version of the dynamic analyzer> \
        --lunaflow-triage <the summary of the review of the round>
    python _verify/qa_round_report.py --falsify
"""

from __future__ import annotations

import argparse
import io
import json
import os
import re
from pathlib import Path

HERE = Path(__file__).resolve().parent
ROOT = HERE.parent
ARTEFACT = HERE / "qa_round.json"

VERDICTS = ("TRUE", "FALSE", "NOT-A-DEFECT", "UNSURE")

# The report of the static analyzer holds these lines.
STATIC_SUMMARY = re.compile(r"^SUMMARY\t(.+)$", re.M)


def read(path: Path) -> str:
    with io.open(path, "r", encoding="utf-8", errors="replace") as handle:
        return handle.read()


def values_of(line: str) -> dict:
    values = {}
    for part in line.split("\t"):
        if "=" in part:
            key, _, value = part.partition("=")
            values[key.strip()] = value.strip()
    return values


def static_analysis(run: Path) -> dict:
    """The measurements of the static analyzer."""
    path = run / "riantr_moonbit_static_analysis_latest.out.txt"
    if not path.exists():
        raise SystemExit(
            "the report of the static analyzer is missing: %s" % path
        )
    report = read(path)
    summary = {}
    for line in report.splitlines():
        if line.startswith("SUMMARY\t"):
            summary = values_of(line)
        elif line.startswith("SCANNED\t"):
            summary["files_scanned"] = line.split("\t")[1].split()[0]
    scanned = summary.get("files_scanned", "0")
    return {
        "command": "moonx riantr/moonbit_static_analysis@latest <the path of the tree>",
        "files": int(summary.get("files", scanned)),
        "parsed": int(summary.get("parsed", 0)),
        "actionable": int(summary.get("actionable", 0)),
        "notices": int(summary.get("notices", 0)),
        "unchecked": int(summary.get("unchecked", 0)),
        "unreliable": int(summary.get("unreliable", 0)),
        "withheld": int(summary.get("withheld", 0)),
    }


def lunaflow_scan(run: Path) -> dict:
    """The measurements of one scan of the dynamic analyzer."""
    summaries = sorted(run.glob("*_summary.json"))
    if not summaries:
        raise SystemExit("the scan %s holds no summary" % run)
    summary = json.loads(read(summaries[0]))
    findings = sorted(run.glob("*_findings.jsonl"))
    if not findings:
        raise SystemExit("the scan %s holds no findings" % run)
    by_rule = {}
    for line in read(findings[0]).splitlines():
        if not line.strip():
            continue
        row = json.loads(line)
        by_rule[row["rule"]] = by_rule.get(row["rule"], 0) + 1
    return {
        "files": summary["files"],
        "functions": summary["functions"],
        "statements": summary["statements"],
        "unsupported_statements": summary["unsupported_statements"],
        "findings": summary["findings"],
        "by_rule": by_rule,
    }


def lunaflow(run: Path, version: str) -> dict:
    """The measurements of the released dynamic analyzer."""
    measured = lunaflow_scan(run / "lunaflow")
    measured["command"] = (
        "moonx riantr/LunaFlow@latest --funnel --metrics <the path of the tree>"
    )
    measured["version"] = version
    return measured


def published_scan(run: Path, version: str, tree: str) -> dict:
    """The measurements of the published analyzer on the tree of a release.

    A published version of the analyzer is what a reader of the registry
    runs, so the number of the findings it holds is the number that the
    reader sees, and the version is pinned in the artefact.
    """
    measured = lunaflow_scan(run)
    measured["command"] = (
        "moonx riantr/LunaFlow@latest --funnel --metrics <the path of the tree>"
    )
    measured["version"] = version
    measured["measured_on"] = tree
    return measured


def merged_scan(run: Path, base: str, tests: int, tree: str) -> dict:
    """The measurements of the local build that carries the repair.

    The build is the tree of the analyser with the repair of the round and
    the work that the analyser has in flight, so that the repair is
    measured on top of the work that is in flight and not only beside it.
    """
    measured = lunaflow_scan(run)
    measured["base_commit"] = base
    measured["tests"] = tests
    measured["measured_on"] = tree
    return measured


def tool_side_fixes(with_repairs: Path, without_repairs: Path) -> dict:
    """The difference the repairs of the round made in the analyzer."""
    fixed = lunaflow_scan(with_repairs)
    base = lunaflow_scan(without_repairs)
    rules = set(fixed["by_rule"]) | set(base["by_rule"])
    removed = {}
    for rule in sorted(rules):
        before = base["by_rule"].get(rule, 0)
        after = fixed["by_rule"].get(rule, 0)
        if before != after:
            removed[rule] = before - after
    return {
        "analyser": "the local build of the dynamic analyser of the registry",
        "with_the_repairs": fixed,
        "without_the_repairs": base,
        "removed": removed,
    }


def lunashield(run: Path) -> dict:
    """The measurements of the guard analyzer."""
    path = run / "lunashield" / "findings.json"
    if not path.exists():
        raise SystemExit("the report of the guard analyzer is missing: %s" % path)
    report = json.loads(read(path))
    return {
        "command": "moonx riantr/LunaShield@latest --format json,markdown <the path of the tree>",
        "version": report["version"],
        "files_scanned": report["stats"]["files_scanned"],
        "files_skipped": report["stats"]["files_skipped"],
        "raw_hits": report["stats"]["raw_hits"],
        "findings": len(report["findings"]),
    }


def lunasanitizer(run: Path) -> dict:
    """The measurements of the taint analyzer."""
    path = run / "riantr_LunaSanitizer_latest.out.txt"
    if not path.exists():
        raise SystemExit("the report of the taint analyzer is missing: %s" % path)
    report = read(path)
    scanned = 0
    parsed = 0
    errors = 0
    findings = 0
    for line in report.splitlines():
        if line.startswith("SCANNED\t"):
            scanned = int(line.split("\t")[1].split()[0])
        elif line.startswith("PARSED\t"):
            parsed = int(line.split("\t")[1].split()[0])
        elif line.startswith("PARSE_ERRORS\t"):
            errors = int(line.split("\t")[1])
        elif line.startswith("FINDINGS\t"):
            findings = int(line.split("\t")[1])
    return {
        "command": "moonx riantr/LunaSanitizer@latest --json <the path of the tree>",
        "files": scanned,
        "parsed": parsed,
        "parse_errors": errors,
        "findings": findings,
    }


GUARD_RUNS = (
    "default",
    "taint_report",
    "taint_strict",
    "positive_moonbit",
    "positive_python",
    "taint_control_off",
    "taint_control_report",
    "taint_control_strict",
    "broken",
)


def guard_scan(run: Path) -> dict:
    """The measurements of one scan of the guard analyzer."""
    path = run / "lunashield" / "findings.json"
    if not path.exists():
        raise SystemExit(
            "the report of the guard analyzer of the round is missing: %s" % path
        )
    report = json.loads(read(path))
    mode = ""
    markdown = run / "lunashield" / "findings.md"
    if markdown.exists():
        found = re.search(r"\|\s*Taint mode\s*\|\s*([a-z]+)\s*\|", read(markdown))
        if found:
            mode = found.group(1)
    rules = {finding["rule_id"] for finding in report["findings"]}
    low = sum(
        1 for finding in report["findings"] if finding.get("confidence") == "low"
    )
    return {
        "version": report["version"],
        "taint_mode": mode,
        "files_scanned": report["stats"]["files_scanned"],
        "files_skipped": report["stats"]["files_skipped"],
        "raw_hits": report["stats"]["raw_hits"],
        "findings": len(report["findings"]),
        "rules": len(rules),
        "low_confidence": low,
        "warnings": len(report["warnings"]),
    }


def guard_round(run: Path, tree: str) -> dict:
    """The measurements of the round of the guard analyzer.

    The round reads the tree of `tree` in the default mode and in the two
    taint modes, and it measures a positive control of the rules of the two
    languages of the port, a taint control whose sink argument is bound to no
    source, and the parse warnings of a broken file.
    """
    measured = {"tree": tree}
    for name in GUARD_RUNS:
        measured[name] = guard_scan(run / name)
    return measured


def message_shape(message: str) -> str:
    """The shape of a message: the digits are replaced by a hash, and it is cut.

    The shape of the review of the earlier round: two messages of one rule in
    one file that differ only in their numbers are one cluster.
    """
    return re.sub(r"\d+", "#", message)[:110]


def lunaflow_round_scan(run: Path) -> dict:
    """The measurements of the scan of the round of the dynamic analyzer."""
    summaries = sorted(run.glob("*_summary.json"))
    if not summaries:
        raise SystemExit(
            "the scan of the round of the dynamic analyzer holds no summary: %s"
            % run
        )
    summary = json.loads(read(summaries[0]))
    findings = sorted(run.glob("*_findings.jsonl"))
    if not findings:
        raise SystemExit(
            "the scan of the round of the dynamic analyzer holds no findings: %s"
            % run
        )
    by_rule = {}
    clusters = set()
    for line in read(findings[0]).splitlines():
        if not line.strip():
            continue
        row = json.loads(line)
        by_rule[row["rule"]] = by_rule.get(row["rule"], 0) + 1
        clusters.add((row["rule"], row["file"], message_shape(row["message"])))
    return {
        "files": summary["files"],
        "functions": summary["functions"],
        "statements": summary["statements"],
        "unsupported_statements": summary["unsupported_statements"],
        "unsupported_expressions": summary["unsupported_expressions"],
        "findings": summary["findings"],
        "findings_project": summary["findings_project"],
        "findings_test": summary["findings_test"],
        "certain": summary["findings_certain"],
        "unknown": summary["findings_unknown"],
        "by_rule": by_rule,
        "clusters": len(clusters),
    }


def lunaflow_round(run: Path, tree: str, version: str, review: Path) -> dict:
    """The measurements of the round of the dynamic analyzer.

    The round reads the tree of `tree` with the version `version` of the
    dynamic analyzer, and the review of the round classifies the clusters of
    its findings.  The summary of the review names the count of the clusters
    of the scan, the count of the clusters judged anew and the count of the
    clusters that carry the verdict of the earlier review, and the last two
    have to add up to the first, so that a summary of another scan cannot be
    read into this one.
    """
    measured = lunaflow_round_scan(run)
    measured["tree"] = tree
    measured["version"] = version
    if not review.exists():
        raise SystemExit(
            "the summary of the review of the round of the dynamic analyzer is "
            "missing: %s" % review
        )
    judged = json.loads(read(review))
    if judged.get("clusters") != measured["clusters"]:
        raise SystemExit(
            "the summary of the review names %s clusters and the scan holds %d"
            % (judged.get("clusters"), measured["clusters"])
        )
    if judged.get("reviewed", 0) + judged.get("carried_over", 0) != judged.get(
        "clusters"
    ):
        raise SystemExit(
            "the summary of the review holds %s reviewed and %s carried over "
            "clusters, which is not the %s clusters of the scan"
            % (
                judged.get("reviewed"),
                judged.get("carried_over"),
                judged.get("clusters"),
            )
        )
    measured["reviewed"] = judged["reviewed"]
    measured["carried_over"] = judged["carried_over"]
    measured["true_positives"] = judged["true_positives"]
    return measured


def triage(verdicts: Path, measured_on: str) -> dict:
    """The verdict of the review of the findings."""
    clusters = 0
    findings = 0
    by_verdict = {verdict: 0 for verdict in VERDICTS}
    findings_by_verdict = {verdict: 0 for verdict in VERDICTS}
    false_clusters_by_rule = {}
    gaps = set()
    for index in (1, 2, 3, 4):
        slice_clusters = json.loads(
            read(verdicts / ("slice-%d.json" % index))
        )["clusters"]
        answers = json.loads(read(verdicts / ("verdict-%d.json" % index)))["verdicts"]
        if len(slice_clusters) != len(answers):
            raise SystemExit(
                "the slice %d holds %d clusters and its verdicts hold %d"
                % (index, len(slice_clusters), len(answers))
            )
        for cluster, answer in zip(slice_clusters, answers):
            for field in ("file", "rule", "count"):
                if cluster.get(field) != answer.get(field):
                    raise SystemExit(
                        "the slice %d and its verdicts disagree about %s" % (index, field)
                    )
            clusters += 1
            findings += cluster["count"]
            by_verdict[answer["verdict"]] += 1
            findings_by_verdict[answer["verdict"]] += cluster["count"]
            if answer["verdict"] == "FALSE":
                rule = cluster.get("rule", "?")
                false_clusters_by_rule[rule] = false_clusters_by_rule.get(rule, 0) + 1
            gap = answer.get("tool_gap", "")
            if gap:
                gaps.add(gap)
    return {
        "measured_on": measured_on,
        "clusters": clusters,
        "findings": findings,
        "by_verdict": by_verdict,
        "findings_by_verdict": findings_by_verdict,
        "false_clusters_by_rule": false_clusters_by_rule,
        "distinct_tool_gaps": len(gaps),
    }


def falsify() -> int:
    """Prove that every reader of the script refuses a report it cannot read.

    Every reader is run against a tree that holds no report, and the reader
    has to refuse it with the message it names.  A reader that measured a
    report that is not there would write numbers that are not the numbers of
    the round, and the artefact of the repository would carry them.
    """
    import tempfile

    cases = []
    with tempfile.TemporaryDirectory() as directory:
        base = Path(directory)
        run = base / "run"
        (run / "lunaflow").mkdir(parents=True)
        (run / "lunashield").mkdir(parents=True)
        cases.append(
            (
                "the report of the static analyzer is missing",
                lambda: static_analysis(run),
                "the report of the static analyzer is missing",
            )
        )
        cases.append(
            (
                "the scan of the dynamic analyzer holds no summary",
                lambda: lunaflow_scan(run / "lunaflow"),
                "holds no summary",
            )
        )
        cases.append(
            (
                "the scan of the published analyzer holds no summary",
                lambda: published_scan(run / "published", "0.0.0", "0.0.0"),
                "holds no summary",
            )
        )
        cases.append(
            (
                "the scan of the published analyzer before the repair holds no "
                "summary",
                lambda: published_scan(run / "published_before", "0.0.0", "0.0.0"),
                "holds no summary",
            )
        )
        cases.append(
            (
                "the report of the guard analyzer is missing",
                lambda: lunashield(run),
                "the report of the guard analyzer is missing",
            )
        )
        cases.append(
            (
                "the report of the taint analyzer is missing",
                lambda: lunasanitizer(run),
                "the report of the taint analyzer is missing",
            )
        )
        cases.append(
            (
                "the report of the guard analyzer of the round is missing",
                lambda: guard_round(run, "0.0.0"),
                "the report of the guard analyzer of the round is missing",
            )
        )
        cases.append(
            (
                "the scan of the round of the dynamic analyzer holds no summary",
                lambda: lunaflow_round(run, "0.0.0", "0.0.0", base / "triage.json"),
                "the scan of the round of the dynamic analyzer holds no summary",
            )
        )
        round_ = base / "round"
        round_.mkdir()
        (round_ / "s_summary.json").write_text(
            json.dumps(
                {
                    "files": 1,
                    "functions": 1,
                    "statements": 1,
                    "unsupported_statements": 0,
                    "unsupported_expressions": 0,
                    "findings": 0,
                    "findings_project": 0,
                    "findings_test": 0,
                    "findings_certain": 0,
                    "findings_unknown": 0,
                }
            ),
            encoding="utf-8",
        )
        (round_ / "s_findings.jsonl").write_text("", encoding="utf-8")
        cases.append(
            (
                "the summary of the review of the round of the dynamic analyzer "
                "is missing",
                lambda: lunaflow_round(
                    round_, "0.0.0", "0.0.0", base / "absent_triage.json"
                ),
                "the summary of the review of the round of the dynamic analyzer "
                "is missing",
            )
        )
        (base / "triage_other.json").write_text(
            json.dumps(
                {"clusters": 3, "reviewed": 1, "carried_over": 2, "true_positives": 0}
            ),
            encoding="utf-8",
        )
        cases.append(
            (
                "the summary of the review names another count of the clusters",
                lambda: lunaflow_round(
                    round_, "0.0.0", "0.0.0", base / "triage_other.json"
                ),
                "and the scan holds 0",
            )
        )
        (base / "triage_split.json").write_text(
            json.dumps(
                {"clusters": 0, "reviewed": 0, "carried_over": 1, "true_positives": 0}
            ),
            encoding="utf-8",
        )
        cases.append(
            (
                "the summary of the review does not add up to the clusters of "
                "the scan",
                lambda: lunaflow_round(
                    round_, "0.0.0", "0.0.0", base / "triage_split.json"
                ),
                "which is not the 0 clusters of the scan",
            )
        )
        verdicts = base / "verdicts"
        verdicts.mkdir()
        (verdicts / "slice-1.json").write_text(
            json.dumps({"clusters": [{"file": "a", "rule": "b", "count": 1}]}),
            encoding="utf-8",
        )
        (verdicts / "verdict-1.json").write_text(
            json.dumps({"verdicts": []}), encoding="utf-8"
        )
        cases.append(
            (
                "the slice and its verdicts disagree",
                lambda: triage(verdicts, "0.0.0"),
                "holds 1 clusters and its verdicts hold 0",
            )
        )

        green = []
        for name, call, expected in cases:
            try:
                call()
            except SystemExit as error:
                if expected in str(error):
                    print("RED  %s" % name)
                    continue
                print("GREEN %s" % name)
                print("      it refused with another message: %s" % error)
                green.append(name)
                continue
            except Exception as error:  # noqa: BLE001
                print("GREEN %s" % name)
                print("      it raised %s" % type(error).__name__)
                green.append(name)
                continue
            print("GREEN %s" % name)
            print("      it measured a report that is not there")
            green.append(name)
        if green:
            print(
                "--- %d check(s) stayed green: %s" % (len(green), ", ".join(green))
            )
            return 1
        print("the script refuses every report that it cannot read")
        return 0


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--run", help="the directory of the reports")
    parser.add_argument("--verdicts", help="the directory of the verdicts")
    parser.add_argument(
        "--triage-release",
        default="",
        help="the release whose tree the review of the findings read",
    )
    parser.add_argument(
        "--local-lunaflow",
        help="the scan of the local build of the dynamic analyser with the "
        "repairs of the round",
    )
    parser.add_argument(
        "--local-lunaflow-base",
        help="the scan of the same build without the repairs of the round",
    )
    parser.add_argument(
        "--release",
        default="",
        help="the release whose tree the round of the analyzers read; the "
        "default is the version of the manifest of the repository",
    )
    parser.add_argument(
        "--lunaflow-version",
        default="",
        help="the version of the dynamic analyzer that read the tree of the "
        "round, so that the number of its findings is pinned to it",
    )
    parser.add_argument(
        "--published-lunaflow",
        help="the scan of the published version of the dynamic analyzer",
    )
    parser.add_argument(
        "--published-version",
        default="",
        help="the version of the published dynamic analyzer of the scan",
    )
    parser.add_argument(
        "--published-lunaflow-before",
        help="the scan of the published version of the dynamic analyzer that "
        "came before the version that carries the repair",
    )
    parser.add_argument(
        "--published-version-before",
        default="",
        help="the version of the published dynamic analyzer of the scan "
        "before the repair was published",
    )
    parser.add_argument(
        "--published-tree-before",
        default="",
        help="the release whose tree the published analyzer read before the "
        "repair was published",
    )
    parser.add_argument(
        "--published-tree",
        default="",
        help="the release whose tree the published analyzer read",
    )
    parser.add_argument(
        "--merged-lunaflow",
        help="the scan of the local build that carries the repair of the "
        "round and the work that the analyzer has in flight",
    )
    parser.add_argument(
        "--merged-base",
        default="",
        help="the commit of the analyzer the local build starts from",
    )
    parser.add_argument(
        "--merged-tests",
        default="",
        help="the number of the tests of the local build of the analyzer",
    )
    parser.add_argument(
        "--merged-tree",
        default="",
        help="the release whose tree the local build read",
    )
    parser.add_argument(
        "--guard-run",
        help="the directory of the reports of the round of the guard analyzer",
    )
    parser.add_argument(
        "--guard-tree",
        default="",
        help="the release whose tree the round of the guard analyzer read",
    )
    parser.add_argument(
        "--lunaflow-round",
        help="the directory of the scan of the round of the dynamic analyzer",
    )
    parser.add_argument(
        "--lunaflow-round-tree",
        default="",
        help="the release whose tree the round of the dynamic analyzer read",
    )
    parser.add_argument(
        "--lunaflow-round-version",
        default="",
        help="the version of the dynamic analyzer that read the tree of the round",
    )
    parser.add_argument(
        "--lunaflow-triage",
        default="",
        help="the summary of the review of the round of the dynamic analyzer",
    )
    parser.add_argument(
        "--falsify",
        action="store_true",
        help="prove that every reader of the script refuses a report that it "
        "cannot read, to show that the script does not measure a report it "
        "cannot read",
    )
    parser.add_argument(
        "--true-positives",
        help="a JSON file that holds the list of the defects of the port that "
        "the review found, with the measurement of the port before and after "
        "the repair",
    )
    arguments = parser.parse_args()
    if arguments.falsify:
        return falsify()
    if not arguments.run or not arguments.verdicts:
        raise SystemExit(
            "the run of the script needs the directory of the reports and the "
            "directory of the verdicts"
        )
    run = Path(arguments.run)
    verdicts = Path(arguments.verdicts)
    true_positives = []
    if arguments.true_positives:
        true_positives = json.loads(read(Path(arguments.true_positives)))
    review = triage(verdicts, arguments.triage_release)
    # The review judged the clusters of the tree of the release BEFORE the
    # round; the true positives of the round are the defects it found, and
    # their number is not the number of the clusters it judged TRUE: the
    # measurement of the port that followed the review found one more.
    review["true_positive_clusters"] = review["by_verdict"]["TRUE"]
    review["true_positives"] = len(true_positives)
    review["true_positives_found_after_the_review"] = (
        len(true_positives) - review["by_verdict"]["TRUE"]
    )
    release = arguments.release
    if not release:
        release = read(ROOT / "moon.mod").split('version = "')[1].split('"')[0]
    measurements = {
        "release": release,
        "tools": {
            "riantr/moonbit_static_analysis": static_analysis(run),
            "riantr/LunaFlow": lunaflow(run, arguments.lunaflow_version),
            "riantr/LunaShield": lunashield(run),
            "riantr/LunaSanitizer": lunasanitizer(run),
        },
        "triage": review,
        "true_positives": true_positives,
    }
    if arguments.local_lunaflow and arguments.local_lunaflow_base:
        fixes = tool_side_fixes(
            Path(arguments.local_lunaflow), Path(arguments.local_lunaflow_base)
        )
        if arguments.published_lunaflow and arguments.published_version:
            fixes["published"] = published_scan(
                Path(arguments.published_lunaflow),
                arguments.published_version,
                arguments.published_tree,
            )
        if arguments.published_lunaflow_before and arguments.published_version_before:
            fixes["published_before"] = published_scan(
                Path(arguments.published_lunaflow_before),
                arguments.published_version_before,
                arguments.published_tree_before,
            )
        if arguments.merged_lunaflow and arguments.merged_base:
            fixes["merged"] = merged_scan(
                Path(arguments.merged_lunaflow),
                arguments.merged_base,
                int(arguments.merged_tests or 0),
                arguments.merged_tree,
            )
        measurements["tool_side_fixes"] = {"riantr/LunaFlow": fixes}
    if arguments.guard_run:
        measurements["guard_round"] = guard_round(
            Path(arguments.guard_run), arguments.guard_tree
        )
    if arguments.lunaflow_round:
        if not arguments.lunaflow_triage:
            raise SystemExit(
                "the round of the dynamic analyzer needs the summary of its "
                "review: --lunaflow-triage"
            )
        measurements["lunaflow_round"] = lunaflow_round(
            Path(arguments.lunaflow_round),
            arguments.lunaflow_round_tree,
            arguments.lunaflow_round_version,
            Path(arguments.lunaflow_triage),
        )
    with io.open(ARTEFACT, "w", encoding="utf-8", newline="\n") as handle:
        handle.write(json.dumps(measurements, indent=1, sort_keys=True))
        handle.write("\n")
    print(json.dumps(measurements, indent=1, sort_keys=True))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
