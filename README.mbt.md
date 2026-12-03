# moonbit_dowhy

A MoonBit port of [DoWhy 0.14](https://github.com/py-why/dowhy) (PyWhy) -- causal
graph construction, effect identification, effect estimation and refutation, with
**zero external runtime dependencies**.

[![CI](https://github.com/riantr/moonbit_doWhy/actions/workflows/check.yml/badge.svg)](https://github.com/riantr/moonbit_doWhy/actions/workflows/check.yml)
[![MoonBit](https://mooncakes.io/assets/badge/riantr/moonbit_dowhy-v0.0.118.svg)](https://mooncakes.io/riantr/moonbit_dowhy)

The package ships as `riantr/moonbit_dowhy` and runs on `native`, `wasm`,
`wasm-gc` and `js`. The test suite executes on all four.

The package is published as a `0.0.x` release, so a release may change the
public API of the package. The [changelog](CHANGELOG.md) of the repository
records what every release changed, and a project that wants a stable API
pins the version of the package it depends on.

## Scope

This release ports the causal core of DoWhy 0.14: the causal graph and its
d-separation, the identification of an effect, the estimation of it and the
refutation of the estimate. The numbers of the port are compared against the
numbers of the upstream, and the behaviours that differ on purpose are listed
one by one in the section
[Deliberate differences from upstream](#deliberate-differences-from-upstream).

The following are **not** in this release. They are named here rather than
approximated, because a wrong answer is worse than a missing one:

- the **causal prediction** of the upstream (`dowhy.causal_prediction`), which
  depends on PyTorch;
- the **causal discovery** of the upstream that loads an external library --
  `dowhy.graph_learners` with GES, CDT or LiNGAM. The upstream 0.14 implements
  no discovery algorithm of its own, so the port carries the PC algorithm and
  its Fisher-z test on its own, and nothing else;
- the **MCMC sampler** of the do samplers, which needs the inference engine the
  upstream takes from PyMC3;
- the **REISZ refuter** of the upstream (`dowhy.causal_refuters.reisz`), which
  needs the `econml` package;
- the **partial linear** and the **non-parametric** sensitivity analyzers of
  the upstream. The linear sensitivity analysis and the E-value analysis are
  ported;
- the **natural direct effect** of the mediation. The natural indirect effect
  is ported;
- the **Lalonde** and the **PSID** data sets, which the upstream downloads from
  the network;
- the **drawing** of a plot. The port computes the attributes of the two
  backends of the upstream and writes the ones of the Graphviz backend as a
  DOT document, but it draws nothing itself;
- the **command line helpers** of the upstream, which ask a question on the
  standard input.

## Requirements

- **MoonBit 0.1.20261126 or newer.** The CI gate installs the latest release of
  the toolchain and fails when the toolchain it found is older than that
  floor. MEASURED: this release was built and tested with `moon 0.1.20261126`
  and `moonc v1.0.0-rc1+3c0520448`.
- **No runtime dependency.** The package is pure MoonBit, so `moon add` pulls
  nothing else in.
- **Python 3 is optional.** The scripts under `_verify/` need it, and they are
  the tooling that measured the numbers of the upstream. The package itself
  does not need it.

## Status

| Area | Upstream | This port |
| --- | --- | --- |
| Causal graph, d-separation | `dowhy.graph`, `dowhy.causal_graph` | ported (the graph, the d-separation, the backdoor and the frontdoor paths, and the readers of the GML graphs, of the DOT graphs and of the graphs of the daggity web site) |
| Causal model | `dowhy.causal_model` | ported (the entry point, the graph given as a graph or as a string, the common causes, the instruments and the effect modifiers of the graph, the cache of the estimators, the conditional estimates of the regression based estimators, the **refutation of the graph**, the **do operator**, the **view of the graph** and the **interpretation** of an estimate -- the **sentence that reads it**, its **balance of the common causes** and its **distribution of a confounder**) |
| Identification | `dowhy.causal_identifier` | ported (backdoor -- default, exhaustive, minimal, maximal, the three efficient strategies of Smucler-Sapienza-Rotnitzky and the optimized search -- frontdoor, general adjustment, IV, mediation -- the mediator, the confounders of its two stages and the natural indirect effect --, and the **ID algorithm** of Shpitser-Pearl) |
| Estimation | `dowhy.causal_estimators` | ported (linear regression, generalised linear model, propensity score weighting / matching / stratification, doubly robust, instrumental variable, two stage regression -- the two stages of the frontdoor and of the mediation estimand --, regression discontinuity, **distance matching**, and the **base estimator** of the upstream, whose placeholders are not implemented) -- and the **symbolic estimators** of every estimator but the instrumental variable one, whose symbolic estimator of the upstream holds the expressions of the sympy |
| Refutation | `dowhy.causal_refuters` | ported (bootstrap, placebo treatment, data subset, dummy outcome -- with its list of transformations of the outcome, **with its random forest, its neural network and its support vector regressor**, and its two branches --, random common cause, unobserved common cause -- with its **linear sensitivity analysis**, its **E-value analysis** and the **default strength** it infers for its confounder --, the **significance test** of the refutations, the **assess overlap** refuter, which learns the rules of the support and of the overlap with boolean rules, and the **graph refutation**, which tests the conditional independences the graph entails against the data) -- the **REISZ refuter** is **not ported**, it needs the `econml` package of the upstream |
| Synthetic data | `dowhy.datasets` | ported (`linear_dataset`, the **data set of the hidden confounder** -- `xy_dataset` --, the **sales data set**, the **random graph** data set and the fixtures the upstream tests use) -- the **Lalonde** and the **PSID** data sets are **not ported**, upstream downloads them from the network |
| Data generating processes | `dowhy.utils.dgp`, `dowhy.utils.dgps` | ported (the linear, the quadratic and the cubic process, the weights and the bias they draw, the binary treatment they convert and the value of the effect they compute) |
| Randomness | the generator of numpy | ported (the Mersenne Twister of numpy with its double, its normal variate, its Bernoulli and its integer, so the port draws the numbers of the upstream for a seed) |
| Categorical encoding | `dowhy.utils.encoding` | ported (the one-hot encoder and the encoder registry of the estimators) |
| Dimensionality reduction | `dowhy.data_transformers` | ported (the PCA reducer, and the **base reducer** of the upstream, whose reduction is not implemented) |
| Intervention sampling | `dowhy.do_sampler`, `dowhy.do_samplers` | ported (the weighting, multivariate weighting and kernel density samplers) -- the MCMC sampler is **not ported**, it needs an inference engine upstream takes from PyMC3 |
| Time series | `dowhy.timeseries` | ported (the temporal graph, its readers of a CSV and of a DOT, and the temporal shift) |
| Plotting | `dowhy.utils.plotting`, `dowhy.utils.graphviz_plotting`, `dowhy.utils.networkx_plotting` | ported (the width of the arrows, the label and the colour of the nodes and of the edges, the layer of every node, the uncertainty bars of a bar plot and the graph of an adjacency matrix) -- the port **draws nothing**, it computes the attributes of the two backends of the upstream and writes the ones of the Graphviz backend as a DOT document |
| Causal discovery | `dowhy.graph_learners` | ported (the PC algorithm with the Fisher-z test of conditional independence) -- **the upstream 0.14 implements no discovery algorithm of its own**: its documentation takes the learnt graph from a discovery library and expects the integration with `causal-learn` and `dodiscover`, so the port carries the PC algorithm on its own |
| Causal discovery | `dowhy.graph_learners` (GES, CDT, LiNGAM) | **not ported** -- upstream loads the class of the discovery library the caller names with `importlib.import_module` -- the package `ges` (https://pypi.org/project/ges), the package `cdt` and the package `lingam` -- so this dependency-free port does not wrap them |
| Graphical causal models | `dowhy.gcm` | **partially ported** -- the configuration, the general helpers, the **CatBoost encoder** of the categorical columns, the p-value merging, the F-test, the marginal expectation, the bootstrap confidence intervals, the Kullback-Leibler divergences, the kernel density estimator, the Shapley values, the independence tests (the regression, **with and without categorical data**, the generalised covariance measure, the **kernel based** one, **with categorical data**, and the **randomised** one), the prediction models -- the linear one, the **polynomial** ones and the **decision tree** --, the **model that selects itself** out of a zoo of models --, the causal mechanisms, the stochastic models, **with the beta distribution, with the automatic selection of the family and with the Bayesian Gaussian mixture**, the noise of a causal model, **with a categorical root and with a categorical target**, the **feature relevance**, the **intrinsic causal influence**, **with a categorical target and with a categorical root**, the **equation parser**, the probabilistic causal models, the fitting of a causal model, the automatic assignment of the mechanisms, **with the selection of the model of a node by cross validation** and **with the model that selects itself**, the **test of a linear relationship** and the **missing values**, the **what-if queries**, **with the categorical variables and with the discrete data**, the **validation** layer, the **falsification** layer, **with the categorical data**, the **model evaluation** layer, the **anomaly detection** layer (the detection and the attribution, **with a non-linear mechanism** and **without a causal model**), the **unit change** layer, **with its dispatcher and with the predicates of the exceptions of the upstream**, the **uncertainty** estimates, the **distribution change** layer -- the plain one and the **multiply-robust** one -- and the **arrow strength** layer are ported |
| Causal prediction | `dowhy.causal_prediction` | **not ported** -- upstream depends on PyTorch |
| Notebooks | `docs/source/example_notebooks` | ported (the scenarios of **twenty** of the notebooks run as test cases -- the **causal API**, the **interpreter**, the **basic graphical causal model**, the **eight estimators**, the **instrumental variable example**, the **simple example**, the **dummy outcome refuter**, the **do sampler**, the **hidden confounder**, the **efficient backdoor**, the **ID algorithm**, the **complete adjustment**, the **mediation**, the **samples of a graphical causal model**, the **falsification**, the **readers of the graphs**, the **sales data set**, the **sensitivity analysis** and the **refuter of the conditional independences** and the **optimized backdoor**; the **twenty-five** notebooks the port does not mirror are named by the script `_verify/upstream_test_coverage.py`, with the reason why) |

Everything that is listed as ported is covered by tests that compare against
the numbers the upstream implementation produces. The rows marked *not
ported* are stated plainly rather than approximated: a wrong answer is worse
than a missing one.

The port mirrors every test file of the upstream: the header of every test
file of the port that mirrors a file of the upstream names that file, and the
script `_verify/upstream_test_coverage.py` maps the two lists. A test file of
the port that mirrors no file of the upstream names none of them, so the
header of the file alone is enough to tell them apart.

The script checks the test **cases** as well, and the number of the cases of
the upstream is the number of the cases pytest collects in it, which is not
the number of its test functions: a parametrized test collects one case for
every parameter of its fixture. The file `_verify/upstream_collected_cases.json`
holds the 635 cases pytest collects, and the script
`_verify/collect_upstream_cases.py` writes it.

The upstream runs its cases with two tasks. The task `test`, which its own
gate runs, leaves the cases marked `advanced` and the ones marked `econml`
out: it runs 620 of the 635 cases. The task `test_advanced` of the nightly
run keeps every one of them, so the 635 are the cases the port has to mirror,
and the file of the collected cases holds the 15 deselected cases as well.

The port runs on the rows of the upstream as well. The script
`_verify/gen_upstream_estimator_testdata.py` builds the data set of the
upstream tests of the estimators with the generator of the upstream,
`dowhy.datasets.linear_dataset`, and with the seed of the fixture
`fixed_seed` of the upstream, and it runs the estimator of the upstream on
those rows. The file `src/tests/upstream_estimator_testdata.mbt` holds the
rows of the upstream and the numbers the upstream computes on them, and the
test `src/tests/upstream_rows.mbt` runs the estimator of the port on those
rows and asserts that the estimate of the port and the estimate of the
upstream are the same number: they differ by less than `1e-12`, which is the
last bits of the double.

Every one of the 635 cases of the upstream is mirrored by a case of the port,
so the table of the cases the port does not mirror is empty. Two files need a
note. The file of the backdoor identifier holds five test functions that
pytest collects 95 times, once for every graph of its fixture; the port
mirrors them with five loops over a table that holds the same 19 graphs, and
the script counts the rows of the table and the parameters of the fixture and
checks that the two numbers are the same. The file of the unit change holds
fewer cases of the port than of the upstream, because two pairs of the
upstream cases share one port case each and one upstream case is mirrored by
two port cases.

The 45 cases of the file of the notebooks are the 45 notebooks of the
documentation of the upstream: the upstream executes every notebook with
`jupyter nbconvert` and asserts that no cell of it fails. A notebook is
**mirrored** when a test case of the port runs its scenario and asserts the
conclusion the notebook demonstrates, and the header of the test file of the
port names the notebook it mirrors. The port mirrors 20 of the 45 notebooks
and the table of the script names the 25 it does not mirror, with the reason
why: the estimators of `econml` and the algorithms of `causal-learn` are not
wrapped, the causal prediction of PyTorch is not ported, the data sets the
upstream downloads from the network are not carried, and two notebooks group a
table or fit a propensity score with a decision tree, which the port does not
do. The upstream itself ignores one more notebook, the one that learns the
causal graph with the algorithms of `causal-learn`.

The upstream does not run its notebooks in this environment as they are: the
upstream is 0.14 and it predates numpy 2 and pandas 3, and three places of the
upstream are broken by them -- the two functions of `dowhy.datasets`
that return the one element array of `numpy.random.choice`, the `numpy.std` of
`dowhy.causal_refuters.add_unobserved_common_cause` and the boolean columns
of the same refuter -- and the interpreter of this machine runs in the
isolated mode, which ignores `PYTHONPATH`. The script
`_verify/upstream_notebook_verdicts.py` runs the 45 notebooks with the runner
of the upstream -- `jupyter nbconvert --execute` -- twice, once as they are
and once with the **five repairs** those four things need -- the boolean
columns of the refuter need two of them --, and the file
`_verify/upstream_notebook_verdicts.json` holds the verdict of every one of
them. The verdicts of the 45 notebooks are: **23** of them run as they are,
**10** run once the repairs are applied, and **12** fail for a reason of the
environment -- the `dot` binary of graphviz is missing, the network refuses
the download of a data set, or a function of scikit-learn has changed. Two
of the notebooks the port mirrors are among the twelve: the one of the hidden
confounder draws its graph with graphviz, and the one of the falsification
downloads its data set. The port needs neither.

The check of the cases is a count, and a count hides a case that was replaced
by another one in a file whose port holds many more cases than its upstream.
The argument `--audit` therefore prints the cases of the two sides of the
twelve files whose margin is the tightest, so that the mapping can be read.

The numbers this README publishes are measurements as well, so they are
measured again and the README has to state the measured number. The script
`_verify/check_published_counts.py` reads the file of the collected cases of
the upstream, the file of the verdicts of the notebooks, the file of the
verdicts of the suite of the upstream and the tree of the port, and requires
every count of this README and of the `AGENTS.md` to be the measured one. A
count that drifts away from its measurement fails the check, and the argument
`--falsify` proves that the check fails when the documents drift.

## Install

Moon keeps the index of the registry of the packages in a git checkout below
the home of the user, so `git` has to be on the `PATH` of the machine that
resolves a package. The metadata of the registry is refreshed before a package
is resolved, so `moon update` is not needed before `moon add`:

```shell
moon add riantr/moonbit_dowhy
```

The command resolves the latest release of the package. A project that wants
one release pins it, by writing the version after the name of the package:

```shell
moon add riantr/moonbit_dowhy@<version>
```

The imports of a package live in the `moon.pkg` of the package that uses
them and not in its `.mbt` files, so the manifest of the package that
calls the port names them:

```moonbit
// cmd/main/moon.pkg
import {
  "riantr/moonbit_dowhy",
  "riantr/moonbit_dowhy/datasets",
}

pkgtype(kind: "executable")
```

## Quick start

```moonbit
// cmd/main/main.mbt
fn main {
  // Build a confounded data set: `W0 -> v0`, `W0 -> y`, `v0 -> y`.
  let dataset = @datasets.linear_dataset(
    42,
    1000,
    @datasets.LinearConfig::confounded(),
  )

  // Build the model. The graph is derived from the semantic roles of the
  // variables when no explicit graph is given.
  let model = @moonbit_dowhy.CausalModel::new(
    dataset.frame(),
    dataset.treatments(),
    [dataset.outcome()],
    None,
    dataset.common_causes(),
    dataset.instruments(),
    dataset.effect_modifiers(),
    dataset.frontdoor_variables(),
  )

  // Identify the effect with the backdoor criterion.
  let estimand = model.identify_effect("backdoor")
  let adjustment = estimand.get_adjustment_set(estimand.identifier_method())
  println("adjustment set: " + adjustment.join(", "))

  // Estimate the average treatment effect.
  let estimate = model.estimate_effect(
    "backdoor.linear_regression",
    1.0,
    0.0,
    "ate",
  )

  println("ATE: " + estimate.estimate().to_string())
  println("95% CI: [" + estimate.confidence_interval_lower().to_string() +
    ", " + estimate.confidence_interval_upper().to_string() + "]")
}
```

The example of the repository begins with the program of this snippet and goes
on with a placebo refutation and a binary outcome. It is the file
[`src/examples/quick_start.mbt`](src/examples/quick_start.mbt), and a checkout
of the repository runs it with `moon run src/examples`. The first lines it
prints on the native backend are:

```text
adjustment set: W0
ATE: 10.000174715908704
95% CI: [9.99889772462138, 10.00145170719603]
```

These are the numbers of the example of the repository, run on the rows of its
own generator. They are not a measurement of a deployment of the package, and
this project has none.

The program of the snippet is compiled by the tree: the file
[`src/tests/readme_quick_start_test.mbt`](src/tests/readme_quick_start_test.mbt)
holds it as a function, every one of the four backends runs it, and the
script `_verify/check_readme_snippet.py` requires the file to hold the program
of this document and the example to begin with it, so that the document and
the tree cannot drift apart.

The last digits of the estimate depend on the backend that computes them, so
the CI compares the run of the example with the artefact of the repository
with a relative tolerance of `1e-9` and not with the last digit. The script
that does it is `_verify/collect_port_measurements.py`.

The script `_verify/consumer_smoke.py` takes the two blocks above out of this
file, installs the published package of the registry into a throwaway project
and runs the program on the four targets of the package, so that this quick
start is checked against the package a user gets and not only against the
source tree. MEASURED: it builds the program and runs it on every target of
the package against the published package of the registry, and the native
backend prints the lines above.

## Package layout

| Package | Import path | Ports |
| --- | --- | --- |
| `api` | `riantr/moonbit_dowhy/api` | the subset of `pandas.DataFrame` the estimators use, plus the one-hot encoder and **the numeric features** |
| `utils` | `riantr/moonbit_dowhy/utils` | matrices, least squares, generalised linear models, distributions, descriptive statistics, a deterministic generator, **the generator of numpy**, the tests of the conditional independence, **the text of a number**, **the ordered set** and **the selection of the rows of a matrix** |
| `graph` | `riantr/moonbit_dowhy/graph` | `dowhy.graph`, `dowhy.causal_graph`, the readers of the GML graphs, of the DOT graphs and of the graphs of the daggity web site, and **the graph operations** of `dowhy.utils.graph_operations` |
| `identifiers` | `riantr/moonbit_dowhy/identifiers` | `dowhy.causal_identifier`, with the mediation identification and the natural indirect effect |
| `model` | `riantr/moonbit_dowhy/model` | `dowhy.causal_estimator` (the estimate objects) |
| `interpreters` | `riantr/moonbit_dowhy/interpreters` | `dowhy.interpreters`: the sentence that reads an estimate, the **balance of the common causes** and the **distribution of a confounder** |
| `estimators` | `riantr/moonbit_dowhy/estimators` | `dowhy.causal_estimators`, with the conditional estimates of the regression based ones, the two stage regression of the frontdoor and of the mediation estimand, the **do operator**, the **distance matching estimator**, the **symbolic estimators** and the **base estimator** of the upstream |
| `refuters` | `riantr/moonbit_dowhy/refuters` | `dowhy.causal_refuters`, with the **graph refutation** |
| `overrule` | `riantr/moonbit_dowhy/overrule` | the `OverRule` algorithm of the refuter that assesses the support and the overlap: the binariser of the features, the sampler of the reference samples, the beam search of the pricing problem, the program of the rules and its rounding |
| `datasets` | `riantr/moonbit_dowhy/datasets` | `dowhy.datasets` (the `linear_dataset` generator, the **data set of the hidden confounder**, the sales data set and the **random graph** data set), the **data generating processes** of `dowhy.utils.dgp` and of `dowhy.utils.dgps`, and the deterministic test fixtures |
| `data_transformers` | `riantr/moonbit_dowhy/data_transformers` | `dowhy.data_transformers` (the PCA reducer and the base reducer of the upstream) |
| `do_samplers` | `riantr/moonbit_dowhy/do_samplers` | `dowhy.do_sampler`, `dowhy.do_samplers`, with **the propensity score of the treatment** |
| `timeseries` | `riantr/moonbit_dowhy/timeseries` | `dowhy.timeseries` (the temporal graph and the temporal shift) |
| `plotting` | `riantr/moonbit_dowhy/plotting` | `dowhy.utils.plotting`, `dowhy.utils.graphviz_plotting` and `dowhy.utils.networkx_plotting`: the width of the arrows, the label and the colour of the nodes and of the edges, the layer of every node, the uncertainty bars of a bar plot and the graph of an adjacency matrix |
| `cm` | `riantr/moonbit_dowhy/cm` | the base class of `dowhy.graph_learner.GraphLearner` and the PC causal discovery algorithm with the Fisher-z independence test -- **the upstream 0.14 has no discovery algorithm of its own** |
| `gcm` | `riantr/moonbit_dowhy/gcm` | the portable core of `dowhy.gcm`: the statistics, the confidence intervals, the divergences, the density estimators, the Shapley values, the independence tests, the **CatBoost encoder** of the categorical columns, the prediction models **with the decision tree** and **with the model that selects itself**, the causal mechanisms, the stochastic models **with their Bayesian Gaussian mixture**, the automatic assignment of the mechanisms with the selection of the model of a node by cross validation, the test of a linear relationship and the missing values, the noise of a causal model **with a categorical root**, the feature relevance, the intrinsic causal influence **with a categorical target and with a categorical root**, the equation parser, the fitting of a causal model, the what-if queries, the validation layer, the falsification layer **with the categorical data**, the model evaluation layer, the anomaly detection layer, the unit change layer **with its dispatcher**, the uncertainty estimates, the distribution change layer -- the plain one and the multiply-robust one -- and the arrow strength layer |
| `tests` | `riantr/moonbit_dowhy/tests` | the cross-package integration tests, including the cases of the upstream test files of the causal model, of the estimators, of the two stage regression estimator, of the placebo treatment refuter, of the bootstrap refuter, of the data subset refuter, of the dummy outcome refuter, of the unobserved common cause refuter, of the linear sensitivity analysis, of the E-value analysis, of the default strength of the confounder, of the **graph refutation** and of the **distance matching estimator**, of the **symbolic estimators**, of the **visual interpreters** and of the **notebooks** |
| `examples` | `riantr/moonbit_dowhy/examples` | the runnable quick start |

The root package `riantr/moonbit_dowhy` holds `CausalModel`, the entry point
that ties the data, the graph and the estimators together. The tree holds
**18** packages below the root.

Every public symbol of the tree carries its documentation, and the toolchain
prints it:

```shell
moon ide doc '@moonbit_dowhy'
```

The query takes a package, a type or a symbol, so
`moon ide doc '@moonbit_dowhy.CausalModel::identify_effect'` prints the
documentation of one symbol of the root package.

## Numerical conventions

The port reproduces the numbers of DoWhy, so the conventions of NumPy, pandas,
statsmodels and scikit-learn are deliberate rather than accidental:

- `variance` uses `ddof = 0` unless another degree of freedom is asked for;
  `cov` uses `ddof = 1`, like `numpy.cov`.
- `percentile` uses the linear interpolation of NumPy.
- `average_rank` reproduces `pandas.Series.rank(ascending=True)`, so ties get
  the mean rank -- the propensity score stratification estimator depends on it.
- `round_half_even` reproduces `numpy.round` and `pandas.Series.round(0)`.
- The partial correlation of the `utils` package is the one of the upstream:
  the covariance of the columns drops the degree of freedom, the pseudo inverse
  of the covariance matrix cuts its eigenvalues off at `1e-15` of the largest
  one, the p-value of the Student-t test is rounded to five decimals and the
  confidence interval of the Fisher z transform to three.
- The conditional mutual information of the upstream reads the *names* of the
  columns of the two variables and not their values, so it is the negative
  entropy of the conditioning columns. The port reproduces that number,
  because the verdict of the graph refuter of the upstream depends on it.
- The do operator of the upstream returns the mean of the interventional
  outcomes of the data, which is the value of the outcome under the
  intervention and not the difference between the two arms. The port returns
  the same number.
- The propensity score estimators trim the scores of the data only where the
  upstream trims them: the inverse propensity score weighting estimator trims
  them to `0.05` and `0.95` and the doubly robust estimator trims them to
  `0.01` and `0.99`, while the matching estimator and the stratification
  estimator use the raw scores, so the trimming moves neither the matches of
  the matching estimator nor the strata of the stratification estimator.
  MEASURED: the estimate of the stratification estimator of the port and the
  estimate of the upstream are both inside the tolerance of `0.1` that the
  upstream test file allows for that estimator, and the estimates of the
  weighting estimator are inside the tolerance of `0.4` that the same file
  allows for that one.
- The number of strata of the propensity score stratification estimator is
  either given or searched for, the way the upstream searches for it: the
  search starts with `0.5 * rows / clipping_threshold` strata and halves the
  number until at least half of the strata hold more than `clipping_threshold`
  units of both arms. The upstream test file uses the search.
- A rank deficient design is solved with the Moore-Penrose pseudo inverse,
  the minimum norm solution, like `statsmodels.OLS`, which uses `pinv`.
- The residual variance uses `df_resid = n - rank`.
- The logistic regression minimises `sum_i log_loss(y_i, p_i) + 1/(2C) ||w||^2`,
  the convention of `sklearn.linear_model.LogisticRegression` with its default
  `penalty="l2"` and `C=1.0`.
- The generalised linear model is fitted with iteratively reweighted least
  squares and **without** a penalty, the convention of `statsmodels.api.GLM`;
  the covariance of its coefficients is the pseudo inverse of the weighted
  Gram matrix, and the dispersion of the binomial and the poisson family is
  fixed at one.
- The randomised independence test of the `gcm` package is the randomised
  independence test of Strobl, Zhang and Visweswaran: the samples are mapped into
  the feature space of the Gaussian kernel with the Nystroem method, whose
  precision is the inverse of the median of the distances between the rows, and
  the p-value is the fraction of the permutations of the rows of the first
  variable whose statistic is not larger than the statistic of the sample. The
  upstream draws its randomness from the global generator of numpy and the port
  draws it from the generator of the `utils` package, so the two p-values are
  different numbers that agree on the decision the tests assert.
- The stochastic models of the `gcm` package are the port of the distributions of
  `dowhy.gcm.stochastic_models`. The fit of the **beta** distribution takes the
  support of the samples and estimates the two shapes with the **method of
  moments**, where the upstream estimates the four parameters with the maximum
  likelihood; both answers are inside the tolerances of the test of the upstream.
  The **automatic selection** of the family of a distribution fits every family
  the port knows -- the normal, the Laplace, the uniform and the beta -- where
  the upstream fits every continuous distribution of scipy, and it keeps the
  first family whose Kullback-Leibler divergence is below the threshold.
- The function of the `gcm` package that gives the value of a target node from
  the noise of its ancestors is the port of
  `dowhy.gcm._noise.get_noise_dependent_function`: the noise is propagated
  through the graph of the target node, so that every node that has no path to
  the target node is left out of it. The approximate branch of the upstream
  fails when the distribution of the root node has not been fitted, because the
  noise of the root node is drawn from that distribution; the view of the graph
  keeps the mechanisms of the nodes, so a distribution that has been fitted is
  carried into it. The port keeps the mechanisms in the model and not in the
  nodes of the graph, so it copies them into the view, and its approximate
  branch works.
- The one-hot encoder drops the first category of every column, like
  `pandas.get_dummies` and like the `Encoders` helper of upstream, and it
  learns its categories in lexicographic order, like `numpy.unique`.
- The prediction model of the `gcm` package fits the way
  `sklearn.linear_model.LinearRegression` does: it centres the features and the
  target before the least squares fit and computes the intercept from the
  offsets. The centring matters, because the one-hot encoding of a categorical
  parent and the intercept are collinear and the two conventions spread the
  same fit over the columns differently. The least squares fit of the `utils`
  package has no intercept at all, so the two are not interchangeable.
- The eigen decomposition of the `utils` package stops when the off-diagonal
  part of the matrix is negligible **against the matrix itself**. The criterion
  is relative, because an absolute one leaves the off-diagonal elements at a
  size of about `3e-8`, and the eigenvalues of a nearly degenerate matrix are
  then only accurate to about `1e-9`. The conditional kernel test of the `gcm`
  package regresses on a nearly degenerate kernel matrix, so the criterion is
  the difference between a p-value that is off by `1.6e-09` and one that agrees
  with the upstream to `8e-12`.
- The parents of a node are taken in the **sorted** order everywhere a design
  matrix is built, the way the upstream takes them with
  `dowhy.graph.get_ordered_predecessors`. The order of the edges of a graph is
  no convention of the upstream, and a design matrix whose columns are in the
  order of the edges fits a different model.
- The two stage regression estimator fits two ordinary least squares models and
  multiplies their effects: the effect of the treatment on the mediator and the
  effect of the mediator on the outcome. The upstream computes the confidence
  interval and the standard error of such an estimate with the generic
  bootstrap of `CausalEstimator`; the port reports none for it, because it has
  no bootstrap for this estimator. On the data set of the upstream test
  `test_dowhy_chapter_7` the estimate of the port and the estimate of the
  upstream agree to `5e-14`, and on the rows of the upstream test
  `test_frontdoor_estimator` they agree inside the tolerance of `1e-12` that the
  integration tests of the port assert.
- The synthetic data of the port is drawn with a hand written xorshift64
  generator, so that the rows do not depend on the random number implementation
  of the toolchain. The rows are therefore not the rows of the upstream, which
  draws them with the generator of numpy. The tests that compare the two
  implementations run the upstream on the rows of the port: the rows are
  replicated in Python by `_verify/port_linear_dataset.py`, and the two
  implementations agree on the estimate of the two stage regression inside the
  tolerance of `1e-12` that the integration tests of the port assert.
- The default adjustment set of the backdoor search is the set with the fewest
  instruments, and the set with the fewest variables among those. An instrument
  of the adjustment set lowers the variance of the treatment variable, which is
  the reason the upstream prefers it.
- The generalised covariance measure of the `gcm` package regresses X and Y on
  Z with the ordinary least squares fit **with an intercept**, which is the
  `sklearn.linear_model.LinearRegression` of the upstream, and it takes the
  standard deviation of the products of the residuals with `ddof = 0`, like
  `numpy.std`. The upstream takes the prediction model from its caller, so the
  upstream test of the falsification layer fits a linear regressor, and the
  p-values of the port and of the upstream agree to `1e-12`.
- The conditional expectation of a causal mechanism of the `gcm` package is the
  prediction of its model with the noise of zero, because every continuous
  model of the upstream is a post non-linear model -- the additive noise model
  of the upstream is a subclass of it. The normalised mean squared error
  divides the root mean squared error by the standard deviation of the
  observed values, like the `nmse` of the upstream, and the F1 measure is the
  macro average of the measures of the classes, like the `f1_score` of
  scikit-learn with `average="macro"` and `zero_division=0`.
- The continuous ranked probability score of the `gcm` package divides the
  target values by their standard deviation, like the `crps` of the upstream, and
  the categorical score is the mean of the scores of the classes, which is the
  Brier score of the classes. The score of the upstream is estimated from a
  hundred samples of the conditional, and so is the score of the port.
- The median absolute deviation of the `gcm` package is the median of the
  absolute deviations divided by the third quartile of the standard normal
  distribution, like `statsmodels.robust.mad` computes it. The divisor is
  `0.6744897501960817`, so the deviation of the port is the one of the upstream
  and not the plain median of the absolute deviations.
- The bandwidth of the kernel density estimator of the `gcm` package is the one
  of Silverman, which is the standard deviation of the samples times the fifth
  root of four thirds of the inverse of their number, like the upstream. The
  density is the sum of the Gaussian kernels of the samples divided by the
  number of the samples and by the bandwidth, which is the density of the
  `KernelDensity` of scikit-learn.
- The uniform distribution of the `gcm` package is the one of `scipy.stats.uniform`,
  whose support is the interval that goes **from the location to the location plus
  the scale**, so that `uniform(0.0, 1.0)` is the uniform distribution on
  `[0, 1]`. Its fit is the maximum likelihood estimate of scipy as well, so the
  location is the smallest and the scale the range of the samples.
- The anomaly scorers of the `gcm` package count the samples of the distribution
  that are equal to a sample, that are greater than it and that are smaller than
  it with a binary search over the sorted samples of the distribution, so the
  counts are the counts of the upstream and the scores are the same numbers. The
  samples that are not a number are equal to each other and are neither greater
  nor smaller than any other sample, like the comparisons of numpy count them.
- The attribution of the anomalies of the `gcm` package takes the noise of the
  nodes that are in the subset of the set function from the anomaly sample and
  permutes the noise of the nodes that are not in it, and the value of the subset
  is the logarithm of the relative frequency of the scores of the distribution
  that are at least the score of the anomaly sample. The sum of the
  contributions is therefore the logarithm of the inverse of that relative
  frequency, which is the anomaly score of the target, and the two agree to
  `1.8e-15`.
- The unit change layer of the `gcm` package puts the difference of the
  intercepts of the two mechanisms into the contribution of the mechanism. The
  upstream drops it, because the linear model of its fixtures is fitted without
  an intercept; the port fits its model with one, like the fit of the `gcm`
  package does everywhere else, so the contributions of the port would not add
  up to the change of the output without it. The intercept of the fixtures of
  the layer is zero up to the rounding of the fit, so the contributions of the
  port and of the upstream are the same numbers.
- The entropy of the `gcm` package is the entropy of `scipy.stats.entropy`, so
  it is measured in nats and the probabilities are normalised by their sum
  before the entropy is computed. The digamma function of the `utils` package
  is the port of `scipy.special.digamma`: the port walks up to an argument of
  ten with the recurrence `ψ(x + 1) = ψ(x) + 1 / x` and uses the asymptotic
  expansion of the remainder, which is the expansion `scipy` uses. For an
  integer `n` the two agree to about `2e-15` at `n = 10000`.
- The estimator of Kozachenko-Leonenko of the `gcm` package uses the distance
  from every row of the sample to its `k`-th nearest neighbour, where `k` is the
  square root of the number of the rows. The upstream asks
  `sklearn.neighbors.NearestNeighbors` for the `k + 1` nearest neighbours of
  every row and keeps the largest of the distances, which is the distance to
  the `k`-th nearest neighbour that is not the row itself. The port computes
  the same distances: for one column it sorts the values and walks the two
  sides of every value, and for more columns it compares every pair of rows.
- The placebo of the placebo treatment refuter is built the way the upstream
  builds it: a continuous treatment becomes the constant zero, a binary
  treatment becomes a random Bernoulli variable with the probability of a half,
  and a categorical treatment becomes a random draw of one of the distinct
  categories of the column. The permuted placebo takes the rows of the
  treatment and permutes them.
- The significance test of a refutation is the port of
  `dowhy.causal_refuter.test_significance`: the automatic test uses the two
  sided percentile test of the bootstrap for a hundred simulations and more and
  the test of the normal distribution below that. The bootstrap test counts the
  estimates that are above the estimate and the half of the ones that are equal
  to it, and the normal test takes the z-score of the estimate against the mean
  and the standard deviation of the simulations, with `ddof = 0`. The two tests
  are public, because the upstream exposes them as the methods
  `perform_bootstrap_test` and `perform_normal_distribution_test` of the base
  class of its refuters.
- The bootstrap refuter resamples the rows of the data **with** replacement and
  perturbs the variables of interest, the way the upstream does: a numeric
  column gets a Gaussian noise whose standard deviation is the given fraction
  of the standard deviation of the column, a column of zeros and ones is
  flipped and a discrete column gets another category, both with the given
  probability of the change. The probability of the change is the noise unless
  it is given, the way the upstream derives it. The data subset refuter
  samples its subset **without** replacement, the way the upstream does with
  `data.sample(frac=subset_fraction)`.
- The propensity score matching estimator matches every treated unit with the
  control unit whose propensity score is the closest, and a tie is broken with
  the index of the unit: the first unit with the smallest distance wins. The
  search is a binary search over the sorted scores, which picks the same unit
  as a scan over every unit of the other group.
- The logistic regression of the `utils` package minimises
  `sum_i log_loss(y_i, p_i) + 1/(2C) ||w||²`, the convention of
  `sklearn.linear_model.LogisticRegression` with the default `penalty="l2"` and
  `C=1.0`, and it is fitted with the iteratively reweighted least squares. The
  weighted normal equations of a step are accumulated over the rows of the
  design matrix, so the fit of a hundred thousand rows needs a matrix of the
  size of the number of the columns and not one of the size of the square of
  the number of the rows.
- The program of the rules of the `overrule` package is solved in its
  **aggregated** form: the rows of the program that cover the same covariates
  are collapsed into one group with a weight, and the program is solved through
  its dual, because the dual has a feasible basis. The aggregation keeps the
  value of the program and the weights of the rules, and the shadow price of a
  group is shared by its rows, so the residuals of the rows of a group are the
  same number. The upstream solves the program with `cvxpy` and the solver
  `CLARABEL`, and the reference script solves it with the `HiGHS` solver of
  `scipy` instead.
- The propensity model of the overlap region of the `overrule` package is a
  logistic regression with a cross fitting of two folds, the way the upstream
  crosses the folds of its random forest. The two models find the same overlap
  region on the fixture of the upstream test file: the hundred rows of the cell
  where the two features are zero.
- The rules of the `overrule` package are learned with the generator of the
  port, and the reference samples of the upstream are drawn with the global
  generator of numpy, so the rules of the port and the rules of the upstream are
  not always the same rules. The upstream test file accepts a set of equivalent
  rule sets for the same reason, and the port asserts that the rules are one of
  them. The program of the **overlap** rules does not depend on the reference
  samples, so its value is the same number in the port and in the upstream:
  `0.00285` on the fixture of the upstream test file.
- The multiply-robust causal change attribution of the `gcm` package is the port
  of `dowhy.gcm.distribution_change_robust`, the estimator of the paper
  "Multiply-Robust Causal Change Attribution" of Quintas-Martinez, Bahadori,
  Santiago, Mu, Janzing and Heckerman (ICML 2024). Three details of it decide
  whether the attribution is the one of the upstream:
  - **the functional of the variance is the second moment of the target minus
    the square of the first moment of the target.** The upstream writes it as
    `(theta(y²) - theta(y)) ** 2`, but the exponent of Python binds tighter
    than the subtraction, so the upstream computes `theta(y²) - theta(y) ** 2`.
    The port computes the functional of the upstream: the attribution of the
    variance is about twenty times smaller than the square of the difference
    would give.
  - **only the weights of the last group of the estimator are standardised.**
    The upstream standardises the weights outside its loop over the groups, so
    the weights of the other groups keep their scale. The port standardises the
    last weight alone, the way the upstream does.
  - **the estimate of the change is the mean of the scores of the estimator,
    and its standard error is the one of
    `statsmodels.stats.weightstats.DescrStatsW` with the weights of one.** The
    standard error is therefore the standard deviation of the scores with
    `ddof = 0` divided by the square root of the number of the scores less one.

- The sales data set of the `datasets` package is the port of
  `dowhy.datasets.sales_dataset`, and four conventions of the upstream decide
  whether the port reproduces its numbers:
  - **the range is a number of days and not a pair of dates.** The upstream takes
    a start date, an end date and a frequency and builds the range with
    `pandas.date_range`; the port takes the number of the days and a seed of its
    own, because it draws its numbers with the generator of the package and not
    with the global generator of numpy. The `Date` column holds the date of the
    day as a string of the form `YYYY-MM-DD`, where the one of the upstream holds
    the timestamps.
  - **the change of the price is measured against the original price and not
    against the base price.** A day whose price is the original one therefore has
    no change of the price at all, and the upstream replaces such a change by
    one, which makes the ratio of the demand and of the change the elasticity of
    the demand on those days. The port reproduces the replacement, because the
    relations of the upstream case depend on it: the discount of the second
    fixture has to sell *more* units than the first one, because the elasticity
    answers the smaller price of that fixture.
  - **the Poisson draws invert the cumulative distribution.** The inversion starts
    ten standard deviations below the mean, where the probability of the
    distribution is below `1e-23` and where the mass of the distribution is still
    representable; a mean below thirty is drawn with the method of Knuth. The
    means of the frame of the port are within a percent of the ones of the
    upstream.
  - **the days of the shopping events are drawn without replacement**, so every
    day of the range holds at most one event.

- The Gaussian mixture of the `gcm` package is the port of
  `dowhy.gcm.density_estimators.GaussianMixtureDensityEstimator`, whose fit is
  a variational Bayesian Gaussian mixture. The port fits the same model with
  the mean field variational update, so a component of the mixture has the same
  meaning on both sides: a weight, a mean and a covariance. The numbers are not
  the same numbers: the upstream draws the centres of the components at random
  and does not seed its generator, so its own fit is not reproducible and its
  case asserts the length of the result and not its values. The port draws the
  centres from the data, so its fit is reproducible.

- The attribution of the anomalies without a causal model of the `gcm` package
  is the port of `dowhy.gcm.anomaly.attribute_anomaly_scores`. The set function
  of the score permutes the rows of the columns that are not in the subset, so
  that the subset represents an interventional distribution, and it replaces the
  columns that are in the subset with the values of the anomaly sample. The
  score of a sample is either the information theoretic score, which is the
  logarithm of the relative frequency of the scores of the distribution that
  are at least the score of the anomaly, or the deviation of the score from its
  expectation, which is the feature relevance of the upstream.
- The what-if queries of the `gcm` package with the categorical variables and
  with the discrete data follow the upstream `dowhy.gcm.whatif`. The class of a
  categorical target is drawn with a uniform noise on `[0, 1]`, and the class is
  the first one whose cumulative probability reaches the noise, so the number of
  the samples that hold the expected class is a random number; the generator of
  the `utils` package is seeded, so the number is the same number at every run.
  The upstream fits the histogram gradient boosting regression on the target of
  the discrete additive noise model; the port fits the nearest neighbour
  regression, which is the non-linear model of the port.
- The mechanism of a node of the `gcm` package can be the model of an equation
  of the port, which is the relation of the node itself and not a fit of it.
  The upstream sets such a mechanism to a model of its own, and the port
  expresses the same model with its equation parser. The difference matters
  outside of the rows of the training data: a model that is fitted to the
  training rows is not the relation of the node itself, and its prediction at
  an anomaly sample, which is far outside of them, is not the number of the
  relation. MEASURED: the contribution of `X0` for the first sample of the
  fixture of the upstream is `9.628884479119142`, and the port asserts it with
  the tolerance of `0.6` that the upstream allows.
- The CatBoost encoder of the `gcm` package is the port of
  `dowhy.gcm.util.catboost_encoder.CatBoostEncoder`, and the automatic encoder
  of the categorical columns is the port of
  `dowhy.gcm.util.general.auto_fit_encoders` and of
  `dowhy.gcm.util.general.auto_apply_encoders`. Two conventions decide whether
  the port reproduces its numbers:
  - **the value of a category is the mean of the target of its rows and the mean
    of the target of the whole column**, and a category that holds a single row
    takes the mean of the whole column. This is the equation (1) of the CatBoost
    paper, which is the equation the upstream implements.
  - **the encoding with the target of the rows leaves the row itself out of the
    mean of its category**: the value of a row is the mean of the target of the
    rows of its category that come before it, smoothed with the mean of the
    target of the whole column. The upstream computes the same number with a
    cumulative sum over the rows of the category.

- The categorical data of the kernel based independence test of the `gcm`
  package is encoded with the one-hot encoder of
  `sklearn.preprocessing.OneHotEncoder`, the way the upstream encodes every
  matrix of its test on its own: the categories of a column are in
  lexicographic order and every category becomes a column of its own. The
  p-values of the port and of the upstream agree inside the tolerance of `1e-10`
  that the kernel test of the package asserts on the categorical fixture of the
  test.
- The data generating processes of the `datasets` package are the port of
  `dowhy.utils.dgp` and of the three processes of `dowhy.utils.dgps`. The
  **order of the draws** of the upstream is a part of its numbers, and the port
  follows it: the linear process draws the weights of the process, the
  confounder and the noise of the treatment; the quadratic process draws the
  confounder, the effect modifier, the weights and the noise of the treatment;
  the cubic process draws the confounder, the effect modifier and then the
  weights and the noise of the treatment of every power. The Bernoulli of the
  generator of numpy follows the rule of the upstream: the binomial of numpy
  takes the complement of the probability when the probability is greater than
  one half, so a trial of a probability above one half is a one when the double
  is at most the probability, and a trial of a probability of at most one half
  is a one when the double is greater than the complement of the probability.
- The graph operations of the `graph` package are the port of
  `dowhy.utils.graph_operations`. The graph of an adjacency matrix holds the
  edges whose weight is larger than `0.01` in absolute value, the label of an
  edge is its weight, and the upstream draws the edges from the column to the
  row of the matrix, the way its own loop over the indices of the matrix does.
  The text of a number is the text of MoonBit with a decimal point added to an
  integral number, so an integral number keeps its decimal point, and it is the
  text of Python for the numbers that Python writes without an exponent, while
  the texts of the port and of the upstream differ for the numbers in the
  exponent range of Python.

## Deliberate differences from upstream

Seven behaviours of the core differ on purpose, and each one is a case where
the upstream code is order-dependent rather than wrong in an absolute sense:

- The backdoor identifier enumerates its candidate adjustment variables in
  sorted order, where the upstream iterates the eligible variables of a Python
  `set`, so the order of its enumeration depends on the hash seed. The
  eligible variables and the validity of a candidate are the same on the two
  sides; the order decides only which set the upstream keeps when several
  minimal sets tie on both the number of instruments and the number of the
  variables, because its default choice takes the first of them in the order
  of its own enumeration. MEASURED: on the fixtures of the test suite the two
  sides return the same set.
- The frontdoor identifier returns the **smallest** valid set. Upstream breaks
  out of its loop after the first match it finds and therefore returns the
  largest one.
- The efficient backdoor criterion (the Smucler-Sapienza-Rotnitzky min-cut) is
  ported. It reports a message instead of raising an error, so a search that
  fails returns an empty adjustment set together with the reason. An empty list
  of costs means that every variable costs one, the way the upstream assumes it
  when no costs are given.
- The optimized backdoor search breaks a tie in its hitting set algorithm with
  the name of the variable. Upstream breaks it with the iteration order of a
  Python dictionary of strings, and the order of the strings changes between
  the runs of the interpreter.
- The ID algorithm keeps the variables of a sum in the order of the nodes of
  the graph. Upstream keeps them in its own `OrderedSet` of
  `dowhy.utils.ordered_set`, whose order is the order of the insertion, so
  the two orders agree; the difference is only the type that carries the
  order, a plain array here and a container of the upstream there.
- The propensity score estimators compute the scores of the data they are
  asked about with the model and the encoder that were fitted on the training
  data, so the scores follow the rows of that data. Upstream assigns the
  scores of the training data to the new rows by position, which mixes two
  different rows up. The scores of the training data itself are the same
  either way.
- The generalised linear model estimator reports the analytic confidence
  interval and standard error of the effect, computed with the delta method
  from the covariance of the coefficients. Upstream leaves the interval to
  the bootstrap, because a link function other than the identity makes the
  effect a function of the coefficients rather than one of them.

Four behaviours of the mediation differ on purpose:

- The mediator search enumerates its candidates in sorted order. Upstream
  iterates over a Python `set`, so its order depends on the hash seed.
- The two stage regression estimator always fits the two linear regressions
  the upstream falls back to. Upstream takes its two stage models as
  arguments, so that a caller can replace them.
- The **natural direct effect** is **not ported**. Upstream computes it with a
  third model, the total effect, and subtracts the natural indirect effect
  from it.
- The upstream raises an error when the estimand holds more than one treatment
  variable, and when it holds no mediator variable or no frontdoor variable. It
  has no check for more than one outcome variable, so the port adds one. The
  port aborts with the message of the upstream, and the method
  `CausalEstimator::two_stage_error` reports that message before the fit,
  because MoonBit cannot catch an abort.

- The check of a backdoor set and of a frontdoor set take the algorithm of
  the upstream as an enumeration, `DseparationAlgorithm`, instead of the string
  `dseparation_algo`: the default algorithm asks for the d-separation of the
  graph and the naive one asks for every path to be blocked. The default branch
  of the frontdoor check is the one the upstream takes when the caller names no
  algorithm, which is the d-separation of the graph rather than the blocking of
  the directed paths.

The public API of the upstream takes one name or a list of names wherever it
takes the states of a model: `parse_state` of `dowhy/utils/api.py` normalises
the argument, so `treatment="x"` and `treatment=["x", "y"]` are both accepted.
The port takes a list of names, because MoonBit has no overloading, cannot
extend an instantiated generic -- `extend Array[String] with Trait` is a parse
error -- and does not take a trait as the type of a parameter. A caller who
ports the code of the upstream writes `["x"]` where the upstream writes `"x"`.

The `estimators` package and the test suites of the port differ from upstream
in the following ways:

- The number of strata of the propensity score stratification estimator is an
  enumeration, `NumStrata`, with a case for a given number of strata and a
  case for the number of strata the upstream searches for. The upstream takes
  the string `"auto"` and an integer.
- The estimator test suite and the bootstrap refuter test suite of the port
  draw their rows with the generator of the port, and the upstream draws its
  rows with the global generator of numpy, which the fixture of the upstream
  test suite seeds with zero. The rows of the port are therefore fixed, and
  the seed of every suite is the one for which the **upstream** stays inside
  the tolerances of its own test files on the very same rows. The estimator
  suite of the port takes the seed **44**.
  `_verify/estimator_suite_reference.py` runs the upstream on the rows of the
  port, on the rows of that seed and on the rows of the seed **42**, which the
  suite does not take. On the rows of the suite every case of the upstream is
  inside its tolerance; on the rows of the other seed the draw decides three
  of the eighteen cases of the estimator suite: the inverse propensity score
  weighting estimator with two common causes, the same estimator with the
  complete adjustment and two common causes, and the doubly robust estimator
  with the complete adjustment and two common causes, whose outcome is binary,
  are outside the tolerance of the upstream, and the upstream is outside it as
  well.
- The estimator test suite of the port asserts the estimates only. The upstream
  test files also ask for the confidence intervals and for the significance of
  the estimate, with ten bootstrap simulations for the stratification and the
  doubly robust estimator; the upstream asserts none of those numbers, and ten
  simulations of a bootstrap over a hundred thousand rows would multiply the
  runtime of the suite by an order of magnitude.
- The distance matching estimator searches the neighbours of a unit with an
  exact scan and breaks a tie between two neighbours at the same distance with
  the order of the rows. Upstream searches them with the ball tree of
  scikit-learn and breaks such a tie with the order of the traversal of the
  tree. The two agree whenever no two candidates are at the same distance.
- The distance matching estimator encodes the data of the estimate with the
  encoder that was fitted with the estimator. Upstream caches the encoded
  common causes when the estimator is fitted and pairs them with the outcomes
  of the data of the estimate, so an estimate on other data pairs the
  covariates of the fitted data with the outcomes of the other data.
- The branch of the exact match columns of the distance matching estimator is
  **not ported**. Upstream indexes the rows of a group with the number of the
  treated units of the whole data, so it raises an `IndexError`.

The `CausalModel` of the root package differs from upstream in the following
ways:

- The graph of the model is a `DirectedGraph` of the `graph` package, or a
  string: a GML graph, a DOT graph or the graph of the daggity web site. The
  upstream also takes a `networkx` graph, a `ProbabilisticCausalModel` and the
  path of a file. The port has no file system and no dynamic import, so the
  caller reads the file and hands its content over.
- The format of a graph string is recognised the way the upstream recognises
  it: a string that starts with `dag` is the graph of the daggity web site, a
  string that holds `graph` followed by a bracket is a GML graph and a string
  that holds `graph` followed by a brace is a DOT graph. The whitespace
  between the keyword and the bracket is optional in the upstream, and it is
  optional here as well.
- The variables of the graph that are not columns of the data and the columns
  of the data that are not variables of the graph are **reported** by
  `unobserved_graph_variables` and `unused_data_variables` instead of being
  warned about. The port has no warning system, and the names of the variables
  are the names the upstream warns about.
- The summary of the model is **returned** by `summary` instead of being
  printed. The upstream logs it and returns it, and prints it only when the
  caller asks for it with `print_to_stdout`.
- The effect modifiers of an estimate are the effect modifiers of the graph
  when the caller names none, the way the upstream does it. The argument is a
  labelled optional one, so it is written `effect_modifier_names=[...]` or
  left out. The key of a conditional estimate is the index of the quantile
  group of the effect modifier, while the upstream labels a group with the
  interval of its values.

The `refuters` package differs from upstream in the following ways:

- The placebo of the placebo treatment refuter is drawn with the generator of
  the port, which is a hand written xorshift64, and not with the global
  generator of numpy, so the refuted estimates of the port are not the
  estimates of the upstream. The behaviour the upstream test asserts is the
  same: the effect of the placebo is close to zero.
- The kind of the treatment is taken from the column itself, because the frame
  of the port holds no dtype. A discrete column is a categorical treatment, a
  numeric column whose values are all zero and one is a binary treatment, and
  every other numeric column is a continuous one. The upstream takes the kind
  from the dtype of the column.
- The upstream raises an error when the placebo of an instrumental variable
  method is not the permuted one. The port aborts with the message of the
  upstream, because MoonBit cannot catch an error.
- A refuter that ran no simulation has no distribution to test the estimate
  against, so its p-value is one. The upstream computes the mean of the
  simulations with numpy, which returns `nan` for an empty array, so its
  p-value is `nan`.
- The variables the bootstrap refuter perturbs are named with an enumeration,
  `RequiredVariables`, and not with the `bool | int | list` of the upstream.
  The enumeration has a case for every variable of interest, for no variable
  at all, for a number of them and for a list of names, and a list that names
  the variables to leave out. The upstream raises an error when a list names
  both the variables to keep and the variables to leave out; the enumeration
  cannot express such a list.
- The category branch of the bootstrap refuter of the upstream is broken: it
  reads a variable that it never defines and it writes the integer zero into
  the rows it does not change. The port perturbs a discrete column with
  another category and leaves the rows it does not change alone.
- The dummy outcome refuter takes the list of transformations of the outcome
  as `Transformation` values: `zero`, `noise`, `permute`, `linear_regression`,
  the k nearest neighbours, a random forest, a neural network, a support vector
  regressor and a model the caller gives. The default list is
  `[zero, noise(1)]`, the `DEFAULT_TRANSFORMATION` of the upstream, so the
  simulated outcome of the default refutation is zero followed by a normal
  noise, and not the uniform draw of `[0, 1]` the port used before 0.0.37.
- The list decides the branch, the way the `_has_estimator` of the upstream
  does: a list without an estimator simulates the whole data at once and
  reports one refutation, a list with an estimator buckets the treatment and
  reports one refutation per bucket, so `refuters.refute_dummy_outcome` returns an
  array. `CausalModel::refute_estimate` reports the first refutation of the
  array.
- The buckets of the estimator branch keep the quirk of the upstream: the
  edges of the cut are the ranges `(max - min)` of every numeric column of the
  frame, divided by `bucket_size_scale_factor * std of the treatment`, in the
  column order of the frame, rather than the range of the treatment column
  alone, and they cut the treatment the way `pandas.cut` does, so a row whose
  treatment lies at or below the first edge takes part in no bucket. A frame
  whose ranges do not increase makes the port abort with the message of
  `pandas.cut`, `bins must increase monotonically.`
- The upstream casts the binary treatment of `dowhy.datasets.linear_dataset` to
  the dtype of a boolean, and its `preprocess_data_by_treatment` groups a
  treatment of booleans by its values, so a binary treatment has two buckets
  and the upstream never cuts it. The port keeps the treatment in a numeric
  column of zeros and ones, because the estimators of the port read a numeric
  treatment, so it recognises a treatment of booleans by its values: a
  treatment whose values are only zero and one is grouped by them. The cut of
  the other treatments is the one of the upstream.
- The data set of the upstream carries an instrument in its binary cases as
  well as in its continuous ones, so the covariates of a bucket are the
  confounder and the instrument. The custom model of the upstream adds the
  first covariate to twice the second one, so it needs the two of them.
- The `svm` of the upstream is the `SVR` of scikit-learn; the port has a support
  vector regressor of its own, in the file
  `src/refuters/dummy_outcome_svm.mbt`, with the radial basis kernel, the
  penalty `C` and the width of the tube of the epsilon insensitive loss of the
  upstream. Its solver is the one of libsvm, the library scikit-learn uses: the
  rows are duplicated with the labels +1 and -1, the matrix of the kernel is
  signed, and two variables are updated at a time until the spread of the signed
  gradient of the copies falls below the tolerance of scikit-learn. The kernel
  is computed row by row and never held in memory, so a fit needs the memory of
  the rows and not the memory of their matrix. The dual of the epsilon
  insensitive loss is not strictly convex, so two solvers of the same tolerance
  reach a nearby but not identical point of the tube: the port and scikit-learn
  agree to `6.9e-8` on the fixture of the reference script
  `_verify/support_vector_machine_reference.py`.
- The `random_forest` of the upstream is the `RandomForestRegressor` of
  scikit-learn; the port has a random forest of its own, in the file
  `src/refuters/dummy_outcome_models.mbt`, with the hundred trees, the sample
  of the training rows with replacement and the square root of the number of
  the features at every split of scikit-learn.
- The `neural_network` of the upstream is the `MLPRegressor` of scikit-learn;
  the port has a network of its own, in the file
  `src/refuters/dummy_outcome_network.mbt`, whose loss and whose gradient are
  the ones of scikit-learn: they agree to `3.6e-15` and to `1.8e-15` on the
  fixture of the reference script `_verify/neural_network_reference.py`, the
  difference of the order of the summations. The optimiser of the port is a
  limited memory BFGS with the two loop recursion and a backtracking line
  search, which is the family of the L-BFGS-B of scipy that scikit-learn uses,
  but the objective of a network with a ReLU activation is not convex, so the
  two reach a nearby but not identical point of it.
- The transformation list of the upstream replaces the outcome by zero right
  after the estimator, so the prediction of the estimator is discarded and the
  dummy outcome is a white noise. The refuted effect is therefore the sampling
  error of the estimator, and it does not depend on the model that the list
  names.
- The model of a custom transformation takes the covariates of the training
  rows, the outcome of the training rows and the covariates of the rows to
  predict, and returns the two predictions. The upstream takes a callable that
  returns a fitted estimator, which is then applied to both, because MoonBit
  has no partial application of a fitted object.
- The known causal effect of the simulated outcome is a function of the
  treatment column, `true_causal_effect`, and it defaults to zero for every
  row, the `DEFAULT_TRUE_CAUSAL_EFFECT` of the upstream.
- The refuter of the unobserved common cause takes the strength on the
  treatment and the strength on the outcome separately, as `kappa_t` and
  `kappa_y`, where the port used to take one `epsilon` for both, and it reports
  a single refutation rather than the mean of a simulation loop: the upstream
  draws one confounder and reports one refutation, so the port has no interval
  to report besides the refuted effect itself. The two kinds of effect are
  enumerations, `ConfoundersEffectOnT` and `ConfoundersEffectOnY`, with the
  defaults of the upstream: `binary_flip` on the treatment and `linear` on the
  outcome. The `binary_flip` strength is the probability of a flip and the port
  reproduces the edges of the upstream, so `0` flips nothing, `0.5` flips half
  of the rows and `1` flips every row.
- The `percent_change_estimate` argument of the upstream refuter, which
  infers the two strengths from the observed common causes, is not ported: the
  strengths are the two arguments of the port. The three `..._range_...` cases of
  the upstream test file are therefore not mirrored either, because they pass a
  list of strengths and draw a matrix of refutations for a plot. Of the
  sensitivity analyzers of the same upstream module, the **non-parametric** one
  (`non-parametric-partial-R2`), which needs the non-parametric analyzer and,
  for the `LinearDML` estimator of the upstream, the partial linear one, is
  not ported. The `linear-partial-R2` of the upstream needs the linear
  sensitivity analyzer, which the port has: it is the method
  `refute_linear_sensitivity` of the model. The E-value analysis is ported.
- The **linear sensitivity analysis** of an unobserved confounder is ported, and
  it is a method of the model, `refute_linear_sensitivity`, because the upstream
  returns the analyzer of the analysis from its `refute_estimate` while the
  port's `refute_estimate` returns a refutation of the estimate. The analysis
  reports the partial R2 of the confounder with the treatment and with the
  outcome, the robustness value of the estimate and the bias adjusted estimate.
- The upstream builds its analyzer without the flag of its refuter, so the flag
  `confounder_increases_estimate` of the linear analysis is always `True` there
  and the bias always moves the estimate toward zero. The port reproduces that:
  the flag is an optional argument of the analysis that defaults to `true`.
- The upstream overwrites the effect under the null hypothesis of the analysis
  with the share of the estimate the confounder has to remove, so the value the
  caller gives it never survives. The port does the same.
- The `datasets` package takes the two noise parameters of the upstream,
  `stddev_treatment_noise` and `stddev_outcome_noise`. Their defaults are the
  values the port already used, so the fixtures of the port keep their rows.
- The sales data set of the `datasets` package takes the number of the days of
  the range and a seed of its own, where the upstream takes a pair of dates and
  draws its numbers with the global generator of numpy. The `Date` column of the
  port holds the date of the day as a string, where the one of the upstream holds
  the timestamps.

The `overrule` package differs from upstream in the following ways:

- The propensity model of the overlap region is a logistic regression with a
  cross fitting of two folds, where upstream fits a random forest with a grid
  search over its depth, over the minimum size of its leaves and over its
  number of trees. The two find the same overlap region on the fixture of the
  upstream test file, and the port has neither a forest nor a grid search.
- The program of the rules is solved by the simplex of the `utils` package,
  through the aggregated form of the program, where upstream solves it with
  `cvxpy` and the solver `CLARABEL`. The value of the program and the weights
  of the rules are the same numbers.
- The reference samples of the support rules are drawn with the generator of the
  port, which is a hand written xorshift64, and not with the generator of the
  upstream, which is a `numpy.random.default_rng` of its own whose seed is the
  seed of the estimator and is not given by default, so the rules of the
  support are not always the rules of the upstream. The upstream test file
  accepts a set of equivalent rule sets for the same reason.
- The refuter of the overlap is a method of the model, `refute_assess_overlap`,
  which returns the analyzer of the rules. Upstream returns the analyzer from
  its `refute_estimate`, whose result is a refutation of the estimate.

The `do_samplers`, `timeseries` and `gcm` packages differ from upstream in the
following ways:

- `do_samplers` replaces the `df.causal.do(...)` accessor of the pandas
  extension with a plain function, because the port has no accessor mechanism.
  The continuous treatment and the kernel density sampler use a Gaussian
  conditional density around the least squares fit where upstream uses
  `KDEMultivariateConditional`, and the categorical treatment uses the one
  versus rest logistic regression of upstream. The **MCMC sampler is not
  ported**: upstream samples a Bayesian network with PyMC3 and NUTS, and a
  hand written sampler would quietly change the numbers, so the method
  reports that it is unavailable instead of returning a wrong answer.
- `timeseries` keeps the link types of the upstream array representation as
  their label strings (`"-->"`, `"<--"`, `"o-o"`, `"x-x"`), because the
  toolchain cannot construct the variants of an enum of another package. The
  CSV and the DOT readers are ported, and they read the **text** of a file
  rather than the file itself, because the library has no file IO;
  `create_graph_from_edges` is the data form they feed.
- `gcm` carries the two settings of `dowhy.gcm.config` in a `Config` value
  that the functions take as an argument, because MoonBit has no mutable
  global for them to live in, and it runs nothing in parallel.
- `gcm` detects a categorical input from the numeric shape instead of from
  the numpy dtype, so a distinct number is a category of the categorical
  divergence, while `auto_estimate_kl_divergence`, which only sees a matrix
  of numbers, dispatches to it when the caller sets its flag `categorical`.
  The flag carries the information the dtype of the upstream would carry.
- `gcm` fits the `GaussianMixtureDensityEstimator` with the model of the
  upstream, which is a variational Bayesian mixture; the port fits the same
  model with the mean field variational update and draws the centres of the
  components from the data, where the upstream draws them at random. The
  kernel density estimator is ported exactly.
- `gcm` draws the folds of the regression based independence test with its
  own generator instead of numpy's shuffled `KFold`, so its p-value differs
  from the upstream's on the same rows, and it regresses on the conditioning
  variable with the ordinary least squares fit where upstream selects a model
  automatically. Both make the same decision on the same data.
- `gcm` takes a frame for the regression based independence test with
  categorical data, because a matrix of the port holds numbers only, and it
  one-hot encodes every discrete column of it. Upstream takes an array and
  encodes the columns whose values are strings. Upstream switches to the
  CatBoost encoder when the data holds more than seven categories; the port has
  the CatBoost encoder and the rule of the upstream now, in `gcm.auto_encode`,
  but the regression based test keeps the one-hot encoder, which is the
  encoder the upstream uses for the fixtures of its own tests.
- The upstream marks its categorical independence tests as flaky, because the
  two models of the F-test have residual sums of squares of the same order in
  the folds of the case that has to find no dependence, so the decision of
  that case depends on the folds the generator draws. The port draws its
  folds with its own generator, so its fixture of the categorical tests holds
  the 5000 samples of the fixture of the upstream, which is the size at which
  both make the same decision on every seed. The reference script prints the
  decision of the upstream on the very rows of the fixture of the port.
- `gcm` always uses the median trick for the kernel width of the kernel based
  independence test and always approximates the null distribution with a gamma
  distribution. Upstream takes the width from the caller (`est_width`) and can
  also simulate the null distribution instead of approximating it, which the
  port does not do. The median trick draws a random subset of at most 1000 rows
  when there are more rows than that, so the kernel width -- and with it the
  p-value -- depends on the generator; upstream draws the subset from the
  global generator of numpy, the port from the generator it is given.
- `gcm` runs the bootstrap runs of the kernel based independence test one
  after another and draws their randomness from the generator it is given.
  Upstream runs them in a process pool with `joblib` and draws from the global
  generator of numpy, and its `bootstrap_n_jobs` parameter has no counterpart.
- `gcm` encodes the categorical data of the kernel based independence test at
  the call site, because the matrices of the port hold numbers only. Upstream
  one-hot encodes every matrix of its test on its own, with the same encoder,
  and the p-values of the port and of the upstream agree inside the tolerance of
  `1e-10` that the kernel test of the package asserts on the categorical fixture
  of the test.
- `gcm` estimates the Shapley values of the feature relevance of every sample of
  the baseline on its own, and it compares the predictions of a randomized
  subset with the predictions of the baseline repeated for every sample of the
  background. Upstream estimates the Shapley values of all the samples in one
  pass over the subsets, and it broadcasts the one prediction of the baseline
  over the predictions of the background. The two give the same numbers for a
  set function that does not depend on the sample, and the same numbers in
  expectation for the others. The prediction method of the port returns one
  number per row, so the two tests of the upstream that use a classifier -- whose
  predictions are a probability per class -- have no counterpart.
- `gcm` draws the noise of the intrinsic causal influence from the generator it
  is given and not from the global generator of numpy, so the contributions it
  computes and the contributions the upstream computes are different numbers.
  What the two share is the relation the upstream test asserts: the contribution
  of a node is the variance of the noise of that node. On the fixture of the
  reference script the variance of the target is `5.7182810415575` in both, the
  upstream contributes `0.772` to `X0` and `3.948` to `X2`, the port `0.856` and
  `4.176`.
- `gcm` fits a linear regression for the approximate prediction of the intrinsic
  causal influence of a continuous target, where upstream picks a model with the
  model selection of `dowhy.gcm.auto`; the quality of the assignment therefore
  has no effect on the result. For a categorical target the port makes the same
  selection as the upstream, with the classifiers of its own zoo.
- `gcm` propagates the noise of the exact prediction of the intrinsic causal
  influence through the sub graph of the ancestors of the target node. Upstream
  propagates it through the whole model, which fails when the model holds a
  descendant of the target node, because the noise of that descendant is not
  among the columns of the noise samples.
- The prediction method of the port returns one number per row for a continuous
  target and one probability per class for a categorical one, the way upstream
  shapes its predictions, so every test of the upstream that uses a categorical
  target has a counterpart here. The last one of them has every node of its
  graph categorical, so the root node of its model has a categorical
  distribution and the noise of that root node is a category; the layer encodes
  such a noise term with the one-hot encoder.
- The approximate prediction of the intrinsic causal influence of a categorical
  target whose ancestors all hold a category is computed with the decision tree
  of the zoo of the port, where the upstream computes it with the histogram
  gradient boosting of its own zoo. The relation of that case is a composition
  of thresholds, which a logistic regression captures poorly; both classifiers
  are sharp, so the drop of the entropy of the port is the drop of the entropy
  of the upstream, and the case satisfies the assertions of the upstream test.
- `gcm` parses the expression of an equation and evaluates it over the rows of
  the design matrix, where upstream evaluates the text of the equation with the
  `eval` of Python. The port knows a fixed set of functions -- `abs`, `acos`,
  `asin`, `atan`, `ceil`, `cos`, `cosh`, `exp`, `floor`, `log`, `log10`, `log2`,
  `pow`, `round`, `sign`, `sin`, `sinh`, `sqrt`, `tan`, `tanh` and `trunc` --
  where upstream lets an expression call every function of numpy and of
  `scipy.stats`. The numbers are the same for the expressions both understand,
  with the exception of `round`: the port rounds a half away from zero, the
  way `Double::round` of the toolchain does it, while `numpy.round` of the
  upstream rounds a half to the even neighbour.
- `gcm` reads the arguments of a noise model as numbers only, where upstream
  reads them with the `literal_eval` of Python. The noise models of the port
  take numbers only.
- `gcm` fits the parameters of a normal distribution for the `parametric()`
  noise model of an equation, where upstream fits the best distribution of
  `scipy.stats` to the data.
- `gcm` controls the false discovery rate with the Benjamini-Hochberg step-up
  procedure of `statsmodels`, which is the method the upstream validation uses
  by default. Upstream passes the name of the method to `multipletests`, which
  knows several of them; the port knows the procedure of Benjamini and
  Hochberg and the Bonferroni correction.
- `gcm` computes the inverse of the regressor of the conditional kernel test
  with the Gauss-Jordan elimination of the `utils` package, where upstream
  computes it with the singular value decomposition of `numpy.linalg.pinv`. The
  regressor is nearly singular and its eigenvalues are clustered, so the eigen
  decomposition of the port pairs them wrongly and the pseudo inverse turns
  its absolute error into a relative error of `6.6e-06`. The elimination
  solves the system directly and agrees with the upstream to `8e-12`.
- `gcm` selects the model of the automatic assignment by cross validation out
  of its own zoo of models, the way the upstream does, so the validation of the
  invertible model of a non-linear relation is not rejected in the port either:
  the nearest neighbour regression of the port captures the relation, the way
  the histogram gradient boosting regression of the upstream does. The
  validation of a linear relation agrees in both.
- `gcm` draws a seed for every bootstrap resample and hands it to the
  estimation function, instead of seeding the global generator of numpy
  before the call, and its F-test fits both models with an ordinary least
  squares fit that has an intercept, which it computes from the offsets of the
  centred design matrix, because the least squares fit of the `utils` package
  has none.
- `gcm` has **one zoo of the models**: the linear regression, the polynomial
  regression and the nearest neighbour regression, and the decision tree, the
  logistic regression and the polynomial logistic regression. Upstream
  wraps the whole zoo of the scikit-learn estimators and picks one of them by
  cross validation, so the mechanism that is fitted can be a random forest or a
  support vector machine; the port fits the models of its own zoo. The nearest
  neighbour model is the non-linear model of the port, the way the histogram
  gradient boost model is the non-linear model of the upstream, and the decision
  tree is the non-linear classifier of the port, the way the histogram gradient
  boost classifier is the non-linear classifier of the upstream. The two cases of
  the upstream test file `tests/gcm/test_stats.py` that fit a histogram gradient
  boost model are mirrored with the polynomial models of the port, whose relation
  is the square of the upstream fixture, and the tolerances of the two upstream
  cases hold.
- `gcm` compares the linear model with the nearest neighbour model in the test
  of a linear relationship, where the upstream compares the linear regression
  with the histogram gradient boosting regression and the logistic regression
  with the histogram gradient boosting classifier. The decisions agree on the
  four fixtures of the upstream test file `tests/gcm/test_auto.py` that test
  the relationship.
- `gcm` fits the classifier of more than two classes with one binary logistic
  regression per class and it normalises the probabilities of the classes,
  where the upstream fits a multinomial logistic regression. The probabilities
  of the port are worse for a target of more than two classes, so the selection
  of the model of such a target picks the polynomial logistic regression of the
  port where the upstream picks the linear model. The case of the upstream test
  file `tests/gcm/test_auto.py` that covers it records the difference.
- `gcm` draws the randomness of a causal model from an explicit generator
  instead of the global generator of numpy, so the samples of a model are
  reproducible.
- `gcm` has one causal model type. The upstream distinguishes the
  probabilistic causal model from the structural one, but every mechanism of
  the port is a functional causal model, so the two are the same here.
- `gcm` encodes the categorical conditioning variable of the generalised
  covariance measure itself, with the one-hot encoding of its own encoding
  layer, where the upstream hands the conditioning variable to the automatic
  model selection of `dowhy.gcm.auto`, which encodes it. The two routes of
  the upstream -- the automatic model selection and the explicit one-hot
  encoding -- agree to `0.0041` on the fixture of the upstream test file and
  lead to the same decision. The explicit encoding is how
  `generalised_cov_based_with_categorical` is exposed.
- `gcm` decides whether a column is categorical from the kind of the column
  of the frame and not from a numpy dtype, because the frame of the port holds
  no dtype: a discrete column is categorical and a numeric one is not.
  `is_categorical` asks whether every column is categorical and
  `has_categorical` whether any one of them is. The upstream refuses a
  categorical input that holds missing values, because only the missing values
  of a numerical variable are supported; the frame of the port holds no missing
  value, so there is no such check.
- `gcm` encodes the discrete parents of a node with the categories the
  encoder was fitted on and encodes a category it has not seen with zeros,
  like the `OneHotEncoder(handle_unknown="ignore")` of upstream; the encoder
  of `dowhy.utils.encoding` drops the first category instead, because that is
  what the upstream helper of the estimators does.
- `gcm` does not select the distribution of a root node automatically. The
  upstream fits the continuous families of scipy one after another and keeps
  the first one whose Kullback-Leibler divergence is below its threshold -- the
  one with the smallest divergence only when no family reaches the threshold;
  the port uses the distribution it was given.
- `gcm` has four parametric noise distributions -- the normal, the Laplace,
  the uniform and the beta -- and two empirical ones, the one of the samples
  and the one of the categories. Upstream has a parametric
  distribution of every family of scipy and a Bayesian Gaussian mixture as a
  **noise distribution** as well; the port has the mixture as a density
  estimator, in `GaussianMixtureDensityEstimator`, but not as a family of the
  noise models of a mechanism, because the mixture needs the variational
  inference of `sklearn.mixture.BayesianGaussianMixture`.
- `gcm` keeps an intervention in a map of functions of a **single value**, not
  of a numpy array. A node of a causal model holds either a number or a
  category, so the value of an intervention is a `CausalValue` that is one of
  the two. The upstream intervention is a function of an array, so it can
  change the shape of a column; the port's cannot.
- `gcm` has **one causal query signature**: the query of `fit_and_compute` takes
  the causal model alone and returns the numbers of the attribution. The
  upstream query takes any number of further arguments and returns a dictionary,
  and the upstream `bootstrap_sampling` alias is a `functools.partial`; the port
  has neither, because the `confidence_intervals` of the port hands the seed of
  the resample to the estimation function already.
- `gcm` takes its independence tests of the falsification layer in **one**
  type, `IndependenceTest`, whose third argument is the optional conditioning
  variable, and it takes two of them, one for the marginal test and one for the
  conditional test. Upstream takes two callables there as well, but of two
  different signatures: the marginal test takes a pair of arrays and the
  conditional test takes a triple of arrays. The marginal test of the port is
  the one that is called
  without the conditioning variable.
- `gcm` builds the set of the non-descendants of a node in the order of the
  graph. Upstream builds it in an arbitrary order, because it iterates over a
  Python `set`; the triples of the parental d-separations are the same.
- `gcm` chooses the pairs of the pairwise dependencies with the generator it is
  given, and it runs the tests of a validation one after another. Upstream
  chooses the pairs from the global generator of numpy and runs the tests in a
  process pool with `joblib`.
- `gcm` reports the summaries of the falsification layer in structures with
  named fields. Upstream reports them in dictionaries that are keyed by the
  constants of its `FalsifyConst` enumeration, and it binds the data and the
  parameters of a method with a `partial` object; the port passes the methods
  and the data separately.
- `gcm` **does not plot** the result of a falsification. The plotting
  functions of the upstream are not ported, because MoonBit has neither
  matplotlib nor Graphviz: the port computes the attributes of the two
  backends of the upstream and writes a DOT document, but it draws nothing.
- The falsification layer of the `gcm` package encodes the columns that hold
  categories with the one-hot encoder, the way the upstream encodes every
  matrix of its independence test on its own: the categories of a column are
  in lexicographic order and every category becomes a column of its own. The
  matrices of the kernel based test of the port hold numbers only, so the
  encoding happens at the call site of the test.
- `gcm` exposes `data_covers_graph` instead of raising when the data is only
  available for a subset of the nodes of the graph and the caller does not
  allow it. MoonBit has no exceptions, so the check is a public function and
  the function that needs it aborts.
- `gcm` compares the mechanisms of an evaluated model with **every** baseline it
  is given. Upstream skips the baseline whose model class is the class of the
  mechanism, and the port has one regression model and one classification
  model, so skipping it would leave no baseline at all and the comparison would
  be vacuous.
- `gcm` takes the settings of the evaluation of a model in a configuration
  object and the parts of the model to evaluate in an options object. Upstream
  takes the parts in the arguments of its `evaluate_causal_model`.
- `gcm` has no parameter that limits the number of the samples of the
  evaluation of a model. Upstream has one, but its code does not use it to take
  a subset of the data: it permutes the data instead.
- `gcm` does not plot the histogram of the falsification in the report of the
  evaluation of a model. The plotting of the upstream is not ported.
- `gcm` uses the generalised covariance measure as the independence test of the
  invertibility assumption and of the falsification by default. Upstream uses
  the kernel based test, which draws its randomness from the global generator
  of numpy and is cubic in the number of the samples; the kernel based test of
  the port takes a generator, `kernel_independence_test` builds one, and the
  test of the invertibility assumption of a node with more than one parent
  needs it, because the generalised covariance measure needs one dimensional
  variables only.
- `gcm` falsifies the graph of a model whose data holds a categorical column:
  the falsification layer encodes the categorical columns before it builds the
  design matrix of a test. The p-values of the port and of the upstream agree
  inside the tolerance of `1e-10` that the assertions of that case use on the
  categorical fixture of the upstream test of the layer, which is the tolerance
  of the kernel test of the package.
- `gcm` writes the numbers of the report of the falsification with the text of
  the number, which is the shortest text that reads the number back. Upstream
  writes them with two decimals and with one decimal.
- `gcm` estimates the density of the inverse density scorer with the kernel
  density estimator of the upstream. Upstream uses the Bayesian Gaussian mixture
  of the upstream by default, whose fit is not reproducible because the
  upstream draws the centres of its components at random; the scorer of the
  port takes the kernel based estimator, whose numbers it can pin down. The
  mixture itself is ported, in `GaussianMixtureDensityEstimator`.
- `gcm` builds its anomaly scorers with a constructor per scorer instead of a
  class per scorer, because MoonBit has no inheritance. The information
  theoretic scorer of the port takes the scorer it wraps, like the upstream
  does.
- `gcm` counts the samples of the distribution that are equal to a sample, that
  are greater than it and that are smaller than it with a binary search over the
  sorted samples of the distribution, where the upstream counts them with a
  vectorised comparison over the whole distribution. The counts and the scores
  are the same numbers.
- `gcm` draws the samples of the anomaly scores of a causal model from the
  generator it is given. Upstream draws them from the global generator of
  numpy, so the scores of the port and of the upstream differ on the same rows;
  they agree on the node with the largest score, which is what the upstream test
  asserts.
- `gcm` has the port of the `attribute_anomaly_scores` of the upstream, whose
  scoring function takes a matrix, so the inverse density of the multivariate
  Gaussian mixture of the port scores several variables at once, the way the
  upstream does. The scorers the port builds itself score one dimensional
  samples, so the port attributes the anomalies with the `attribute_anomalies`
  of the upstream, which reduces the samples of the distribution to the values
  of the target before it scores them.
- `gcm` computes the Shapley values of the attribution of one anomaly sample at
  a time. The upstream computes the values of every sample at once, with a set
  function that returns an array; the Shapley estimator of the port takes one
  set function at a time, so the port calls it once per sample. The exact
  estimator evaluates the same subsets of the players in both, so the
  contributions are the same numbers.
- `gcm` has the `unit_change` dispatcher of the upstream. It picks between the
  linear and the non-linear attribution with the type of its mechanism, and it
  attributes the change to the mechanism only when a foreground mechanism is
  given. The port picks the linear branch when its mechanism is fitted and is
  not the nearest neighbour model, which means every model of the port but the
  nearest neighbour one, because the linear attribution reads the coefficients
  of the mechanism.
- `gcm` computes the Shapley values of the unit change of one row at a time.
  The upstream computes the values of every row at once, with a set function
  that returns an array; the Shapley estimator of the port takes one set
  function at a time, so the port calls it once per row. The exact estimator
  evaluates the same subsets of the players in both, so the contributions are
  the same numbers.
- `gcm` has no random forest regressor, so the non-linear attribution of the
  unit change layer is used with the linear model of the port, and the
  non-linear branch of the dispatcher is used with the nearest neighbour
  regression of the port. The upstream test file
  `tests/gcm/test_unit_change.py` compares the linear attribution with the
  non-linear one, and the port compares them as well.
- `gcm` cannot catch an exception, so the cases of the upstream test files that
  expect one are ported as predicates: the unit change layer exposes
  `can_evaluate_unit_change_linear` and `can_evaluate_unit_change_nonlinear`,
  which are the `NotFittedError` and the `AttributeError` of the upstream, and
  the attribution of the unit change aborts when the mechanism of a node has no
  coefficients.
- `gcm` estimates the relevance of the parents of a node with a categorical
  target with the nearest neighbour classifier of one neighbour, while the
  upstream uses its default classifier, which is the histogram gradient boosting
  classifier. Both are sharp, so the noise of the mechanism does not change the
  class of a sample and the relevance of the noise is zero; a soft classifier,
  like the logistic regression of the port, lets the noise flip the class and
  the relevance of the noise grows. The upstream and the port also differ in
  the way they aggregate the samples of the baseline: the upstream evaluates the
  set function once per subset and averages its values over the samples of the
  baseline, while the port estimates the Shapley values of every sample on its
  own and averages them, which is the same thing in expectation, because the
  Shapley value is linear.
- `gcm` takes a matrix where the upstream takes a numpy array, because
  `shape_into_2d` of the upstream turns every input into a two dimensional
  matrix anyway. A vector is a matrix with one column.
- `gcm` computes the distances to the nearest neighbours of a sample with more
  than one column by comparing every pair of rows, which costs `O(n^2 d)`. The
  upstream asks `sklearn.neighbors.NearestNeighbors`, which builds a tree; the
  distances are the same numbers, and the one column case of the port sorts the
  values instead, which costs `O(n k)`.
- `gcm` computes the distance to the k-th nearest neighbour of a sample with
  one column with a walk over the sorted values, so the Kullback-Leibler
  divergence of two samples of a few thousand values costs `O(n log n)` instead
  of the `O(n^2)` of the pairwise search. The distances are the same numbers,
  because the walk takes the nearer of the two sides of the value first.
- `gcm` draws the folds of the cross validation of the classifier based
  divergence with the generator it is given, and the upstream draws them with
  the global generator of numpy. The two estimates therefore differ on the
  same rows, and they agree to `0.0015` on the rows of the fixtures of the
  port. The classifier itself is fitted with the penalty of the upstream, the
  `L2` penalty of `sklearn.linear_model.LogisticRegression` with its default
  `C = 1.0`; the penalty is what keeps the fit of a sample with a categorical
  column stable, because the one-hot encoding of the column and the intercept
  are collinear.
- `gcm` computes the entropy of a sample of discrete values by counting the
  distinct rows, like `numpy.unique(x, axis=0)`. The rows are identified by
  their values, so two rows that hold the same numbers are the same row.
- `gcm` keeps the mechanisms and the root distributions of a causal model in the
  model itself, where the upstream keeps them in the node attributes of the
  graph. The distribution change layer therefore clones the two models where the
  upstream clones them, and copies the **fitted** mechanisms where the upstream
  relies on the node attributes surviving the subgraph view of the target node.
  A clone of a mechanism is unfitted, so a model whose mechanisms were cloned has
  to be fitted again before it can be used.
- `gcm` exposes the distribution change layer with a configuration value and a
  result value instead of the `return_additional_info` flag and the
  `auto_assignment_quality` parameter of the upstream. The port always returns
  the attribution, the change of every mechanism and the two models; the caller
  assigns the mechanisms itself when it wants to.
- `gcm` encodes the binary label of the test of the change of a mechanism with a
  two column one hot matrix, like the `OneHotEncoder(handle_unknown="ignore")` of
  the upstream, which keeps every category of the label.
- `gcm` permutes the rows of the two samples of the test of the change of a
  mechanism with the generator it is given, and the upstream permutes them with
  the global generator of numpy. The p-values therefore differ on the same rows,
  and the decision they lead to is the same.
- `gcm` takes the measure of the difference of two distributions as a function of
  two samples, and the measure of the configuration is the Kullback-Leibler
  divergence of `auto_estimate_kl_divergence` when the caller does not give one.
- `gcm` measures the strength of an edge with the difference of the variances of
  the two distributions of the target, like the upstream does for a continuous
  target. For a categorical target the upstream measures the Kullback-Leibler
  divergence of the class probabilities, and the port does the same.
- `gcm` runs the estimate of the strength of an edge for one edge at a time,
  while the upstream runs it for every edge in a process pool. The upstream
  draws a seed for every edge and sets it before the estimate of that edge, so
  the estimate of one edge does not depend on the others; the port draws from
  one generator for all of them, so the estimate of an edge depends on the
  edges before it, and the strengths are close to the numbers of the upstream
  and not equal to them.
- `gcm` has neither a calibrator nor sample weights for the multiply-robust
  change attribution. The upstream can calibrate the probabilities of its
  classifier on a calibration set and can weigh the samples; the models of the
  upstream mostly do not support the weights either, and the port has neither.
- The upstream cannot build a data set with a binary treatment with the numpy
  of today. Its `dowhy.datasets.linear_dataset` converts the treatment with
  `numpy.vectorize(convert_to_binary)`, and `convert_to_binary` returns an
  array of one element, which numpy 2 refuses with `ValueError: setting an
  array element with a sequence`. The upstream 0.14 predates numpy 2, and every
  upstream test file that uses a binary treatment therefore fails in the
  upstream itself. Measured by running the upstream's own suite: **fifteen**
  of its test files fail that way, and **69** of its cases do. They are the
  files of the estimators, the files of the refuters that add an unobserved
  common cause and of the placebo and of the dummy outcome refuters, the file
  of the pandas do sampler, and the files of the causal graph and of the
  causal model. The script `_verify/upstream_verdicts.py` runs the upstream's
  suite and checks that list against the run, so the claim cannot rot. The
  port draws its rows with its own generator, so the port runs the cases; the
  reference scripts hand the upstream the rows of the port, so the upstream
  runs on them as well.
- The upstream permutes the outcome of the dummy outcome refuter in place: it
  writes the permuted values into the column of the outcome of its frame of
  pandas, and a column of a frame of pandas 3 is read only. The two cases of a
  continuous treatment raise before they reach their assertion: the case of
  the permutation of the whole outcome raises `ValueError: output array is
  read-only`, and the case of the permuted custom model raises `ValueError:
  assignment destination is read-only`. The case of a binary treatment fails
  earlier, with the numpy 2 error of the bullet above. The port permutes its
  own copy of the outcome, so it reaches the number of every case.
- The upstream's do sampler gives the `multi_class` argument to the
  `LogisticRegression` of scikit-learn, and scikit-learn 1.7 removed that
  argument, so the two cases of the upstream that use a discrete cause fail
  with `TypeError: LogisticRegression.__init__() got an unexpected keyword
  argument 'multi_class'`. The port's do sampler does not pass the argument.
- The estimator of the upstream keeps the name of the running variable, the
  threshold and the bandwidth at `None` when the caller does not give them, and
  its fit reads `data[None]`, which is a column of the data frame that does
  not exist. The estimator of the port takes the three values as arguments. The
  test file of the upstream of the estimator passes the name of the running
  variable, the threshold and the bandwidth itself, so the file is not broken a
  second time: its one case fails with the binary treatment of numpy 2, like
  the files of the other estimators.
- `refuters` computes the E-value of an estimate the way the upstream does,
  and it benchmarks it against the measured confounders the way the
  upstream does: every measured confounder is dropped, the estimator is
  refitted and the Observed Covariate E-value of the confounder is
  reported. The port does not draw the contour plot of the upstream.
- `gcm` expands the features of its polynomial models the way the upstream
  does, with the columns of `PolynomialFeatures(degree, include_bias=False)`
  in the order of the upstream, but the port expands the design matrix it is
  given instead of encoding it itself. The upstream fits the encoder of its
  categorical columns inside the model, so the expansion of the upstream sees
  the encoded columns; the port encodes before the fit, the way the mechanism
  of the `gcm` package does it for every other model.
- `gcm` splits the rows of the cross-fitting of the multiply-robust change
  attribution with its own shuffle, and the upstream splits them with the
  `StratifiedKFold` of scikit-learn. The two splits differ, so the attribution
  of the port and the attribution of the upstream are close to each other and
  not equal to each other: on the ten thousand rows of the fixture of the port
  they agree to `0.004` for the mean and to `0.048` for the variance.
- `timeseries` reads the temporal graphs of a CSV and of a DOT from the text
  of the files, because the library has no file system. The upstream reads the
  files themselves.
- `timeseries` reads a CSV in its plain form, where the fields are separated by
  commas and no field is quoted. The upstream reads the file with
  `pandas.read_csv`, which understands the quoted fields as well.
- `timeseries` refuses a row of a CSV that holds fewer fields than the header
  names, and it reads an empty field as an empty node name. The upstream reads
  a missing value as "nan", the name numpy gives to it.
- `timeseries` keeps the order of the entries when it merges the entries of
  one edge of a DOT file. The upstream merges them with a set, whose order is
  the order of the set of the interpreter, so the two differ when the entries
  of one edge do not come in the order of their lags. The entries of the
  upstream test file hold one label per edge, so the two agree there.
- `refuters` infers the default strength of the confounder of the unobserved
  common cause refuter the way the upstream does: a logistic regression of the
  column on the standardised common causes is fitted, and the share of the
  predictions that flip when one common cause is set to zero is the strength of
  that common cause. The port and the upstream agree on every number of the
  fixture, because the reference script hands the rows of the port to the
  upstream.
- The `linear` effect of the upstream reads the standard deviation of the
  column with `np.std(t)[0]`, and the standard deviation of a column is a
  number and not an array, so the branch raises an `IndexError` on the numpy of
  today. The port computes the number that branch means to compute, the
  correlation of every common cause with the column scaled with its standard
  deviation.
- The `binary_flip` effect of the upstream fits a classifier on the column, and
  a continuous column is refused with a `ValueError`. The port aborts with a
  message of the same kind, because MoonBit cannot catch an error. The upstream
  fits a multinomial model for a column with more levels, and the share of the
  flips is then the distance between the classes rather than a share, so the
  port refuses such a column as well.
- The upstream returns the single strength of a range of one number as a number
  and the range of many numbers as an array; the port returns an array in both
  cases.
- The upstream runs a matrix of refutations when the inferred strength holds
  more than one number, and the port has no matrix of refutations: it reports
  one refutation.
- `gcm` selects the model of a node of a causal model by cross validation, the
  way the upstream does, and it evaluates the models of the `gcm` package
  instead of the zoo of the scikit-learn estimators of the upstream: the linear
  and the nearest neighbour regression for the `GOOD` quality, and the
  polynomial regression as well for the `BETTER` quality. The nearest
  neighbour regression is the non-linear model of the port, the way the
  histogram gradient boosting regression is the non-linear model of the
  upstream.
- `gcm` uses the model that selects itself out of a zoo of models for the
  `BEST` quality of the automatic assignment, where the upstream uses the
  model of AutoGluon, which needs the optional dependency of AutoGluon. The
  model of the port tries the linear model, the polynomial model, the nearest
  neighbour model and the decision tree, and it keeps the one with the
  smallest error of a cross validation of five folds, the way the model of the
  upstream keeps the model with the best score of its own validation. The
  upstream shuffles the rows of its validation with the global generator of
  numpy and the port shuffles them with the generator of the `utils` package.
- `gcm` shuffles the rows of the cross validation of the model selection with
  the generator of the `utils` package, whose seed is an argument of the
  functions. The upstream shuffles them with the global generator of numpy and
  it does not seed it, so its own selection is not reproducible.
- `gcm` fits the classifier of more than two classes with one binary logistic
  regression per class and it normalises the probabilities of the classes. The
  upstream fits the same classifier with the multinomial solver of
  scikit-learn.
- `gcm` takes the experimental flag of the missing values of the upstream, and
  it stops when the data holds a missing value and the flag is not set, the way
  the upstream raises. The upstream keeps the rows whose features hold a
  missing value, because its histogram gradient boosting model reads them; the
  port has no model that reads them, so it drops the rows that hold a missing
  value in a feature as well.

- The `plotting` package draws nothing: MoonBit has neither Graphviz
  nor matplotlib, so the port computes the attributes the two backends
  of the upstream compute and writes the attributes of the Graphviz
  backend as a Graphviz DOT document, which Graphviz reads and draws.
- The upstream keeps the strengths of a plot in one dictionary, whose keys are
  the pair of the names of an edge, and the colours of a plot in another one,
  whose keys are the name of a node or the pair of the names of an edge. The
  port keeps them apart, in a map of the nodes and in a map of the edges,
  because MoonBit has no type that holds two kinds of keys.
- The upstream takes the strength of an edge from the `CAUSAL_STRENGTH`
  attribute of the edge when the caller gave none. The graph of the port
  holds no attribute on its edges, so the strength of an edge is the one
  of the caller and an edge the caller gave no strength for has none.
- The upstream writes the bars it has no uncertainty for into the
  dictionary of the uncertainties of the caller. The port reads the
  dictionary and never writes into it.
- The upstream places the ticks of the x-axis of a bar plot at the keys of the
  dictionary of the uncertainties, `plt.xticks(list(uncertainties.keys()),
  xticks)`, in the insertion order of the dictionary. MEASURED: matplotlib
  accepts those strings, because the bars were drawn with the string keys of
  the values and the axis is therefore categorical there; the call only
  raises `ConversionError: Failed to convert value(s) to axis units` when it
  is made on an axis that holds no category at all. The ticks are therefore
  attached to the categories in the order of the values, which is the order
  the dictionary holds. The port does not place the ticks on categories at
  all: it returns the labels of the ticks and leaves their positions to the
  caller, which sets them at the bars, in the order of the values.
- The count of the nodes vertically of the upstream is the maximum of the
  numbers of the layers and of their counts, because it takes the
  maximum of the pairs of the layer and of the count. The port does the
  same.
- The upstream writes the binary column of a node of its random graph with
  `numpy.vectorize(convert_to_binary)`, and the function it vectorizes returns
  an array of one element instead of a number, so the call fails with the
  numpy of the version two and the data set of the upstream cannot be built.
  The port draws the column the way the upstream means it: one Bernoulli
  variate per row, with the probability of the sigmoid of the value of the
  row.
- The upstream computes the average treatment effect of a random graph from
  the two frames of the intervention, and the frames miss the outcome when a
  treatment is a root of the graph. The upstream raises a `KeyError` there,
  and the port reports the effect as `None`.
- The upstream hashes the key of the result of a conditional independence, and
  the key holds the list of the variables that are conditioned on, which cannot
  be hashed. The port keys the results with the text of the two variables and
  of the variables that are conditioned on.
- The upstream reads the kind of a column of its data from the type of the
  column, so a column of integers is discrete and a column of floating point
  numbers is continuous. The port reads the kind of a column from its payload,
  so a column of text is discrete and a column of numbers is continuous.
- The do operator of the upstream is named `do`, and `do` is a reserved word of
  the toolchain, so the port calls it `do_operator`. The upstream reads the
  identifier of the estimator before it is bound when the caller gives no name
  of a method, and it raises a `NameError`; the port takes the name of the
  method. The upstream documents the do operator of the model as an estimate
  object, and the operator it calls returns a number; but the do operator of
  the model cannot run in the upstream 0.14, because it fits the estimator
  with the data, the treatment and the outcome, while the fit of the
  estimators of the upstream takes the data and the names of the effect
  modifiers, so the call raises a `TypeError`; the distance matching estimator
  takes a third argument of its own, and the outcome binds to it there instead
  of raising. The port returns the number.
- The interpreter of the upstream writes the name of the outcome as the list it
  holds it in, so its sentence holds `[['y']]`. The port holds one name, so its
  sentence holds `[y]`.
- The upstream passes the model to the interpreter of an estimate, which reads
  the estimate from the model, and the model of the upstream holds no estimate,
  so the upstream raises an `AttributeError`. The port takes the estimate of
  the caller.
- Python writes a number with the shortest text that reads it back, and the
  toolchain writes seventeen digits, so the sentence of the port holds
  `1.9999297752808973` where the sentence of the upstream holds
  `1.9999297752809`. The two are not the same double: they differ by
  `2.7e-15`, which is the order of the epsilon of a double of that size, and
  they agree to the fourteen digits that the upstream writes.
- The upstream draws its randomness from the global generator of numpy, so
  a data set of the upstream is only reproducible with the seed it was drawn
  with. The `utils` package carries the generator of numpy, so the port
  draws the numbers of the upstream for a seed. The generator of the
  `utils` package is the one the port used before, and it is the one the
  refuters and the `gcm` package still use, so their numbers are the numbers
  of the port and not the numbers of the upstream.
- The two base classes of the upstream, the class `CausalEstimator` and the class
  `DimensionalityReducer`, leave the operations of their subclasses to them: the
  class of the estimator raises a `NotImplementedError` when the effect, the do
  operator or the symbolic estimator is asked for, and the class of the reducer
  raises a `NotImplementedError` when the reduction is asked for. The port holds
  them as the kinds `Base` of the estimator and of the reducer, and it reports
  the placeholders with a predicate and with a `None` return, because MoonBit
  cannot catch the abort of a method.
- The upstream defines the public do operator once, in the class
  `CausalEstimator` of `dowhy/causal_estimator.py`, where it calls the `_do` of
  the estimator; the implementation in terms of the coefficients of a regression
  estimator is the `_do` of the class `RegressionEstimator` of
  `dowhy/causal_estimators/regression_estimator.py`, and the class of the doubly
  robust estimator defines a `_do` of its own. MEASURED: the string `def do(`
  appears in the base class, in the causal model and in the accessor of pandas,
  and in no estimator. The port exposes
  the do operator as a method of the model and of the estimators that hold
  coefficients, and the predicate `supports_do_operator` tells which of them
  can answer it.
- The upstream draws the two visual interpreters with the matplotlib of the
  upstream, and the port returns the numbers of the two figures: the
  standardized mean differences of the common causes of the balance, and the
  counts of the categories of a confounder of the distribution.
- The upstream takes the difference of the two means of a common cause as the
  difference of the largest and the smallest of them, so its standardized mean
  differences of the balance are the absolute differences. The port takes the
  absolute difference as well.
- The upstream takes the strata of the data of the balance from the column
  that the propensity score stratification estimator adds to the data, and the
  port computes them with the number of the strata of the estimator.
- The upstream melts only the columns whose names start with a `W` when it
  builds the frame of the balance, so its balance holds the common causes named
  that way only. The port holds every common cause of the estimator.
- The upstream builds its symbolic estimators with the sympy of the upstream,
  and the port builds them as the strings of the upstream, because every
  estimator but the instrumental variable one builds a plain string. The
  instrumental variable estimator builds the expressions of the sympy, so the
  port gives `None` for it, and so does the port for the base estimator, whose
  symbolic estimator of the upstream raises a `NotImplementedError`.
- The data generating processes of the upstream draw their randomness from the
  global generator of numpy, which every object of the program shares, and they
  seed it in their constructor. The port gives every process its own generator
  of numpy, so the data of the port does not depend on the other objects of the
  program.
- The upstream holds the weights of a process in a dictionary and the weights of
  the quadratic and the cubic process in a list of the dictionaries of the
  powers, and every dictionary of that list is the same dictionary, because the
  upstream keeps a reference to one dictionary and rewrites it. The port holds
  the set of the weights and the number of the sets, and `weights_of_powers`
  gives the list of the sets.
- The upstream raises a `ValueError` when a percentile is given for a treatment
  that is not binary, and it holds the text `NA` as the percentile of such a
  treatment. The port holds the percentile in every configuration and uses it
  only for a binary treatment.
- The deterministic conversion of the upstream passes the percentile of the
  process, which is a fraction, to the percentile of numpy, which expects a
  number between zero and a hundred, so the upstream takes the percentile of a
  fraction of a percent. The port takes the same number.
- The upstream converts the first column of the treatment and returns a
  treatment of one column, so a binary treatment of the upstream has one
  treatment column.
- The upstream sorts the treatment with the quicksort of numpy, whose order of
  the rows that hold the same value is not the order of the rows. The port
  sorts the rows that hold the same value in the order of the rows, so the two
  differ only when the treatment holds the same value twice.
- The upstream computes the mean of a column with the pairwise sum of numpy and
  the port computes it with a plain sum, and the upstream computes the product
  of its matrices with the library of linear algebra and the port computes it
  with a plain loop, so the numbers of the data generating processes differ in
  the last digits.
- The upstream draws the edges of the graph of an adjacency matrix from the
  column to the row of the matrix, the way its own loop over the indices of the
  matrix does. The port draws them the same way, so the graph of the port has
  the edges of the graph of the upstream.
- The upstream raises an error when it is asked whether a graph without a node
  is connected, and when it is given the empty graph to compact. The port
  answers that such a graph is connected and returns the empty string.
- The upstream draws the two numbers of a random pair of nodes from the global
  generator of numpy. The port draws them from the generator of numpy it is
  given, so the two numbers are the numbers of numpy for the seed of that
  generator.
- The upstream closes over the loop variable of the loop that builds its
  polynomial functions, so every function of the list it returns raises the
  column to the highest degree of the list and the list is of no use. The port
  closes over the degree of its own function, so every function of the list
  raises the column to its own degree.

## Verification

### What the CI gate runs

Every push to `master` runs the gate of `.github/workflows/check.yml` on
`ubuntu-latest`, and every tag runs the gate of `.github/workflows/publish.yml`
before it publishes:

```shell
moon clean                          # the gate builds from a clean tree
moon check --target native --deny-warn
moon check --target wasm --deny-warn
moon check --target wasm-gc --deny-warn
moon check --target js --deny-warn
moon test --target native --deny-warn
moon test --target wasm --deny-warn
moon test --target wasm-gc --deny-warn
moon test --target js --deny-warn
moon build --target all --release
moon run src/examples               # the numbers of the quick start
python3 _verify/check_readme_snippet.py
python3 _verify/collect_port_measurements.py --logs "$RUNNER_TEMP"
moon fmt --check
typos
python3 .github/scripts/check_readme_sync.py
python3 _verify/check_published_counts.py
python3 _verify/check_number_coverage.py
python3 _verify/check_readme_sentences.py
```

A warning is a failure: the check and the test of every backend run with
`--deny-warn`. Neither the release build of the four targets nor the run of
the example takes the flag.
MEASURED: every one of the four backends passes the 890 test cases of the
package, and the release build of the four targets succeeds.

The gate starts with a clean build. The build directory of a workspace holds
the objects of the toolchain that built them, and a toolchain that has moved on
does not mark the objects of the older one as stale: the test binaries of such
a directory are linked against a runtime that is not the one of the toolchain
that runs them, and they crash in `moonbit_panic` when they run. MEASURED: with
the build directory that a newer toolchain had left behind, the tests of the
native, the wasm and the wasm-gc backends crashed in `moonbit_panic` while the
tests of the javascript backend passed all of them; after `moon clean`, every
one of the four backends passes its 890 tests.

### What the tests cover

- **The cases of the upstream.** The port mirrors every test file of DoWhy
  0.14, and the 635 cases pytest collects in them are the cases the port has
  to mirror. The suite of the port is spread over **72** test files, and the
  section [Status](#status) says what is covered and what is not.
- **The program of the quick start.** The file
  `src/tests/readme_quick_start_test.mbt` holds the program of the quick start
  of this document as a function, every one of the four backends runs it, and
  the script `_verify/check_readme_snippet.py` requires the file to hold the
  program of this document, so a quick start that does not compile is a failure
  of the gate.
- **The numbers of the upstream.** Every estimate of the port is compared
  against the number the upstream computes on the same rows. The scripts under
  `_verify/` are the tooling that produced those reference numbers, and the
  script `_verify/check_published_counts.py` measures every count this README
  publishes and requires the document to state the measured one. It requires
  the table of the layout of the packages to name every package of the tree as
  well, so a table that names the wrong packages holds the right number and the
  wrong names.
- **The sentences of this README.** The script `_verify/audit_readme.py` ties
  every claim of this document to the source of the upstream and to the tree of
  the port, and checks every one of them. Every claim names a text of this
  document and not a line number, so a document that grows does not move a
  claim away from the sentence it describes, and the audit is red when a claim
  names a text this document does not hold. It reads the modules of the
  upstream out of the table of the layout of the packages and requires the
  checkout to hold every one of them, so a module of an older version of the
  upstream is reported. It reads the upstream out of an absolute path, so it
  runs on the machine of the repository and not on the runner of the CI.
- **The blind spot of the audit.** The script `_verify/readme_sentences.py`
  splits this document into sentences and counts the ones that a claim of the
  audit names, the ones that a number of the checker of the counts binds and
  the ones that are bound by neither. The script
  `_verify/check_readme_sentences.py` measures the coverage again and requires
  the artefact of the repository to hold the measurement, so a sentence that
  nobody binds is a diff of the artefact and not a silent change. MEASURED: 0
  of the sentences of this document are bound by neither a claim of the audit
  nor a number of the checker of the counts, so every sentence of the document
  is held by a claim of the audit or by a number of the checker of the counts,
  and the checker of the published counts requires this document to state that
  number, so the blind spot cannot grow without a number of the document that
  says so.
- **The reference numbers of the upstream.** The scripts under `_verify/` that
  run the upstream need its checkout beside the repository, so they run on the
  machine of the repository and not on the runner of the CI. The CI reads the
  constants and the artefacts those scripts publish and requires this document
  to state the numbers they hold; it does not run the scripts.
- **The summary of the package.** The script
  `.github/scripts/check_readme_sync.py` requires the badge of the registry to
  name the version of the manifest, and it requires the description of the
  manifest to agree with this document: the version of the upstream the
  package is a port of, and the claim that the package has no runtime
  dependency. It reports every disagreement it finds and not only the first
  one, so a document that names no version at all is reported as a document
  that names no version *and* a description that disagrees with it. The
  description is the summary on the page of the registry, and the list of the
  features is the table of the section [Status](#status), so the description
  has to stay a summary.
- **The numbers of this document.** The script
  `_verify/check_number_coverage.py` reads every number of this document and
  requires it to be one of two things: a **measurement**, which the checker of
  the published counts binds to the tree of the port or to an artefact of the
  repository, or a **property of somebody else** -- the version of the
  upstream, the convention of numpy, the year of a paper -- which the script
  names in a table with the reason why it is not a measurement of the port. A
  number that is neither is a number that drifts without a warning, and the
  script is red about it. The script reads the counts that this document
  spells as a word as well, because a count that is spelled is a count that
  drifts the same way, and the table of the spelled counts names every one of
  them with the reason why it is not a measurement.
- **The agreements of this document are bounds.** Where this document states
  how far the port and the upstream agree, the figure is a bound on the
  measured difference: the test of the port holds the two numbers to it, so
  the figure has to hold the measurement and cannot be tighter than it. The
  bound is the smallest number with two significant digits that is not below
  the measurement, and the module `_verify/agreement.py` holds the rule.

The cross-package tests live in `src/tests/` rather than inside the
implementation packages, so that a published package never carries a test-only
dependency on `datasets`.

### What this project does not claim

The port reproduces the numbers of the upstream on the fixtures of the
upstream, and the differences that are left are deliberate and listed. It has
not been measured against a production load, it has not been deployed by a
third party, and it does not claim to be faster or better than the
implementation of the upstream.

## Source and license

The port is written in MoonBit and has no runtime dependency. It follows
[DoWhy 0.14](https://github.com/py-why/dowhy) of PyWhy, which is the MIT
licensed project this one is a port of, and the MIT license of this repository
covers the port.

The source of the repository is on
[gitee](https://gitee.com/ren-yongxiang/moonbit_doWhy) and on
[GitHub](https://github.com/riantr/moonbit_doWhy), and the releases of the
package are published to the registry of MoonBit by the CI of the repository.

MIT. The text of the license is in the file
[LICENSE](LICENSE).
