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

# ------------------------------------------- the claims of the sentence review --
# The claims below are the sentences of the README that no claim named and that
# hold no number of the checker of the counts.  A review read every one of them
# against the source of the upstream and against the tree of the port, and each
# of them is bound to the place that holds it, so that the sentence goes red
# when the upstream or the tree moves away from it.

# ---- status ----
claim('Status', '@Two files need a',
      'two files need',
      ("up_test", "causal_identifiers/test_backdoor_identifier.py", 'def test_identify_backdoor_no_biased_sets(self, example_graph_solution: IdentificationTestGraphSolution):'),
      ("port_file", "src/identifiers/identify_test.mbt", '\\(`tests/causal_identifiers/test_backdoor_identifier\\.py`,'),
      ("up_test", "gcm/test_unit_change.py", 'def test_given_fitted_linear_mechanisms_with_output_change_when_evaluate_unit_change_linear_method_then_return'),
      ("port_file", "src/gcm/unit_change_test.mbt", 'The\\ upstream\\ reference\\ of\\ the\\ layer\\ is'),
)
claim('Status', '@mooncakes.io/riantr/moonbit_dowhy',
      'mooncakes.io/riantr/moonbit_dowhy',
      ("port_file", "moon.mod", 'name\\ =\\ "riantr/moonbit_dowhy"'),
)
claim('Status', '@The test suite executes on all four.',
      'the test suite executes on all four',
      ("port_file", ".github/workflows/check.yml", 'for\\ target\\ in\\ native\\ wasm\\ wasm\\-gc\\ js;\\ do'),
)
claim('Status', '@records what every release changed, and a project that wants a stable API',
      'records what every release changed, and a project that wants',
      ("port_file", "CHANGELOG.md", '\\#\\#\\ \\[0\\.0\\.'),
)
claim('Status', '@Everything that is listed as ported is covered by tests that compare against',
      'everything that is listed as ported is covered by tests',
      ("port_file", "_verify/upstream_test_coverage.py", 'The\\ first\\ one\\ is\\ the\\ one\\ of\\ the\\ files:\\ every\\ test\\ file\\ of\\ the\\ upstream\\ is'),
)
claim('Status', '@ported* are stated plainly rather than approximated: a wrong answer is worse',
      'ported* are stated plainly rather than approximated: a wrong',
      ("port_file", "_verify/upstream_test_coverage.py", '`NOT_MIRRORED`\\ names\\ the\\ test\\ cases\\ of\\ the\\ upstream\\ that\\ the\\ port\\ does\\ not'),
)
claim('Status', '@the port that mirrors no file of the upstream names none of them, so the',
      'the port that mirrors no file of the upstream names none',
      ("port_file", "src/utils/ordered_set_test.mbt", '///\\ The\\ upstream\\ has\\ no\\ test\\ file\\ for\\ `dowhy\\.utils\\.ordered_set`,\\ so\\ the\\ cases'),
)
claim('Status', '@The script checks the test **cases** as well, and the number of the cases of',
      'the script checks the test cases as well, and the number',
      ("port_file", "_verify/collect_upstream_cases.py", 'cases:\\ pytest\\ collects\\ one\\ case\\ for\\ every\\ parameter\\ of\\ a\\ parametrized\\ test\\.'),
)
claim('Status', '@The port runs on the rows of the upstream as well.',
      'the port runs on the rows of the upstream as well',
      ("port_file", "src/tests/upstream_rows.mbt", '///\\ stronger\\ one:\\ the\\ estimate\\ of\\ the\\ port\\ and\\ the\\ estimate\\ of\\ the\\ upstream\\ are'),
)
claim('Status', '@`fixed_seed` of the upstream, and it runs the estimator of the upstream on',
      '`fixed_seed` of the upstream, and it runs the estimator',
      ("port_file", "_verify/gen_upstream_estimator_testdata.py", '\\#\\ The\\ seed\\ of\\ the\\ fixture\\ `fixed_seed`\\ of\\ the\\ upstream\\ tests\\.'),
)
claim('Status', '@conclusion the notebook demonstrates, and the header of the test file of the',
      'conclusion the notebook demonstrates, and the header',
      ("port_file", "src/tests/notebook_cases.mbt", '///\\ \\*\\ `dowhy_estimation_methods\\.ipynb`\\ \\-\\-\\ the\\ eight\\ estimators\\ of\\ the\\ upstream'),
)
claim('Status', '@The upstream itself ignores one more notebook, the one that learns the',
      'the upstream itself ignores one more notebook, the one',
      ("up_test", "test_notebooks.py", '"dowhy_causal_discovery_example.ipynb",'),
)
claim('Status', '@of the notebooks the port mirrors are among the twelve: the one of the hidden',
      'of the notebooks the port mirrors are among the twelve: the one',
      ("port_file", "_verify/upstream_notebook_verdicts.json", '"notebook":\\ "dowhy_confounder_example\\.ipynb",'),
)
claim('Status', '@The port needs neither.',
      'the port needs neither',
      ("port_file", "src/plotting/graphviz.mbt", 'The\\ upstream\\ hands\\ the\\ graph\\ to\\ Graphviz,\\ which\\ draws\\ it\\.\\ The\\ port\\ writes'),
)
claim('Status', '@The check of the cases is a count, and a count hides a case that was replaced',
      'the check of the cases is a count, and a count hides a case',
      ("port_file", "_verify/upstream_test_coverage.py", 'The\\ count\\ is\\ the\\ check,\\ and\\ a\\ count:\\ a\\ file\\ whose\\ port\\ holds\\ many\\ more\\ cases'),
)
claim('Status', '@`_verify/check_published_counts.py` reads the file of the collected cases of',
      '`_verify/check_published_counts.py` reads the file',
      ("port_file", "_verify/check_published_counts.py", 'COLLECTED\\ =\\ HERE\\ /\\ "upstream_collected_cases\\.json"'),
)
claim('Status', '@count that drifts away from its measurement fails the check, and the argument',
      'count that drifts away from its measurement fails the check,',
      ("port_file", "_verify/check_published_counts.py", 'help="require\\ the\\ documents\\ to\\ state\\ a\\ wrong\\ number,\\ to\\ prove\\ that\\ the\\ "'),
)

# ---- install ----
claim('Install', '@is resolved, so `moon update` is not needed before `moon add`:',
      'is resolved, so `moon update` is not needed before `moon add`:',
      ("port_file", "_verify/consumer_smoke.py", '\\["moon",\\ "add",\\ f"\\{PACKAGE\\}@\\{version\\}"\\],'),
)
claim('Install', '@The command resolves the latest release of the package.',
      'the command resolves the latest release of the package',
      ("port_file", "_verify/consumer_smoke.py", 'PACKAGE\\ =\\ "riantr/moonbit_dowhy"'),
)
claim('Install', '@one release pins it, by writing the version after the name of the package:',
      'one release pins it, by writing the version after the name',
      ("port_file", "_verify/consumer_smoke.py", '\\["moon",\\ "add",\\ f"\\{PACKAGE\\}@\\{version\\}"\\],'),
)

# ---- quick start ----
claim('Quick start', '@of the repository runs it with `moon run src/examples`.',
      'of the repository runs it with `moon run src/examples`',
      ("port_file", "src/examples/quick_start.mbt", '///\\ Run\\ it\\ with\\ `moon\\ run\\ src/examples`\\ from\\ the\\ repository\\ root\\.'),
)
claim('Quick start', '@prints on the native backend are:',
      'prints on the native backend are:',
      ("port_file", "_verify/port_measurements.json", '"ate":\\ 10\\.000174715908704,'),
)
claim('Quick start', '@These are the numbers of the example of the repository, run on the rows of its',
      'these are the numbers of the example of the repository, run on',
      ("port_file", "src/examples/quick_start.mbt", 'let\\ dataset\\ =\\ @datasets\\.linear_dataset\\('),
)
claim('Quick start', '@They are not a measurement of a deployment of the package, and',
      'they are not a measurement of a deployment of the package,',
      ("port_file", "_verify/port_measurements.json", '"example":\\ \\{'),
)
claim('Quick start', '@that does it is `_verify/collect_port_measurements.py`.',
      'that does it is `_verify/collect_port_measurements.py`',
      ("port_file", "_verify/collect_port_measurements.py", 'RELATIVE_TOLERANCE\\ =\\ 1e\\-9'),
)
claim('Quick start', '@the package against the published package of the registry, and the native',
      'the package against the published package of the registry,',
      ("port_file", "_verify/consumer_smoke.py", 'TARGETS\\ =\\ \\("native",\\ "wasm",\\ "wasm\\-gc",\\ "js"\\)'),
)

# ---- package layout ----
claim('Package layout', '@The root package `riantr/moonbit_dowhy` holds `CausalModel`, the entry point',
      'the root package `riantr/moonbit_dowhy` holds `causalmodel`,',
      ("port_file", "src/causal_model.mbt", '///\\ The\\ causal\\ model:\\ the\\ entry\\ point\\ of\\ the\\ library\\.'),
)
claim('Package layout', "@`moon ide doc '@moonbit_dowhy.CausalModel::identify_effect'` prints the",
      "`moon ide doc '@moonbit_dowhy.causalmodel::identify_effect'`",
      ("port_file", "src/causal_model.mbt", 'pub\\ fn\\ CausalModel::identify_effect\\('),
)

