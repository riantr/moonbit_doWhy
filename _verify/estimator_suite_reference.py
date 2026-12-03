"""Runs the upstream on the rows of the estimator test suite of the port.

The script runs the upstream `dowhy` on the very rows the port works on, for
the cases of the upstream estimator test files:

  * the propensity score matching estimator, the propensity score weighting
    estimator, the propensity score stratification estimator and the doubly
    robust estimator, with one and with two common causes, and with the two
    identifiers the upstream uses for them: the backdoor criterion and the
    complete adjustment criterion.
  * the doubly robust estimator with an instrument and with a binary outcome,
    which are the two other configurations of its upstream test file.

The rows of the port are replicated by `_verify/port_linear_dataset.py`, so the
upstream runs on the same rows and the two numbers can be compared directly.
The upstream package cannot be imported as it is, because its `__init__` pulls
in `causallearn`, so the modules are read straight from their files with the
loader of `upstream_gcm.py`.

The script runs the table of the configurations on the rows of **two** seeds:

  * the seed of the estimator test suite of the port, which is the seed the
    suite takes, because the upstream stays inside the tolerances of its own
    test files on those rows,
  * the seed the suite does not take, on which the draw decides three of the
    eighteen cases of the suite: the upstream is outside its own tolerance
    there as well, so the two sides cannot be compared on those rows.

The script asserts both verdicts, so a run of it that disagrees with the
README is a run that fails.  The published form of the four numbers it
measures is in the constants below: the README states them, the checker of the
published counts reads them from this file, and every run of this script
compares them with the measurement of the run.

Usage:
    python _verify/estimator_suite_reference.py
"""

from __future__ import annotations

import os
import sys
from dataclasses import dataclass

import pandas as pd

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

from port_linear_dataset import binary_treatment_dataset  # noqa: E402
from upstream_gcm import load  # noqa: E402

# The modules of the upstream, in the order they have to be loaded in.
load("dowhy.utils.ordered_set")
load("dowhy.utils.api")
load("dowhy.utils.encoding")
load("dowhy.utils.graph_operations")
load("dowhy.graph")
load("dowhy.causal_identifier.adjustment_set")
load("dowhy.causal_identifier.identified_estimand")
load("dowhy.causal_identifier.efficient_backdoor")
auto_identifier = load("dowhy.causal_identifier.auto_identifier")
load("dowhy.causal_identifier")
load("dowhy.causal_estimator")
load("dowhy.causal_estimators.regression_estimator")
load("dowhy.causal_estimators.linear_regression_estimator")
load("dowhy.causal_estimators.propensity_score_estimator")
load("dowhy.causal_estimators.propensity_score_matching_estimator")
load("dowhy.causal_estimators.propensity_score_weighting_estimator")
load("dowhy.causal_estimators.propensity_score_stratification_estimator")
load("dowhy.causal_estimators.doubly_robust_estimator")

EstimandType = auto_identifier.EstimandType
identify_effect_auto = auto_identifier.identify_effect_auto
build_graph_from_str = sys.modules["dowhy.graph"].build_graph_from_str

PropensityScoreMatchingEstimator = sys.modules[
    "dowhy.causal_estimators.propensity_score_matching_estimator"
].PropensityScoreMatchingEstimator
PropensityScoreWeightingEstimator = sys.modules[
    "dowhy.causal_estimators.propensity_score_weighting_estimator"
].PropensityScoreWeightingEstimator
PropensityScoreStratificationEstimator = sys.modules[
    "dowhy.causal_estimators.propensity_score_stratification_estimator"
].PropensityScoreStratificationEstimator
DoublyRobustEstimator = sys.modules[
    "dowhy.causal_estimators.doubly_robust_estimator"
].DoublyRobustEstimator

# The number of rows of the upstream test suite.
NUM_ROWS = 100000

# The seed of the generator of the port, the seed of the estimator test
# suite of the port.
SEED = 44

# The seed the estimator test suite of the port does not take.
OTHER_SEED = 42

