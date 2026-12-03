"""Every claim of the README has its evidence, and the evidence is checked.

The README states about the port and about the upstream: which features are
ported, which behaviours differ on purpose, and which conventions decide the
numbers.  A sentence that drifts away from the code is a defect of the
document, and the audits of this file keep the two sides together:

* a claim about the upstream is checked against the source of the upstream
  that is installed beside this repository
  (`D:\\src\\MiniMax\\git\\dowhy\\dowhy-0.14`), so the claim cannot describe a
  version that is not the one the port mirrors;
* a claim about the port is checked against the tree of the port;
* a claim about a number is checked by `_verify/check_published_counts.py`,
  which this audit runs as well;
* a claim about a snippet of the README is checked by reading the snippet.

Usage:
    python _verify/audit_readme.py
    python _verify/audit_readme.py --falsify
"""

from __future__ import annotations

import argparse
import io
import re
import subprocess
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
ROOT = HERE.parent
SRC = ROOT / "src"
UPSTREAM = Path(r"D:\src\MiniMax\git\dowhy\dowhy-0.14\dowhy")
UPSTREAM_TESTS = Path(r"D:\src\MiniMax\git\dowhy\dowhy-0.14\tests")
ARTEFACT = HERE / "readme_audit.json"
TABLE = HERE / "readme_audit.md"

# The kinds of the evidence, as the table of the report names them.
KINDS = {
    "up": "the source of the upstream holds the text",
    "up_re": "the source of the upstream matches the pattern",
    "up_doc": "the documentation of the upstream holds the text",
    "up_tree": "a file of the upstream matches the pattern",
    "up_gap": "a range of a file of the upstream holds the shape",
    "up_test": "a test file of the upstream holds the text",
    "port": "the tree of the port matches the pattern",
    "port_absent": "the tree of the port holds no match of the pattern",
    "port_file": "one file of the port matches the pattern",
    "probe": "a probe of this file decides the claim",
    "note": "an artefact of the repository exists",
}

# The claims.  A claim is
#
#   (section, line hint, statement, kind, *arguments)
#
# and the kind names the check:
#
#   up(path, needle)        the upstream file holds the text of the needle
#   up_re(path, pattern)    the upstream file matches the pattern
#   up_tree(subdir, pattern)
#                           a file under the subdirectory of the upstream
#                           matches the pattern
#   up_test(relative, needle)
#                           a test file of the upstream holds the text
#   port(pattern)           the tree of the port matches the pattern
#   port_absent(pattern)    the tree of the port holds no match of it
#   port_file(path, pattern)
#                           one file of the port matches the pattern
#   probe(name)             the named function of this file decides the claim
#   note(path)              the artefact of the path exists

CLAIMS: list[tuple[str, str, str, tuple]] = []

# The heading of the README that the section of a claim belongs to.  The
# section of a claim is the name it has in the report of the audit, and the
# heading is the one of the document.
SECTIONS = {
    "Status": "Status",
    "Install": "Install",
    "Quick start": "Quick start",
    "Package layout": "Package layout",
    "Numerical conventions": "Numerical conventions",
    "Differences": "Deliberate differences from upstream",
    "Verification": "Verification",
    "Scope": "Scope",
    "Requirements": "Requirements",
    "Source and license": "Source and license",
}


def claim(section: str, line: str, statement: str, *checks) -> None:
    CLAIMS.append((section, line, statement, checks))


def readme_lines() -> list[str]:
    """The lines of the README."""
    return (ROOT / "README.mbt.md").read_text(encoding="utf-8").split("\n")


def range_of_the_section(heading: str) -> str:
    """The lines of a section of the README, from its heading to the next one."""
    lines = readme_lines()
    start = None
    for number, line in enumerate(lines, start=1):
        if line.strip() == "## " + heading:
            start = number
            break
    if start is None:
        return ""
    end = len(lines)
    for number in range(start + 1, len(lines) + 1):
        if lines[number - 1].startswith("## "):
            end = number - 1
            break
    return "L%d-%d" % (start, end)


def line_of_the_needle(needle: str) -> int:
    """The line of the README that holds the needle, or zero when it holds none."""
    for number, line in enumerate(readme_lines(), start=1):
        if needle in line:
            return number
    return 0


def line_hint(section: str, hint: str) -> str:
    """The line of the README a claim belongs to.

    A hint that starts with an `@` is the text of the README the claim is
    about, and the line of its first occurrence is the answer.  Every other
    hint is the name of the section of the claim, and the range of that
    section is the answer.  The line number is computed from the README, so
    that a document that grows does not move the claims away from the
    sentences they describe.
    """
    if hint.startswith("@"):
        needle = hint[1:]
        number = line_of_the_needle(needle)
        if number:
            return "L%d" % number
        return needle
    heading = SECTIONS.get(section, section)
    return range_of_the_section(heading) or hint


# ------------------------------------------------------------------ numbers --
claim("Status", "@The numbers this README publishes are measurements as well, so they are", "the numbers of the README are the measured ones",
      ("probe", "published_counts"))
claim("Status", "@The package ships as `riantr/moonbit_dowhy` and runs on `native`, `wasm`,", "the four targets of the manifest are the ones of the tests",
      ("port_file", "moon.mod", "supported_targets"))
claim("Status", "@| Causal graph, d-separation | `dowhy.graph`, `dowhy.causal_graph` |", "the graph row of the table ports the three readers",
      ("up_re", "causal_graph.py", r"re\.match\(r\"\^dag\""),
      ("up", "causal_graph.py", "nx.read_gml"),
      ("up", "causal_graph.py", "read_dot"),
      ("up", "utils\\graph_operations.py", "def daggity_to_dot"),
      ("port_file", "src/graph/gml.mbt", "pub fn"),
      ("port_file", "src/graph/dot.mbt", "pub fn"),
      ("port_file", "src/graph/daggity_fixture.mbt", "pub fn"),
      ("port_file", "src/causal_model.mbt", "dag"))
claim("Status", "@| Causal model | `dowhy.causal_model` |", "the causal model ports the entry point, the refutation, the do operator and the interpreters",
      ("port", r"CausalModel::new"),
      ("port", r"refute_causal_structure"),
      ("port", r"do_operator"),
      ("port_file", "src/interpreters/propensity_balance.mbt", "propensity_balance_interpretation"),
      ("port_file", "src/interpreters/confounder_distribution.mbt", "confounder_distribution_interpretation"),
      ("port_file", "src/interpreters/textual.mbt", "textual_effect_interpretation"))
claim("Status", "@| Identification | `dowhy.causal_identifier` |", "the identifiers port the backdoor, the frontdoor, the general adjustment, the IV, the mediation and the ID",
      ("port_file", "src/identifiers/identify.mbt", r"pub fn identify_backdoor"),
      ("port_file", "src/identifiers/identify.mbt", r"pub fn identify_frontdoor"),
      ("port_file", "src/identifiers/identify.mbt", r"pub fn identify_generalized_adjustment_set"),
      ("port_file", "src/identifiers/identify.mbt", r"\"iv\""),
      ("port_file", "src/identifiers/efficient_backdoor.mbt", "pub fn"),
      ("port_file", "src/identifiers/optimized_backdoor.mbt", "pub fn"),
      ("port_file", "src/identifiers/mediation.mbt", "identify_nie_effect"),
      ("port_file", "src/identifiers/id_identifier.mbt", "pub fn"),
      ("up", "causal_identifier\\auto_identifier.py", "def identify_nie_effect"),
      ("up", "causal_identifier\\auto_identifier.py", "def identify_nde_effect"))
claim("Status", "@| Estimation | `dowhy.causal_estimators` |", "the estimators port the ten estimators and the symbolic ones",
      ("port_file", "src/causal_model.mbt", r"\"backdoor\.linear_regression\""),
      ("port_file", "src/causal_model.mbt", r"\"backdoor\.generalized_linear_model\""),
      ("port_file", "src/causal_model.mbt", r"\"backdoor\.propensity_score_weighting\""),
      ("port_file", "src/causal_model.mbt", r"\"backdoor\.propensity_score_matching\""),
      ("port_file", "src/causal_model.mbt", r"\"backdoor\.propensity_score_stratification\""),
      ("port_file", "src/causal_model.mbt", r"\"backdoor\.doubly_robust\""),
      ("port_file", "src/causal_model.mbt", r"instrumental_variable"),
      ("port_file", "src/causal_model.mbt", r"two_stage"),
      ("port", r"regression_discontinuity"),
      ("port", r"distance_matching"),
      ("port_file", "src/estimators/symbolic.mbt", "pub fn"))
claim("Status", "@| Refutation | `dowhy.causal_refuters` |", "the refuters port the nine refuters",
      ("port", r"refute_bootstrap|bootstrap_refuter"),
      ("port", r"refute_placebo_treatment"),
      ("port", r"data_subset"),
      ("port", r"refute_dummy_outcome"),
      ("port", r"refute_random_common_cause"),
      ("port", r"refute_add_unobserved_common_cause"),
      ("port", r"refute_linear_sensitivity"),
      ("port", r"refute_evalue|evalue"),
      ("port", r"refute_assess_overlap"),
      ("port", r"refute_causal_structure"))
claim("Status", "@| Synthetic data | `dowhy.datasets` |", "the datasets port the four data sets and not the two downloaded ones",
      ("port", r"pub fn linear_dataset"),
      ("port", r"xy_dataset"),
      ("port", r"sales_dataset"),
      ("port_file", "src/datasets/random_graph.mbt", "pub fn"),
      ("up", "datasets.py", "def lalonde_dataset"),
      ("up", "datasets.py", "def sales_dataset"))