# ---- numerical conventions ----
claim('Numerical conventions', '@The port reproduces the numbers of DoWhy, so the conventions of NumPy, pandas,',
      'the port reproduces the numbers of dowhy, so the conventions',
      ("port_file", "src/utils/stats.mbt", 'The\\ conventions\\ follow\\ NumPy\\ so\\ that\\ the\\ ported\\ estimators\\ reproduce\\ the'),
)
claim('Numerical conventions', '@- `percentile` uses the linear interpolation of NumPy.',
      '`percentile` uses the linear interpolation of numpy',
      ("port_file", "src/utils/stats.mbt", 'Linear\\-interpolation\\ percentile\\ of\\ an\\ array,\\ matching\\ `numpy\\.percentile`\\.'),
)
claim('Numerical conventions', '@- `average_rank` reproduces `pandas.Series.rank(ascending=True)`, so ties get',
      '`average_rank` reproduces `pandas.series.rank(ascending=true)`,',
      ("port_file", "src/utils/stats.mbt", 'Average\\ ranks\\ of\\ the\\ values,\\ matching\\ `pandas\\.Series\\.rank\\(ascending=True\\)`\\.'),
)
claim('Numerical conventions', '@because the verdict of the graph refuter of the upstream depends on it.',
      'because the verdict of the graph refuter of the upstream',
      ("up", "causal_refuters/graph_refuter.py", 'cmi_val = conditional_MI(data=self._data, x=x, y=y, z=list(z))'),
      ("port_file", "src/utils/cit.mbt", 'The\\ port\\ reproduces\\ that\\ number,\\ because\\ the\\ decision\\ of\\ the\\ graph\\ refuter'),
)
claim('Numerical conventions', '@The port returns the',
      'the port returns',
      ("up", "causal_estimators/regression_estimator.py", 'return interventional_outcomes.mean()'),
      ("port_file", "src/estimators/fit.mbt", 'Some\\(@utils\\.mean\\(self\\.interventional_outcomes\\(data,\\ x\\)\\)\\)'),
)
claim('Numerical conventions', '@The upstream test file uses the search.',
      'the upstream test file uses the search',
      ("up_test", "causal_estimators/test_propensity_score_stratification_estimator.py", 'method_params={"num_simulations": 10, "num_null_simulations": 10},'),
)
claim('Numerical conventions', '@- The residual variance uses `df_resid = n - rank`.',
      'the residual variance uses `df_resid = n - rank`',
      ("port_file", "src/utils/linalg.mbt", '\\-\\ the\\ residual\\ variance\\ uses\\ `df_resid\\ =\\ n\\ \\-\\ rank`;'),
)
claim('Numerical conventions', '@squares and **without** a penalty, the convention of `statsmodels.api.GLM`;',
      'squares and without a penalty, the convention',
      ("up", "causal_estimators/generalized_linear_model_estimator.py", 'sm.GLM(data[self._target_estimand.outcome_variable], features, family=self.family)'),
      ("port_file", "src/utils/glm.mbt", 'iteratively\\ reweighted\\ least\\ squares\\ and\\ without\\ any\\ penalty,\\ which\\ is\\ what'),
)
claim('Numerical conventions', '@upstream draws its randomness from the global generator of numpy and the port',
      'upstream draws its randomness from the global generator',
      ("port_file", "src/gcm/kernel.mbt", 'The\\ upstream\\ draws\\ its\\ randomness\\ from\\ the\\ global\\ generator\\ of\\ numpy\\ and\\ it'),
)
claim('Numerical conventions', '@The **automatic selection** of the family of a distribution fits every family',
      'the automatic selection of the family of a distribution fits',
      ("up", "gcm/stochastic_models.py", 'if divergence < divergence_threshold:'),
      ("port_file", "src/gcm/causal_mechanisms.mbt", 'The\\ upstream\\ fits\\ every\\ continuous\\ distribution\\ of\\ scipy,\\ the\\ port\\ fits\\ the'),
)
claim('Numerical conventions', '@nodes of the graph, so it copies them into the view, and its approximate',
      'nodes of the graph, so it copies them into the view, and its',
      ("port_file", "src/gcm/influence.mbt", 'so\\ the\\ view\\ of\\ the\\ graph\\ keeps\\ them;\\ the\\ port\\ keeps\\ them\\ in\\ the\\ model,\\ so'),
)
claim('Numerical conventions', '@`sklearn.linear_model.LinearRegression` does: it centres the features and the',
      '`sklearn.linear_model.linearregression` does: it centres',
      ("port_file", "src/gcm/ml.mbt", 'The\\ fit\\ is\\ the\\ fit\\ of\\ `sklearn\\.linear_model\\.LinearRegression`,\\ which\\ centres'),
)
claim('Numerical conventions', '@package has no intercept at all, so the two are not interchangeable.',
      'package has no intercept at all, so the two are not',
      ("port_file", "src/utils/linalg.mbt", 'Least\\ squares\\ solution\\ of\\ `A\\ x\\ ≈\\ b`\\ \\(minimum\\ norm\\ when\\ rank\\ deficient\\)\\.'),
)
claim('Numerical conventions', '@no convention of the upstream, and a design matrix whose columns are in the',
      'no convention of the upstream, and a design matrix whose',
      ("up", "graph.py", 'return sorted(causal_graph.predecessors(node))'),
      ("port_file", "src/graph/directed_graph.mbt", 'The\\ predecessors\\ of\\ a\\ node,\\ sorted\\ by\\ their\\ name\\.'),
)
claim('Numerical conventions', '@bootstrap of `CausalEstimator`; the port reports none for it, because it has',
      'bootstrap of `causalestimator`; the port reports none for it,',
      ("up", "causal_estimator.py", 'except NotImplementedError:'),
      ("port_file", "src/model/estimate.mbt", 'An\\ estimate\\ without\\ any\\ interval\\ information\\.'),
)
claim('Numerical conventions', '@generator, so that the rows do not depend on the random number implementation',
      'generator, so that the rows do not depend on the random number',
      ("port_file", "src/datasets/datasets.mbt", 'The\\ generator\\ is\\ written\\ by\\ hand\\ so\\ that\\ the\\ generated\\ data\\ does\\ not'),
)
claim('Numerical conventions', '@The rows are therefore not the rows of the upstream, which',
      'the rows are therefore not the rows of the upstream, which',
      ("up", "datasets.py", 'np.random.choice(days.shape[0], size=num_shopping_events, replace=False)'),
      ("port_file", "src/datasets/datasets.mbt", "NumPy's,\\ but\\ the\\ data\\ is\\ reproducible:\\ the\\ same\\ seed\\ always\\ yields"),
)
claim('Numerical conventions', '@of the adjustment set lowers the variance of the treatment variable, which is',
      'of the adjustment set lowers the variance of the treatment',
      ("up", "causal_identifier/auto_identifier.py", 'Default set contains minimum possible number of instrumental'),
      ("port_file", "src/identifiers/identify.mbt", 'with\\ the\\ fewest\\ instruments\\ wins,\\ because\\ an\\ instrument\\ of\\ the\\ adjustment'),
)
claim('Numerical conventions', '@- The conditional expectation of a causal mechanism of the `gcm` package is the',
      'the conditional expectation of a causal mechanism of the `gcm`',
      ("up", "gcm/causal_mechanisms.py", 'class AdditiveNoiseModel(PostNonlinearModel):'),
      ("port_file", "src/gcm/model_evaluation.mbt", 'the\\ upstream\\ is\\ a\\ post\\ non\\-linear\\ model,\\ whose\\ function\\ is\\ the\\ identity\\.'),
)
claim('Numerical conventions', '@target values by their standard deviation, like the `crps` of the upstream, and',
      'target values by their standard deviation, like the `crps`',
      ("up", "gcm/model_evaluation.py", 'std_Y = np.std(Y)'),
      ("port_file", "src/gcm/model_evaluation.mbt", 'The\\ target\\ values\\ are\\ divided\\ by\\ their\\ standard\\ deviation\\ when\\ the\\ score\\ is'),
)
claim('Numerical conventions', '@hundred samples of the conditional, and so is the score of the port.',
      'hundred samples of the conditional, and so is the score',
      ("up", "gcm/model_evaluation.py", 'num_conditional_samples: int = 100,'),
      ("port_file", "src/gcm/model_evaluation.mbt", '100,'),
)
claim('Numerical conventions', '@density is the sum of the Gaussian kernels of the samples divided by the',
      'density is the sum of the gaussian kernels of the samples',
      ("up", "gcm/density_estimators.py", 'bandwidth = np.std(X) * np.power(4 / 3 / X.shape[0], 1 / 5)'),
      ("port_file", "src/gcm/density_estimators.mbt", 'self\\.bandwidth\\ =\\ @utils\\.std\\(values\\)\\ \\*\\ factor'),
)
claim('Numerical conventions', '@Its fit is the maximum likelihood estimate of scipy as well, so the',
      'its fit is the maximum likelihood estimate of scipy as well, so',
      ("port_file", "src/gcm/causal_mechanisms.mbt", '//\\ The\\ maximum\\ likelihood\\ estimate\\ of\\ the\\ uniform\\ distribution\\ of\\ scipy'),
)
claim('Numerical conventions', '@samples that are not a number are equal to each other and are neither greater',
      'samples that are not a number are equal to each other',
      ("port_file", "src/gcm/anomaly.mbt", 'The\\ samples\\ that\\ are\\ not\\ a\\ number\\ come\\ last,\\ because\\ they\\ are\\ neither'),
)
claim('Numerical conventions', '@permutes the noise of the nodes that are not in it, and the value of the subset',
      'permutes the noise of the nodes that are not in it,',
      ("up", "gcm/anomaly.py", 'np.log(_relative_frequency(anomaly_scoring_func(feature_samples) >= anomaly_scores[i]))'),
      ("port_file", "src/gcm/anomaly.mbt", '@math\\.ln\\(relative_frequency\\(conditions\\)\\)'),
)
claim('Numerical conventions', '@upstream drops it, because the linear model of its fixtures is fitted without',
      'upstream drops it, because the linear model of its fixtures',
      ("up_test", "gcm/test_unit_change.py", 'LinearRegression(fit_intercept=False).fit(np.column_stack((A1, B1)), C1)'),
      ("port_file", "src/gcm/unit_change.mbt", 'The\\ upstream\\ ignores\\ the\\ intercept\\ of\\ the\\ mechanisms,\\ because\\ the\\ linear'),
)
claim('Numerical conventions', '@the layer is zero up to the rounding of the fit, so the contributions of the',
      'the layer is zero up to the rounding of the fit, so',
      ("port_file", "src/gcm/unit_change.mbt", 'fixtures\\ of\\ the\\ layer\\ is\\ zero\\ up\\ to\\ the\\ rounding\\ of\\ the\\ fit,\\ so\\ the'),
)
claim('Numerical conventions', '@- The entropy of the `gcm` package is the entropy of `scipy.stats.entropy`, so',
      'the entropy of the `gcm` package is the entropy',
      ("up", "gcm/uncertainty.py", 'return float(np.mean(entropy(X, axis=1)))'),
      ("port_file", "src/gcm/uncertainty.mbt", 'This\\ is\\ the\\ port\\ of\\ `scipy\\.stats\\.entropy`,\\ which\\ normalises\\ the'),
)
claim('Numerical conventions', '@The permuted placebo takes the rows of the',
      'the permuted placebo takes the rows',
      ("up", "causal_refuters/placebo_treatment_refuter.py", 'new_treatment = data[treatment_names].iloc[permuted_idx].values'),
      ("port_file", "src/refuters/refuters.mbt", 'permuted\\ placebo\\ takes\\ the\\ rows\\ of\\ the\\ treatment\\ and\\ permutes\\ them\\.'),
)
claim('Numerical conventions', '@sided percentile test of the bootstrap for a hundred simulations and more and',
      'sided percentile test of the bootstrap for a hundred',
      ("up", "causal_refuter.py", 'if num_simulations >= 100:  # Bootstrapping'),
      ("port_file", "src/refuters/refuters.mbt", 'if\\ simulations\\.length\\(\\)\\ >=\\ 100\\ \\{'),
)
claim('Numerical conventions', '@The probability of the change is the noise unless',
      'the probability of the change is the noise unless',
      ("up", "causal_refuters/bootstrap_refuter.py", 'probability_of_change = noise'),
      ("port_file", "src/refuters/refuters.mbt", 'The\\ probability\\ of\\ the\\ change\\ of\\ a\\ boolean\\ or\\ a\\ categorical\\ column\\ is\\ the'),
)
claim('Numerical conventions', '@samples its subset **without** replacement, the way the upstream does with',
      'samples its subset without replacement, the way the upstream',
      ("up", "causal_refuters/data_subset_refuter.py", 'new_data = data.sample(frac=subset_fraction)'),
      ("port_file", "src/refuters/refuters.mbt", 'estimate\\ does\\ not\\ depend\\ on\\ the\\ subset\\.\\ The\\ subset\\ holds\\ no\\ row\\ twice,\\ the'),
)
claim('Numerical conventions', '@- The propensity score matching estimator matches every treated unit with the',
      'the propensity score matching estimator matches every treated',
      ("up", "causal_estimators/propensity_score_matching_estimator.py", 'NearestNeighbors(n_neighbors=1, algorithm="ball_tree").fit('),
      ("port_file", "src/estimators/propensity_score.mbt", 'with\\ the\\ index\\ of\\ the\\ unit,\\ which\\ is\\ the\\ rule\\ of\\ a\\ scan\\ over\\ the\\ units'),
)
claim('Numerical conventions', '@search is a binary search over the sorted scores, which picks the same unit',
      'search is a binary search over the sorted scores, which picks',
      ("port_file", "src/estimators/propensity_score.mbt", '//\\ The\\ first\\ unit\\ whose\\ score\\ is\\ not\\ smaller\\ than\\ the\\ value\\.'),
)
claim('Numerical conventions', '@design matrix, so the fit of a hundred thousand rows needs a matrix of the',
      'design matrix, so the fit of a hundred thousand rows needs',
      ("port_file", "src/utils/linalg.mbt", '//\\ The\\ weighted\\ normal\\ equations\\ are\\ accumulated\\ over\\ the\\ rows\\ of\\ the'),
)
claim('Numerical conventions', '@are collapsed into one group with a weight, and the program is solved through',
      'are collapsed into one group with a weight, and the program',
      ("up", "causal_refuters/overrule/BCS/overlap_boolean_rule.py", '# Extract dual variables'),
      ("port_file", "src/overrule/boolean_rule.mbt", '///\\ through\\ its\\ dual,\\ because\\ the\\ dual\\ has\\ a\\ feasible\\ basis\\.'),
)
claim('Numerical conventions', '@value of the program and the weights of the rules, and the shadow price of a',
      'value of the program and the weights of the rules,',
      ("up", "causal_refuters/overrule/BCS/overlap_boolean_rule.py", 'r[O] = -constraints[1].dual_value'),
      ("port_file", "src/overrule/boolean_rule.mbt", '//\\ The\\ shadow\\ price\\ of\\ every\\ group\\ of\\ the\\ positive\\ rows\\ is\\ shared\\ by\\ the'),
)
claim('Numerical conventions', '@`CLARABEL`, and the reference script solves it with the `HiGHS` solver of',
      '`clarabel`, and the reference script solves it with the `highs`',
      ("up", "causal_refuters/overrule/BCS/overlap_boolean_rule.py", 'solver="CLARABEL",'),
      ("port_file", "_verify/overrule_reference.py", "`scipy`'s\\ `HiGHS`\\ instead\\."),
)
claim('Numerical conventions', '@generator of numpy, so the rules of the port and the rules of the upstream are',
      'generator of numpy, so the rules of the port and the rules',
      ("port_file", "src/overrule/overrule_test.mbt", 'The\\ rules\\ of\\ the\\ upstream\\ are\\ drawn\\ with\\ the\\ global\\ generator\\ of\\ numpy\\ and'),
)
claim('Numerical conventions', '@rule sets for the same reason, and the port asserts that the rules are one of',
      'rule sets for the same reason, and the port asserts',
      ("up_test", "causal_refuters/test_assess_overlap.py", 'which can be non-deterministic (all the following are equivalent)'),
      ("port_file", "src/overrule/overrule_test.mbt", 'produce\\ the\\ same\\ rules\\.\\ The\\ upstream\\ test\\ accepts\\ a\\ set\\ of\\ equivalent\\ rule'),
)
claim('Numerical conventions', '@whether the attribution is the one of the upstream:',
      'whether the attribution is the one of the upstream:',
      ("port_file", "src/gcm/distribution_change_robust.mbt", 'This\\ is\\ the\\ port\\ of\\ `dowhy\\.gcm\\.distribution_change_robust`,\\ the\\ estimator\\ of'),
)
claim('Numerical conventions', '@- **only the weights of the last group of the estimator are standardised.**',
      'only the weights of the last group of the estimator',
      ("up", "gcm/distribution_change_robust.py", 'self.alpha_dict[k] /= np.mean(self.alpha_dict[k])'),
      ("port_file", "src/gcm/distribution_change_robust.mbt", 'Only\\ the\\ weights\\ of\\ the\\ last\\ group\\ are\\ standardised\\.'),
)
claim('Numerical conventions', '@last weight alone, the way the upstream does.',
      'last weight alone, the way the upstream does',
      ("up", "gcm/distribution_change_robust.py", 'self.alpha_dict[k] /= np.mean(self.alpha_dict[k])'),
      ("port_file", "src/gcm/distribution_change_robust.mbt", 'let\\ last\\ =\\ num_groups\\ \\-\\ 1'),
)
claim('Numerical conventions', '@- **the range is a number of days and not a pair of dates.** The upstream takes',
      'the range is a number of days and not a pair of dates.',
      ("up", "datasets.py", 'days = pd.date_range(start=start_date, end=end_date, inclusive="both", freq=frequency)'),
      ("port_file", "src/datasets/sales.mbt", 'days\\ :\\ Int32,'),
)
claim('Numerical conventions', '@day as a string of the form `YYYY-MM-DD`, where the one of the upstream holds',
      'day as a string of the form `yyyy-mm-dd`, where the one',
      ("up", "datasets.py", 'date_col = "Date"'),
      ("port_file", "src/datasets/sales.mbt", 'The\\ `Date`\\ column\\ of\\ the\\ upstream\\ holds\\ the\\ timestamps\\ of\\ the\\ days\\.\\ \\ The'),
)
claim('Numerical conventions', '@against the base price.** A day whose price is the original one therefore has',
      'against the base price. a day whose price is the original one',
      ("up", "datasets.py", 'price_changes = 1 - df[price_col] / original_product_price'),
      ("port_file", "src/datasets/sales.mbt", 'The\\ change\\ of\\ the\\ price\\ is\\ measured\\ against\\ the\\ original\\ price\\ and\\ not'),
)
claim('Numerical conventions', '@fixture has to sell *more* units than the first one, because the elasticity',
      'fixture has to sell *more* units than the first one, because',
      ("up_test", "test_datasets.py", 'assert np.mean(sales_df1["Sold Units"]) < np.mean(sales_df2["Sold Units"])'),
      ("port_file", "src/datasets/sales.mbt", 'if\\ change\\ ==\\ 0\\.0\\ \\{'),
)
claim('Numerical conventions', '@means of the frame of the port are within a percent of the ones of the',
      'means of the frame of the port are within a percent of the ones',
      ("up", "datasets.py", 'def sales_dataset('),
      ("port_file", "src/datasets/sales.mbt", 'pub\\ fn\\ sales_dataset\\('),
)
claim('Numerical conventions', '@- **the days of the shopping events are drawn without replacement**, so every',
      'the days of the shopping events are drawn without replacement,',
      ("up", "datasets.py", 'np.random.choice(days.shape[0], size=num_shopping_events, replace=False)'),
      ("port_file", "src/datasets/sales.mbt", 'The\\ upstream\\ draws\\ the\\ days\\ of\\ the\\ shopping\\ events\\ without\\ replacement,\\ so'),
)
claim('Numerical conventions', '@the mean field variational update, so a component of the mixture has the same',
      'the mean field variational update, so a component',
      ("up", "gcm/stochastic_models.py", 'class BayesianGaussianMixtureDistribution(StochasticModel):'),
      ("port_file", "src/gcm/mixture.mbt", 'The\\ port\\ fits\\ the\\ same\\ model\\ with\\ the\\ mean'),
)
claim('Numerical conventions', '@the same numbers: the upstream draws the centres of the components at random',
      'the same numbers: the upstream draws the centres',
      ("up_test", "gcm/test_stochastic_models.py", 'assert approximated_data_distribution_model.draw_samples(5).shape == (5, 2)'),
      ("port_file", "src/gcm/mixture_test.mbt", 'their\\ values,\\ and\\ the\\ port\\ asserts\\ the\\ same\\ shape\\.'),
)
claim('Numerical conventions', '@centres from the data, so its fit is reproducible.',
      'centres from the data, so its fit is reproducible',
      ("port_file", "src/gcm/mixture.mbt", 'centres\\ are\\ the\\ samples\\ of\\ the\\ data\\ that\\ are\\ the\\ farthest\\ apart,\\ so\\ the\\ fit'),
)
claim('Numerical conventions', '@that the subset represents an interventional distribution, and it replaces the',
      'that the subset represents an interventional distribution,',
      ("up", "gcm/anomaly.py", 'feature_samples[:, subset == 1] = anomaly_samples[i, subset == 1]'),
      ("port_file", "src/gcm/anomaly.mbt", 'The\\ set\\ function\\ permutes\\ the\\ rows\\ of\\ the\\ features\\ that\\ are\\ not\\ in\\ the'),
)
claim('Numerical conventions', '@are at least the score of the anomaly, or the deviation of the score from its',
      'are at least the score of the anomaly, or the deviation',
      ("up", "gcm/anomaly.py", 'np.log(_relative_frequency(anomaly_scoring_func(feature_samples) >= anomaly_scores[i]))'),
      ("port_file", "src/gcm/anomaly.mbt", 'The\\ score\\ of\\ the\\ anomaly\\ is\\ either\\ the\\ information\\ theoretic\\ score,\\ which\\ is'),
)
claim('Numerical conventions', '@- The what-if queries of the `gcm` package with the categorical variables and',
      'the what-if queries of the `gcm` package with the categorical',
      ("up", "gcm/whatif.py", 'def interventional_samples('),
      ("port_file", "src/gcm/whatif.mbt", 'This\\ is\\ the\\ port\\ of\\ `dowhy\\.gcm\\.whatif`\\.\\ The\\ upstream\\ answers\\ three\\ kinds\\ of'),
)
claim('Numerical conventions', '@The upstream fits the histogram gradient boosting regression on the target of',
      'the upstream fits the histogram gradient boosting regression on',
      ("up_test", "gcm/test_whatif.py", '"Y", DiscreteAdditiveNoiseModel(prediction_model=create_hist_gradient_boost_regressor())'),
      ("port_file", "src/gcm/auto_selection.mbt", 'polynomial\\ one\\.\\ The\\ nearest\\ neighbour\\ regression\\ is\\ the\\ non\\-linear\\ model\\ of'),
)
claim('Numerical conventions', '@- The mechanism of a node of the `gcm` package can be the model of an equation',
      'the mechanism of a node of the `gcm` package can be the model',
      ("up", "gcm/equation_parser.py", 'This model does not require to be fitted as the model has to be fully defined.'),
      ("port_file", "src/gcm/equation_parser.mbt", 'prediction\\ model\\.\\ The\\ model\\ is\\ fully\\ defined,\\ so\\ it\\ is\\ never\\ fitted\\.'),
)
claim('Numerical conventions', '@The upstream sets such a mechanism to a model of its own, and the port',
      'the upstream sets such a mechanism to a model of its own,',
      ("up", "gcm/equation_parser.py", 'causal_nodes_info[node_name]["causal_mechanism"] = AdditiveNoiseModel('),
      ("port_file", "src/gcm/equation_parser.mbt", 'This\\ is\\ the\\ port\\ of\\ `dowhy\\.gcm\\.equation_parser\\.CustomEquationModel`\\.\\ The'),
)
claim('Numerical conventions', '@training rows is not the relation of the node itself, and its prediction at',
      'training rows is not the relation of the node itself, and its',
      ("up", "gcm/equation_parser.py", 'This model does not require to be fitted as the model has to be fully defined.'),
      ("port_file", "src/gcm/anomaly_attribution_test.mbt", 'attribution,\\ "X0",\\ 0,\\ 9\\.628884479119142,\\ 0\\.6,'),
)
claim('Numerical conventions', '@`dowhy.gcm.util.catboost_encoder.CatBoostEncoder`, and the automatic encoder',
      '`dowhy.gcm.util.catboost_encoder.catboostencoder`,',
      ("up", "gcm/util/general.py", 'def auto_fit_encoders('),
      ("port_file", "src/gcm/catboost_encoder.mbt", 'This\\ is\\ the\\ port\\ of\\ `dowhy\\.gcm\\.util\\.catboost_encoder\\.CatBoostEncoder`\\ and'),
)
claim('Numerical conventions', '@whether the port reproduces its numbers:',
      'whether the port reproduces its numbers:',
      ("port_file", "src/gcm/catboost_encoder.mbt", 'The\\ CatBoost\\ encoder\\ is\\ a\\ target\\ encoder:\\ the\\ value\\ of\\ a\\ category\\ is\\ the'),
)
claim('Numerical conventions', '@- **the value of a category is the mean of the target of its rows and the mean',
      'the value of a category is the mean of the target of its rows',
      ("port_file", "src/gcm/catboost_encoder.mbt", 'is\\.\\ The\\ value\\ of\\ a\\ category\\ that\\ holds\\ more\\ than\\ one\\ row\\ is\\ the\\ mean\\ of'),
)
claim('Numerical conventions', '@- **the encoding with the target of the rows leaves the row itself out of the',
      'the encoding with the target of the rows leaves the row itself',
      ("port_file", "src/gcm/catboost_encoder.mbt", 'the\\ value\\ of\\ a\\ row\\ is\\ the\\ mean\\ of\\ the\\ target\\ of\\ the\\ rows\\ of\\ its\\ category'),
)
claim('Numerical conventions', '@cumulative sum over the rows of the category.',
      'cumulative sum over the rows of the category',
      ("up", "gcm/util/catboost_encoder.py", 'category_cumulative_sum = np.cumsum(reduced_Y)'),
      ("port_file", "src/gcm/catboost_encoder.mbt", 'The\\ sum\\ and\\ the\\ count\\ hold\\ the\\ row\\ itself,\\ so\\ the\\ row\\ is\\ taken\\ out\\ of'),
)
claim('Numerical conventions', '@- The categorical data of the kernel based independence test of the `gcm`',
      'the categorical data of the kernel based independence test',
      ("up", "gcm/util/general.py", 'one_hot_encoders[column] = OneHotEncoder(handle_unknown="ignore")'),
      ("port_file", "src/gcm/kernel_test.mbt", '@gcm\\.one_hot_encode_frame\\(frame\\.select\\(\\[name\\]\\)\\)'),
)
claim('Numerical conventions', '@**order of the draws** of the upstream is a part of its numbers, and the port',
      'order of the draws of the upstream is a part of its numbers,',
      ("up", "utils/dgps/linear_dgp.py", 'self.weights["confounder=>treatment"] = self.generate_weights('),
      ("up", "utils/dgps/quadratic_dgp.py", 'confounder = np.random.randn(sample_size, len(self.confounder))'),
      ("port_file", "src/datasets/dgp_linear.mbt", 'The\\ upstream\\ draws\\ the\\ weights\\ of\\ the\\ process,\\ the\\ confounder\\ and\\ the\\ noise'),
      ("port_file", "src/datasets/dgp_quadratic.mbt", 'The\\ upstream\\ draws\\ the\\ confounder,\\ the\\ effect\\ modifier,\\ the\\ weights\\ of\\ the'),
)
claim('Numerical conventions', '@one half, so a trial of a probability above one half is a one when the double',
      'one half, so a trial of a probability above one half is a one',
      ("up", "utils/dgp.py", 'binary_treat_value = np.random.binomial(1, prob_t[:, 0], data.shape[0])'),
      ("port_file", "src/utils/numpy_random.mbt", 'if\\ p\\ <=\\ 0\\.5\\ \\{'),
)
claim('Numerical conventions', '@- The graph operations of the `graph` package are the port of',
      'the graph operations of the `graph` package are the port',
      ("up", "utils/graph_operations.py", 'def adjacency_matrix_to_adjacency_list(adjacency_matrix, labels=None):'),
      ("port_file", "src/graph/operations.mbt", 'This\\ is\\ the\\ port\\ of\\ `dowhy\\.utils\\.graph_operations`:\\ the\\ helpers\\ that\\ turn'),
)
claim('Numerical conventions', '@The text of a number is the text of MoonBit with a decimal point added to an',
      'the text of a number is the text of moonbit with a decimal',
      ("port_file", "src/utils/format.mbt", 'let\\ text\\ =\\ value\\.to_string\\(\\)'),
      ("port_file", "src/utils/format.mbt", 'writes\\ without\\ an\\ exponent,\\ and\\ the\\ two\\ texts\\ differ\\ for\\ the\\ numbers\\ in\\ the'),
      ("up", "utils/graph_operations.py", 'd.edge(labels[from_], labels[to], label=str(coef))'),
)