# The published form of the numbers this script measures.  The README states
# them, the checker of the published counts reads them from this file, and
# every run of this script compares them with the measurement of the run.
PUBLISHED_SUITE_SEED = "44"
PUBLISHED_OTHER_SEED = "42"
PUBLISHED_CASES = "18"
PUBLISHED_CASES_OUTSIDE = "3"


@dataclass(frozen=True)
class Case:
    """One configuration of the upstream estimator test files."""

    key: str
    estimator: type
    identifier: str
    common_causes: int
    tolerance: float
    instruments: int = 0
    binary_outcome: bool = False
    in_the_suite: bool = True

    @property
    def name(self) -> str:
        """The name of the configuration, with the data set it runs on."""
        parts = [self.key]
        if self.instruments:
            parts.append("with an instrument")
        if self.binary_outcome:
            parts.append("with a binary outcome")
        parts.append(
            "with %d common cause%s"
            % (self.common_causes, "" if self.common_causes == 1 else "s")
        )
        return " ".join(parts)

    @property
    def identity(self) -> tuple[str, int, bool, int]:
        """What tells two configurations of the table apart."""
        return (self.key, self.instruments, self.binary_outcome, self.common_causes)


def cases_of_the_upstream() -> list[Case]:
    """The configurations of the upstream estimator test files.

    Eighteen of them are the cases of the estimator test suite of the port.
    The two others are the configurations of the doubly robust estimator with
    the complete adjustment criterion and a continuous outcome, which the
    upstream test file holds next to the one with a binary outcome and which
    the port does not mirror: the port keeps the binary outcome of the
    upstream test file.
    """
    table: list[Case] = []
    for causes in (1, 2):
        table.extend(
            [
                Case(
                    "psm backdoor",
                    PropensityScoreMatchingEstimator,
                    "backdoor",
                    causes,
                    0.3,
                ),
                Case(
                    "psw backdoor",
                    PropensityScoreWeightingEstimator,
                    "backdoor",
                    causes,
                    0.4,
                ),
                Case(
                    "pss backdoor",
                    PropensityScoreStratificationEstimator,
                    "backdoor",
                    causes,
                    0.1,
                ),
                Case(
                    "dr backdoor",
                    DoublyRobustEstimator,
                    "backdoor",
                    causes,
                    0.1,
                ),
                Case(
                    "psm general_adjustment",
                    PropensityScoreMatchingEstimator,
                    "general_adjustment",
                    causes,
                    0.3,
                ),
                Case(
                    "psw general_adjustment",
                    PropensityScoreWeightingEstimator,
                    "general_adjustment",
                    causes,
                    0.4,
                ),
                Case(
                    "pss general_adjustment",
                    PropensityScoreStratificationEstimator,
                    "general_adjustment",
                    causes,
                    0.1,
                ),
                Case(
                    "dr general_adjustment",
                    DoublyRobustEstimator,
                    "general_adjustment",
                    causes,
                    0.1,
                    in_the_suite=False,
                ),
                Case(
                    "dr backdoor",
                    DoublyRobustEstimator,
                    "backdoor",
                    causes,
                    0.1,
                    instruments=1,
                ),
                Case(
                    "dr general_adjustment",
                    DoublyRobustEstimator,
                    "general_adjustment",
                    causes,
                    0.2,
                    binary_outcome=True,
                ),
            ]
        )
    return table


# The cases the draw decides on the rows of the other seed.  The upstream is
# outside the tolerance of its own test file on those rows as well, so the
# two sides are not comparable there.
CASES_OUTSIDE_ON_THE_OTHER_SEED = (
    ("psw backdoor", 0, False, 2),
    ("psw general_adjustment", 0, False, 2),
    ("dr general_adjustment", 0, True, 2),
)