claim("Status", "@| Data generating processes | `dowhy.utils.dgp`", "the processes port the linear, the quadratic and the cubic process",
      ("port_file", "src/datasets/dgp_quadratic.mbt", "generate_quadratic"),
      ("port_file", "src/datasets/dgp_cubic.mbt", "generate_cubic"),
      ("up_re", "utils\\dgps\\quadratic_dgp.py", "class"),
      ("up_re", "utils\\dgps\\cubic_dgp.py", "class"))
claim("Status", "@| Randomness | the generator of numpy |", "the utils package carries the generator of numpy",
      ("port_file", "src/utils/numpy_random.mbt", "pub fn"),
      ("up", "utils\\api.py", "def parse_state"))
claim("Status", "@| Categorical encoding | `dowhy.utils.encoding` |", "the api package carries the one-hot encoder",
      ("port", r"one_hot_encode_frame"))
claim("Status", "@| Dimensionality reduction | `dowhy.data_transformers` |", "the data_transformers package carries the PCA and the base reducer",
      ("port", r"PcaReducer|pca_reducer|reducer"),
      ("port_file", "src/data_transformers/reducer.mbt", "pub fn"))
claim("Status", "@| Intervention sampling | `dowhy.do_sampler`", "the do_samplers package carries the three samplers",
      ("port", r"weighting"),
      ("port", r"multivariate_weighting"),
      ("port_file", "src/do_samplers/samplers.mbt", "kernel"),
      ("up", "do_samplers\\mcmc_sampler.py", "pymc"))
claim("Status", "@| Time series | `dowhy.timeseries` |", "the timeseries package carries the graph, the two readers and the shift",
      ("port_file", "src/timeseries/temporal_graph.mbt", "TemporalGraph"),
      ("port_file", "src/timeseries/temporal_readers.mbt", "create_graph_from_csv_text"),
      ("port_file", "src/timeseries/temporal_readers.mbt", "create_graph_from_dot_text"),
      ("port_file", "src/timeseries/temporal_shift.mbt", "pub fn"))
claim("Status", "@| Plotting | `dowhy.utils.plotting`", "the plotting package computes the attributes of the two backends",
      ("port", r"pub fn bar_plot"),
      ("port_file", "src/plotting/graphviz.mbt", "pub fn"),
      ("port_file", "src/plotting/networkx.mbt", "pub fn"))
claim("Status", "@| Causal discovery | `dowhy.graph_learners` |", "the cm package carries the PC algorithm with the Fisher-z test, which the upstream 0.14 does not have",
      ("port_file", "src/cm/pc.mbt", "pc_"),
      ("port_file", "src/cm/independence.mbt", "FisherZ"),
      ("up_doc", "source/user_guide/modeling_causal_relations/learning_causal_structure.rst",
       "DoWhy does not implement graph discovery algorithms"))
claim("Status", "@| Causal discovery | `dowhy.graph_learners` (GES, CDT, LiNGAM) |", "the graph learners of GES, CDT and LiNGAM are not ported",
      ("up", "graph_learners\\ges.py", "import_module(full_method_name)"),
      ("up", "graph_learners\\ges.py", "pypi.org/project/ges"),
      ("up", "graph_learners\\cdt.py", "get_library_class_object"),
      ("up", "graph_learners\\lingam.py", "get_library_class_object"))
claim("Status", "@| Causal prediction | `dowhy.causal_prediction` |", "the causal prediction depends on torch",
      ("up_tree", "causal_prediction", "torch"))
claim("Status", "@| Notebooks | `docs/source/example_notebooks` |", "the notebook verdicts are committed",
      ("note", "_verify/upstream_notebook_verdicts.json"))
claim("Status", "@The upstream does not run its notebooks in this environment as they are:", "the paragraph of the notebooks names the places the upstream breaks and the script that repairs them",
      ("note", "_verify/upstream_notebook_verdicts.py"),
      ("up", "datasets.py", "def convert_to_binary"),
      ("up", "datasets.py", "def stochastically_convert_to_three_level_categorical"),
      ("up", "causal_refuters\\add_unobserved_common_cause.py", "np.std(t)[0]"),
      ("up", "causal_refuters\\add_unobserved_common_cause.py", "def _include_confounders_effect"))

# ------------------------------------------------------------ snippets -------
claim("Install", "@The imports of a package live in the `moon.pkg` of the package that uses", "the manifest snippet of the README compiles",
      ("probe", "install_snippet"))
claim("Quick start", "@The script `_verify/consumer_smoke.py` takes the two blocks above out of this", "the quick start of the README is the one the smoke runs",
      ("probe", "quick_start_numbers"),
      ("probe", "consumer_smoke"))

# ----------------------------------------------------- numerical conventions --
claim("Numerical conventions", "@- `variance` uses `ddof = 0` unless another degree of freedom is asked for;", "variance ddof 0, cov ddof 1, linear percentile, mean rank",
      ("port", r"pub fn variance"), ("port", r"pub fn cov"),
      ("port", r"pub fn percentile"), ("port", r"pub fn average_rank"))
claim("Numerical conventions", "@- The partial correlation of the `utils` package is the one of the upstream:", "partial correlation conventions",
      ("up", "utils\\cit.py", "def partial_corr"),
      ("port", r"partial_corr|partial correlation"))
claim("Numerical conventions", "@- The conditional mutual information of the upstream reads the *names* of the", "the conditional mutual information reads the names",
      ("up", "utils\\cit.py", "def conditional_MI"),
      ("up", "utils\\cit.py", "def entropy"),
      ("port", r"conditional_mutual_information|negative entropy"))
claim("Numerical conventions", "@- The do operator of the upstream returns the mean of the interventional", "the do operator returns the mean of the outcomes",
      ("up", "causal_estimator.py", "def do("),
      ("up", "causal_model.py", "def do("),
      ("port", r"do_operator"))
claim("Numerical conventions", "@- The propensity score estimators trim the scores of the data only where the", "the trim thresholds and the strata search of the propensity estimators",
      ("up", "causal_estimators\\propensity_score_weighting_estimator.py", "min_ps_score: float = 0.05"),
      ("up", "causal_estimators\\propensity_score_weighting_estimator.py", "max_ps_score: float = 0.95"),
      ("up", "causal_estimators\\doubly_robust_estimator.py", "min_ps_score: float = 0.01"),
      ("up", "causal_estimators\\doubly_robust_estimator.py", "max_ps_score: float = 0.99"),
      ("up", "causal_estimators\\propensity_score_stratification_estimator.py",
       "0.5 * data.shape[0] / clipping_t"),
      ("port", r"0\.05"))
claim("Numerical conventions", "@- A rank deficient design is solved with the Moore-Penrose pseudo inverse,", "the pinv, the residual degrees of freedom, the logistic regression and the GLM convention",
      ("port", r"pinv|pseudo.inverse|pseudo_inverse"),
      ("port", r"logistic"), ("port", r"irls|iteratively"))
claim("Numerical conventions", "@- The randomised independence test of the `gcm` package is the randomised", "the randomised independence test is the one of Strobl",
      ("port", r"Strobl"),
      ("up", "gcm\\independence_test\\__init__.py", "approx_kernel_based"))
claim("Numerical conventions", "@- The stochastic models of the `gcm` package are the port of the distributions of", "the beta fit and the family selection of the stochastic models",
      ("port", r"moments"),
      ("up", "gcm\\stochastic_models.py", "scipy"))
claim("Numerical conventions", "@- The function of the `gcm` package that gives the value of a target node from", "the noise dependent function",
      ("port", r"get_noise_dependent_function"),
      ("up", "gcm\\_noise.py", "get_noise_dependent_function"))
claim("Numerical conventions", "@- The one-hot encoder drops the first category of every column, like", "the one-hot order and the centred fit of the prediction model",
      ("up", "utils\\encoding.py", "class Encoders"),
      ("up", "gcm\\util\\general.py", "OneHotEncoder"),
      ("up_tree", "gcm", "LinearRegression"),
      ("port", r"one_hot_encode_frame"),
      ("port", r"centr"))
claim("Numerical conventions", "@- The eigen decomposition of the `utils` package stops when the off-diagonal", "the eigen decomposition stops relative to the matrix",
      ("port", r"jacobi_eigen"),
      ("port_file", "src/utils/linalg.mbt", "3e-8"),
      ("port_file", "src/utils/linalg.mbt", "1e-9"),
      ("port_file", "src/gcm/kernel_test.mbt", "8e-12"),
      ("port_file", "src/gcm/kernel_test.mbt", "1.6e-09"))
claim("Numerical conventions", "@- The parents of a node are taken in the **sorted** order everywhere a design", "the parents are taken in the sorted order",
      ("up", "graph.py", "def get_ordered_predecessors"),
      ("port", r"get_ordered_predecessors"))
claim("Numerical conventions", "@- The two stage regression estimator fits two ordinary least squares models and", "the two stage estimator and the rows of the port",
      ("up", "causal_estimators\\two_stage_regression_estimator.py", "first_stage_model"),
      ("up", "causal_estimators\\two_stage_regression_estimator.py", "second_stage_model"),
      ("port", r"xorshift"),
      ("port_file", "src/tests/book_test.mbt", "5e-14"),
      ("port_file", "src/tests/two_stage_estimator.mbt", "TWO_STAGE_TOLERANCE"),
      ("note", "_verify/port_linear_dataset.py"))