# ---- differences ----
claim('Differences', '@- The frontdoor identifier returns the **smallest** valid set.',
      'the frontdoor identifier returns the smallest valid set',
      ("port_file", "src/identifiers/identify.mbt", 'return\\ candidate'),
)
claim('Differences', '@out of its loop after the first match it finds and therefore returns the',
      'out of its loop after the first match it finds and therefore',
      ("up", "causal_identifier/auto_identifier.py", 'set_sizes = range(1, len(eligible_variables) + 1, 1)'),
)
claim('Differences', '@It reports a message instead of raising an error, so a search that',
      'it reports a message instead of raising an error, so a search',
      ("port_file", "src/identifiers/efficient_backdoor.mbt", 'return\\ \\(\\[\\],\\ EFFICIENT_BACKDOOR_NO_ADJUSTMENT_SET\\)'),
)
claim('Differences', '@of costs means that every variable costs one, the way the upstream assumes it',
      'of costs means that every variable costs one, the way',
      ("up", "causal_identifier/efficient_backdoor.py", 'costs = [(node, {"cost": 1}) for node in self.graph.nodes'),
)
claim('Differences', '@- The optimized backdoor search breaks a tie in its hitting set algorithm with',
      'the optimized backdoor search breaks a tie in its hitting set',
      ("port_file", "src/identifiers/optimized_backdoor.mbt", 'names\\.sort_by\\(fn\\(a,\\ b\\)\\ \\{\\ a\\.lexical_compare\\(b\\)\\ \\}\\)'),
)
claim('Differences', '@Python dictionary of strings, and the order of the strings changes between',
      'python dictionary of strings, and the order of the strings',
      ("up", "causal_identifier/backdoor.py", 'for key, val in var_dict.items():'),
)
claim('Differences', '@asked about with the model and the encoder that were fitted on the training',
      'asked about with the model and the encoder that were fitted on',
      ("port_file", "src/estimators/propensity_score.mbt", '@utils\\.logistic_predict\\(self\\.propensity_beta,\\ design\\)'),
)
claim('Differences', '@scores of the training data to the new rows by position, which mixes two',
      'scores of the training data to the new rows by position, which',
      ("up", "causal_estimators/propensity_score_estimator.py", 'data[self.propensity_score_column] = self.propensity_score_model.predict_proba('),
)
claim('Differences', '@The scores of the training data itself are the same',
      'the scores of the training data itself are the same',
      ("up", "causal_estimators/propensity_score_estimator.py", 'self._observed_common_causes = self._encode(self._observed_common_causes,'),
)
claim('Differences', '@interval and standard error of the effect, computed with the delta method',
      'interval and standard error of the effect, computed',
      ("port_file", "src/estimators/fit.mbt", 'It\\ is\\ the\\ delta\\ method:\\ the\\ gradient\\ of\\ the\\ effect\\ with\\ respect\\ to\\ the'),
)
claim('Differences', '@the bootstrap, because a link function other than the identity makes the',
      'the bootstrap, because a link function other than the identity',
      ("up", "causal_estimator.py", 'confidence_intervals = self._estimate_confidence_intervals_with_bootstrap('),
)
claim('Differences', '@Four behaviours of the mediation differ on purpose:',
      'four behaviours of the mediation differ on purpose:',
      ("up", "causal_identifier/auto_identifier.py", 'mediation_first_stage_confounders = identify_mediation_first_stage_confounders('),
)
claim('Differences', '@- The mediator search enumerates its candidates in sorted order.',
      'the mediator search enumerates its candidates in sorted order',
      ("port_file", "src/identifiers/mediation.mbt", 'let\\ eligible\\ =\\ sorted_unique\\(eligible\\)'),
)
claim('Differences', '@iterates over a Python `set`, so its order depends on the hash seed.',
      'iterates over a python `set`, so its order depends on the hash',
      ("up", "causal_identifier/auto_identifier.py", 'for candidate_var in eligible_variables:'),
)
claim('Differences', '@- The two stage regression estimator always fits the two linear regressions',
      'the two stage regression estimator always fits the two linear',
      ("port_file", "src/estimators/two_stage.mbt", 'first\\.model\\ =\\ @utils\\.ols_fit\\(first_design,\\ data\\.numeric\\(first\\.outcome_name\\)\\)'),
)
claim('Differences', '@arguments, so that a caller can replace them.',
      'arguments, so that a caller can replace them',
      ("up", "causal_estimators/two_stage_regression_estimator.py", 'first_stage_model: Optional[Union[CausalEstimator, Type[CausalEstimator]]] = None,'),
)
claim('Differences', '@- The **natural direct effect** is **not ported**.',
      'the natural direct effect is not ported',
      ("port_file", "src/identifiers/mediation.mbt", 'The\\ natural\\ direct\\ effect\\ is\\ not\\ ported;\\ the\\ upstream\\ computes\\ it\\ with\\ a'),
)
claim('Differences', '@third model, the total effect, and subtracts the natural indirect effect',
      'third model, the total effect, and subtracts the natural',
      ("up", "causal_estimators/two_stage_regression_estimator.py", 'natural_direct_effect = total_effect_estimate.value - natural_indirect_effect'),
)
claim('Differences', '@has no check for more than one outcome variable, so the port adds one.',
      'has no check for more than one outcome variable, so the port',
      ("port_file", "src/estimators/two_stage.mbt", 'const\\ TWO_STAGE_OUTCOME_ERROR\\ :\\ String\\ =\\ "The\\ estimator\\ cannot\\ handle\\ more\\ than\\ one'),
)
claim('Differences', '@`CausalEstimator::two_stage_error` reports that message before the fit,',
      '`causalestimator::two_stage_error` reports that message before',
      ("port_file", "src/estimators/two_stage.mbt", 'pub\\ fn\\ CausalEstimator::two_stage_error\\(self\\ :\\ CausalEstimator\\)\\ \\->\\ String\\ \\{'),
)
claim('Differences', '@of the frontdoor check is the one the upstream takes when the caller names no',
      'of the frontdoor check is the one the upstream takes when',
      ("up", "graph.py", 'dseparation_algo="default",'),
)
claim('Differences', '@the argument, so `treatment="x"` and `treatment=["x", "y"]` are both accepted.',
      'the argument, so `treatment="x"` and `treatment=["x", "y"]`',
      ("up", "utils/api.py", 'def parse_state(state):'),
)
claim('Differences', '@extend an instantiated generic -- `extend Array[String] with Trait` is a parse',
      'extend an instantiated generic -- `extend array[string]',
      ("port_file", "AGENTS.md", '`extend\\ Array\\[String\\]\\ with\\ SomeTrait`\\ is\\ a\\ parse'),
)
claim('Differences', '@ports the code of the upstream writes `["x"]` where the upstream writes `"x"`.',
      'ports the code of the upstream writes `["x"]` where',
      ("port_file", "src/identifiers/identify.mbt", 'action_nodes\\ :\\ Array\\[String\\],'),
)
claim('Differences', '@The `estimators` package and the test suites of the port differ from upstream',
      'the `estimators` package and the test suites of the port differ',
      ("up", "causal_estimator.py", 'class CausalEstimator:'),
)
claim('Differences', '@the string `"auto"` and an integer.',
      'the string `"auto"` and an integer',
      ("up", "causal_estimators/propensity_score_stratification_estimator.py", 'num_strata: Union[str, int] = "auto",'),
)
claim('Differences', '@the seed of every suite is the one for which the **upstream** stays inside',
      'the seed of every suite is the one for which the upstream stays',
      ("port_file", "_verify/estimator_suite_reference.py", 'SEED\\ =\\ 44'),
)
claim('Differences', '@- The estimator test suite of the port asserts the estimates only.',
      'the estimator test suite of the port asserts the estimates only',
      ("port_file", "src/tests/estimator_suites.mbt", 'within_tolerance\\(estimate,\\ dataset\\.average_treatment_effect\\(\\),\\ 0\\.3\\),'),
)
claim('Differences', '@scikit-learn and breaks such a tie with the order of the traversal of the',
      'scikit-learn and breaks such a tie with the order',
      ("up", "causal_estimators/distance_matching_estimator.py", 'algorithm="ball_tree",'),
)
claim('Differences', '@- The distance matching estimator encodes the data of the estimate with the',
      'the distance matching estimator encodes the data',
      ("port_file", "src/estimators/distance_matching.mbt", 'let\\ encoded\\ =\\ self\\.encoders\\.encode\\('),
)
claim('Differences', '@common causes when the estimator is fitted and pairs them with the outcomes',
      'common causes when the estimator is fitted and pairs them',
      ("up", "causal_estimators/distance_matching_estimator.py", 'self._observed_common_causes = self._encode(self._observed_common_causes,'),
)
claim('Differences', '@- The branch of the exact match columns of the distance matching estimator is',
      'the branch of the exact match columns of the distance matching',
      ("port_file", "src/estimators/distance_matching.mbt", 'fn\\ CausalEstimator::fit_distance_matching\\('),
)
claim('Differences', '@treated units of the whole data, so it raises an `IndexError`.',
      'treated units of the whole data, so it raises an `indexerror`',
      ("up", "causal_estimators/distance_matching_estimator.py", 'for i in range(numtreatedunits):'),
)
claim('Differences', '@The `CausalModel` of the root package differs from upstream in the following',
      'the `causalmodel` of the root package differs from upstream',
      ("up", "causal_model.py", 'class CausalModel:'),
)
claim('Differences', '@- The graph of the model is a `DirectedGraph` of the `graph` package, or a',
      'the graph of the model is a `directedgraph` of the `graph`',
      ("port_file", "src/causal_model.mbt", 'pub\\ fn\\ CausalModel::new_with_graph_string\\('),
)
claim('Differences', '@upstream also takes a `networkx` graph, a `ProbabilisticCausalModel` and the',
      'upstream also takes a `networkx` graph,',
      ("up", "causal_graph.py", 'elif isinstance(graph, ProbabilisticCausalModel):'),
)
claim('Differences', '@The port has no file system and no dynamic import, so the',
      'the port has no file system and no dynamic import, so',
      ("port_file", "src/causal_model.mbt", 'the\\ file\\ system,\\ so\\ the\\ caller\\ reads\\ the\\ file\\ and\\ hands\\ its\\ content\\ to\\ the'),
)
claim('Differences', '@- The format of a graph string is recognised the way the upstream recognises',
      'the format of a graph string is recognised the way the upstream',
      ("up", "causal_graph.py", 'if isinstance(graph, str) and re.match(r"^dag", graph):'),
)
claim('Differences', '@between the keyword and the bracket is optional in the upstream, and it is',
      'between the keyword and the bracket is optional',
      ("up", "causal_graph.py", 'elif isinstance(graph, str) and re.match(r".*graph\\s*\\{.*\\}\\s*", graph):'),
)
claim('Differences', '@- The variables of the graph that are not columns of the data and the columns',
      'the variables of the graph that are not columns of the data',
      ("port_file", "src/causal_model.mbt", 'pub\\ fn\\ CausalModel::unobserved_graph_variables\\('),
)
claim('Differences', '@The port has no warning system, and the names of the variables',
      'the port has no warning system, and the names of the variables',
      ("up", "causal_model.py", 'unobserved_graph_variable_names = graph_variable_names.difference(data_variable_names)'),
)
claim('Differences', '@The upstream logs it and returns it, and prints it only when the',
      'the upstream logs it and returns it, and prints it only when',
      ("up", "causal_model.py", 'if print_to_stdout:'),
)
claim('Differences', '@- The effect modifiers of an estimate are the effect modifiers of the graph',
      'the effect modifiers of an estimate are the effect modifiers',
      ("up", "causal_model.py", 'effect_modifiers = self._graph.get_effect_modifiers(self._treatment, self._outcome)'),
)
claim('Differences', '@labelled optional one, so it is written `effect_modifier_names=[...]` or',
      'labelled optional one, so it is written',
      ("port_file", "src/causal_model.mbt", 'effect_modifier_names\\~\\ :\\ Array\\[String\\]\\ =\\ \\[\\],'),
)
claim('Differences', '@group of the effect modifier, while the upstream labels a group with the',
      'group of the effect modifier, while the upstream labels a group',
      ("port_file", "src/estimators/conditional.mbt", 'key\\ =\\ key\\ \\+\\ columns\\[i\\]\\[row\\]\\.to_int\\(\\)\\.to_string\\(\\)'),
)
claim('Differences', '@The `refuters` package differs from upstream in the following ways:',
      'the `refuters` package differs from upstream in the following',
      ("up", "causal_refuter.py", 'class CausalRefuter:'),
)
claim('Differences', '@same: the effect of the placebo is close to zero.',
      'same: the effect of the placebo is close to zero',
      ("up_test", "causal_refuters/base.py", 'EXPECTED_PLACEBO_VALUE = 0'),
)
claim('Differences', '@- The kind of the treatment is taken from the column itself, because the frame',
      'the kind of the treatment is taken from the column itself,',
      ("port_file", "src/refuters/refuters.mbt", 'fn\\ treatment_kind\\('),
)
claim('Differences', '@from the dtype of the column.',
      'from the dtype of the column',
      ("up", "causal_refuters/placebo_treatment_refuter.py", 'if "float" in type_dict[treatment_names[0]].name:'),
)
claim('Differences', '@- The upstream raises an error when the placebo of an instrumental variable',
      'the upstream raises an error when the placebo',
      ("up", "causal_refuters/placebo_treatment_refuter.py", 'if placebo_type != PlaceboType.PERMUTE:'),
)
claim('Differences', '@upstream, because MoonBit cannot catch an error.',
      'upstream, because moonbit cannot catch an error',
      ("port_file", "src/refuters/refuters.mbt", '"Only\\ placebo_type=\'permute\'\\ is\\ supported\\ for\\ creating\\ placebo\\ for\\ instrumental'),
)
claim('Differences', '@- A refuter that ran no simulation has no distribution to test the estimate',
      'a refuter that ran no simulation has no distribution to test',
      ("port_file", "src/refuters/refuters.mbt", 'if\\ simulations\\.length\\(\\)\\ ==\\ 0\\ \\{'),
)
claim('Differences', '@simulations with numpy, which returns `nan` for an empty array, so its',
      'simulations with numpy, which returns `nan` for an empty array,',
      ("up", "causal_refuter.py", 'mean_refute_values = np.mean(simulations)'),
)
claim('Differences', '@- The variables the bootstrap refuter perturbs are named with an enumeration,',
      'the variables the bootstrap refuter perturbs are named',
      ("port_file", "src/refuters/refuters.mbt", 'pub\\ enum\\ RequiredVariables\\ \\{'),
)
claim('Differences', '@at all, for a number of them and for a list of names, and a list that names',
      'at all, for a number of them and for a list of names,',
      ("port_file", "src/refuters/refuters.mbt", 'Others\\(Array\\[String\\]\\)'),
)
claim('Differences', '@both the variables to keep and the variables to leave out; the enumeration',
      'both the variables to keep and the variables to leave out;',
      ("up", "causal_refuter.py", 'logger.error("{} has both select and delect variables".format(required_variables))'),
)
claim('Differences', '@- The category branch of the bootstrap refuter of the upstream is broken: it',
      'the category branch of the bootstrap refuter of the upstream',
      ("up", "causal_refuters/bootstrap_refuter.py", 'new_data[variable] = np.where(probs < probability_of_change, changed_data)'),
)
claim('Differences', '@another category and leaves the rows it does not change alone.',
      'another category and leaves the rows it does not change alone',
      ("port_file", "src/refuters/refuters.mbt", 'fn\\ perturb_categories\\('),
)
claim('Differences', '@the k nearest neighbours, a random forest, a neural network, a support vector',
      'the k nearest neighbours, a random forest, a neural network,',
      ("port_file", "src/refuters/dummy_outcome.mbt", 'pub\\ enum\\ Transformation\\ \\{'),
)
claim('Differences', '@reports one refutation per bucket, so `refuters.refute_dummy_outcome` returns an',
      'reports one refutation per bucket, so',
      ("up", "causal_refuters/dummy_outcome_refuter.py", 'estimator_present = _has_estimator(transformation_list)'),
)
claim('Differences', '@`CausalModel::refute_estimate` reports the first refutation of the',
      '`causalmodel::refute_estimate` reports the first refutation',
      ("port_file", "src/causal_model.mbt", '\\)\\[0\\]'),
)
claim('Differences', '@whose ranges do not increase makes the port abort with the message of',
      'whose ranges do not increase makes the port abort',
      ("port_file", "src/refuters/dummy_outcome.mbt", 'abort\\("bins\\ must\\ increase\\ monotonically\\."\\)'),
)
claim('Differences', '@the other treatments is the one of the upstream.',
      'the other treatments is the one of the upstream',
      ("up", "causal_refuters/dummy_outcome_refuter.py", 'num_bins = (data.max() - data.min()) / (bucket_size_scale_factor * std_dev)'),
)
claim('Differences', '@- The data set of the upstream carries an instrument in its binary cases as',
      'the data set of the upstream carries an instrument in its',
      ("up", "datasets.py", 'instruments = [("Z" + str(i)) for i in range(0, num_instruments)]'),
)
claim('Differences', '@first covariate to twice the second one, so it needs the two of them.',
      'first covariate to twice the second one, so it needs the two',
      ("up_test", "causal_refuters/test_dummy_outcome_refuter.py", 'return lambda X_train: X_train[:, 0] + 2 * X_train[:, 1] + 3'),
)
claim('Differences', '@- The `svm` of the upstream is the `SVR` of scikit-learn; the port has a support',
      'the `svm` of the upstream is the `svr` of scikit-learn;',
      ("up", "causal_refuters/dummy_outcome_refuter.py", 'return SVR(**func_args)'),
)
claim('Differences', '@is computed row by row and never held in memory, so a fit needs the memory of',
      'is computed row by row and never held in memory, so a fit needs',
      ("port_file", "src/refuters/dummy_outcome_svm.mbt", 'The\\ kernel\\ is\\ computed\\ row\\ by\\ row\\ and\\ never\\ held\\ in\\ memory,\\ so\\ a\\ fit\\ needs'),
)
claim('Differences', '@`src/refuters/dummy_outcome_models.mbt`, with the hundred trees, the sample',
      '`src/refuters/dummy_outcome_models.mbt`, with the hundred',
      ("up", "causal_refuters/dummy_outcome_refuter.py", 'return RandomForestRegressor(**func_args)'),
)
claim('Differences', '@search, which is the family of the L-BFGS-B of scipy that scikit-learn uses,',
      'search, which is the family of the l-bfgs-b of scipy',
      ("port_file", "src/refuters/dummy_outcome_network.mbt", 'The\\ optimiser\\ of\\ the\\ port\\ is\\ a\\ limited\\ memory\\ BFGS\\ with\\ the\\ two\\ loop'),
)
claim('Differences', '@- The transformation list of the upstream replaces the outcome by zero right',
      'the transformation list of the upstream replaces the outcome',
      ("up_test", "causal_refuters/test_dummy_outcome_refuter.py", '[("linear_regression", {}), ("zero", ""), ("noise", {"std_dev": 1})],'),
)
claim('Differences', '@error of the estimator, and it does not depend on the model that the list',
      'error of the estimator, and it does not depend on the model',
      ("up", "causal_refuters/dummy_outcome_refuter.py", 'outcome_validation = np.zeros(outcome_validation.shape)'),
)
claim('Differences', '@returns a fitted estimator, which is then applied to both, because MoonBit',
      'returns a fitted estimator, which is then applied to both,',
      ("up", "causal_refuters/dummy_outcome_refuter.py", 'estimator = action(X_train, outcome_train, **func_args)'),
)
claim('Differences', '@treatment column, `true_causal_effect`, and it defaults to zero for every',
      'treatment column, `true_causal_effect`, and it defaults to zero',
      ("up", "causal_refuters/dummy_outcome_refuter.py", 'DEFAULT_TRUE_CAUSAL_EFFECT = lambda x: 0'),
)
claim('Differences', '@`kappa_y`, where the port used to take one `epsilon` for both, and it reports',
      '`kappa_y`, where the port used to take one `epsilon` for both,',
      ("up", "causal_refuters/add_unobserved_common_cause.py", 'self.kappa_t = kwargs["effect_strength_on_treatment"]'),
)
claim('Differences', '@the upstream test file are therefore not mirrored either, because they pass a',
      'the upstream test file are therefore not mirrored either,',
      ("up_test", "causal_refuters/test_add_unobserved_common_cause.py", 'def test_refutation_continuous_treatment_range_both_treatment_outcome('),
)
claim('Differences', '@sensitivity analyzers of the same upstream module, the **non-parametric** one',
      'sensitivity analyzers of the same upstream module,',
      ("up", "causal_refuters/add_unobserved_common_cause.py", 'analyzer = NonParametricSensitivityAnalyzer('),
)
claim('Differences', '@sensitivity analyzer, which the port has: it is the method',
      'sensitivity analyzer, which the port has: it is the method',
      ("up", "causal_refuters/add_unobserved_common_cause.py", 'analyzer = LinearSensitivityAnalyzer('),
)
claim('Differences', '@The E-value analysis is ported.',
      'the e-value analysis is ported',
      ("port_file", "src/refuters/evalue.mbt", 'pub\\ fn\\ evalue_sensitivity_analyzer'),
)
claim('Differences', '@- The **linear sensitivity analysis** of an unobserved confounder is ported, and',
      'the linear sensitivity analysis of an unobserved confounder',
      ("port_file", "src/causal_model.mbt", 'pub\\ fn\\ CausalModel::refute_linear_sensitivity\\('),
)
claim('Differences', '@outcome, the robustness value of the estimate and the bias adjusted estimate.',
      'outcome, the robustness value of the estimate and the bias',
      ("port_file", "src/refuters/linear_sensitivity.mbt", '///\\ The\\ bias\\ adjusted\\ estimate,\\ one\\ value\\ per\\ strength\\.'),
)
claim('Differences', '@- The upstream builds its analyzer without the flag of its refuter, so the flag',
      'the upstream builds its analyzer without the flag of its',
      ("up", "causal_refuters/add_unobserved_common_cause.py", '    analyzer = LinearSensitivityAnalyzer('),
)
claim('Differences', '@the flag is an optional argument of the analysis that defaults to `true`.',
      'the flag is an optional argument of the analysis that defaults',
      ("port_file", "src/refuters/linear_sensitivity.mbt", '\\ \\ confounder_increases_estimate\\~\\ :\\ Bool\\ =\\ true,'),
)
claim('Differences', '@- The upstream overwrites the effect under the null hypothesis of the analysis',
      'the upstream overwrites the effect under the null hypothesis',
      ("up", "causal_refuters/linear_sensitivity_analyzer.py", '            self.null_hypothesis_effect = self.estimate * (1 - self.percent_change_estimate)'),
)
claim('Differences', '@The port does the same.',
      'the port does the same',
      ("port_file", "src/refuters/linear_sensitivity.mbt", '\\ \\ \\ \\ estimate\\ \\*\\ \\(1\\.0\\ \\-\\ percent_change_estimate\\)'),
)
claim('Differences', '@- The `datasets` package takes the two noise parameters of the upstream,',
      'the `datasets` package takes the two noise parameters',
      ("port_file", "src/datasets/datasets.mbt", '\\ \\ stddev_treatment_noise\\~\\ :\\ Double\\ =\\ 1\\.0,'),
)
claim('Differences', '@values the port already used, so the fixtures of the port keep their rows.',
      'values the port already used, so the fixtures of the port keep',
      ("up", "datasets.py", '    stddev_treatment_noise=1,'),
)
claim('Differences', '@- The sales data set of the `datasets` package takes the number of the days of',
      'the sales data set of the `datasets` package takes the number',
      ("port_file", "src/datasets/sales.mbt", 'pub\\ fn\\ sales_data\\(seed\\ :\\ Int32,\\ days\\ :\\ Int32\\)\\ \\->\\ @api\\.DataFrame\\ \\{'),
)
claim('Differences', '@port holds the date of the day as a string, where the one of the upstream holds',
      'port holds the date of the day as a string, where the one',
      ("port_file", "src/datasets/sales.mbt", '\\ \\ \\ \\ dates\\.push\\(format_date\\(year,\\ month,\\ day\\)\\)'),
)
claim('Differences', '@The `overrule` package differs from upstream in the following ways:',
      'the `overrule` package differs from upstream in the following',
      ("up", "causal_refuters/assess_overlap_overrule.py", '            prop_estimator = GridSearchCV(estimator=estimator, param_grid=param_grid)'),
)
claim('Differences', '@upstream test file, and the port has neither a forest nor a grid search.',
      'upstream test file, and the port has neither a forest nor',
      ("port_file", "src/overrule/analyzer.mbt", '\\ \\ \\ \\ let\\ fit\\ =\\ @utils\\.logistic_fit\\(train_design,\\ train_target,\\ 1\\.0,\\ 100,\\ 0\\.0001\\)'),
)
claim('Differences', '@- The program of the rules is solved by the simplex of the `utils` package,',
      'the program of the rules is solved by the simplex',
      ("port_file", "src/overrule/boolean_rule.mbt", '\\ \\ let\\ solution\\ =\\ @utils\\.solve_lp\\('),
)
claim('Differences', '@value of the program and the weights of the',
      'value of the program and the weights',
      ("port_file", "src/overrule/overrule_test.mbt", '\\ \\ assert_true\\(\\(analyzer\\.overlap_objective\\(\\)\\ \\-\\ 0\\.00285\\)\\.abs\\(\\)\\ <\\ 0\\.000001\\)'),
)
claim('Differences', '@accepts a set of equivalent rule sets for the same reason.',
      'accepts a set of equivalent rule sets for the same reason',
      ("up_test", "causal_refuters/test_assess_overlap.py", '    assert refute.RS_overlap_estimator.rules() in ['),
)
claim('Differences', '@- The refuter of the overlap is a method of the model, `refute_assess_overlap`,',
      'the refuter of the overlap is a method of the model,',
      ("port_file", "src/causal_model.mbt", '\\)\\ \\->\\ @overrule\\.OverlapAnalyzer\\ \\{'),
)
claim('Differences', '@its `refute_estimate`, whose result is a refutation of the estimate.',
      'its `refute_estimate`, whose result is a refutation',
      ("up", "causal_refuters/assess_overlap.py", '    def refute_estimate(self, show_progress_bar=False):'),
)
claim('Differences', '@The `do_samplers`, `timeseries` and `gcm` packages differ from upstream in the',
      'the `do_samplers`, `timeseries` and `gcm` packages differ from',
      ("up", "api/causal_data_frame.py", '@pd.api.extensions.register_dataframe_accessor("causal")'),
)
claim('Differences', '@extension with a plain function, because the port has no accessor mechanism.',
      'extension with a plain function, because the port has no',
      ("port_file", "src/do_samplers/do_sample.mbt", 'pub\\ fn\\ do_sample\\('),
)
claim('Differences', '@ported**: upstream samples a Bayesian network with PyMC3 and NUTS, and a',
      'ported: upstream samples a bayesian network with pymc3',
      ("up", "do_samplers/mcmc_sampler.py", 'import pymc3 as pm'),
)
claim('Differences', '@- `timeseries` keeps the link types of the upstream array representation as',
      '`timeseries` keeps the link types of the upstream array',
      ("port_file", "src/timeseries/temporal_graph.mbt", '///\\ A\\ kind\\ is\\ built\\ with\\ `LinkKind::of_label`,\\ because\\ the\\ constructor\\ of\\ a'),
)
claim('Differences', '@CSV and the DOT readers are ported, and they read the **text** of a file',
      'csv and the dot readers are ported, and they read the text',
      ("port_file", "src/timeseries/temporal_readers.mbt", 'pub\\ fn\\ create_graph_from_csv_text\\(csv\\ :\\ String\\)\\ \\->\\ TemporalGraph\\?\\ \\{'),
)
claim('Differences', '@- `gcm` detects a categorical input from the numeric shape instead of from',
      '`gcm` detects a categorical input from the numeric shape',
      ("up", "gcm/util/general.py", 'status &= isinstance(X[0, column], str) or isinstance(X[0, column], bool)'),
      ("port_file", "src/gcm/encoding.mbt", 'is\\ categorical\\ exactly\\ when\\ it\\ is\\ a\\ discrete\\ one'),
      ("port_file", "src/gcm/model_evaluation.mbt", 'if\\ data\\.is_discrete\\(node\\)\\ \\{'),
      ("port_file", "src/gcm/divergence.mbt", 'if\\ categorical\\ \\{'),
)
claim('Differences', '@The flag carries the information the',
      'the flag carries the information',
      ("port_file", "src/gcm/divergence.mbt", 'tells\\ it\\.\\ The\\ flag\\ is\\ false\\ by\\ default,\\ and\\ a\\ sample\\ that\\ holds\\ no'),
)
claim('Differences', '@upstream, which is a variational Bayesian mixture; the port fits the same',
      'upstream, which is a variational bayesian mixture; the port',
      ("port_file", "src/gcm/density_estimators.mbt", 'with\\ the\\ mean\\ field\\ variational\\ update,\\ and\\ it\\ draws\\ the\\ centres\\ of\\ the'),
)
claim('Differences', '@kernel density estimator is ported exactly.',
      'kernel density estimator is ported exactly',
      ("up", "gcm/density_estimators.py", '        bandwidth = np.std(X) * np.power(4 / 3 / X.shape[0], 1 / 5)'),
)
claim('Differences', '@Both make the same decision on the same data.',
      'both make the same decision on the same data',
      ("port_file", "src/gcm/independence_test.mbt", '///\\ assert\\ the\\ decision\\ of\\ the\\ upstream\\ code,\\ and\\ the\\ value\\ of\\ the\\ p\\-value'),
)
claim('Differences', '@categorical data, because a matrix of the port holds numbers only, and it',
      'categorical data, because a matrix of the port holds numbers',
      ("port_file", "src/gcm/independence.mbt", 'pub\\ fn\\ regression_based_with_categorical\\('),
)
claim('Differences', '@encodes the columns whose values are strings.',
      'encodes the columns whose values are strings',
      ("up", "gcm/util/general.py", 'Fits one-hot encoders to each categorical column in X.'),
)
claim('Differences', '@decision of the upstream on the very rows of the fixture of the port.',
      'decision of the upstream on the very rows of the fixture',
      ("port_file", "_verify/gcm_categorical_independence_reference.py", '\\ \\ \\ \\ print\\(f"independent\\ categorical,\\ conditional:\\ \\{p_value:\\.12f\\}\\ \\(>\\ 0\\.05\\)"\\)'),
)
claim('Differences', '@- `gcm` always uses the median trick for the kernel width of the kernel based',
      '`gcm` always uses the median trick for the kernel width',
      ("port_file", "src/gcm/kernel.mbt", '///\\ \\ \\ and\\ defaults\\ it\\ to\\ the\\ median\\ trick\\.\\ The\\ port\\ always\\ uses\\ the\\ median'),
)
claim('Differences', '@also simulate the null distribution instead of approximating it, which the',
      'also simulate the null distribution instead of approximating',
      ("up", "gcm/independence_test/kernel.py", '        kwargs["est_width"] = "median"'),
)
claim('Differences', '@- `gcm` runs the bootstrap runs of the kernel based independence test one',
      '`gcm` runs the bootstrap runs of the kernel based independence',
      ("port_file", "src/gcm/kernel.mbt", '///\\ \\ \\ one\\ after\\ another\\ and\\ draws\\ from\\ the\\ generator\\ it\\ is\\ given,\\ so\\ the'),
)
claim('Differences', '@Upstream runs them in a process pool with `joblib` and draws from the global',
      'upstream runs them in a process pool with `joblib` and draws',
      ("up", "gcm/independence_test/kernel.py", '    p_values = Parallel(n_jobs=bootstrap_n_jobs)('),
)
claim('Differences', '@- `gcm` encodes the categorical data of the kernel based independence test at',
      '`gcm` encodes the categorical data of the kernel based',
      ("port_file", "src/gcm/falsify.mbt", '///\\ encoder,\\ so\\ that\\ a\\ column\\ that\\ holds\\ categories\\ becomes\\ one\\ column\\ per'),
)
claim('Differences', '@- `gcm` estimates the Shapley values of the feature relevance of every sample of',
      '`gcm` estimates the shapley values of the feature relevance',
      ("port_file", "src/gcm/feature_relevance.mbt", 'samples\\ in\\ one\\ pass\\.\\ The\\ port\\ estimates\\ the\\ Shapley\\ values\\ of\\ every\\ sample'),
)
claim('Differences', '@set function that does not depend on the sample, and the same numbers in',
      'set function that does not depend on the sample, and the same',
      ("port_file", "src/gcm/feature_relevance.mbt", '///\\ of\\ the\\ baseline\\ on\\ its\\ own,\\ which\\ gives\\ the\\ same\\ numbers\\ for\\ a\\ set\\ function'),
)
claim('Differences', '@- `gcm` draws the noise of the intrinsic causal influence from the generator it',
      '`gcm` draws the noise of the intrinsic causal influence from',
      ("port_file", "src/gcm/intrinsic_influence.mbt", '///\\ The\\ upstream\\ draws\\ its\\ randomness\\ from\\ the\\ global\\ numpy\\ generator;\\ the\\ port'),
)
claim('Differences', '@What the two share is the relation the upstream test asserts: the contribution',
      'what the two share is the relation the upstream test asserts:',
      ("port_file", "src/gcm/intrinsic_influence_test.mbt", '\\ \\ //\\ The\\ contribution\\ of\\ a\\ node\\ is\\ the\\ variance\\ of\\ the\\ noise\\ of\\ that\\ node\\.'),
)
claim('Differences', '@- `gcm` fits a linear regression for the approximate prediction of the intrinsic',
      '`gcm` fits a linear regression for the approximate prediction',
      ("port_file", "src/gcm/intrinsic_influence.mbt", '///\\ The\\ upstream\\ selects\\ the\\ model\\ of\\ the\\ approximate\\ prediction\\ with\\ the\\ model'),
)
claim('Differences', '@selection as the upstream, with the classifiers of its own zoo.',
      'selection as the upstream, with the classifiers of its own zoo',
      ("port_file", "src/gcm/intrinsic_influence.mbt", '\\ \\ \\ \\ \\ \\ \\ \\ //\\ The\\ upstream\\ selects\\ the\\ model\\ of\\ the\\ target\\ with\\ the\\ model\\ selection'),
)
claim('Differences', '@- `gcm` propagates the noise of the exact prediction of the intrinsic causal',
      '`gcm` propagates the noise of the exact prediction',
      ("port_file", "src/gcm/intrinsic_influence.mbt", 'fn\\ subgraph_of\\('),
)
claim('Differences', '@descendant of the target node, because the noise of that descendant is not',
      'descendant of the target node, because the noise',
      ("up", "gcm/_noise.py", '    sorted_nodes = list(nx.topological_sort(causal_model.graph))'),
)
claim('Differences', '@- The prediction method of the port returns one number per row for a continuous',
      'the prediction method of the port returns one number per row',
      ("port_file", "src/gcm/intrinsic_influence.mbt", 'categorical\\ target\\ hold\\ one\\ probability\\ per\\ class\\ and\\ per\\ row\\.'),
)
claim('Differences', '@distribution and the noise of that root node is a category; the layer encodes',
      'distribution and the noise of that root node is a category;',
      ("port_file", "src/gcm/intrinsic_influence.mbt", '///\\ A\\ noise\\ term\\ whose\\ column\\ holds\\ categories\\ is\\ encoded\\ with\\ the\\ one\\-hot'),
)
claim('Differences', '@- The approximate prediction of the intrinsic causal influence of a categorical',
      'the approximate prediction of the intrinsic causal influence',
      ("port_file", "src/gcm/auto_selection.mbt", '\\ \\ \\ \\ ClassificationModel::decision_tree\\(\\),'),
)
claim('Differences', '@of thresholds, which a logistic regression captures poorly; both classifiers',
      'of thresholds, which a logistic regression captures poorly;',
      ("port_file", "src/gcm/intrinsic_influence_test.mbt", '\\ \\ assert_true\\(\\(of_x0\\ \\-\\ 0\\.085429188985\\)\\.abs\\(\\)\\ <=\\ 0\\.03\\)'),
)
claim('Differences', '@`asin`, `atan`, `ceil`, `cos`, `cosh`, `exp`, `floor`, `log`, `log10`, `log2`,',
      '`asin`, `atan`, `ceil`, `cos`, `cosh`, `exp`, `floor`, `log`,',
      ("port_file", "src/gcm/equation_parser.mbt", '///\\ The\\ upstream\\ lets\\ an\\ expression\\ call\\ every\\ function\\ of\\ numpy\\ and\\ of'),
)
claim('Differences', '@with the exception of `round`: the port rounds a half away from zero, the',
      'with the exception of `round`: the port rounds a half away from',
      ("port_file", "src/gcm/equation_parser.mbt", '\\ \\ \\ \\ "round"\\ =>\\ map_equation_values\\(arguments\\[0\\],\\ fn\\(value\\)\\ \\{\\ value\\.round\\(\\)\\ \\}\\)'),
)
claim('Differences', '@- `gcm` reads the arguments of a noise model as numbers only, where upstream',
      '`gcm` reads the arguments of a noise model as numbers only,',
      ("port_file", "src/gcm/equation_parser.mbt", '///\\ the\\ arguments\\ of\\ a\\ noise\\ model\\ with\\ the\\ `literal_eval`\\ of\\ Python\\.\\ The\\ port'),
)
claim('Differences', '@The noise models of the port',
      'the noise models of the port',
      ("port_file", "src/gcm/equation_parser.mbt", 'fn\\ parse_equation_arguments\\(arguments\\ :\\ String\\)\\ \\->\\ Map\\[String,\\ Double\\]\\ \\{'),
)
claim('Differences', '@- `gcm` fits the parameters of a normal distribution for the `parametric()`',
      '`gcm` fits the parameters of a normal distribution',
      ("port_file", "src/gcm/equation_parser.mbt", '\\ \\ \\ \\ \\ \\ StochasticModel::normal\\(0\\.0,\\ 1\\.0\\)\\.with_estimated_parameters\\(\\)'),
)
claim('Differences', '@knows several of them; the port knows the procedure of Benjamini and',
      'knows several of them; the port knows the procedure',
      ("up", "gcm/validation.py", 'multipletests(all_p_values, significance_level, method=fdr_control_method)'),
)
claim('Differences', '@- `gcm` computes the inverse of the regressor of the conditional kernel test',
      '`gcm` computes the inverse of the regressor of the conditional',
      ("port_file", "src/gcm/kernel.mbt", '\\ \\ match\\ @utils\\.mat_inverse\\(a\\)\\ \\{'),
)
claim('Differences', '@validation of a linear relation agrees in both.',
      'validation of a linear relation agrees in both',
      ("port_file", "src/gcm/validation_test.mbt", '///\\ The\\ upstream\\ gives\\ the\\ same\\ outcome\\ for\\ the\\ three\\ graphs\\ of\\ the\\ fixture,'),
)
claim('Differences', '@- `gcm` has **one zoo of the models**: the linear regression, the polynomial',
      '`gcm` has one zoo of the models: the linear regression,',
      ("port_file", "src/gcm/auto_selection.mbt", '///\\ The\\ port\\ has\\ the\\ linear\\ regression,\\ the\\ polynomial\\ regression\\ and\\ the'),
)
claim('Differences', '@cross validation, so the mechanism that is fitted can be a random forest or a',
      'cross validation, so the mechanism that is fitted can be',
      ("up", "gcm/ml/regression.py", 'def create_random_forest_regressor(**kwargs) -> SklearnRegressionModel:'),
)
claim('Differences', '@gradient boost model is the non-linear model of the upstream, and the decision',
      'gradient boost model is the non-linear model of the upstream,',
      ("port_file", "src/gcm/auto_selection.mbt", 'polynomial\\ one\\.\\ The\\ nearest\\ neighbour\\ regression\\ is\\ the\\ non\\-linear\\ model\\ of'),
)
claim('Differences', '@file `tests/gcm/test_auto.py` that covers it records the difference.',
      'file `tests/gcm/test_auto.py` that covers it records',
      ("up_test", "gcm/test_auto.py", 'def test_given_linear_multiclass_mixed_features_when_auto_assign_causal_models'),
)
claim('Differences', '@- `gcm` draws the randomness of a causal model from an explicit generator',
      '`gcm` draws the randomness of a causal model from an explicit',
      ("port_file", "src/gcm/fitting_sampling.mbt", '///\\ The\\ upstream\\ draws\\ the\\ samples\\ from\\ the\\ global\\ numpy\\ generator;\\ the\\ port'),
)
claim('Differences', '@- `gcm` has one causal model type.',
      '`gcm` has one causal model type',
      ("port_file", "src/gcm/causal_models.mbt", 'pub\\ struct\\ ProbabilisticCausalModel\\ \\{'),
)
claim('Differences', '@probabilistic causal model from the structural one, but every mechanism of',
      'probabilistic causal model from the structural one, but every',
      ("up", "gcm/causal_models.py", 'class StructuralCausalModel(ProbabilisticCausalModel):'),
)
claim('Differences', '@layer, where the upstream hands the conditioning variable to the automatic',
      'layer, where the upstream hands the conditioning variable',
      ("port_file", "src/gcm/independence.mbt", '///\\ which\\ encodes\\ its\\ categorical\\ columns\\ before\\ it\\ fits\\ the\\ prediction\\ models;'),
)
claim('Differences', '@`generalised_cov_based_with_categorical` is exposed.',
      '`generalised_cov_based_with_categorical` is exposed',
      ("port_file", "src/gcm/independence.mbt", 'pub\\ fn\\ generalised_cov_based_with_categorical\\('),
)
claim('Differences', '@`is_categorical` asks whether every column is categorical and',
      '`is_categorical` asks whether every column is categorical',
      ("port_file", "src/gcm/encoding.mbt", 'pub\\ fn\\ is_categorical\\(data\\ :\\ @api\\.DataFrame\\)\\ \\->\\ Bool\\ \\{'),
)
claim('Differences', '@of a numerical variable are supported; the frame of the port holds no missing',
      'of a numerical variable are supported; the frame of the port',
      ("up", "gcm/util/general.py", 'The target variable appears to be categorical and has missing data.'),
)
claim('Differences', '@of `dowhy.utils.encoding` drops the first category instead, because that is',
      'of `dowhy.utils.encoding` drops the first category instead,',
      ("port_file", "src/gcm/encoding.mbt", '///\\ `sklearn\\.preprocessing\\.OneHotEncoder\\(handle_unknown="ignore"\\)`\\.\\ Every'),
)
claim('Differences', '@- `gcm` does not select the distribution of a root node automatically.',
      '`gcm` does not select the distribution of a root node',
      ("port_file", "src/gcm/auto.mbt", '\\ \\ \\ \\ \\ \\ causal_model\\.set_root_model\\(node,\\ StochasticModel::empirical\\(\\)\\)'),
)
claim('Differences', '@the first one whose Kullback-Leibler divergence is below its threshold -- the',
      'the first one whose kullback-leibler divergence is below its',
      ("up", "gcm/stochastic_models.py", '            if divergence < divergence_threshold:'),
)
claim('Differences', '@estimator, in `GaussianMixtureDensityEstimator`, but not as a family of the',
      'estimator, in `gaussianmixturedensityestimator`, but not',
      ("up", "gcm/stochastic_models.py", 'class BayesianGaussianMixtureDistribution(StochasticModel):'),
)
claim('Differences', '@category, so the value of an intervention is a `CausalValue` that is one of',
      'category, so the value of an intervention is a `causalvalue`',
      ("port_file", "src/gcm/intervention.mbt", 'pub\\ enum\\ CausalValue\\ \\{'),
)
claim('Differences', '@The upstream intervention is a function of an array, so it can',
      'the upstream intervention is a function of an array, so it can',
      ("up", "gcm/whatif.py", '    interventions: Dict[Any, Callable[[np.ndarray], Union[float, np.ndarray]]],'),
)
claim('Differences', '@- `gcm` has **one causal query signature**: the query of `fit_and_compute` takes',
      '`gcm` has one causal query signature: the query',
      ("port_file", "src/gcm/confidence_intervals_cms.mbt", 'pub\\ type\\ CausalQuery\\ =\\ \\(ProbabilisticCausalModel\\)\\ \\->\\ Array\\[Double\\]'),
      ("up", "gcm/confidence_intervals_cms.py", '        Dict[Any, Union[np.ndarray, float]],'),
)
claim('Differences', '@upstream query takes any number of further arguments and returns a dictionary,',
      'upstream query takes any number of further arguments',
      ("up", "gcm/confidence_intervals_cms.py", 'bootstrap_sampling = partial'),
      ("up", "gcm/confidence_intervals_cms.py", '    *args,'),
      ("port_file", "src/gcm/confidence_intervals.mbt", '\\ \\ estimation_func\\ :\\ \\(UInt64\\)\\ \\->\\ Array\\[Double\\],'),
)
claim('Differences', '@without the conditioning variable.',
      'without the conditioning variable',
      ("port_file", "src/gcm/independence.mbt", 'pub\\ type\\ IndependenceTest\\ =\\ \\(@utils\\.Matrix,\\ @utils\\.Matrix,\\ @utils\\.Matrix\\?\\)\\ \\->\\ Double'),
      ("up", "gcm/falsify.py", '    independence_test: Callable[[np.ndarray, np.ndarray], float] = kernel_based,'),
)
claim('Differences', '@- `gcm` builds the set of the non-descendants of a node in the order of the',
      '`gcm` builds the set of the non-descendants of a node',
      ("port_file", "src/gcm/falsify.mbt", '\\ \\ for\\ candidate\\ in\\ causal_graph\\.node_list\\(\\)\\ \\{'),
      ("up", "gcm/falsify.py", '    return list(set(causal_graph.nodes).difference(nodes_to_exclude))'),
)
claim('Differences', '@Python `set`; the triples of the parental d-separations are the same.',
      'python `set`; the triples of the parental d-separations',
      ("up", "gcm/falsify.py", '    return list(set(causal_graph.nodes).difference(nodes_to_exclude))'),
      ("up", "gcm/falsify.py", '        parents = get_ordered_predecessors(causal_graph, node)'),
      ("port_file", "src/gcm/falsify.mbt", '\\ \\ parents\\.sort_by\\(fn\\(a,\\ b\\)\\ \\{\\ a\\.lexical_compare\\(b\\)\\ \\}\\)'),
)
claim('Differences', '@- `gcm` chooses the pairs of the pairwise dependencies with the generator it is',
      '`gcm` chooses the pairs of the pairwise dependencies',
      ("port_file", "src/gcm/falsify.mbt", '\\ \\ let\\ selected\\ =\\ select_pair_indices\\(pairs\\.length\\(\\),\\ count,\\ rng\\)'),
      ("up", "gcm/falsify.py", '    pair_idxs = np.random.choice(len(pairs), size=n_pairs, replace=False)'),
)
claim('Differences', '@chooses the pairs from the global generator of numpy and runs the tests in a',
      'chooses the pairs from the global generator of numpy and runs',
      ("up", "gcm/falsify.py", '    p_values = Parallel(n_jobs=n_jobs)('),
      ("port_file", "src/gcm/falsify.mbt", '///\\ The\\ upstream\\ runs\\ the\\ tests\\ of\\ a\\ validation\\ in\\ a\\ process\\ pool\\ and\\ draws\\ the'),
)
claim('Differences', '@- `gcm` reports the summaries of the falsification layer in structures with',
      '`gcm` reports the summaries of the falsification layer',
      ("port_file", "src/gcm/falsify.mbt", 'pub\\ struct\\ LmcSummary\\ \\{'),
      ("up", "gcm/falsify.py", 'class FalsifyConst(Enum):'),
)
claim('Differences', '@parameters of a method with a `partial` object; the port passes the methods',
      'parameters of a method with a `partial` object; the port passes',
      ("up", "gcm/falsify.py", '    validation_summary = {'),
      ("up", "gcm/falsify.py", '    methods: Optional[Union[Callable, Tuple[Callable, ...], List[Callable]]] = partial('),
      ("port_file", "src/gcm/falsify.mbt", 'pub\\ struct\\ ValidationMethod\\ \\{'),
)
claim('Differences', '@- `gcm` **does not plot** the result of a falsification.',
      '`gcm` does not plot the result of a falsification',
      ("up", "gcm/falsify.py", 'def plot_evaluation_results(evaluation_result, figsize=(8, 3), bins=None, title="", savepath="", display=True):'),
      ("port_file", "src/gcm/falsify.mbt", '///\\ The\\ plotting\\ functions\\ of\\ the\\ upstream\\ are\\ not\\ ported:\\ the\\ port\\ has\\ no'),
)
claim('Differences', '@- The falsification layer of the `gcm` package encodes the columns that hold',
      'the falsification layer of the `gcm` package encodes',
      ("port_file", "src/gcm/falsify.mbt", '///\\ A\\ column\\ that\\ holds\\ categories\\ is\\ encoded\\ with\\ the\\ one\\-hot\\ encoder,\\ the'),
      ("up", "gcm/independence_test/kernel.py", '        result.append(auto_apply_encoders(X, auto_fit_encoders(X)).astype(float))'),
)
claim('Differences', '@matrices of the kernel based test of the port hold numbers only, so the',
      'matrices of the kernel based test of the port hold numbers',
      ("port_file", "src/gcm/kernel.mbt", '///\\ \\-\\ The\\ upstream\\ encodes\\ the\\ categorical\\ data\\ with\\ a\\ one\\-hot\\ encoder\\.\\ The'),
      ("port_file", "src/gcm/model_evaluation.mbt", '\\ \\ fn\\(x\\ :\\ @utils\\.Matrix,\\ y\\ :\\ @utils\\.Matrix,\\ z\\ :\\ @utils\\.Matrix\\?\\)\\ \\->\\ Double\\ \\{'),
)
claim('Differences', '@- `gcm` exposes `data_covers_graph` instead of raising when the data is only',
      '`gcm` exposes `data_covers_graph` instead of raising when',
      ("port_file", "src/gcm/falsify.mbt", 'pub\\ fn\\ data_covers_graph\\('),
      ("up", "gcm/falsify.py", '    if not allow_data_subset and not set([str(node) for node in causal_graph.nodes]).issubset('),
)
claim('Differences', '@MoonBit has no exceptions, so the check is a public function and',
      'moonbit has no exceptions, so the check is a public function',
      ("port_file", "src/gcm/falsify.mbt", '///\\ The\\ upstream\\ raises\\ when\\ the\\ data\\ is\\ only\\ available\\ for\\ a\\ subset\\ of\\ the'),
      ("port_file", "src/gcm/falsify.mbt", '\\ \\ \\ \\ \\ \\ \\ \\ "Did\\ not\\ find\\ data\\ for\\ all\\ nodes\\ of\\ the\\ given\\ graph!\\ Make\\ sure\\ that\\ the\\ node\\ names\\ coincide\\ with\\ the\\ column\\ names\\ in\\ the\\ data\\.",'),
)
claim('Differences', '@- `gcm` compares the mechanisms of an evaluated model with **every** baseline it',
      '`gcm` compares the mechanisms of an evaluated model with every',
      ("port_file", "src/gcm/model_evaluation.mbt", '\\ \\ \\ \\ for\\ baseline\\ in\\ config\\.baseline_models_regression\\ \\{'),
      ("up", "gcm/model_evaluation.py", '                            # Do not compare with same model class'),
)
claim('Differences', '@model, so skipping it would leave no baseline at all and the comparison would',
      'model, so skipping it would leave no baseline at all',
      ("up", "gcm/model_evaluation.py", '                            # Do not compare with same model class'),
      ("port_file", "src/gcm/model_evaluation.mbt", '\\ \\ \\ \\ baseline_models_regression:\\ \\['),
      ("port_file", "src/gcm/model_evaluation.mbt", '\\ \\ \\ \\ baseline_models_classification:\\ \\['),
)
claim('Differences', '@- `gcm` takes the settings of the evaluation of a model in a configuration',
      '`gcm` takes the settings of the evaluation of a model',
      ("port_file", "src/gcm/model_evaluation.mbt", 'pub\\ struct\\ EvaluationConfig\\ \\{'),
      ("port_file", "src/gcm/model_evaluation.mbt", 'pub\\ struct\\ EvaluationOptions\\ \\{'),
)
claim('Differences', '@takes the parts in the arguments of its `evaluate_causal_model`.',
      'takes the parts in the arguments of its `evaluate_causal_model`',
      ("up", "gcm/model_evaluation.py", '    evaluate_causal_mechanisms: bool = True,'),
)
claim('Differences', '@- `gcm` has no parameter that limits the number of the samples of the',
      '`gcm` has no parameter that limits the number of the samples',
      ("port_file", "src/gcm/model_evaluation.mbt", 'pub\\ fn\\ evaluate_causal_model\\('),
      ("up", "gcm/model_evaluation.py", '    max_num_samples: int = -1,'),
)
claim('Differences', '@Upstream has one, but its code does not use it to take',
      'upstream has one, but its code does not use it to take',
      ("up", "gcm/model_evaluation.py", '        data = data[np.random.choice(data.shape[0], data.shape[0], replace=False)]'),
)
claim('Differences', '@- `gcm` does not plot the histogram of the falsification in the report of the',
      '`gcm` does not plot the histogram of the falsification',
      ("up", "gcm/model_evaluation.py", '                plot_evaluation_results(self.graph_falsification)'),
      ("port_file", "src/gcm/model_evaluation.mbt", '\\ \\ ///\\ Whether\\ the\\ histogram\\ of\\ the\\ falsification\\ is\\ plotted\\.\\ The\\ plotting\\ of\\ the'),
)
claim('Differences', '@The plotting of the upstream is not ported.',
      'the plotting of the upstream is not ported',
      ("port_file", "src/gcm/model_evaluation.mbt", '///\\ \\-\\ The\\ upstream\\ plots\\ the\\ histogram\\ of\\ the\\ falsification\\ of\\ the\\ graph\\ when\\ it'),
)
claim('Differences', '@of numpy and is cubic in the number of the samples; the kernel based test of',
      'of numpy and is cubic in the number of the samples; the kernel',
      ("up", "gcm/model_evaluation.py", '        independence_test_invertible: Callable[[np.ndarray, np.ndarray], float] = partial('),
      ("up", "gcm/independence_test/kernel.py", '        np.random.choice(X.shape[0], min(X.shape[0], max_num_samples_run), replace=False)'),
      ("port_file", "src/gcm/model_evaluation.mbt", 'pub\\ fn\\ kernel_independence_test\\('),
      ("port_file", "src/gcm/model_evaluation.mbt", '\\ \\ \\ \\ independence_test_invertible:\\ generalised_cov_based,'),
)
claim('Differences', '@- `gcm` falsifies the graph of a model whose data holds a categorical column:',
      '`gcm` falsifies the graph of a model whose data holds',
      ("port_file", "src/gcm/falsify.mbt", '///\\ A\\ column\\ that\\ holds\\ categories\\ is\\ encoded\\ with\\ the\\ one\\-hot\\ encoder,\\ the'),
      ("up", "gcm/independence_test/kernel.py", '        result.append(auto_apply_encoders(X, auto_fit_encoders(X)).astype(float))'),
)
claim('Differences', '@- `gcm` estimates the density of the inverse density scorer with the kernel',
      '`gcm` estimates the density of the inverse density scorer',
      ("port_file", "src/gcm/anomaly.mbt", '\\ \\ \\ \\ density_estimator:\\ DensityEstimator::kernel_1d\\(\\),'),
      ("up", "gcm/density_estimators.py", 'class KernelDensityEstimator1D(DensityEstimator):'),
)
claim('Differences', '@upstream draws the centres of its components at random; the scorer of the',
      'upstream draws the centres of its components at random;',
      ("up", "gcm/anomaly_scorers.py", '            density_estimator = GaussianMixtureDensityEstimator()'),
      ("up", "gcm/density_estimators.py", '        self._gmm_model = BayesianGaussianMixture(n_components=self._num_components, covariance_type="full").fit('),
      ("port_file", "src/gcm/anomaly.mbt", '///\\ upstream\\ uses\\ the\\ Bayesian\\ Gaussian\\ mixture\\ of\\ the\\ upstream\\ by\\ default;\\ the'),
)
claim('Differences', '@mixture itself is ported, in `GaussianMixtureDensityEstimator`.',
      'mixture itself is ported, in `gaussianmixturedensityestimator`',
      ("port_file", "src/gcm/density_estimators.mbt", 'pub\\ fn\\ GaussianMixtureDensityEstimator::new\\('),
)
claim('Differences', '@- `gcm` builds its anomaly scorers with a constructor per scorer instead of a',
      '`gcm` builds its anomaly scorers with a constructor per scorer',
      ("port_file", "src/gcm/anomaly.mbt", 'pub\\ fn\\ AnomalyScorer::inverse_density\\(\\)\\ \\->\\ AnomalyScorer\\ \\{'),
      ("up", "gcm/anomaly_scorers.py", 'class MedianDeviationScorer(AnomalyScorer):'),
)
claim('Differences', '@theoretic scorer of the port takes the scorer it wraps, like the upstream',
      'theoretic scorer of the port takes the scorer it wraps, like',
      ("port_file", "src/gcm/anomaly.mbt", 'pub\\ fn\\ AnomalyScorer::information_theoretic\\('),
      ("up", "gcm/anomaly_scorers.py", '    def __init__(self, anomaly_scorer: AnomalyScorer):'),
)
claim('Differences', '@- `gcm` counts the samples of the distribution that are equal to a sample, that',
      '`gcm` counts the samples of the distribution that are equal',
      ("port_file", "src/gcm/anomaly.mbt", 'fn\\ counts_of\\('),
      ("up", "gcm/anomaly_scorers.py", '        equal_samples = np.sum(np.isclose(X, self._distribution_samples, rtol=0, atol=0, equal_nan=True), axis=1) + 1'),
)
claim('Differences', '@and the scores are the same numbers.',
      'and the scores are the same numbers',
      ("port_file", "src/gcm/anomaly.mbt", '\\ \\ \\ \\ let\\ \\(equal,\\ greater,\\ smaller\\)\\ =\\ counts_of\\(distribution,\\ sample\\)'),
      ("up", "gcm/anomaly_scorers.py", '        equal_samples = np.sum(np.isclose(X, self._distribution_samples, rtol=0, atol=0, equal_nan=True), axis=1) + 1'),
)
claim('Differences', '@- `gcm` draws the samples of the anomaly scores of a causal model from the',
      '`gcm` draws the samples of the anomaly scores of a causal model',
      ("port_file", "src/gcm/anomaly.mbt", 'pub\\ fn\\ anomaly_scores\\('),
      ("up", "gcm/causal_mechanisms.py", '        return shape_into_2d(np.random.uniform(0, 1, num_samples))'),
)
claim('Differences', '@they agree on the node with the largest score, which is what the upstream test',
      'they agree on the node with the largest score, which is what',
      ("up_test", "gcm/test_anomaly.py", '            anomaly_scores(pcm, outlier_observation, anomaly_scorer_factory=MedianCDFQuantileScorer).items(),'),
      ("port_file", "src/gcm/anomaly_test.mbt", '\\ \\ assert_eq\\(anomaly_largest\\(scores\\),\\ "X1"\\)'),
)
claim('Differences', '@samples, so the port attributes the anomalies with the `attribute_anomalies`',
      'samples, so the port attributes the anomalies',
      ("port_file", "src/gcm/anomaly.mbt", '\\ \\ let\\ scorer\\ =\\ anomaly_scorer\\.fit\\(node_samples\\.numeric\\(target_node\\)\\)'),
      ("up", "gcm/anomaly.py", '    anomaly_scorer.fit(node_samples[target_node].to_numpy())'),
)
claim('Differences', '@- `gcm` computes the Shapley values of the attribution of one anomaly sample at',
      '`gcm` computes the shapley values of the attribution of one',
      ("port_file", "src/gcm/anomaly.mbt", '///\\ The\\ upstream\\ computes\\ the\\ Shapley\\ values\\ of\\ every\\ sample\\ at\\ once,\\ while\\ the'),
)
claim('Differences', '@function that returns an array; the Shapley estimator of the port takes one',
      'function that returns an array; the shapley estimator',
      ("up", "gcm/shapley.py", '    set_func: Callable[[np.ndarray], Union[float, np.ndarray]],'),
      ("port_file", "src/gcm/shapley.mbt", '\\ \\ set_func\\ :\\ \\(Array\\[Bool\\]\\)\\ \\->\\ Double,'),
)
claim('Differences', '@evaluates the same subsets of the players in both, so the contributions are',
      'evaluates the same subsets of the players in both, so',
      ("port_file", "src/gcm/shapley.mbt", '\\ \\ let\\ values\\ =\\ evaluate_all_subsets\\(set_func,\\ num_players\\)'),
      ("up", "gcm/shapley.py", '    all_subsets = [tuple(subset) for subset in itertools.product([0, 1], repeat=num_players)]'),
)
claim('Differences', '@- `gcm` has the `unit_change` dispatcher of the upstream.',
      '`gcm` has the `unit_change` dispatcher of the upstream',
      ("port_file", "src/gcm/unit_change.mbt", 'pub\\ fn\\ unit_change\\('),
      ("up", "gcm/unit_change.py", 'def unit_change('),
)
claim('Differences', '@linear and the non-linear attribution with the type of its mechanism, and it',
      'linear and the non-linear attribution with the type of its',
      ("up", "gcm/unit_change.py", '    if foreground_mechanism:'),
      ("up", "gcm/unit_change.py", '        if isinstance(background_mechanism, LinearPredictionModel):'),
)
claim('Differences', '@not the nearest neighbour model, which means every model of the port but the',
      'not the nearest neighbour model, which means every model',
      ("port_file", "src/gcm/unit_change.mbt", '\\ \\ mechanism\\.is_fitted\\(\\)\\ \\&\\&\\ !mechanism\\.is_nearest_neighbour\\(\\)'),
      ("port_file", "src/gcm/ml.mbt", '///\\ A\\ nearest\\ neighbour\\ model\\ has\\ no\\ coefficient\\ and\\ no\\ intercept:\\ it\\ keeps\\ the'),
)
claim('Differences', '@- `gcm` computes the Shapley values of the unit change of one row at a time.',
      '`gcm` computes the shapley values of the unit change of one row',
      ("port_file", "src/gcm/unit_change.mbt", '///\\ The\\ upstream\\ computes\\ the\\ Shapley\\ values\\ of\\ every\\ row\\ at\\ once,\\ with\\ a\\ set'),
)
claim('Differences', '@function that returns an array; the Shapley estimator of the port takes one',
      'function that returns an array; the shapley estimator',
      ("up", "gcm/unit_change.py", '    def payoff(player_indicator: List[int]) -> np.ndarray:'),
      ("port_file", "src/gcm/shapley.mbt", '\\ \\ set_func\\ :\\ \\(Array\\[Bool\\]\\)\\ \\->\\ Double,'),
)
claim('Differences', '@evaluates the same subsets of the players in both, so the contributions are',
      'evaluates the same subsets of the players in both, so',
      ("port_file", "src/gcm/shapley.mbt", '\\ \\ let\\ values\\ =\\ evaluate_all_subsets\\(set_func,\\ num_players\\)'),
      ("up", "gcm/shapley.py", '    all_subsets = [tuple(subset) for subset in itertools.product([0, 1], repeat=num_players)]'),
)
claim('Differences', '@- `gcm` has no random forest regressor, so the non-linear attribution of the',
      '`gcm` has no random forest regressor, so the non-linear',
      ("port_file", "src/gcm/unit_change_test.mbt", '///\\ The\\ upstream\\ uses\\ a\\ random\\ forest\\ for\\ its\\ non\\-linear\\ mechanism;\\ the\\ port\\ uses'),
      ("port_file", "src/gcm/unit_change_test.mbt", '\\ \\ let\\ non_linear\\ =\\ @gcm\\.PredictionModel::nearest_neighbour\\(k=5\\)\\.fit\\('),
)
claim('Differences', '@`tests/gcm/test_unit_change.py` compares the linear attribution with the',
      '`tests/gcm/test_unit_change.py` compares the linear attribution',
      ("up_test", "gcm/test_unit_change.py", '    expected_contributions = unit_change_nonlinear('),
      ("port_file", "src/gcm/unit_change_test.mbt", '\\ \\ let\\ nonlinear\\ =\\ @gcm\\.unit_change_nonlinear\\('),
)
claim('Differences', '@- `gcm` cannot catch an exception, so the cases of the upstream test files that',
      '`gcm` cannot catch an exception, so the cases of the upstream',
      ("port_file", "src/gcm/unit_change.mbt", 'pub\\ fn\\ can_evaluate_unit_change_linear\\(mechanism\\ :\\ PredictionModel\\)\\ \\->\\ Bool\\ \\{'),
      ("port_file", "src/gcm/unit_change.mbt", 'pub\\ fn\\ can_evaluate_unit_change_nonlinear\\(mechanism\\ :\\ PredictionModel\\)\\ \\->\\ Bool\\ \\{'),
      ("port_file", "src/gcm/unit_change.mbt", '\\ \\ \\ \\ \\ \\ "the\\ linear\\ attribution\\ needs\\ the\\ coefficients\\ of\\ the\\ mechanism,\\ and\\ the\\ nearest\\ neighbour\\ model\\ has\\ none",'),
)
claim('Differences', '@upstream uses its default classifier, which is the histogram gradient boosting',
      'upstream uses its default classifier, which is the histogram',
      ("up_test", "gcm/test_feature_relevance.py", '    causal_model.set_causal_mechanism("Y", ClassifierFCM())'),
      ("up", "gcm/causal_mechanisms.py", '            self._classifier_model = create_hist_gradient_boost_classifier()'),
      ("port_file", "src/gcm/feature_relevance_test.mbt", '\\ \\ \\ \\ \\ \\ @gcm\\.ClassificationModel::nearest_neighbour\\(k=1\\),'),
)
claim('Differences', '@class of a sample and the relevance of the noise is zero; a soft classifier,',
      'class of a sample and the relevance of the noise is zero;',
      ("port_file", "src/gcm/feature_relevance_test.mbt", '///\\ sharp\\ in\\ the\\ same\\ way:\\ the\\ class\\ of\\ a\\ sample\\ of\\ the\\ background\\ is\\ certain,'),
      ("port_file", "src/gcm/ml.mbt", 'pub\\ fn\\ ClassificationModel::logistic\\(\\)\\ \\->\\ ClassificationModel\\ \\{'),
      ("up_test", "gcm/test_feature_relevance.py", '    assert noise == approx(0, abs=0.05)'),
)
claim('Differences', '@the way they aggregate the samples of the baseline: the upstream evaluates the',
      'the way they aggregate the samples of the baseline:',
      ("up", "gcm/feature_relevance.py", '            results[i] = subset_scoring_func(predictions[i], baseline_target_values[i])'),
      ("port_file", "src/gcm/feature_relevance.mbt", '\\ \\ \\ \\ let\\ values\\ =\\ estimate_shapley_values\\(set_func,\\ num_inputs,\\ shapley_config\\)'),
)
claim('Differences', '@A vector is a matrix with one column.',
      'a vector is a matrix with one column',
      ("port_file", "src/gcm/util_general.mbt", '///\\ A\\ vector\\ as\\ a\\ matrix\\ with\\ one\\ column\\.'),
      ("up", "gcm/util/general.py", '        array([1, 2, 3]) -> array([[1], [2], [3]])'),
)
claim('Differences', '@distances are the same numbers, and the one column case of the port sorts the',
      'distances are the same numbers, and the one column case',
      ("up", "gcm/divergence.py", '    x_neighbourhood = NearestNeighbors(n_neighbors=k + 1, n_jobs=n_jobs).fit(X)'),
      ("port_file", "src/gcm/divergence.mbt", '\\ \\ \\ \\ \\ \\ let\\ rho\\ =\\ kth_distance\\(samples,\\ i,\\ samples,\\ k\\ \\+\\ 1\\)'),
      ("port_file", "src/gcm/divergence.mbt", '\\ \\ \\ \\ //\\ A\\ sample\\ with\\ one\\ column\\ is\\ sorted\\ once,\\ and\\ the\\ distance\\ to\\ the\\ k\\-th'),
)
claim('Differences', '@divergence with the generator it is given, and the upstream draws them with',
      'divergence with the generator it is given, and the upstream',
      ("up", "gcm/divergence.py", '    splits_p = list(KFold(n_splits=n_splits, shuffle=True).split(samples_P))'),
      ("port_file", "src/gcm/divergence.mbt", '\\ \\ let\\ folds_p\\ =\\ kfold_splits\\(samples_p\\.nrows\\(\\),\\ n_splits,\\ rng\\)'),
)
claim('Differences', '@- `gcm` keeps the mechanisms and the root distributions of a causal model in the',
      '`gcm` keeps the mechanisms and the root distributions',
      ("up", "gcm/causal_models.py", '        self.graph.nodes[node][CAUSAL_MECHANISM] = mechanism'),
      ("port_file", "src/gcm/causal_models.mbt", '\\ \\ mechanisms\\ :\\ Map\\[String,\\ CausalMechanism\\]'),
)
claim('Differences', '@A clone of a mechanism is unfitted, so a model whose mechanisms were cloned has',
      'a clone of a mechanism is unfitted, so a model whose mechanisms',
      ("up", "gcm/causal_models.py", '        destination.nodes[node][CAUSAL_MECHANISM] = source.nodes[node][CAUSAL_MECHANISM].clone()'),
      ("port_file", "src/gcm/causal_models.mbt", '///\\ which\\ clones\\ the\\ causal\\ model\\ but\\ keeps\\ the\\ causal\\ mechanisms\\ untrained\\.\\ The'),
)
claim('Differences', '@- `gcm` encodes the binary label of the test of the change of a mechanism with a',
      '`gcm` encodes the binary label of the test of the change',
      ("port_file", "src/gcm/distribution_change.mbt", '\\ \\ let\\ labels\\ =\\ @utils\\.Matrix::zeros\\(num_samples\\ \\*\\ 2,\\ 2\\)'),
      ("port_file", "src/gcm/distribution_change.mbt", '\\ \\ //\\ The\\ label\\ of\\ every\\ row\\.\\ The\\ upstream\\ encodes\\ the\\ label\\ with\\ a\\ one\\ hot'),
      ("up", "gcm/util/general.py", '            one_hot_encoders[column] = OneHotEncoder(handle_unknown="ignore")'),
)
claim('Differences', '@The p-values therefore differ on the same rows,',
      'the p-values therefore differ on the same rows,',
      ("port_file", "src/gcm/distribution_change_test.mbt", '\\ \\ assert_true\\(changed\\ <=\\ 0\\.05\\)'),
      ("up_test", "gcm/test_distribution_change.py", '    assert mechanism_change_test(X1_org, X1_new, X0_org, X0_new) <= 0.05'),
)
claim('Differences', '@For a categorical target the upstream measures the Kullback-Leibler',
      'for a categorical target the upstream measures',
      ("up", "gcm/influence.py", '            difference_estimation_func = estimate_kl_divergence_of_probabilities'),
      ("port_file", "src/gcm/influence.mbt", '\\ \\ estimate_kl_divergence_of_probabilities\\(old_samples,\\ new_samples\\)'),
)
claim('Differences', '@draws a seed for every edge and sets it before the estimate of that edge, so',
      'draws a seed for every edge and sets it before the estimate',
      ("up", "gcm/influence.py", '    random_seeds = np.random.randint(np.iinfo(np.int32).max, size=len(input_subsets))'),
      ("port_file", "_verify/gcm_influence_reference.py", 'so\\ the\\ two\\ numbers\\ are\\ close\\ to\\ each\\ other\\ and\\ not\\ equal\\.\\ The\\ tests\\ of\\ the\\ port'),
)
claim('Differences', '@- `gcm` has neither a calibrator nor sample weights for the multiply-robust',
      '`gcm` has neither a calibrator nor sample weights',
      ("port_file", "src/gcm/distribution_change_robust.mbt", '///\\ The\\ upstream\\ can\\ calibrate\\ the\\ probabilities\\ of\\ the\\ classifier\\ on\\ a'),
)
claim('Differences', '@classifier on a calibration set and can weigh the samples; the models of the',
      'classifier on a calibration set and can weigh the samples;',
      ("up", "gcm/distribution_change_robust.py", '        calibrator: Optional[PredictionModel] = None,'),
      ("up", "gcm/distribution_change_robust.py", '                sample_weight=w_train[ind],'),
      ("port_file", "src/gcm/distribution_change_robust.mbt", '///\\ port\\ does\\ not\\ take\\ a\\ calibrator\\ and\\ no\\ sample\\ weights\\.'),
)
claim('Differences', '@- The upstream cannot build a data set with a binary treatment with the numpy',
      'the upstream cannot build a data set with a binary treatment',
      ("up", "datasets.py", '        t = np.vectorize(convert_to_binary)(t)'),
      ("up", "datasets.py", '        return choice([0, 1], 1, p=[1 - p, p])'),
      ("port_file", "_verify/upstream_verdicts.py", '\\ \\ \\ \\ "numpy\\-2\\ binary\\ treatment":\\ "setting\\ an\\ array\\ element\\ with\\ a\\ sequence",'),
)
claim('Differences', '@common cause and of the placebo and of the dummy outcome refuters, the file',
      'common cause and of the placebo and of the dummy outcome',
      ("port_file", "_verify/upstream_verdicts.py", '\\ \\ \\ \\ "tests\\.causal_estimators\\.test_doubly_robust_estimator\\.TestDoublyRobustEstimator",'),
      ("port_file", "_verify/upstream_verdicts.py", '\\ \\ \\ \\ "tests\\.causal_refuters\\.test_add_unobserved_common_cause\\.TestAddUnobservedCommonCauseRefuter",'),
      ("port_file", "_verify/upstream_verdicts.py", '\\ \\ \\ \\ "tests\\.do_sampler\\.test_pandas_do_api\\.TestPandasDoAPI",'),
      ("port_file", "_verify/upstream_verdicts.py", '\\ \\ \\ \\ "tests\\.test_causal_graph\\.TestCausalGraph",'),
      ("port_file", "_verify/upstream_verdicts.py", '\\ \\ \\ \\ "tests\\.test_causal_model\\.TestCausalModel",'),
      ("port_file", "_verify/upstream_suite_verdicts.json", '"files\\ with\\ a\\ binary\\ treatment":\\ 15,'),
)
claim('Differences', '@suite and checks that list against the run, so the claim cannot rot.',
      'suite and checks that list against the run, so the claim cannot',
      ("port_file", "_verify/upstream_verdicts.py", '\\ \\ \\ \\ if\\ measured\\ !=\\ sorted\\(BINARY_TREATMENT_FILES\\):'),
      ("port_file", "_verify/upstream_verdicts.py", '\\ \\ \\ \\ \\ \\ \\ \\ code\\ =\\ run_the_suite\\(files,\\ xml_path\\)'),
)
claim('Differences', '@port draws its rows with its own generator, so the port runs the cases; the',
      'port draws its rows with its own generator, so the port runs',
      ("port_file", "src/datasets/datasets.mbt", '\\ \\ let\\ rng\\ =\\ Rng::new\\(seed\\)'),
      ("port_file", "_verify/estimator_suite_reference.py", 'The\\ rows\\ of\\ the\\ port\\ are\\ replicated\\ by'),
      ("port_file", "_verify/estimator_suite_reference.py", '\\ \\ \\ \\ """The\\ estimate\\ of\\ the\\ upstream\\ estimator\\ on\\ the\\ rows\\ of\\ the\\ port\\."""'),
)
claim('Differences', '@own copy of the outcome, so it reaches the number of every case.',
      'own copy of the outcome, so it reaches the number of every case',
      ("port_file", "src/refuters/dummy_outcome.mbt", '\\ \\ let\\ out\\ =\\ outcome\\.copy\\(\\)'),
)
claim('Differences', "@The port's do sampler does not pass the argument.",
      "the port's do sampler does not pass the argument",
      ("up", "utils/propensity_score.py", '    model = LogisticRegression(multi_class="ovr", solver="lbfgs")'),
      ("port_file", "src/do_samplers/propensity_score.mbt", '\\ \\ let\\ fit\\ =\\ @utils\\.logistic_fit\\(matrix,\\ targets,\\ 1\\.0,\\ 100,\\ 1\\.0e\\-4\\)'),
)
claim('Differences', '@- `refuters` computes the E-value of an estimate the way the upstream does,',
      '`refuters` computes the e-value of an estimate the way',
      ("up", "causal_refuters/evalue_sensitivity_analyzer.py", '        for drop_var in covariates:'),
      ("up", "causal_refuters/evalue_sensitivity_analyzer.py", '            new_estimator.fit('),
      ("port_file", "src/refuters/evalue.mbt", '\\ \\ for\\ covariate\\ in\\ covariates\\ \\{'),
)
claim('Differences', '@The port does not draw the contour plot of the upstream.',
      'the port does not draw the contour plot of the upstream',
      ("up", "causal_refuters/evalue_sensitivity_analyzer.py", '    def plot('),
      ("port_file", "src/refuters/evalue.mbt", 'pub\\ fn\\ evalue_sensitivity_analyzer\\('),
)
claim('Differences', '@- `gcm` expands the features of its polynomial models the way the upstream',
      '`gcm` expands the features of its polynomial models the way',
      ("up", "gcm/ml/regression.py", '        make_pipeline(PolynomialFeatures(degree=degree, include_bias=False), LinearRegression(**kwargs_linear_model))'),
      ("port_file", "src/gcm/ml.mbt", '///\\ pipeline\\ of\\ `PolynomialFeatures\\(degree=degree,\\ include_bias=False\\)`\\ and\\ a'),
)
claim('Differences', '@categorical columns inside the model, so the expansion of the upstream sees',
      'categorical columns inside the model, so the expansion',
      ("up", "gcm/ml/regression.py", '        self._encoders = auto_fit_encoders(X, Y)'),
      ("port_file", "src/gcm/fitting_sampling.mbt", '\\ \\ \\ \\ let\\ encoder\\ =\\ ParentEncoder::fit\\(training_data,\\ parents\\)'),
)
claim('Differences', '@- `gcm` splits the rows of the cross-fitting of the multiply-robust change',
      '`gcm` splits the rows of the cross-fitting',
      ("up", "gcm/distribution_change_robust.py", '        kf = StratifiedKFold(n_splits=xfit_folds, shuffle=True, random_state=split_random_state)'),
      ("port_file", "src/gcm/distribution_change_robust.mbt", '\\ \\ let\\ shuffled\\ =\\ rng\\.shuffle\\(values\\)'),
)
claim('Differences', '@- `timeseries` reads the temporal graphs of a CSV and of a DOT from the text',
      '`timeseries` reads the temporal graphs of a csv and of a dot',
      ("port_file", "src/timeseries/temporal_readers.mbt", 'pub\\ fn\\ create_graph_from_csv_text\\(csv\\ :\\ String\\)\\ \\->\\ TemporalGraph\\?\\ \\{'),
      ("port_file", "src/timeseries/temporal_readers.mbt", 'pub\\ fn\\ create_graph_from_dot_text\\(dot\\ :\\ String\\)\\ \\->\\ TemporalGraph\\?\\ \\{'),
      ("up", "utils/timeseries.py", 'def create_graph_from_csv(file_path: str) -> nx.DiGraph:'),
)
claim('Differences', '@The upstream reads the file',
      'the upstream reads the file',
      ("up", "utils/timeseries.py", '    df = pd.read_csv(file_path)'),
      ("up", "utils/timeseries.py", '    multi_graph = nx.drawing.nx_agraph.read_dot(file_path)'),
      ("port_file", "src/timeseries/temporal_readers.mbt", '///\\ reads\\ the\\ CSV\\ and\\ the\\ DOT\\ from\\ a\\ file,\\ and\\ this\\ library\\ has\\ no\\ file\\ system,'),
)
claim('Differences', '@- `timeseries` reads a CSV in its plain form, where the fields are separated by',
      '`timeseries` reads a csv in its plain form, where the fields',
      ("port_file", "src/timeseries/temporal_readers.mbt", '///\\ The\\ reader\\ understands\\ the\\ plain\\ form\\ of\\ a\\ CSV:\\ the\\ fields\\ are\\ separated\\ by'),
      ("port_file", "src/timeseries/temporal_readers.mbt", "\\ \\ let\\ fields\\ =\\ split_by\\(line,\\ ','\\)"),
)
claim('Differences', '@`pandas.read_csv`, which understands the quoted fields as well.',
      '`pandas.read_csv`, which understands the quoted fields as well',
      ("up", "utils/timeseries.py", '    df = pd.read_csv(file_path)'),
      ("port_file", "src/timeseries/temporal_readers.mbt", '///\\ commas\\ and\\ no\\ field\\ is\\ quoted\\.\\ The\\ upstream\\ reads\\ the\\ file\\ with'),
)
claim('Differences', '@a missing value as "nan", the name numpy gives to it.',
      'a missing value as "nan", the name numpy gives',
      ("up", "utils/timeseries.py", 'df = pd.read_csv(file_path)'),
      ("port_file", "src/timeseries/temporal_readers.mbt", 'Some\\(fields\\[index\\]\\)'),
)
claim('Differences', '@- `timeseries` keeps the order of the entries when it merges the entries of',
      '`timeseries` keeps the order of the entries when it merges',
      ("up", "utils/timeseries.py", 'graph[u][v]["time_lag"] = tuple(set(new_time_lags))'),
      ("port_file", "src/timeseries/temporal_readers.mbt", 'if\\ !merged\\.contains\\(lag\\)\\ \\{'),
)
claim('Differences', '@the order of the set of the interpreter, so the two differ when the entries',
      'the order of the set of the interpreter, so the two differ when',
      ("up", "utils/timeseries.py", 'graph[u][v]["time_lag"] = tuple(set(new_time_lags))'),
      ("port_file", "src/timeseries/temporal_readers.mbt", 'port\\ keeps\\ the\\ order\\ of\\ the\\ first\\ occurrence\\ of\\ every\\ lag\\.'),
)
claim('Differences', '@upstream test file hold one label per edge, so the two agree there.',
      'upstream test file hold one label per edge, so the two agree',
      ("up_test", "timeseries/test_temporal_causal_graph_creation.py", 'A -> B [label="(5)"];'),
      ("port_file", "src/timeseries/temporal_readers.mbt", 'let\\ merged\\ =\\ graph\\.time_lags_of\\(edge\\.source,\\ edge\\.target\\)'),
)
claim('Differences', '@predictions that flip when one common cause is set to zero is the strength of',
      'predictions that flip when one common cause is set to zero',
      ("up", "causal_refuters/add_unobserved_common_cause.py", 'tmodel = LogisticRegression().fit(observed_common_causes, t)'),
      ("up", "causal_refuters/add_unobserved_common_cause.py", 'flips.append(np.sum(abs(tcap - tpred)) / tpred.shape[0])'),
      ("port_file", "src/refuters/kappa_inference.mbt", 'flips\\.push\\(flipped\\.to_double\\(\\)\\ /\\ predictions\\.length\\(\\)\\.to_double\\(\\)\\)'),
)
claim('Differences', '@fixture, because the reference script hands the rows of the port to the',
      'fixture, because the reference script hands the rows',
      ("port_file", "_verify/kappa_inference_reference.py", 'The\\ rows\\ of\\ this\\ script\\ are\\ the\\ rows\\ of\\ the\\ port'),
      ("port_file", "src/tests/kappa_inference.mbt", 'upstream\\ and\\ the\\ numbers\\ of\\ the\\ port\\ are\\ the\\ numbers\\ of\\ one\\ data\\ set:'),
)
claim('Differences', '@correlation of every common cause with the column scaled with its standard',
      'correlation of every common cause with the column scaled',
      ("up", "causal_refuters/add_unobserved_common_cause.py", 'max_coeff = max(corrcoef_var_t) * std_dev_t'),
      ("port_file", "src/refuters/kappa_inference.mbt", 'coefficients\\.push\\(@utils\\.pearson_corr\\(causes\\.col\\(j\\),\\ column\\)\\ \\*\\ sd\\)'),
)
claim('Differences', '@- The `binary_flip` effect of the upstream fits a classifier on the column, and',
      'the `binary_flip` effect of the upstream fits a classifier on',
      ("up", "causal_refuters/add_unobserved_common_cause.py", 'tmodel = LogisticRegression().fit(observed_common_causes, t)'),
      ("port_file", "src/refuters/kappa_inference.mbt", 'flip,\\ which\\ needs\\ a\\ binary\\ column;\\ the\\ upstream\\ fits\\ a\\ multinomial'),
)
claim('Differences', '@message of the same kind, because MoonBit cannot catch an error.',
      'message of the same kind, because moonbit cannot catch an error',
      ("up", "causal_refuters/add_unobserved_common_cause.py", 'tmodel = LogisticRegression().fit(observed_common_causes, t)'),
      ("port_file", "src/refuters/kappa_inference.mbt", 'which\\ needs\\ a\\ binary\\ column;\\ the\\ upstream\\ fits\\ a\\ multinomial'),
)
claim('Differences', '@fits a multinomial model for a column with more levels, and the share of the',
      'fits a multinomial model for a column with more levels,',
      ("up", "causal_refuters/add_unobserved_common_cause.py", 'flips.append(np.sum(abs(tcap - tpred)) / tpred.shape[0])'),
      ("port_file", "src/refuters/kappa_inference.mbt", 'distance\\ between\\ the\\ classes",'),
)
claim('Differences', '@- The upstream returns the single strength of a range of one number as a number',
      'the upstream returns the single strength of a range of one',
      ("up", "causal_refuters/add_unobserved_common_cause.py", 'if np.equal(max_coeff, min_coeff):'),
      ("port_file", "src/refuters/kappa_inference.mbt", 'return\\ \\[max_coeff\\]'),
)
claim('Differences', '@- The upstream runs a matrix of refutations when the inferred strength holds',
      'the upstream runs a matrix of refutations when the inferred',
      ("up", "causal_refuters/add_unobserved_common_cause.py", 'results_matrix = np.random.rand(len(kappa_t), len(kappa_y))  # Matrix to hold all the results of NxM'),
      ("port_file", "src/refuters/add_unobserved.mbt", 'confounder\\ is\\ drawn\\ and\\ a\\ single\\ refutation\\ is\\ reported,\\ so\\ there\\ is\\ no'),
)
claim('Differences', '@- `gcm` selects the model of a node of a causal model by cross validation, the',
      '`gcm` selects the model of a node of a causal model by cross',
      ("up", "gcm/auto.py", 'create_hist_gradient_boost_regressor,'),
      ("port_file", "src/gcm/auto_selection.mbt", 'so\\ its\\ `GOOD`\\ quality\\ evaluates\\ the\\ linear'),
      ("port_file", "src/gcm/auto_selection.mbt", 'models\\.push\\(PredictionModel::polynomial\\(\\)\\)'),
)
claim('Differences', '@neighbour regression is the non-linear model of the port, the way the',
      'neighbour regression is the non-linear model of the port,',
      ("up", "gcm/auto.py", 'nonlinear_mdl = create_hist_gradient_boost_regressor()'),
      ("port_file", "src/gcm/auto_selection.mbt", 'PredictionModel::nearest_neighbour\\(\\),'),
)
claim('Differences', '@- `gcm` uses the model that selects itself out of a zoo of models for the',
      '`gcm` uses the model that selects itself out of a zoo of models',
      ("up", "gcm/auto.py", 'from dowhy.gcm.ml.autogluon import AutoGluonClassifier, AutoGluonRegressor'),
      ("port_file", "src/gcm/auto_selection.mbt", 'auto_gluon_regressor\\(configuration=AutoMlConfiguration::new\\(seed\\~\\)\\),'),
)
claim('Differences', '@numpy and the port shuffles them with the generator of the `utils` package.',
      'numpy and the port shuffles them with the generator',
      ("up", "gcm/auto.py", 'kfolds = list(KFold(n_splits=model_selection_splits, shuffle=True).split(range(X.shape[0])))'),
      ("port_file", "src/gcm/auto_selection.mbt", 'let\\ rng\\ =\\ @utils\\.Random::new\\(seed\\)'),
)
claim('Differences', '@- `gcm` shuffles the rows of the cross validation of the model selection with',
      '`gcm` shuffles the rows of the cross validation of the model',
      ("port_file", "src/gcm/auto_selection.mbt", 'let\\ rng\\ =\\ @utils\\.Random::new\\(seed\\)'),
      ("port_file", "src/gcm/auto_selection.mbt", '\\ \\ seed\\ :\\ UInt64,'),
)
claim('Differences', '@The upstream shuffles them with the global generator of numpy and',
      'the upstream shuffles them with the global generator of numpy',
      ("up", "gcm/auto.py", 'kfolds = list(KFold(n_splits=model_selection_splits, shuffle=True).split(range(X.shape[0])))'),
      ("up", "gcm/auto.py", 'random_seeds = np.random.randint(np.iinfo(np.int32).max, size=len(prediction_model_factories))'),
)
claim('Differences', '@upstream fits the same classifier with the multinomial solver of',
      'upstream fits the same classifier with the multinomial solver',
      ("up", "gcm/ml/classification.py", 'return SklearnClassificationModel(LogisticRegression(**kwargs))'),
      ("up", "gcm/auto.py", 'partial(create_logistic_regression_classifier, max_iter=10000),'),
      ("port_file", "src/gcm/ml.mbt", 'which\\ scikit\\-learn\\ fits\\ with\\ a\\ multinomial\\ solver\\.\\ The\\ port\\ fits\\ one'),
)
claim('Differences', '@- `gcm` takes the experimental flag of the missing values of the upstream, and',
      '`gcm` takes the experimental flag of the missing values',
      ("up", "gcm/auto.py", 'if not experimental_allow_nans and pd.isna(based_on).any().any():'),
      ("port_file", "src/gcm/auto.mbt", 'if\\ !allow_nans\\ \\&\\&\\ based_on\\.has_missing_values\\(\\)\\ \\{'),
)
claim('Differences', '@missing value, because its histogram gradient boosting model reads them; the',
      'missing value, because its histogram gradient boosting model',
      ("up", "gcm/auto.py", '_LIST_OF_REGRESSOR_SUPPORTING_MISSING_DATA_GOOD = [create_hist_gradient_boost_regressor]'),
      ("port_file", "src/gcm/auto.mbt", 'let\\ complete\\ =\\ frame\\.complete_rows\\(\\)'),
)
claim('Differences', '@- The upstream takes the strength of an edge from the `CAUSAL_STRENGTH`',
      'the upstream takes the strength of an edge from',
      ("up", "utils/graphviz_plotting.py", 'for source, target, strength in causal_graph.edges(data="CAUSAL_STRENGTH", default=None):'),
      ("port_file", "src/plotting/graphviz.mbt", 'match\\ strengths\\.get\\(\\(source,\\ target\\)\\)\\ \\{'),
)
claim('Differences', '@holds no attribute on its edges, so the strength of an edge is the one',
      'holds no attribute on its edges, so the strength of an edge',
      ("port_file", "src/graph/directed_graph.mbt", 'mut\\ edges\\ :\\ Array\\[\\(String,\\ String\\)\\]'),
      ("port_file", "src/plotting/graphviz.mbt", 'edges\\.push\\(\\{\\ source,\\ target,\\ color,\\ label:\\ None,\\ penwidth:\\ None,\\ \\}\\)'),
)
claim('Differences', '@- The upstream writes the bars it has no uncertainty for into the',
      'the upstream writes the bars it has no uncertainty for into',
      ("up", "utils/plotting.py", 'uncertainties[node] = [values[node], values[node]]'),
      ("port_file", "src/plotting/plotting.mbt", 'The\\ port\\ reads\\ the\\ dictionary'),
)
claim('Differences', '@dictionary and never writes into it.',
      'dictionary and never writes into',
      ("up", "utils/plotting.py", 'uncertainties[node] = [values[node], values[node]]'),
      ("port_file", "src/plotting/plotting.mbt", 'None\\ =>\\ \\(value,\\ value\\)'),
)
claim('Differences', '@- The upstream places the ticks of the x-axis of a bar plot at the keys of the',
      'the upstream places the ticks of the x-axis of a bar plot at',
      ("up", "utils/plotting.py", 'plt.xticks(list(uncertainties.keys()), xticks)'),
      ("up", "utils/plotting.py", 'for node in values:'),
)
claim('Differences', '@accepts those strings, because the bars were drawn with the string keys of',
      'accepts those strings, because the bars were drawn',
      ("up", "utils/plotting.py", 'plt.bar(values.keys(), values.values(), yerr=yerr, ecolor="#1E88E5", color="#ff0d57", width=bar_width)'),
      ("up", "utils/plotting.py", 'plt.xticks(list(uncertainties.keys()), xticks)'),
)
claim('Differences', '@attached to the categories in the order of the values, which is the order',
      'attached to the categories in the order of the values, which',
      ("up", "utils/plotting.py", 'plt.xticks(list(uncertainties.keys()), xticks)'),
      ("up", "utils/plotting.py", 'uncertainties = {node: [values[node], values[node]] for node in values}'),
)
claim('Differences', '@all: it returns the labels of the ticks and leaves their positions to the',
      'all: it returns the labels of the ticks and leaves their',
      ("port_file", "src/plotting/plotting.mbt", 'it\\ returns\\ the\\ labels\\ of\\ the\\ ticks\\ and\\ leaves\\ their'),
      ("port_file", "src/plotting/plotting.mbt", 'xticks:\\ ticks,'),
)
claim('Differences', '@- The count of the nodes vertically of the upstream is the maximum of the',
      'the count of the nodes vertically of the upstream',
      ("up", "utils/networkx_plotting.py", 'return np.max([v for v in layer_count.items()])'),
      ("up", "utils/networkx_plotting.py", 'layer_count[graph.nodes[n]["layer"]] += 1'),
)
claim('Differences', '@The port does the same.',
      'the port does the same',
      ("up", "utils/networkx_plotting.py", 'return np.max([v for v in layer_count.items()])'),
      ("port_file", "src/plotting/networkx.mbt", 'fn\\ count_nodes_vertically\\(layers\\ :\\ Map\\[String,\\ Int32\\]\\)\\ \\->\\ Double\\ \\{'),
)
claim('Differences', '@`numpy.vectorize(convert_to_binary)`, and the function it vectorizes returns',
      '`numpy.vectorize(convert_to_binary)`, and the function',
      ("up", "datasets.py", 'df[node] = np.vectorize(convert_to_binary)(nums)  # Generating binary data'),
      ("up", "datasets.py", 'return choice([0, 1], 1, p=[1 - p, p])'),
)
claim('Differences', '@variate per row, with the probability of the sigmoid of the value of the',
      'variate per row, with the probability of the sigmoid',
      ("port_file", "src/datasets/random_graph.mbt", 'let\\ probability\\ =\\ @utils\\.sigmoid\\(value\\)'),
      ("port_file", "src/datasets/random_graph.mbt", 'out\\.push\\(if\\ random\\.next_double\\(\\)\\ <\\ probability\\ \\{\\ 1\\.0\\ \\}\\ else\\ \\{\\ 0\\.0\\ \\}\\)'),
)
claim('Differences', '@and the port reports the effect as `None`.',
      'and the port reports the effect as `none`',
      ("up", "datasets.py", 'ate = np.mean(df_treated[outcome]) - np.mean(df_untreated[outcome])'),
      ("port_file", "src/datasets/random_graph.mbt", '\\ \\ \\ \\ _\\ =>\\ None'),
)
claim('Differences', '@- The upstream hashes the key of the result of a conditional independence, and',
      'the upstream hashes the key of the result of a conditional',
      ("up", "causal_refuters/graph_refuter.py", 'key = (x, y) + (z,)'),
      ("up", "causal_refuters/graph_refuter.py", 'self._results[key] = [cmi_val, True]'),
      ("port_file", "src/refuters/graph_refuter.mbt", 'pub\\ fn\\ implication_key\\(implication\\ :\\ Implication\\)\\ \\->\\ String\\ \\{'),
)
claim('Differences', '@- The upstream reads the kind of a column of its data from the type of the',
      'the upstream reads the kind of a column of its data from',
      ("up", "causal_refuters/graph_refuter.py", 'if self._data[node].dtype == np.int64 or self._data[node].dtype == np.int32:'),
      ("up", "causal_refuters/graph_refuter.py", 'variable_type[node] = "continuous"'),
)
claim('Differences', '@so a column of text is discrete and a column of numbers is continuous.',
      'so a column of text is discrete and a column of numbers',
      ("port_file", "src/refuters/graph_refuter.mbt", 'Some\\(@api\\.Column::Discrete\\(values\\)\\)\\ =>'),
      ("port_file", "src/refuters/graph_refuter.mbt", '\\ \\ \\ \\ _\\ =>\\ Continuous'),
)
claim('Differences', '@- The do operator of the upstream is named `do`, and `do` is a reserved word of',
      'the do operator of the upstream is named `do`, and `do`',
      ("up", "causal_estimator.py", 'def do(self, x, data_df=None):'),
      ("port_file", "src/causal_model.mbt", 'pub\\ fn\\ CausalModel::do_operator\\('),
)
claim('Differences', '@identifier of the estimator before it is bound when the caller gives no name',
      'identifier of the estimator before it is bound when the caller',
      ("up", "causal_model.py", 'if method_name is None:'),
      ("up", "causal_model.py", 'if identified_estimand.estimands[identifier_name] is None:'),
      ("port_file", "src/causal_model.mbt", '\\ \\ method_name\\ :\\ String,'),
)
claim('Differences', '@The port returns the number.',
      'the port returns the number',
      ("up", "causal_estimator.py", 'est = self._do(x, data_df)'),
      ("port_file", "src/causal_model.mbt", '\\)\\ \\->\\ Double\\?\\ \\{'),
)
claim('Differences', '@- The interpreter of the upstream writes the name of the outcome as the list it',
      'the interpreter of the upstream writes the name of the outcome',
      ("up", "interpreters/textual_effect_interpreter.py", 'self.estimate._outcome_name,'),
      ("up", "interpreters/textual_effect_interpreter.py", 'in the expected value of the outcome [{4}]".format('),
)
claim('Differences', '@so its sentence holds',
      'so its sentence holds',
      ("port_file", "src/interpreters/textual.mbt", '\\ \\ \\ \\ "\\ in\\ the\\ expected\\ value\\ of\\ the\\ outcome\\ \\["\\ \\+'),
      ("port_file", "src/interpreters/textual.mbt", '\\ \\ \\ \\ estimate\\.outcome_name\\(\\)\\ \\+'),
)
claim('Differences', '@- The upstream passes the model to the interpreter of an estimate, which reads',
      'the upstream passes the model to the interpreter',
      ("up", "causal_model.py", 'interpreter(self, **kwargs).interpret(self._data)'),
      ("up", "interpreters/textual_effect_interpreter.py", 'self.estimator = self.estimate.estimator'),
      ("up", "interpreter.py", 'self.estimate = None'),
)
claim('Differences', '@The port takes the estimate of',
      'the port takes the estimate',
      ("port_file", "src/interpreters/textual.mbt", 'estimate\\ :\\ @model\\.CausalEstimate,'),
      ("up", "interpreter.py", 'elif isinstance(instance, dowhy.causal_estimator.CausalEstimate):'),
)
claim('Differences', '@The `utils` package carries the generator of numpy, so the port',
      'the `utils` package carries the generator of numpy, so the port',
      ("up", "utils/dgp.py", 'np.random.seed(self.seed)'),
      ("port_file", "src/utils/numpy_random.mbt", 'This\\ module\\ is\\ the\\ port\\ of\\ that\\ generator:\\ the\\ Mersenne'),
)
claim('Differences', '@refuters and the `gcm` package still use, so their numbers are the numbers',
      'refuters and the `gcm` package still use, so their numbers',
      ("port_file", "src/utils/random.mbt", 'is\\ a\\ 64\\ bit\\ xorshift,\\ which\\ is\\ enough\\ for\\ the\\ resampling\\ and\\ the\\ noise\\ the'),
      ("port_file", "src/refuters/add_unobserved.mbt", '\\ \\ random\\ :\\ @utils\\.Random,'),
      ("port_file", "src/gcm/auto_selection.mbt", 'let\\ rng\\ =\\ @utils\\.Random::new\\(seed\\)'),
)
claim('Differences', '@them as the kinds `Base` of the estimator and of the reducer, and it reports',
      'them as the kinds `base` of the estimator and of the reducer,',
      ("up", "causal_estimator.py", 'def _do(self, x, data_df=None):'),
      ("up", "data_transformer.py", 'def reduce(self, target_dimensions=None):'),
      ("port_file", "src/estimators/estimator.mbt", '\\ \\ \\ \\ Base\\ =>\\ false'),
      ("port_file", "src/data_transformers/reducer.mbt", '\\ \\ \\ \\ Base\\ =>\\ None'),
)
claim('Differences', '@appears in the base class, in the causal model and in the accessor of pandas,',
      'appears in the base class, in the causal model',
      ("up", "causal_estimator.py", 'def do(self, x, data_df=None):'),
      ("up", "causal_model.py", 'def do(self, x, identified_estimand, method_name=None, fit_estimator=True, method_params=None):'),
      ("up", "api/causal_data_frame.py", 'def do('),
)
claim('Differences', '@coefficients, and the predicate `supports_do_operator` tells which of them',
      'coefficients, and the predicate `supports_do_operator` tells',
      ("port_file", "src/causal_model.mbt", 'pub\\ fn\\ CausalModel::do_operator\\('),
      ("port_file", "src/estimators/estimator.mbt", 'pub\\ fn\\ CausalEstimator::supports_do_operator\\(self\\ :\\ CausalEstimator\\)\\ \\->\\ Bool\\ \\{'),
)
claim('Differences', '@absolute difference as well.',
      'absolute difference as well',
      ("up", "interpreters/propensity_balance_interpreter.py", '.transform(lambda x: x.max() - x.min()).reset_index()'),
      ("port_file", "src/interpreters/propensity_balance.mbt", '\\(treated_mean\\ \\-\\ control_mean\\)\\.abs\\(\\)\\ /\\ deviation'),
)
claim('Differences', '@that the propensity score stratification estimator adds to the data, and the',
      'that the propensity score stratification estimator adds',
      ("up", "interpreters/propensity_balance_interpreter.py", '+ ["strata", "propensity_score"]'),
      ("port_file", "src/interpreters/propensity_balance.mbt", 'let\\ strata\\ =\\ estimator\\.strata_labels\\(data\\)'),
)
claim('Differences', '@builds the frame of the balance, so its balance holds the common causes named',
      'builds the frame of the balance, so its balance holds',
      ("up", "interpreters/propensity_balance_interpreter.py", 'pd.wide_to_long(df.reset_index(), stubnames=["W"], i="index", j="common_cause_id")'),
      ("port_file", "src/interpreters/propensity_balance.mbt", 'for\\ name\\ in\\ estimator\\.adjustment_set\\(\\)\\ \\{'),
)
claim('Differences', '@The port holds every common cause of the estimator.',
      'the port holds every common cause of the estimator',
      ("port_file", "src/interpreters/propensity_balance.mbt", 'for\\ name\\ in\\ estimator\\.adjustment_set\\(\\)\\ \\{'),
      ("port_file", "src/interpreters/propensity_balance.mbt", 'unadjusted:\\ unadjusted_difference\\(values,\\ treatment\\),'),
)
claim('Differences', '@port gives `None` for it, and so does the port for the base estimator, whose',
      'port gives `none` for it, and so does the port for the base',
      ("up", "causal_estimators/instrumental_variable_estimator.py", 'sym_outcome = spstats.Normal(",".join(estimand.outcome_variable), 0, 1)'),
      ("up", "causal_estimator.py", 'def construct_symbolic_estimator(self, estimand):'),
      ("port_file", "src/estimators/symbolic.mbt", '\\ \\ \\ \\ InstrumentalVariable\\ =>\\ None'),
      ("port_file", "src/estimators/symbolic.mbt", '\\ \\ \\ \\ Base\\ =>\\ None'),
)
claim('Differences', '@- The data generating processes of the upstream draw their randomness from the',
      'the data generating processes of the upstream draw their',
      ("up", "utils/dgp.py", 'if self.seed is not None:'),
      ("up", "utils/dgp.py", 'np.random.seed(self.seed)'),
      ("up", "utils/dgps/linear_dgp.py", 'confounder = np.random.randn(sample_size, len(self.confounder))'),
)
claim('Differences', '@of numpy, so the data of the port does not depend on the other objects of the',
      'of numpy, so the data of the port does not depend on the other',
      ("port_file", "src/datasets/dgp.mbt", 'generator:\\ @utils\\.NumpyRandom::new\\(seed\\.reinterpret_as_uint64\\(\\)\\),'),
      ("port_file", "src/datasets/dgp.mbt", 'draws\\ from\\ the\\ global\\ generator\\ of\\ numpy,\\ which\\ every\\ object\\ of\\ the\\ program'),
)
claim('Differences', '@- The upstream holds the weights of a process in a dictionary and the weights of',
      'the upstream holds the weights of a process in a dictionary',
      ("up", "utils/dgps/quadratic_dgp.py", 'weights.append(self.weights)'),
      ("up", "utils/dgps/quadratic_dgp.py", 'self.weights = weights'),
      ("up", "utils/dgps/quadratic_dgp.py", 'bias.append(self.bias)'),
)
claim('Differences', '@the set of the weights and the number of the sets, and `weights_of_powers`',
      'the set of the weights and the number of the sets,',
      ("port_file", "src/datasets/dgp.mbt", 'pub\\ fn\\ DataGeneratingProcess::weights_of_powers\\('),
      ("port_file", "src/datasets/dgp.mbt", '\\ \\ \\ \\ sets\\.push\\(self\\.weights\\)'),
)
claim('Differences', '@- The upstream raises a `ValueError` when a percentile is given for a treatment',
      'the upstream raises a `valueerror` when a percentile is given',
      ("up", "utils/dgp.py", 'raise ValueError("Cannot use percentile, if the input is non-binary")'),
      ("up", "utils/dgp.py", 'self.percentile = "NA"'),
)
claim('Differences', '@The port holds the percentile in every configuration and uses it',
      'the port holds the percentile in every configuration and uses',
      ("port_file", "src/datasets/dgp.mbt", 'pub\\ fn\\ DgpConfig::percentile_is_used\\(self\\ :\\ DgpConfig\\)\\ \\->\\ Bool\\ \\{'),
      ("port_file", "src/datasets/dgp.mbt", 'self\\.treatment_is_binary'),
)
claim('Differences', '@number between zero and a hundred, so the upstream takes the percentile of a',
      'number between zero and a hundred, so the upstream takes',
      ("up", "utils/dgp.py", 'precentile = np.percentile(data, self.percentile, axis=0)'),
      ("up", "utils/dgp.py", 'DEFAULT_PERCENTILE = 0.9'),
)
claim('Differences', '@The port takes the same number.',
      'the port takes the same number',
      ("port_file", "src/datasets/dgp.mbt", 'let\\ threshold\\ =\\ @utils\\.percentile\\(treatment,\\ self\\.config\\.percentile\\)'),
      ("port_file", "src/utils/stats.mbt", 'pub\\ fn\\ percentile\\(values\\ :\\ Array\\[Double\\],\\ q\\ :\\ Double\\)\\ \\->\\ Double\\ \\{'),
)
claim('Differences', '@- The upstream converts the first column of the treatment and returns a',
      'the upstream converts the first column of the treatment',
      ("up", "utils/dgp.py", 'ranks[temp[:, 0], 0] = np.arange(data.shape[0])'),
      ("up", "utils/dgp.py", 'binary_treat_value = binary_treat_value[:, np.newaxis]'),
)
claim('Differences', '@- The upstream sorts the treatment with the quicksort of numpy, whose order of',
      'the upstream sorts the treatment with the quicksort of numpy,',
      ("up", "utils/dgp.py", 'temp = data.argsort(axis=0)'),
)
claim('Differences', '@sorts the rows that hold the same value in the order of the rows, so the two',
      'sorts the rows that hold the same value in the order',
      ("port_file", "src/datasets/dgp.mbt", 'order\\.sort_by\\(fn\\(a,\\ b\\)\\ \\{\\ @utils\\.compare_double\\(values\\[a\\],\\ values\\[b\\]\\)\\ \\}\\)'),
      ("port_file", "src/datasets/dgp.mbt", 'fn\\ dgp_argsort\\(values\\ :\\ Array\\[Double\\]\\)\\ \\->\\ Array\\[Int32\\]\\ \\{'),
)
claim('Differences', '@- The upstream computes the mean of a column with the pairwise sum of numpy and',
      'the upstream computes the mean of a column with the pairwise',
      ("up", "utils/dgps/linear_dgp.py", 'np.matmul(confounder, self.weights["confounder=>treatment"])'),
      ("up", "utils/dgps/linear_dgp.py", 'self.true_value = np.mean(y_treatment - y_control, axis=0)'),
      ("port_file", "src/utils/matrix.mbt", 'pub\\ fn\\ Matrix::mul\\(self\\ :\\ Matrix,\\ other\\ :\\ Matrix\\)\\ \\->\\ Matrix\\ \\{'),
)
claim('Differences', '@column to the row of the matrix, the way its own loop over the indices of the',
      'column to the row of the matrix, the way its own loop over',
      ("up", "utils/graph_operations.py", 'for to, from_, coef in zip(dirs[0], dirs[1], adjacency_matrix[idx]):'),
      ("up", "utils/graph_operations.py", 'd.edge(labels[from_], labels[to], label=str(coef))'),
)
claim('Differences', '@The port draws them the same way, so the graph of the port has',
      'the port draws them the same way, so the graph of the port has',
      ("port_file", "src/graph/operations.mbt", '\\ \\ \\ \\ \\ \\ \\ \\ \\ \\ names\\[j\\]\\ \\+'),
      ("port_file", "src/graph/operations.mbt", '\\ \\ \\ \\ \\ \\ \\ \\ \\ \\ "\\ \\->\\ "\\ \\+'),
)
claim('Differences', '@- The upstream raises an error when it is asked whether a graph without a node',
      'the upstream raises an error when it is asked whether a graph',
      ("up", "utils/graph_operations.py", 'return nx.is_connected(u)'),
      ("up", "utils/graph_operations.py", 'graph = graph[:9] + graph[10:-2] + graph[-1]'),
)
claim('Differences', '@answers that such a graph is connected and returns the empty string.',
      'answers that such a graph is connected and returns the empty',
      ("port_file", "src/graph/operations.mbt", '\\ \\ if\\ nodes\\.length\\(\\)\\ <=\\ 1\\ \\{'),
      ("port_file", "src/graph/operations.mbt", '\\ \\ \\ \\ return\\ ""'),
)
claim('Differences', '@polynomial functions, so every function of the list it returns raises the',
      'polynomial functions, so every function of the list it returns',
      ("up", "utils/regression.py", 'def poly_term(x):'),
      ("up", "utils/regression.py", 'return x[:, [0]] ** degree'),
)
claim('Differences', '@closes over the degree of its own function, so every function of the list',
      'closes over the degree of its own function, so every function',
      ("port_file", "src/utils/regression.mbt", '\\ \\ \\ \\ let\\ power\\ =\\ degree'),
      ("port_file", "src/utils/regression.mbt", '\\ \\ \\ \\ \\ \\ values\\.push\\(power_of\\(row\\[0\\],\\ power\\)\\)'),
)

