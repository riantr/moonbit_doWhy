"""The measurements of the port that the README publishes.

The number of the test cases and the output of the example are the numbers the
toolchain itself produces. The gate writes the output of `moon test` and of
`moon run src/examples` into a log, and this script reads the two logs and
holds what it found in `_verify/port_measurements.json`. The checker of the
published counts reads that file, and the CI of the repository compares it
with the run of the runner, so that the file cannot drift away from the
package it describes.

The counts of the cases and the adjustment set of the example are compared
as they are. The three numbers of the example are compared with a relative
tolerance: the estimate is a least squares fit and a quantile, and the last
digits of a logarithm depend on the backend that computes them, so the run of
another host can be one unit in the last place away from the run that wrote
the artefact.

Usage:
    python _verify/collect_port_measurements.py --logs <dir> --write
    python _verify/collect_port_measurements.py --logs <dir>
    python _verify/collect_port_measurements.py --logs <dir> --falsify
"""

from __future__ import annotations

import argparse
import copy
import json
import re
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
ROOT = HERE.parent
ARTEFACT = HERE / "port_measurements.json"

# The targets the package runs on, in the order of the manifest.
TARGETS = ("native", "wasm", "wasm-gc", "js")

# The relative distance within which two numbers are the same number for the
# purpose of the check.  It is far above the noise of the last digits of a
# logarithm and far below any change of the estimate itself.
RELATIVE_TOLERANCE = 1e-9

# The line the toolchain prints when it counts the cases of a target.
TOTAL = re.compile(r"Total tests:\s*(\d+),\s*passed:\s*(\d+),\s*failed:\s*(\d+)")

# The lines of the output of the example.
EXAMPLE = re.compile(r"^(adjustment set|ATE|95% CI):\s*(.+)$", re.MULTILINE)


def read_a_log(path: Path) -> str:
    """The text of a log.

    The runner of the CI writes the log with the shell of the runner, which
    writes UTF-8, and the gate of the machine writes it with the shell of
    Windows, which writes UTF-16 with a byte order mark. The mark of the
    file tells the two apart.
    """
    raw = path.read_bytes()
    if raw.startswith(b"\xff\xfe"):
        return raw.decode("utf-16", errors="replace")
    if raw.startswith(b"\xef\xbb\xbf"):
        return raw.decode("utf-8-sig", errors="replace")
    return raw.decode("utf-8", errors="replace")


def read_the_logs(directory: Path) -> dict:
    """The measurements of the logs of the run of the toolchain."""
    measured: dict = {"targets": {}}
    for target in TARGETS:
        path = directory / f"test-{target}.log"
        if not path.exists():
            raise SystemExit(f"the log of the target {target} is missing: {path}")
        text = read_a_log(path)
        found = TOTAL.findall(text)
        if not found:
            raise SystemExit(f"the log of the target {target} counts no case")
        total, passed, failed = found[-1]
        if failed != "0":
            raise SystemExit(f"the target {target} failed {failed} case(s)")
        measured["targets"][target] = {
            "total": int(total),
            "passed": int(passed),
            "failed": int(failed),
        }
    example = directory / "example.log"
    if not example.exists():
        raise SystemExit(f"the log of the example is missing: {example}")
    lines = {
        name: value.strip()
        for name, value in EXAMPLE.findall(read_a_log(example))
    }
    for name in ("adjustment set", "ATE", "95% CI"):
        if name not in lines:
            raise SystemExit(f"the log of the example holds no {name}")
    limits = re.findall(r"[-0-9.eE+]+", lines["95% CI"])
    if len(limits) != 2:
        raise SystemExit(f"the interval of the example holds {len(limits)} limits")
    measured["example"] = {
        "adjustment_set": lines["adjustment set"],
        "ate": float(lines["ATE"]),
        "confidence_interval_lower": float(limits[0]),
        "confidence_interval_upper": float(limits[1]),
    }
    return measured


def close(first: float, second: float) -> bool:
    """Whether two numbers are the same number for the purpose of the check."""
    if first == second:
        return True
    scale = max(abs(first), abs(second))
    return abs(first - second) <= RELATIVE_TOLERANCE * scale


def the_differences(stored: dict, measured: dict) -> list[str]:
    """The ways the artefact and the run of the toolchain differ.

    The counts of the cases and the adjustment set are compared as they are:
    the first are integers and the second is a text.  The three numbers of
    the example are compared with a relative tolerance, because the last
    digits of the estimate depend on the backend that computes them.
    """
    differences: list[str] = []
    for target in TARGETS:
        want = (stored.get("targets") or {}).get(target)
        have = measured["targets"][target]
        if want != have:
            differences.append(
                "the target %s: the artefact %s, the run %s" % (target, want, have)
            )
    want_example = stored.get("example") or {}
    have_example = measured["example"]
    if want_example.get("adjustment_set") != have_example["adjustment_set"]:
        differences.append(
            "the adjustment set of the example: the artefact %s, the run %s"
            % (want_example.get("adjustment_set"), have_example["adjustment_set"])
        )
    for name in ("ate", "confidence_interval_lower", "confidence_interval_upper"):
        want = want_example.get(name)
        have = have_example[name]
        if want is None or not close(float(want), have):
            differences.append(
                "the %s of the example: the artefact %s, the run %s"
                % (name, want, have)
            )
    return differences


def force_a_difference(measured: dict) -> dict:
    """A run that differs from the artefact.

    The falsifying mode needs a run that the check has to refuse: the count of
    the cases of one target is one case short, and the estimate of the example
    moved by a millionth, which is far above the tolerance.
    """
    forced = copy.deepcopy(measured)
    forced["targets"]["native"]["total"] += 1
    forced["example"]["ate"] = forced["example"]["ate"] * (1 + 1e-6)
    return forced


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument(
        "--logs",
        default=str(ROOT),
        help="the directory that holds the logs of the run of the toolchain",
    )
    parser.add_argument(
        "--write",
        action="store_true",
        help="write the artefact instead of comparing the run with it",
    )
    parser.add_argument(
        "--falsify",
        action="store_true",
        help="require the check to refuse a run that differs from the artefact, "
        "to show that it goes red",
    )
    arguments = parser.parse_args()

    measured = read_the_logs(Path(arguments.logs))

    if arguments.write:
        ARTEFACT.write_text(
            json.dumps(measured, indent=2, sort_keys=True) + "\n",
            encoding="utf-8",
            newline="\n",
        )
        print(f"the measurements of the port are written to {ARTEFACT}")
        return 0

    if not ARTEFACT.exists():
        raise SystemExit(f"the artefact of the measurements is missing: {ARTEFACT}")
    stored = json.loads(ARTEFACT.read_text(encoding="utf-8"))

    if arguments.falsify:
        differences = the_differences(stored, force_a_difference(measured))
        if not differences:
            # The check did not go red, so the mode cannot prove anything.
            print("the check does not refuse a run that differs from the artefact")
            return 2
        print("the check refuses a run that differs from the artefact:")
        for difference in differences:
            print("   ", difference)
        return 1

    differences = the_differences(stored, measured)
    if differences:
        print("the artefact of the measurements and the run of the toolchain differ:")
        for difference in differences:
            print("   ", difference)
        return 1
    print("the measurements of the artefact are the ones of the run")
    return 0


if __name__ == "__main__":
    sys.exit(main())