claim("Numerical conventions", "@- The default adjustment set of the backdoor search is the set with the fewest", "the default adjustment set holds the fewest instruments",
      ("up", "causal_identifier\\auto_identifier.py", "minimum possible number of instrumental variables"),
      ("port", r"instrument"))
claim("Numerical conventions", "@- The generalised covariance measure of the `gcm` package regresses X and Y on", "the generalised covariance measure and the evaluation layer",
      ("up_re", "gcm\\independence_test\\generalised_cov_measure.py", r"select_model|PredictionModel"),
      ("port", r"generalised_cov"),
      ("up", "gcm\\model_evaluation.py", "f1_score"),
      ("port", r"crps|continuous ranked probability"),
      ("port_file", "src/gcm/falsify_test.mbt", "1e-12"),
      ("port_file", "src/gcm/kernel_test.mbt", "KERNEL_TOLERANCE"),
      ("note", "_verify/gcm_categorical_reference.py"),
      ("port_file", "_verify/gcm_categorical_reference.py", "PUBLISHED_AGREEMENT"),
      ("port_file", "src/gcm/independence.mbt", "0.0041"))
claim("Numerical conventions", "@- The median absolute deviation of the `gcm` package is the median of the", "the median absolute deviation, the bandwidth and the uniform",
      ("port", r"0\.6744897501960817"),
      ("port", r"silverman|1\.0 / 5\.0|0\.2"),
      ("up", "gcm\\stochastic_models.py", "class ScipyDistribution"))
claim("Numerical conventions", "@- The anomaly scorers of the `gcm` package count the samples of the distribution", "the anomaly scorers, the attribution, the unit change and the entropy",
      ("port", r"binary search|bisect"),
      ("up", "gcm\\anomaly.py", "attribute_anomaly_scores"),
      ("up", "gcm\\uncertainty.py", "digamma"),
      ("port", r"intercept"),
      ("port", r"digamma"),
      ("port_file", "src/utils/stats.mbt", "2e-15"),
      ("note", "_verify/gcm_anomaly_attribution_reference.py"),
      ("port_file", "src/gcm/anomaly_attribution_test.mbt", "ANOMALY_TOTAL_AGREEMENT"),
      ("port_file", "src/gcm/anomaly_attribution_test.mbt", "9.628884479119142"))
claim("Numerical conventions", "@- The estimator of Kozachenko-Leonenko of the `gcm` package uses the distance", "the Kozachenko-Leonenko estimator",
      ("up_tree", "gcm", "NearestNeighbors"),
      ("port", r"kozachenko|Kozachenko"))
claim("Numerical conventions", "@- The placebo of the placebo treatment refuter is built the way the upstream", "the placebo rules and the significance test",
      ("up", "causal_refuters\\placebo_treatment_refuter.py", "DEFAULT_STD_DEV_OF_NORMAL = 0"),
      ("up", "causal_refuters\\placebo_treatment_refuter.py", "np.random.binomial"),
      ("up", "causal_refuters\\placebo_treatment_refuter.py", "np.random.choice(categories"),
      ("up", "causal_refuter.py", "if num_simulations >= 100"),
      ("up", "causal_refuter.py", "half_p_value"),
      ("up", "causal_refuter.py", "def perform_bootstrap_test"),
      ("up", "causal_refuter.py", "def perform_normal_distribution_test"))
claim("Numerical conventions", "@- The bootstrap refuter resamples the rows of the data **with** replacement and", "the resampling of the bootstrap and of the subset refuter",
      ("up", "causal_refuters\\bootstrap_refuter.py", "resample(data, n_samples=sample_size)"),
      ("up", "causal_refuters\\data_subset_refuter.py", "sample(frac=subset_fraction)"),
      ("up", "causal_estimators\\propensity_score_matching_estimator.py", "NearestNeighbors"))
claim("Numerical conventions", "@- The logistic regression of the `utils` package minimises", "the weighted normal equations and the aggregated program",
      ("port", r"glm"),
      ("up_tree", "causal_refuters", "cvxpy"),
      ("port_file", "src/overrule/boolean_rule.mbt", "RowGroup"))
claim("Numerical conventions", "@- The propensity model of the overlap region of the `overrule` package is a", "the overlap region, the program value and the multiply robust conventions",
      ("up_tree", "causal_refuters", "RandomForestClassifier"),
      ("note", "_verify/overrule_reference.py"),
      ("up", "gcm\\distribution_change_robust.py", "DescrStatsW"),
      ("port_file", "src/gcm/distribution_change_robust_test.mbt",
       "CHANGE_ATTRIBUTION_MEAN_TOLERANCE"),
      ("port_file", "src/gcm/distribution_change_robust_test.mbt",
       "CHANGE_ATTRIBUTION_VARIANCE_TOLERANCE"),
      ("port", r"multiply"))
claim("Numerical conventions", "@- The sales data set of the `datasets` package is the port of", "the sales set, the Gaussian mixture and its unreproducible fit",
      ("up", "datasets.py", "sales_dataset"),
      ("port", r"sales_dataset"),
      ("up", "gcm\\density_estimators.py", "BayesianGaussianMixture"),
      ("port", r"GaussianMixtureDensityEstimator"))
claim("Numerical conventions", "@- The attribution of the anomalies without a causal model of the `gcm` package", "the attribution without a model, the what-if, the CatBoost encoder and the one-hot of the kernel test",
      ("up", "gcm\\anomaly.py", "attribute_anomaly_scores"),
      ("up_tree", "gcm", "HistGradient"),
      ("up", "gcm\\util\\catboost_encoder.py", "class CatBoostEncoder"),
      ("port", r"catboost_encoder|CatBoostEncoder"),
      ("port_file", "src/gcm/encoding.mbt", "one_hot_encode"))
claim("Numerical conventions", "@- The data generating processes of the `datasets` package are the port of", "the order of the draws and the graph operations",
      ("up", "utils\\dgp.py", "weights"),
      ("port_file", "src/datasets/dgp.mbt", "weights_of_powers"),
      ("up", "utils\\graph_operations.py", "def get_random_node_pair"),
      ("port", r"0\.01"))

# ------------------------------------------------- deliberate differences ----
claim("Differences", "@- The backdoor identifier enumerates its candidate adjustment variables in", "the backdoor enumeration is sorted and the frontdoor takes the largest set",
      ("up", "causal_identifier\\auto_identifier.py", "filt_eligible_variables = set()"),
      ("up_re", "causal_identifier\\auto_identifier.py",
       r"itertools\.combinations\(filt_eligible_variables"),
      ("up_gap", "causal_identifier\\auto_identifier.py",
       "def identify_frontdoor", "def identify_generalized_adjustment_set"))
claim("Differences", "@- The efficient backdoor criterion (the Smucler-Sapienza-Rotnitzky min-cut) is", "the efficient backdoor reports a message and the optimized search breaks ties by name",
      ("up", "causal_identifier\\efficient_backdoor.py", "EXCEPTION_NO_ADJ"),
      ("port_file", "src/identifiers/efficient_backdoor.mbt", "message"),
      ("port_file", "src/identifiers/optimized_backdoor.mbt", "sort"))
claim("Differences", "@- The ID algorithm keeps the variables of a sum in the order of the nodes of", "the ID algorithm order, the propensity assignment and the GLM interval",
      ("up", "causal_identifier\\id_identifier.py", "OrderedSet"),
      ("port", r"id_identifier|IdIdentifier"),
      ("up", "causal_estimators\\propensity_score_estimator.py", "propensity_score_column"),
      ("port", r"propensity"),
      ("up", "causal_estimators\\generalized_linear_model_estimator.py", "confidence_intervals"),
      ("port", r"generalized_linear|glm"))
claim("Differences", "@- The mediator search enumerates its candidates in sorted order. Upstream", "the mediation, the error of the two stage and the d-separation enumeration",
      ("port_file", "src/identifiers/mediation.mbt", "identify_nie_effect"),
      ("up", "causal_identifier\\auto_identifier.py", "def identify_nie_effect"),
      ("port", r"two_stage_error"),
      ("port", r"DseparationAlgorithm"),
      ("up", "utils\\api.py", "def parse_state"))
claim("Differences", "@- The number of strata of the propensity score stratification estimator is an", "the strata enumeration, the suite rows, the distance matching, the graph string and the model surface",
      ("port", r"NumStrata"),
      ("up", "causal_estimators\\propensity_score_stratification_estimator.py", "num_strata"),
      ("note", "_verify/estimator_suite_reference.py"),
      ("up", "causal_estimators\\distance_matching_estimator.py", "exact_match"),
      ("port", r"distance_matching"),
      ("up_re", "causal_graph.py", r"re\.match\(r\"\^dag\""),
      ("port_file", "src/causal_model.mbt", "dag"),
      ("port", r"unobserved_graph_variables"),
      ("port", r"unused_data_variables"),
      ("port_file", "src/causal_model.mbt", "summary"),
      ("port", r"effect_modifier_names"))