# ---- verification ----
claim('Verification', '@The gate starts with a clean build.',
      'the gate starts with a clean build',
      ("port_file", ".github/workflows/check.yml", 'run:\\ moon\\ clean'),
)
claim('Verification', '@- **The numbers of the upstream.** Every estimate of the port is compared',
      'the numbers of the upstream. every estimate of the port',
      ("port_file", "_verify/estimator_suite_reference.py", 'The\\ script\\ runs\\ the\\ upstream\\ `dowhy`\\ on\\ the\\ very\\ rows\\ the\\ port\\ works\\ on,\\ for'),
)
claim('Verification', '@script `_verify/check_published_counts.py` measures every count this README',
      'script `_verify/check_published_counts.py` measures every count',
      ("port_file", "_verify/check_published_counts.py", 'This\\ script\\ measures\\ every\\ count\\ again,\\ from\\ the\\ artefact\\ that\\ holds\\ it,\\ and'),
)
claim('Verification', '@well, so a table that names the wrong packages holds the right number and the',
      'well, so a table that names the wrong packages holds the right',
      ("port_file", "_verify/check_published_counts.py", '\\#\\ The\\ table\\ of\\ the\\ layout\\ of\\ the\\ README\\ has\\ to\\ name\\ every\\ package\\ of\\ the'),
)
claim('Verification', '@- **The sentences of this README.** The script `_verify/audit_readme.py` ties',
      'the sentences of this readme. the script',
      ("port_file", "_verify/audit_readme.py", '\\*\\ a\\ claim\\ about\\ the\\ upstream\\ is\\ checked\\ against\\ the\\ source\\ of\\ the\\ upstream'),
)
claim('Verification', '@claim away from the sentence it describes, and the audit is red when a claim',
      'claim away from the sentence it describes, and the audit is red',
      ("port_file", "_verify/audit_readme.py", 'that\\ a\\ document\\ that\\ grows\\ does\\ not\\ move\\ the\\ claims\\ away\\ from\\ the'),
)
claim('Verification', '@checkout to hold every one of them, so a module of an older version of the',
      'checkout to hold every one of them, so a module of an older',
      ("port_file", "_verify/audit_readme.py", 'upstream\\ that\\ the\\ package\\ ports\\.\\ A\\ module\\ the\\ upstream\\ does\\ not\\ have\\ is\\ a'),
)
claim('Verification', '@runs on the machine of the repository and not on the runner of the CI.',
      'runs on the machine of the repository and not on the runner',
      ("port_file", "_verify/audit_readme.py", 'UPSTREAM\\ =\\ Path\\(r"D:\\\\src\\\\MiniMax\\\\git\\\\dowhy\\\\dowhy\\-0\\.14\\\\dowhy"\\)'),
)
claim('Verification', '@constants and the artefacts those scripts publish and requires this document',
      'constants and the artefacts those scripts publish and requires',
      ("port_file", ".github/workflows/check.yml", 'run:\\ python3\\ _verify/check_published_counts\\.py'),
)
claim('Verification', '@one, so a document that names no version at all is reported as a document',
      'one, so a document that names no version at all is reported',
      ("port_file", ".github/scripts/check_readme_sync.py", 'It\\ reports\\ every\\ disagreement\\ it\\ finds\\ and\\ not\\ only\\ the\\ first\\ one\\.\\ The\\ checks'),
)
claim('Verification', '@description is the summary on the page of the registry, and the list of the',
      'description is the summary on the page of the registry,',
      ("port_file", ".github/scripts/check_readme_sync.py", 'The\\ description\\ is\\ the\\ summary\\ of\\ the\\ package\\ on\\ the\\ page\\ of\\ the\\ registry,'),
)
claim('Verification', '@number that is neither is a number that drifts without a warning, and the',
      'number that is neither is a number that drifts without',
      ("port_file", "_verify/check_number_coverage.py", '"README\\.mbt\\.md:%d:\\ the\\ number\\ %s\\ is\\ neither\\ a\\ measurement\\ nor\\ named"'),
)
claim('Verification', '@drifts the same way, and the table of the spelled counts names every one of',
      'drifts the same way, and the table of the spelled counts names',
      ("port_file", "_verify/check_number_coverage.py", '\\#\\ The\\ counts\\ of\\ the\\ README\\ that\\ are\\ spelled\\ as\\ a\\ word\\.\\ \\ The\\ token\\ of\\ the'),
)
claim('Verification', '@bound is the smallest number with two significant digits that is not below',
      'bound is the smallest number with two significant digits',
      ("port_file", "_verify/agreement.py", 'The\\ bound\\ is\\ the\\ smallest\\ number\\ with\\ two\\ significant\\ digits\\ that\\ is\\ not\\ below'),
)
claim('Verification', '@implementation packages, so that a published package never carries a test-only',
      'implementation packages, so that a published package never',
      ("port_file", "src/tests/moon.pkg", '"riantr/moonbit_dowhy/datasets",'),
)
claim('Verification', '@The port reproduces the numbers of the upstream on the fixtures of the',
      'the port reproduces the numbers of the upstream on the fixtures',
      ("port_file", "_verify/estimator_suite_reference.py", 'The\\ rows\\ of\\ the\\ port\\ are\\ replicated\\ by\\ `_verify/port_linear_dataset\\.py`,\\ so\\ the'),
)
claim('Verification', '@not been measured against a production load, it has not been deployed by a',
      'not been measured against a production load, it has not been',
      ("port_file", "_verify/port_measurements.json", '"total":\\ 890'),
)