def estimate_of(
    data: dict,
    estimator_class: type,
    identifier_method: str,
) -> float:
    """The estimate of the upstream estimator on the rows of the port."""
    frame = pd.DataFrame(
        {name: data["columns"][name] for name in data["column_order"]},
    )
    graph = build_graph_from_str(data["gml_graph"])
    estimand = identify_effect_auto(
        graph,
        observed_nodes=list(frame.columns),
        action_nodes=data["treatment_names"],
        outcome_nodes=[data["outcome_name"]],
        estimand_type=EstimandType.NONPARAMETRIC_ATE,
    )
    estimand.set_identifier_method(identifier_method)
    estimator = estimator_class(identified_estimand=estimand)
    estimator.fit(frame, effect_modifier_names=[])
    estimate = estimator.estimate_effect(
        frame,
        control_value=0,
        treatment_value=1,
        target_units="ate",
    )
    return float(estimate.value)


def run_case(case: Case, seed: int) -> tuple[float, float, bool]:
    """The estimate of the upstream on the rows of the given seed.

    The result holds the estimate of the upstream, the true average treatment
    effect of the rows and whether the estimate is inside the tolerance of
    the upstream test file.
    """
    data = binary_treatment_dataset(
        seed,
        NUM_ROWS,
        case.common_causes,
        num_instruments=case.instruments,
        outcome_is_binary=case.binary_outcome,
    )
    value = estimate_of(data, case.estimator, case.identifier)
    truth = data["ate"]
    share = abs(value - truth) / abs(truth)
    return value, truth, share < case.tolerance


def report(seed: int) -> list[Case]:
    """The report of the table on the rows of the given seed.

    The result holds the cases that are outside the tolerance of the upstream
    test file on those rows.
    """
    print()
    print("=" * 72)
    print("the rows of the seed %d" % seed)
    print("=" * 72)
    outside: list[Case] = []
    for case in cases_of_the_upstream():
        value, truth, inside = run_case(case, seed)
        if not inside:
            outside.append(case)
        print(
            "  %-52s value=%-20r truth=%-20r %s"
            % (
                case.name,
                value,
                truth,
                "ok" if inside else "OVER",
            )
        )
    return outside


def main() -> int:
    table = cases_of_the_upstream()
    in_the_suite = [case for case in table if case.in_the_suite]
    print("the cases of the table: %d" % len(table))
    print("the cases of the estimator test suite: %d" % len(in_the_suite))

    failures: list[str] = []

    outside = report(SEED)
    if outside:
        failures.append(
            "the upstream is outside its tolerance on the rows of the seed %d "
            "in %d case(s): %s"
            % (
                SEED,
                len(outside),
                ", ".join(case.name for case in outside),
            )
        )

    outside = report(OTHER_SEED)
    measured = tuple(case.identity for case in outside)
    if measured != CASES_OUTSIDE_ON_THE_OTHER_SEED:
        failures.append(
            "the cases outside the tolerance on the rows of the seed %d are %s "
            "and the published ones are %s"
            % (
                OTHER_SEED,
                ", ".join(case.name for case in outside) or "none",
                ", ".join(
                    "%s with %d common cause%s" % (pair[0], pair[3], "" if pair[3] == 1 else "s")
                    for pair in CASES_OUTSIDE_ON_THE_OTHER_SEED
                ),
            )
        )

    published = {
        "the seed of the estimator test suite": (PUBLISHED_SUITE_SEED, str(SEED)),
        "the seed the suite does not take": (PUBLISHED_OTHER_SEED, str(OTHER_SEED)),
        "the cases of the estimator test suite": (PUBLISHED_CASES, str(len(in_the_suite))),
        "the cases outside the tolerance on the other seed": (
            PUBLISHED_CASES_OUTSIDE,
            str(len(CASES_OUTSIDE_ON_THE_OTHER_SEED)),
        ),
    }
    print()
    for name, (stated, measured_value) in published.items():
        if stated != measured_value:
            failures.append(
                "the published form of %s is %s and the measurement is %s"
                % (name, stated, measured_value)
            )
        else:
            print("  %-52s %s" % (name, stated))

    if failures:
        print()
        print("--- %d failure(s)" % len(failures))
        for failure in failures:
            print("   ", failure)
        return 1
    print()
    print("every case of the suite is inside the tolerance of the upstream "
          "on the rows of the seed %d" % SEED)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