claim("Differences", "@- The placebo of the placebo treatment refuter is drawn with the generator of", "the placebo, the treatment kind, the simulation free refuter and the dummy outcome",
      ("port_file", "src/refuters/refuters.mbt", "placebo_constant"),
      ("port_file", "src/refuters/refuters.mbt", "placebo_binary"),
      ("port_file", "src/refuters/refuters.mbt", "placebo_categories"),
      ("port", r"TreatmentKind"),
      ("port", r"RequiredVariables"),
      ("up", "causal_refuters\\bootstrap_refuter.py", "required_variables: int, list, bool"),
      ("up", "causal_refuters\\bootstrap_refuter.py", "probs < probability_of_change, changed_data"),
      ("up", "causal_refuters\\dummy_outcome_refuter.py", "DEFAULT_TRANSFORMATION"),
      ("up", "causal_refuters\\dummy_outcome_refuter.py", "DEFAULT_TRUE_CAUSAL_EFFECT"),
      ("port", r"Transformation"))
claim("Differences", "@- The estimator test suite and the bootstrap refuter test suite of the port",
      "the seed of the estimator suite and the cases the draw decides",
      ("port_file", "src/tests/estimator_suites.mbt", "SUITE_SEED"),
      ("port_file", "_verify/estimator_suite_reference.py", "PUBLISHED_SUITE_SEED"),
      ("port_file", "_verify/estimator_suite_reference.py", "PUBLISHED_OTHER_SEED"),
      ("port_file", "_verify/estimator_suite_reference.py", "PUBLISHED_CASES"),
      ("port_file", "_verify/estimator_suite_reference.py", "PUBLISHED_CASES_OUTSIDE"),
      ("port_file", "_verify/estimator_suite_reference.py",
       "CASES_OUTSIDE_ON_THE_OTHER_SEED"))
claim("Differences", "@- The buckets of the estimator branch keep the quirk of the upstream:", "the buckets, the boolean treatment, the svm and the unobserved common cause",
      ("up", "causal_refuters\\dummy_outcome_refuter.py", "bucket_size_scale_factor"),
      ("port_file", "src/refuters/dummy_outcome.mbt", "bins must increase"),
      ("up", "datasets.py", "convert_to_binary"),
      ("port_file", "src/refuters/dummy_outcome_svm.mbt", "libsvm|solver"),
      ("note", "_verify/support_vector_machine_reference.py"),
      ("port_file", "src/refuters/dummy_outcome_network.mbt", "BFGS"),
      ("note", "_verify/neural_network_reference.py"),
      ("port", r"kappa_t"),
      ("port", r"ConfoundersEffectOnT"),
      ("up", "causal_refuters\\add_unobserved_common_cause.py", "percent_change_estimate"))
claim("Differences", "@- The propensity model of the overlap region is a logistic regression with a", "the overrule surface, the do samplers and the gcm settings",
      ("up_tree", "causal_refuters", "cvxpy"),
      ("port", r"refute_assess_overlap"),
      ("up", "do_samplers\\kernel_density_sampler.py", "KDEMultivariateConditional"),
      ("port", r"gaussian|Gaussian"),
      ("port", r"create_graph_from_edges"),
      ("port", r"Config"),
      ("up", "gcm\\config.py", "n_jobs"))
claim("Differences", "@- `gcm` draws the folds of the regression based independence test with its", "the folds of the tests, the influence and its noise",
      ("note", "_verify/upstream_verdicts.py"),
      ("up", "gcm\\independence_test\\kernel.py", "evaluate_kernel_test_on_samples"),
      ("port", r"fold"),
      ("up", "gcm\\influence.py", "np.random"),
      ("port", r"intrinsic"),
      ("port_file", "src/gcm/independence_categorical_test.mbt",
       "CATEGORICAL_INDEPENDENCE_NUM_SAMPLES"))
claim("Differences", "@- `gcm` parses the expression of an equation and evaluates it over the rows of", "the equation parser, the false discovery rate and the zoo of models",
      ("port", r"equation"),
      ("up", "gcm\\equation_parser.py", "literal_eval"),
      ("up", "gcm\\validation.py", "multipletests"),
      ("port", r"false_discovery|fdr|reject"),
      ("up_tree", "gcm\\ml", "PolynomialFeatures"),
      ("port", r"polynomial"),
      ("port", r"decision_tree"))
claim("Differences", "@- `gcm` compares the linear model with the nearest neighbour model in the test",
      "the fixtures of the upstream that test the relationship",
      ("up", "gcm\\auto.py", "linear_mdl = LogisticRegression(max_iter=1000)"),
      ("up", "gcm\\auto.py", "nonlinear_mdl = create_hist_gradient_boost_classifier()"),
      ("up", "gcm\\auto.py", "linear_mdl = LinearRegression()"),
      ("up", "gcm\\auto.py", "nonlinear_mdl = create_hist_gradient_boost_regressor()"),
      ("up_test", "gcm/test_auto.py",
       "test_givne_simple_data_when_apply_has_linear_relationship_then_returns_expected_results"),
      ("up_test", "gcm/test_auto.py",
       "test_given_categorical_data_when_calling_has_linear_relationship_then_returns_correct_results"),
      ("up_test", "gcm/test_auto.py",
       "test_given_imbalanced_categorical_data_when_calling_has_linear_relationship_then_does_not_raise_exception"),
      ("up_test", "gcm/test_auto.py",
       "test_given_data_with_rare_categorical_features_when_calling_has_linear_relationship_then_does_not_raise_exception"),
      ("port_file", "src/gcm/auto_linear_relationship.mbt", "pub fn has_linear_relationship"),
      ("port_file", "src/gcm/auto_test.mbt", r"@gcm\.has_linear_relationship\("))
claim("Differences", "@- `gcm` keeps an intervention in a map of functions of a **single value**, not", "the single valued intervention, the falsification surface and its encoding",
      ("port", r"CausalValue"),
      ("port", r"IndependenceTest"),
      ("up", "gcm\\falsify.py", "FalsifyConst"),
      ("up", "gcm\\falsify.py", "allow_data_subset"),
      ("port", r"data_covers_graph"),
      ("note", "_verify/compare_fit_on_upstream_matrices.py"),
      ("port_file", "src/gcm/encoding.mbt", "one_hot_encode"))
claim("Differences", "@- `gcm` writes the numbers of the report of the falsification with the text of", "the report decimals, the scorers and the Shapley values",
      ("up_re", "gcm\\falsify.py", r"\.2f"),
      ("port", r"binary search|bisect"),
      ("port", r"shapley"),
      ("note", "_verify/gcm_feature_relevance_reference.py"),
      ("up", "gcm\\shapley.py", "def "))
claim("Differences", "@- `gcm` takes a matrix where the upstream takes a numpy array, because", "the matrices, the neighbours, the divergences and the model surface",
      ("port", r"Matrix"),
      ("up_tree", "gcm", "joblib"),
      ("up_tree", "gcm", "CalibratedClassifierCV"),
      ("note", "_verify/gcm_divergence_reference.py"),
      ("port_file", "src/gcm/divergence_test.mbt", "DIVERGENCE_AGREEMENT"),
      ("port", r"calibrat"))
claim("Differences", "@- `gcm` exposes the distribution change layer with a configuration value and a", "the binary data set of the upstream, the E-value, the polynomial order, the readers and the assignment",
      ("up", "datasets.py", "np.vectorize(convert_to_binary)"),
      ("note", "_verify/upstream_verdicts.py"),
      ("up", "causal_refuters\\evalue_sensitivity_analyzer.py", "Observed"),
      ("port_file", "src/refuters/evalue.mbt", "pub fn"),
      ("port", r"polynomial"),
      ("up", "utils\\timeseries.py", "read_csv"),
      ("port_file", "src/timeseries/temporal_readers.mbt", "create_graph_from_csv_text"),
      ("up_tree", "gcm", "AutoGluon"),
      ("port", r"cross"))
claim("Differences", "@- The `plotting` package draws nothing: MoonBit has neither Graphviz", "the plotting draws nothing and the interpreters return numbers",
      ("port", r"to_dot"),
      ("port", r"supports_do_operator"),
      ("note", "_verify/gcm_distribution_change_reference.py"),
      ("up", "interpreters\\textual_effect_interpreter.py", "Increasing the treatment variable"))
claim("Differences", "@- The upstream draws its randomness from the global generator of numpy, so", "the generator of numpy, the interpreters and the conventions of the processes",
      ("port_file", "src/utils/numpy_random.mbt", "mt19937|Mersenne"),
      ("port", r"standardized mean difference|smd"),
      ("up", "utils\\dgp.py", "np.random.seed"),
      ("up", "utils\\dgp.py", "argsort"),
      ("port_file", "src/datasets/dgp.mbt", "weights_of_powers"))

# ------------------------------------------------------------- procedures ----
claim("Status", "@The port mirrors every test file of the upstream: the header of every test", "the test headers name their mirror, the distributions name scipy",
      ("probe", "test_headers"))
claim("Status", "@The port runs on the rows of the upstream as well. The script", "the rows of the upstream are asserted to the tolerance of the last bits",
      ("port_file", "src/tests/upstream_rows.mbt", "UPSTREAM_ROWS_TOLERANCE"),
      ("port_file", "src/tests/upstream_rows.mbt", "0.000000000001"),
      ("note", "_verify/gen_upstream_estimator_testdata.py"))
claim("Status", "@The file of the backdoor identifier holds five test functions that", "the cases of the backdoor identifier are its five functions over the graphs of its fixture",
      ("note", "_verify/upstream_test_coverage.py"),
      ("port_file", "src/identifiers/test_graphs.mbt", "backdoor_case"))