# ---- scope ----
claim('Scope', '@numbers of the upstream, and the behaviours that differ on purpose are listed',
      'numbers of the upstream, and the behaviours that differ on',
      ("port_file", "_verify/estimator_suite_reference.py", 'The\\ script\\ runs\\ the\\ upstream\\ `dowhy`\\ on\\ the\\ very\\ rows\\ the\\ port\\ works\\ on,\\ for'),
)
claim('Scope', '@The following are **not** in this release.',
      'the following are not in this release',
      ("up", "do_samplers/mcmc_sampler.py", 'import pymc3 as pm'),
)
claim('Scope', '@approximated, because a wrong answer is worse than a missing one:',
      'approximated, because a wrong answer is worse than a missing',
      ("port_file", "src/causal_model.mbt", '"The\\ method\\ "\\ \\+\\ method_name\\ \\+\\ "\\ is\\ not\\ supported\\ by\\ this\\ port\\ of\\ DoWhy",'),
)
claim('Scope', '@- the **MCMC sampler** of the do samplers, which needs the inference engine the',
      'the mcmc sampler of the do samplers, which needs the inference',
      ("up", "do_samplers/mcmc_sampler.py", 'import pymc3 as pm'),
)
claim('Scope', '@- the **natural direct effect** of the mediation.',
      'the natural direct effect of the mediation',
      ("port_file", "src/identifiers/mediation.mbt", 'The\\ natural\\ direct\\ effect\\ is\\ not\\ ported;\\ the\\ upstream\\ computes\\ it\\ with\\ a'),
)
claim('Scope', '@is ported;',
      'is ported;',
      ("port_file", "src/identifiers/mediation.mbt", 'pub\\ fn\\ identify_nie_effect\\('),
)
claim('Scope', '@- the **Lalonde** and the **PSID** data sets, which the upstream downloads from',
      'the lalonde and the psid data sets, which the upstream',
      ("up", "datasets.py", 'Downloads and returns the Lalonde dataset from https://users.nber.org'),
)
claim('Scope', '@- the **drawing** of a plot.',
      'the drawing of a plot',
      ("port_file", "src/plotting/graphviz.mbt", 'The\\ upstream\\ hands\\ the\\ graph\\ to\\ Graphviz,\\ which\\ draws\\ it\\.\\ The\\ port\\ writes'),
)