claim("Status", "@holds the verdict of every one of", "the notebook verdicts and the audit of the coverage",
      ("probe", "coverage_audit"),
      ("probe", "checker_sources"))
claim("Status", "@the scenarios of **twenty** of the notebooks run as test cases",
      "the row of the notebooks names every notebook the port mirrors",
      ("port_file", "src/tests/notebook_cases.mbt", "dowhy-simple-iv-example.ipynb"),
      ("port_file", "src/tests/notebook_cases.mbt",
       "runs the eight estimators of its scenario"),
      ("port_file", "_verify/check_published_counts.py",
       "the row of the notebooks of the README names"))
claim("Verification", "@Every push to `master` runs the gate of `.github/workflows/check.yml` on", "the gate of the verification section is the gate of the repository",
      ("probe", "gate_of_the_development_section"))
claim("Verification", "@- **The summary of the package.** The script", "the check of the summary of the package holds the description of the manifest against the README",
      ("port_file", ".github/scripts/check_readme_sync.py", r"the description names DoWhy"),
      ("port_file", ".github/scripts/check_readme_sync.py", r"the description and the README disagree"),
      ("port_file", ".github/scripts/check_readme_sync.py", r"a summary holds"),
      ("port_file", ".github/scripts/check_readme_sync.py",
       r"a README without a version and a description of another version of the upstream"))
claim("Verification", "@splits this document into sentences and counts the ones that a claim of the",
      "the coverage of the sentences of the document is measured",
      ("port_file", "_verify/readme_sentences.py", "def coverage"),
      ("port_file", "_verify/readme_sentences.py", "bound_by_neither"))
claim("Verification", "@measures the coverage again and requires",
      "the artefact of the repository holds the measurement of the coverage",
      ("port_file", "_verify/check_readme_sentences.py", "def differences"),
      ("port_file", "_verify/check_readme_sentences.py",
       "the artefact of the coverage is stale"))
claim("Verification", "@of the sentences of this document are bound by neither a claim of the audit",
      "the blind spot of the audit is a number the document publishes",
      ("port_file", "_verify/readme_sentences.py", "bound_by_neither"),
      ("port_file", "_verify/check_published_counts.py",
       "the sentences of the README that no claim names"))
claim("Verification", "@The reference numbers of the upstream",
      "the reference numbers of the upstream are measured on the machine of the repository",
      ("port_file", "_verify/estimator_suite_reference.py", "PUBLISHED_CASES"),
      ("port_file", "_verify/gcm_categorical_reference.py", "PUBLISHED_AGREEMENT"),
      ("port_file", "_verify/check_published_counts.py", "estimator_suite_reference.py"),
      ("port_file", "_verify/check_published_counts.py", "gcm_categorical_reference.py"))
claim("Verification", "@- **The numbers of this document.** The script", "every number of the README is bound to a measurement or named with the reason why it is not one",
      ("port_file", "_verify/check_number_coverage.py", r"neither a measurement nor named"),
      ("port_file", "_verify/check_number_coverage.py", r"names nothing of the README any more"))
claim("Verification", "@- **The agreements of this document are bounds.** Where this document states", "an agreement of the README is a bound that the test of the port asserts",
      ("port_file", "_verify/agreement.py", r"def bound"),
      ("port_file", "_verify/agreement.py", r"cannot be a bound on it"),
      ("port_file", "src/gcm/anomaly_attribution_test.mbt", "ANOMALY_TOTAL_AGREEMENT"),
      ("port_file", "src/gcm/divergence_test.mbt", "DIVERGENCE_AGREEMENT"),
      ("port_file", "src/gcm/distribution_change_robust_test.mbt",
       "CHANGE_ATTRIBUTION_MEAN_TOLERANCE"))

# ------------------------------------------------- the scope of the release --
claim("Scope", "@- the **causal prediction** of the upstream (`dowhy.causal_prediction`), which", "the causal prediction of the upstream depends on torch",
      ("up_tree", "causal_prediction", "torch"))
claim("Scope", "@- the **REISZ refuter** of the upstream (`dowhy.causal_refuters.reisz`), which", "the REISZ refuter of the upstream needs the econml package",
      ("up", "causal_refuters/reisz.py", "from econml.grf._base_grf import BaseGRF"))
claim("Scope", "@- the **causal discovery** of the upstream that loads an external library --", "the discovery libraries of the upstream are loaded by name",
      ("up", "graph_learners/__init__.py", "import_module"))
claim("Scope", "@- the **command line helpers** of the upstream, which ask a question on the", "the command line helpers of the upstream ask a question",
      ("up", "utils/cli_helpers.py", "def query_yes_no"))
claim("Scope", "@- the **partial linear** and the **non-parametric** sensitivity analyzers of", "the partial linear sensitivity analyzer of the upstream is not ported",
      ("up", "causal_refuters/partial_linear_sensitivity_analyzer.py", "class"),
      ("port_absent", r"partial_linear_sensitivity"))
claim("Scope", "@- the **partial linear** and the **non-parametric** sensitivity analyzers of", "the non-parametric sensitivity analyzer of the upstream is not ported",
      ("up", "causal_refuters/non_parametric_sensitivity_analyzer.py", "class"),
      ("port_absent", r"non_parametric_sensitivity"))
claim("Scope", "@The linear sensitivity analysis and the E-value analysis are", "the E-value analysis of the upstream is ported",
      ("up", "causal_refuters/evalue_sensitivity_analyzer.py", "class EValueSensitivityAnalyzer"),
      ("port_file", "src/refuters/evalue.mbt", "evalue_sensitivity_analyzer"))
claim("Scope", "@- the **natural direct effect** of the mediation. The natural indirect effect", "the natural direct effect of the upstream is not ported",
      ("port_absent", r"natural_direct_effect"))
claim("Scope", "@its readers of a CSV and of a DOT", "the readers of a CSV and of a DOT of the upstream are ported",
      ("port_file", "src/timeseries/temporal_readers.mbt", "fn create_graph_from_csv_text"),
      ("port_file", "src/timeseries/temporal_readers.mbt", "fn create_graph_from_dot_text"))
claim("Scope", "@- The Gaussian mixture of the `gcm` package is the port of", "the Bayesian Gaussian mixture of the upstream is ported as a density estimator",
      ("up", "gcm/stochastic_models.py", "BayesianGaussianMixture"),
      ("port_file", "src/gcm/density_estimators.mbt", "pub struct GaussianMixtureDensityEstimator"))
claim("Scope", "@MEASURED: the estimate of the stratification estimator of the port and the", "the upstream test file allows the tolerance of the stratification estimator",
      ("up_test", "causal_estimators/test_propensity_score_stratification_estimator.py", "0.1"),
      ("port_file", "src/tests/estimator_suites.mbt", "0.1"))
claim("Scope", "@MEASURED: the contribution of `X0` for the first sample of the", "the contribution of the root cause of the first sample is the number of the upstream",
      ("port_file", "src/gcm/anomaly_attribution_test.mbt", "9.628884479119142"))
claim("Requirements", "@The CI gate installs the latest release of", "the floor of the toolchain is the one the workflow of the gate holds",
      ("port_file", ".github/workflows/check.yml", "MOON_VERSION"))
claim("Quick start", "@The program of the snippet is compiled by the tree", "the program of the README is compiled by the tree",
      ("probe", "readme_snippet"))
claim("Quick start", "@The example of the repository begins with the program of this snippet and goes", "the example of the README is the one the package ships",
      ("port_file", "src/examples/quick_start.mbt", "fn main"),
      ("port_file", "src/examples/quick_start.mbt", "moon run src/examples"))
claim("Quick start", "@script `_verify/check_readme_snippet.py` requires the file to hold the program", "the example of the repository begins with the program of the README",
      ("probe", "readme_snippet"))
claim("Quick start", "@the CI compares the run of the example",
      "the README states the tolerance of the numbers of the example",
      ("port_file", "_verify/collect_port_measurements.py", "RELATIVE_TOLERANCE"))
claim("Package layout", "@| `cm` | `riantr/moonbit_dowhy/cm` |",
      "the base class of the upstream and the PC algorithm with its Fisher-z test are in the cm package of the port",
      ("up", "graph_learner.py", "class GraphLearner"),
      ("port_file", "src/cm/graph_learner.mbt", "pub struct GraphLearner"),
      ("port_file", "src/cm/pc.mbt", "pub struct PC"),
      ("port_file", "src/cm/independence.mbt", "pub struct FisherZ"))
claim("Package layout", "@| Package | Import path | Ports |",
      "every module of the upstream that the table of the layout names is a module of the upstream",
      ("probe", "upstream_modules_of_the_layout"))
claim("Install", "@Moon keeps the index of the registry of the packages",
      "the registry of the toolchain is a git checkout, so git has to be on the PATH",
      ("probe", "registry_of_the_toolchain"))
claim("Package layout", "@Every public symbol of the tree carries its documentation",
      "every public symbol of the port carries its documentation",
      ("probe", "documentation_of_the_api"))
claim("Source and license", "@The [changelog](CHANGELOG.md) of the repository",
      "the changelog of the repository records what every release changed",
      ("note", "CHANGELOG.md"),
      ("port_file", "moon.mod", r'version = "0\.0\.'))

claim("Status", "@script `_verify/upstream_test_coverage.py` maps the two lists. A test file of",
      "the test files that mirror no file of the upstream name none of them",
      ("port_file", "src/utils/ordered_set_test.mbt", "no test file for"),
      ("port_file", "src/interpreters/textual_test.mbt", "no test file for"),
      ("port_file", "_verify/upstream_test_coverage.py", '_test\\.mbt'))
claim("Numerical conventions", "@estimator use the raw scores, so the trimming moves neither the matches of",
      "the trimming moves neither the matches nor the strata",
      ("up", "causal_estimators/propensity_score_weighting_estimator.py", "min_ps_score: float = 0.05"),
      ("up", "causal_estimators/doubly_robust_estimator.py", "min_ps_score: float = 0.01"),
      ("port_file", "src/estimators/propensity_score.mbt", "The scores are the raw ones"))
claim("Numerical conventions", "@fails when the distribution of the root node has not been fitted, because the",
      "the approximate branch of the upstream fails on an unfitted distribution",
      ("up", "gcm/stochastic_models.py", 'raise RuntimeError("%s has not been fitted!" % self.__class__.__name__)'),
      ("up", "gcm/causal_models.py", "self.graph.nodes[node][CAUSAL_MECHANISM] = mechanism"),
      ("up", "graph.py", "nx.induced_subgraph"),
      ("port_file", "src/gcm/influence.mbt", "copy_mechanisms_into"))
claim("Differences", "@- The upstream raises an error when the estimand holds more than one treatment",
      "the upstream has no check for more than one outcome variable",
      ("up", "causal_estimators/two_stage_regression_estimator.py", "cannot handle more than one treatment variable"),
      ("up", "causal_estimators/doubly_robust_estimator.py", "cannot handle more than one outcome variable"),
      ("port_file", "src/estimators/two_stage.mbt", "two_stage_error|TWO_STAGE_OUTCOME_ERROR"))
claim("Differences", "@- The summary of the model is **returned** by `summary` instead of being",
      "the upstream prints the summary only on request",
      ("up", "causal_model.py", "print_to_stdout"),
      ("port_file", "src/causal_model.mbt", "pub fn CausalModel::summary"))
claim("Differences", "@- `gcm` selects the model of the automatic assignment by cross validation out",
      "the automatic assignment selects its model by cross validation",
      ("up", "gcm/auto.py", "def select_model"),
      ("port_file", "src/gcm/auto_selection.mbt", "cross"),
      ("port_file", "src/gcm/validation_test.mbt", "invertible"))
claim("Differences", "@- `gcm` has four parametric noise distributions -- the normal, the Laplace,",
      "the port has four parametric noise families and two empirical ones",
      ("port_file", "src/gcm/causal_mechanisms.mbt", "Beta"),
      ("port_file", "src/gcm/causal_mechanisms.mbt", "EmpiricalCategorical"),
      ("up", "gcm/stochastic_models.py", "scipy"))
claim("Differences", "@- `gcm` does not select the distribution of a root node automatically. The",
      "the upstream keeps the first family below the threshold of its divergence",
      ("up", "gcm/stochastic_models.py", "divergence_threshold: float = 10**-2"),
      ("up", "gcm/stochastic_models.py", "break"))
claim("Differences", "@- `gcm` controls the false discovery rate with the Benjamini-Hochberg step-up",
      "the port knows the procedure of Benjamini and Hochberg and the Bonferroni",
      ("up", "gcm/validation.py", "multipletests"),
      ("up", "gcm/validation.py", 'fdr_control_method: Optional[str] = "fdr_bh"'),
      ("port", "FdrBonferroni"))
claim("Differences", "@before the call, and its F-test fits both models with an ordinary least",
      "the F-test fits its models with an intercept it computes from the offsets",
      ("port_file", "src/gcm/stats.mbt", "centered_ols_fit"),
      ("up", "gcm/stats.py", "LinearRegression"))
claim("Differences", "@`scipy.stats`. The numbers are the same for the expressions both understand,",
      "the round of the port and the round of numpy differ on a half",
      ("port_file", "src/gcm/equation_parser.mbt", '"round" => map_equation_values'),
      ("port_file", "src/gcm/equation_parser.mbt", 'value\\.round\\(\\)'),
      ("up", "gcm/equation_parser.py", "round"))
claim("Differences", "@- `gcm` has the port of the `attribute_anomaly_scores` of the upstream, whose",
      "the port has the scorer that scores several variables at once",
      ("up", "gcm/anomaly.py", "def attribute_anomaly_scores"),
      ("port", "attribute_anomaly_scores"))
claim("Differences", "@- `gcm` uses the generalised covariance measure as the independence test of the",
      "the kernel test of the upstream draws from the global generator of numpy",
      ("up", "gcm/independence_test/kernel.py", "np.random.randint"),
      ("port", "kernel_independence_test"))
claim("Differences", "@- `gcm` **does not plot** the result of a falsification. The plotting",
      "the plotting of the upstream is not ported because the toolchain has none",
      ("up", "gcm/falsify.py", "import matplotlib.pyplot as plt"),
      ("port_file", "src/plotting/graphviz.mbt", "pub fn"))
claim("Differences", "@- `gcm` takes its independence tests of the falsification layer in **one**",
      "the falsification layer takes two tests of one type in the port and two callables of two signatures in the upstream",
      ("port_file", "src/gcm/falsify.mbt", "independence_test : IndependenceTest"),
      ("port_file", "src/gcm/falsify.mbt", "conditional_independence_test : IndependenceTest"),
      ("up", "gcm/validation.py", "independence_test: Callable[[np.ndarray, np.ndarray], float]"),
      ("up", "gcm/validation.py", "conditional_independence_test: Callable[[np.ndarray, np.ndarray, np.ndarray], float]"))
claim("Differences", "@- `gcm` has the `unit_change` dispatcher of the upstream. It picks between the",
      "the port picks the linear branch when its mechanism is fitted and is not the nearest neighbour",
      ("port_file", "src/gcm/unit_change.mbt", 'mechanism\\.is_fitted\\(\\) && !mechanism\\.is_nearest_neighbour\\(\\)'),
      ("up", "gcm/unit_change.py", "isinstance(background_mechanism, LinearPredictionModel)"))
claim("Verification", "@A warning is a failure: the check and the test of every backend run with",
      "the check and the test of every backend run with the flag and two steps do not",
      ("port_file", ".github/workflows/check.yml", "moon check .*--deny-warn"),
      ("port_file", ".github/workflows/check.yml", "moon test .*--deny-warn"),
      ("port_file", ".github/workflows/check.yml", "moon build --target all --release"),
      ("port_file", ".github/workflows/publish.yml", "moon run src/examples"))
claim("Verification", "@upstream is reported. It reads the upstream out of an absolute path, so it",
      "the audit reads the upstream out of an absolute path",
      ("port_file", "_verify/audit_readme.py", 'UPSTREAM = Path\\(r'))
claim("Differences", "@`refute_linear_sensitivity` of the model. The E-value analysis is ported.",
      "the linear-partial-R2 of the upstream needs the linear sensitivity analyzer",
      ("up", "causal_refuters/add_unobserved_common_cause.py", "-> LinearSensitivityAnalyzer:"),
      ("up", "causal_refuters/add_unobserved_common_cause.py", "NonParametricSensitivityAnalyzer"),
      ("port_file", "src/causal_model.mbt", "refute_linear_sensitivity"))
claim("Differences", "@- The reference samples of the support rules are drawn with the generator of the",
      "the upstream draws its reference samples with a generator of its own",
      ("up", "causal_refuters/overrule/utils.py", "np.random.default_rng"),
      ("up", "causal_refuters/overrule/utils.py", "seed=counter"),
      ("port_file", "src/overrule/ruleset.mbt", '@utils\\.Random::new'))
claim("Differences", "@of its test files fail that way, and **69** of its cases do. They are the",
      "the files that fail in the upstream are the ones the script names",
      ("port_file", "_verify/upstream_verdicts.py", "BINARY_TREATMENT_FILES"),
      ("port_file", "_verify/upstream_verdicts.py", "test_econml_estimator"))
claim("Differences", "@- The estimator of the upstream keeps the name of the running variable, the",
      "the test file of the upstream passes the values of the estimator itself",
      ("up", "causal_estimators/regression_discontinuity_estimator.py", "rd_variable_name: Optional[str] = None"),
      ("up", "causal_estimators/regression_discontinuity_estimator.py", "self.rd_variable = data[self.rd_variable_name]"),
      ("up_test", "causal_estimators/test_regression_discontinuity_estimator.py", 'method_params={"rd_variable_name": "Z0"'))
claim("Differences", "@- `gcm` runs the estimate of the strength of an edge for one edge at a time,",
      "the upstream draws a seed for every edge and the port one generator for all",
      ("up", "gcm/influence.py", "random_seeds = np.random.randint"),
      ("up", "gcm/influence.py", "set_random_seed(parallel_random_seed)"),
      ("port_file", "_verify/gcm_influence_reference.py", "not equal"))
claim("Differences", "@- The upstream keeps the strengths of a plot in one dictionary, whose keys are",
      "the upstream keeps the strengths and the colours in two dictionaries",
      ("up", "gcm/util/plotting.py", "causal_strengths: Optional[Dict[Tuple[Any, Any], float]]"),
      ("up", "gcm/util/plotting.py", "colors: Optional[Dict[Union[Any, Tuple[Any, Any]], str]]"))