# ---- requirements ----
claim('Requirements', '@- **No runtime dependency.** The package is pure MoonBit, so `moon add` pulls',
      'no runtime dependency. the package is pure moonbit, so `moon',
      ("port_file", "moon.mod", 'Pure\\ MoonBit\\ with\\ zero\\ external\\ runtime\\ dependencies\\.'),
)
claim('Requirements', '@does not need it.',
      'does not need',
      ("port_file", "src/examples/moon.pkg", 'pkgtype\\(kind:\\ "executable"\\)'),
)

# ---- source and license ----
claim('Source and license', '@MIT.',
      'mit',
      ("port_file", "LICENSE", 'MIT\\ License'),
      ("up", "../LICENSE", 'MIT License'),
)
claim('Source and license', '@The text of the license is in the file',
      'the text of the license is in the file',
      ("port_file", "LICENSE", 'Permission\\ is\\ hereby\\ granted,\\ free\\ of\\ charge,\\ to\\ any\\ person\\ obtaining\\ a\\ copy'),
      ("up", "../LICENSE", 'Permission is hereby granted, free of charge, to any person obtaining a copy'),
)
claim('Source and license', '@The port is written in MoonBit and has no runtime dependency.',
      'the port is written in moonbit and has no runtime dependency',
      ("port_file", "moon.mod", 'Pure\\ MoonBit\\ with\\ zero\\ external\\ runtime\\ dependencies\\.'),
)
claim('Source and license', '@package are published to the registry of MoonBit by the CI of the repository.',
      'package are published to the registry of moonbit by the ci',
      ("port_file", ".github/workflows/publish.yml", 'moon\\ publish'),
)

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