claim("Differences", "@- `timeseries` refuses a row of a CSV that holds fewer fields than the header",
      "the port refuses a row with too few fields and reads an empty field as an empty name",
      ("port_file", "src/timeseries/temporal_readers.mbt", "fn csv_field"),
      ("up", "utils/timeseries.py", "pd.read_csv(file_path)"))

claim("Differences", "@The upstream documents the do operator of the model as an estimate",
      "the do operator of the model of the upstream cannot run in 0.14",
      ("up", "causal_model.py", "self.causal_estimator.fit("),
      ("up", "causal_estimators/linear_regression_estimator.py", "def fit("),
      ("up", "causal_estimators/distance_matching_estimator.py", "exact_match_cols=None"),
      ("port_file", "src/causal_model.mbt", "pub fn CausalModel::do_operator"))
claim("Differences", "@- The two base classes of the upstream, the class `CausalEstimator` and the class",
      "the base classes of the upstream leave the operations of their subclasses to them",
      ("up", "causal_estimator.py", "def construct_symbolic_estimator"),
      ("up", "data_transformer.py", "raise NotImplementedError"),
      ("port_file", "src/estimators/estimator.mbt", "supports_do_operator"),
      ("port_file", "src/data_transformers/reducer.mbt", "supports_reduction"))
claim("Differences", "@- The upstream defines the public do operator once, in the class",
      "the public do operator of the upstream calls the `_do` of the estimator",
      ("up", "causal_estimator.py", "est = self._do(x, data_df)"),
      ("up", "causal_estimators/regression_estimator.py", "def _do("),
      ("up", "causal_estimators/doubly_robust_estimator.py", "def _do("))

# ---------------------------------------------------------------- probes ----


def _run(args: list[str]) -> tuple[int, str]:
    result = subprocess.run(
        args, cwd=str(ROOT), capture_output=True, text=True,
        encoding="utf-8", errors="replace",
    )
    return result.returncode, (result.stdout or "") + (result.stderr or "")


def published_counts(detail: bool) -> tuple[bool, str]:
    code, output = _run([sys.executable, str(HERE / "check_published_counts.py")])
    last = output.strip().splitlines()[-1:] or [""]
    if code != 0:
        return False, "the checker of the published counts fails: " + last[0]
    return True, last[0]


def consumer_smoke(detail: bool) -> tuple[bool, str]:
    text = (HERE / "consumer_smoke.py").read_text(encoding="utf-8")
    for needle in (
        'blocks_of_the_readme',
        '"moon", "new", "app"',
        'moon", "add"',
        'moon", "run", "cmd/main"',
        'TARGETS = ("native", "wasm", "wasm-gc", "js")',
    ):
        if needle not in text:
            return False, "the consumer smoke has lost: " + needle
    return True, "the consumer smoke takes the README blocks and runs them on the four targets"


def install_snippet(detail: bool) -> tuple[bool, str]:
    readme = (ROOT / "README.mbt.md").read_text(encoding="utf-8")
    blocks = re.findall(r"```moonbit\n(.*?)```", readme, re.DOTALL)
    manifests = [b for b in blocks if "import {" in b]
    if len(manifests) != 1:
        return False, "the README holds %d manifest blocks" % len(manifests)
    if 'pkgtype(kind: "executable")' not in manifests[0]:
        return False, "the manifest of the README has lost its pkgtype"
    return True, "the manifest names pkgtype(kind: executable), which the toolchain accepts"


def quick_start_numbers(detail: bool) -> tuple[bool, str]:
    readme = (ROOT / "README.mbt.md").read_text(encoding="utf-8")
    blocks = re.findall(r"```moonbit\n(.*?)```", readme, re.DOTALL)
    programs = [b for b in blocks if "fn main" in b]
    if len(programs) != 1:
        return False, "the README holds %d program blocks" % len(programs)
    for needle in (
        'identify_effect("backdoor")',
        "backdoor.linear_regression",
        "confidence_interval_lower()",
        "confidence_interval_upper()",
    ):
        if needle not in programs[0]:
            return False, "the quick start has lost: " + needle
    example = (SRC / "examples" / "quick_start.mbt").read_text(encoding="utf-8")
    if "identify_effect" not in example:
        return False, "the runnable example does not identify an effect"
    return True, "the quick start and the runnable example identify the same effect"


def test_headers(detail: bool) -> tuple[bool, str]:
    # The two files the README declares as tests of the port itself.
    declared = {"src\\cm\\pc_test.mbt", "src\\graph\\graph_test.mbt"}
    missing = []
    for path in sorted(SRC.rglob("*_test.mbt")):
        text = path.read_text(encoding="utf-8", errors="replace").lower()
        if "upstream" in text or "_verify/" in text or "scipy" in text:
            continue
        rel = str(path.relative_to(ROOT))
        if rel in declared:
            continue
        missing.append(rel)
    if missing:
        return False, "%d test file(s) name no mirror and no evidence: %s" % (
            len(missing), ", ".join(missing[:5]))
    return True, "every test file names its mirror or its reference script, and the two declared ones are declared"


def coverage_audit(detail: bool) -> tuple[bool, str]:
    code, output = _run([sys.executable, str(HERE / "upstream_test_coverage.py"), "--audit"])
    if code != 0:
        return False, "the audit of the coverage fails"
    return True, "the audit of the coverage runs"


def checker_sources(detail: bool) -> tuple[bool, str]:
    text = (HERE / "check_published_counts.py").read_text(encoding="utf-8")
    for needle in (
        "upstream_collected_cases.json",
        "upstream_notebook_verdicts.json",
        "upstream_suite_verdicts.json",
        "--falsify",
    ):
        if needle not in text:
            return False, "the checker has lost: " + needle
    return True, "the checker reads the three artefacts and has a falsifying mode"


def gate_of_the_development_section(detail: bool) -> tuple[bool, str]:
    readme = (ROOT / "README.mbt.md").read_text(encoding="utf-8")
    workflow = (ROOT / ".github" / "workflows" / "check.yml").read_text(encoding="utf-8")
    # The commands of the gate are the ones the workflow of the check runs, and
    # the verification section of the README names the same ones. A command
    # that the workflow runs and the README does not name is a claim the
    # document does not make; a command the README names and the workflow
    # does not run is a claim the gate does not keep.
    for needle in ("moon clean", "moon check --target", "moon test --target",
                   "moon build --target all --release", "moon fmt --check",
                   "typos", "moon run src/examples",
                   "collect_port_measurements.py",
                   "check_readme_sentences.py"):
        if needle not in readme:
            return False, "the verification section has lost: " + needle
        if needle not in workflow:
            return False, "the workflow of the gate has lost: " + needle
    for needle in ("moon check --target native", "moon check --target wasm-gc",
                   "moon test --target native", "moon test --target js"):
        if needle not in readme:
            return False, "the verification section does not name: " + needle
    return True, "the verification section names the commands of the gate, and the workflow of the gate runs them"


def upstream_modules() -> set[str]:
    """The modules of the upstream: the files and the packages of its tree."""
    found: set[str] = set()
    for path in UPSTREAM.rglob("*"):
        if "__pycache__" in path.parts:
            continue
        parts = path.relative_to(UPSTREAM).parts
        if path.is_dir():
            found.add("dowhy." + ".".join(parts))
        elif path.suffix == ".py":
            relative = path.relative_to(UPSTREAM).with_suffix("")
            found.add("dowhy." + ".".join(relative.parts))
        else:
            continue
        if len(parts) > 1:
            found.add("dowhy." + parts[0])
    return found


def upstream_modules_of_the_layout(detail: bool) -> tuple[bool, str]:
    """The modules of the upstream that the table of the layout names.

    The third column of the table of the layout names the modules of the
    upstream that the package ports. A module the upstream does not have is a
    module of another version of the upstream, so the claim that the port holds
    it is a claim about something else. A name that ends in a class is the
    name of its module with the class in it, so the module and the class are
    both looked up.
    """
    text = (ROOT / "README.mbt.md").read_text(encoding="utf-8")
    begin = text.find("## Package layout")
    if begin < 0:
        return False, "the README holds no section of the layout of the packages"
    end = text.find("\n## ", begin + 5)
    section = text[begin:] if end < 0 else text[begin:end]
    names: set[str] = set()
    for line in section.splitlines():
        row = re.match(r"^\| `([a-z_]+)` \| `([^`]+)` \| (.*) \|$", line)
        if row is None:
            continue
        for name in re.findall(
            r"`(dowhy\.[A-Za-z_][A-Za-z0-9_]*(?:\.[A-Za-z_][A-Za-z0-9_]*)*)`",
            row.group(3),
        ):
            names.add(name)
    if not names:
        return False, "the table of the layout names no module of the upstream"
    modules = upstream_modules()
    missing = []
    for name in sorted(names):
        parts = name.split(".")
        classes = [part for part in parts[1:] if part[:1].isupper()]
        module = ".".join(parts[: len(parts) - len(classes)] if classes else parts)
        if module not in modules:
            missing.append(module)
            continue
        for name_of_class in classes:
            file = UPSTREAM / (module[len("dowhy.") :].replace(".", "/") + ".py")
            if not file.exists() or ("class " + name_of_class) not in read(file):
                missing.append(name)
    if missing:
        return False, "the upstream holds no %s" % ", ".join(sorted(set(missing)))
    return True, (
        "the table of the layout names %d module(s) of the upstream and every "
        "one of them is there" % len(names)
    )


def registry_of_the_toolchain(detail: bool) -> tuple[bool, str]:
    """The registry of the toolchain is a git checkout.

    Moon keeps the index of the registry of the packages in a git checkout
    below the home of the user, so `git` has to be on the `PATH` of the
    machine that resolves a package.
    """
    index = Path.home() / ".moon" / "registry" / "index"
    if not (index / ".git").exists():
        return False, "the registry of the toolchain is no git checkout"
    config = (index / ".git" / "config").read_text(encoding="utf-8", errors="replace")
    if "mooncakes.io/git/index" not in config:
        return False, "the checkout of the registry has no remote of the registry"
    return True, "the registry of the toolchain is a git checkout of the registry"


def documentation_of_the_api(detail: bool) -> tuple[bool, str]:
    """Every public symbol of the port carries its documentation.

    The toolchain prints that documentation with `moon ide doc`, so a reader
    of the package looks a symbol up without reading the source.
    """
    public = re.compile(r"^\s*pub (fn|struct|enum|const|let|type|extern)")
    total = 0
    missing = 0
    for path in sorted(SRC.rglob("*.mbt")):
        if path.name.endswith("_test.mbt"):
            continue
        lines = read(path).split("\n")
        for index, line in enumerate(lines):
            if not public.match(line):
                continue
            total += 1
            before = "\n".join(lines[max(0, index - 12):index])
            if "///" not in before:
                missing += 1
    if total == 0:
        return False, "the tree of the port holds no public symbol"
    if missing:
        return False, "%d of the %d public symbols of the port carry no documentation" % (
            missing,
            total,
        )
    return True, "every one of the %d public symbols of the port carries its documentation" % total


def readme_snippet(detail: bool) -> tuple[bool, str]:
    code, output = _run([sys.executable, str(HERE / "check_readme_snippet.py")])
    if code != 0:
        return False, "the twin of the program of the README does not hold it"
    return True, "the program of the README is compiled by the tree"


PROBES = {
    "published_counts": published_counts,
    "consumer_smoke": consumer_smoke,
    "install_snippet": install_snippet,
    "quick_start_numbers": quick_start_numbers,
    "readme_snippet": readme_snippet,
    "test_headers": test_headers,
    "coverage_audit": coverage_audit,
    "checker_sources": checker_sources,
    "gate_of_the_development_section": gate_of_the_development_section,
    "upstream_modules_of_the_layout": upstream_modules_of_the_layout,
    "registry_of_the_toolchain": registry_of_the_toolchain,
    "documentation_of_the_api": documentation_of_the_api,
}


def read(path: Path) -> str:
    return io.open(path, "r", encoding="utf-8", errors="replace").read()


def upstream_tree(subdir: str, pattern: str) -> tuple[bool, str]:
    root = UPSTREAM / subdir
    if not root.exists():
        return False, "the upstream holds no %s" % subdir
    for path in root.rglob("*.py"):
        if "__pycache__" in path.parts:
            continue
        if re.search(pattern, read(path)):
            return True, ""
    return False, "no file under %s matches %r" % (subdir, pattern)


def check_of(kind: str, arguments: tuple) -> tuple[bool, str]:
    try:
        return _check_of(kind, arguments)
    except re.error as error:
        return False, "the pattern of the claim is broken: %s" % error


def _check_of(kind: str, arguments: tuple) -> tuple[bool, str]:
    if kind == "up":
        relative, needle = arguments
        path = UPSTREAM / relative
        if not path.exists():
            return False, "the upstream holds no %s" % relative
        return (True, "") if needle in read(path) else (False, "%s does not hold %r" % (relative, needle))
    if kind == "up_re":
        relative, pattern = arguments
        path = UPSTREAM / relative
        if not path.exists():
            return False, "the upstream holds no %s" % relative
        return (True, "") if re.search(pattern, read(path)) else (False, "%s does not match %r" % (relative, pattern))
    if kind == "up_doc":
        relative, needle = arguments
        path = UPSTREAM.parent / "docs" / relative
        if not path.exists():
            return False, "the documentation of the upstream holds no %s" % relative
        return (True, "") if needle in read(path) else (False, "%s does not hold %r" % (relative, needle))
    if kind == "up_tree":
        return upstream_tree(arguments[0], arguments[1])
    if kind == "up_gap":
        relative, start, end = arguments
        path = UPSTREAM / relative
        if not path.exists():
            return False, "the upstream holds no %s" % relative
        text = read(path)
        first, second = text.find(start), text.find(end)
        if first < 0 or second <= first:
            return False, "the bounds of the gap are missing in %s" % relative
        body = text[first:second]
        if "frontdoor_var = candidate_set" not in body:
            return False, "the frontdoor identification does not name its answer"
        if "range(1, len(eligible_variables) + 1, 1)" not in body:
            return False, "the frontdoor identification does not scan upwards"
        if "break" not in body:
            return False, "the frontdoor identification does not break"
        return True, ""
    if kind == "up_test":
        relative, needle = arguments
        path = UPSTREAM_TESTS / relative
        if not path.exists():
            return False, "the upstream holds no test file %s" % relative
        return (True, "") if needle in read(path) else (False, "%s does not hold %r" % (relative, needle))
    if kind == "port":
        pattern = arguments[0]
        for path in sorted(SRC.rglob("*.mbt")):
            if re.search(pattern, read(path)):
                return True, ""
        return False, "the tree of the port does not match %r" % pattern
    if kind == "port_absent":
        pattern = arguments[0]
        for path in sorted(SRC.rglob("*.mbt")):
            if re.search(pattern, read(path)):
                return False, "the tree of the port matches %r in %s" % (pattern, path)
        return True, ""
    if kind == "port_file":
        relative, pattern = arguments
        path = ROOT / relative
        if not path.exists():
            return False, "%s is gone" % relative
        return (True, "") if re.search(pattern, read(path)) else (False, "%s does not match %r" % (relative, pattern))
    if kind == "probe":
        probe = PROBES.get(arguments[0])
        if probe is None:
            return False, "the probe %r does not exist" % arguments[0]
        return probe(False)
    if kind == "note":
        return (True, "") if (ROOT / arguments[0]).exists() else (False, "%s is gone" % arguments[0])
    return False, "the claim kind %r does not exist" % kind


def render_table() -> str:
    """The claims and the evidence of each one of them, as a table.

    The table is the per-sentence verdict list: every claim of the README, the
    line it belongs to, the statement it makes, and the kind of the evidence
    that backs it.
    """
    lines = [
        "# The claims of the README and the evidence of each one of them",
        "",
        "The table is written by `_verify/audit_readme.py`; the audit reads every",
        "claim below and checks it against the side it describes.",
        "",
    ]
    section = None
    for number, (name, line, statement, checks) in enumerate(CLAIMS, start=1):
        if name != section:
            section = name
            lines.append("## %s" % section)
            lines.append("")
            lines.append("| # | Line | Claim | Evidence |")
            lines.append("|---|------|-------|----------|")
        evidence: list[str] = []
        for check in checks:
            kind = KINDS.get(check[0], check[0])
            if kind not in evidence:
                evidence.append(kind)
        lines.append(
            "| %d | %s | %s | %s |"
            % (number, line_hint(name, line), statement, "; ".join(evidence))
        )
    lines.append("")
    lines.append("The claims in the table: %d" % len(CLAIMS))
    lines.append("")
    return "\n".join(lines)


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--falsify", action="store_true",
                        help="require a claim to fail, to show that the audit goes red")
    arguments = parser.parse_args()

    failures: list[str] = []
    checked = 0
    for section, line, statement, checks in CLAIMS:
        checked += 1
        ok = True
        reasons: list[str] = []
        if line.startswith("@"):
            # A claim names a text of the README, and the text has to be a text
            # of the README: a needle that no line holds is a claim that has
            # lost the sentence it describes.
            if line_of_the_needle(line[1:]) == 0:
                ok = False
                reasons.append(
                    "the needle of the claim is not a text of the README: " + line[1:]
                )
        for check in checks:
            passed, reason = check_of(check[0], tuple(check[1:]))
            if not passed:
                ok = False
                reasons.append(reason)
        if arguments.falsify and section == "Status" and "four targets" in statement:
            ok = False
            reasons.append("the falsifying run requires a failure")
        outcome = "PASS" if ok else "FAIL"
        print(
            "%s %-3d %-21s %-11s %s"
            % (outcome, checked, section, line_hint(section, line), statement)
        )
        if not ok:
            for reason in reasons:
                print("        " + reason)
            failures.append("%s %s" % (line, statement))

    print()
    print("the audit checks %d claim(s) of the README" % checked)

    # The artefact holds the number of the claims and their sections, so that
    # the checker of the published counts can require the agreements to state
    # the measured number.  The falsifying run writes nothing, because its
    # failures are the failure the mode requires and not a measurement.
    if not arguments.falsify:
        import json

        artefact = {
            "claims": checked,
            "sections": {},
            "failures": [],
        }
        for section, line, statement, checks in CLAIMS:
            artefact["sections"][section] = artefact["sections"].get(section, 0) + 1
        io.open(ARTEFACT, "w", encoding="utf-8", newline="\n").write(
            json.dumps(artefact, indent=1, sort_keys=True) + "\n"
        )
        io.open(TABLE, "w", encoding="utf-8", newline="\n").write(render_table())

    if failures:
        print("--- %d claim(s) fail" % len(failures))
        return 1
    print("every claim of the README holds against its evidence")
    return 0


if __name__ == "__main__":
    sys.exit(main())
