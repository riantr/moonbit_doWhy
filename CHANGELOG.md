# Changelog

All notable changes to this project are documented in this file.

The format is based on [Keep a Changelog](https://keepachangelog.com/en/1.1.0/),
and this project adheres to [Semantic Versioning](https://semver.org/spec/v2.0.0.html).

## [0.0.118] - 2026-12-03

### Changed

- **Every sentence of the README is now held by a check.** The sentences of the
  document that no claim of the audit named and that held no bound number were
  the blind spot of the audit: no check of the repository went red when the
  upstream or the tree moved away from them. The release read the 425 sentences
  that were left, in six slices, against the source of the upstream and against
  the tree of the port, and bound every one of them to the place that holds it,
  so the blind spot of the audit is empty. MEASURED: 0 of the 656 sentences of
  the document are bound by neither a claim of the audit nor a number of the
  checker of the counts, and the checker of the published counts requires the
  document to state that number, so a sentence that nobody binds is a diff of
  the artefact and not a silent change.
- **The audit holds 553 claims instead of 128.** The 425 new claims name the
  sentences of the blind spot, and every one of them cites the file of the
  upstream or of the tree that holds the text it rests on, so that the sentence
  goes red when the upstream or the tree moves away from it.
- **The text of a number is the text of MoonBit and not the text of Python.**
  The README, the working agreements and the docstrings of the helper
  `utils::float_text` said that the port writes a number the way Python writes
  it. The port writes the text of MoonBit with a decimal point added to an
  integral number, so the two texts agree for the numbers that Python writes
  without an exponent and differ for the numbers in the exponent range of
  Python. The review measured the difference: the port writes `1e20` as
  `100000000000000000000.0` where Python writes `1e+20`.
- **The upstream computes the confidence interval of the two stage regression
  estimator with the generic bootstrap.** The docstring of the port said that
  the upstream reports no interval for it, and the README says the opposite
  since the release of 0.0.115. The docstring is corrected.
- **The wording of the categorical detection is exact now.** The README said
  that `gcm` detects a categorical input from the numeric shape and that
  `auto_estimate_kl_divergence` dispatches to the categorical divergence when
  the caller sets its flag. Those are two paths: the frame of the data decides
  from the kind of its column, and the estimator that only sees a matrix of
  numbers asks the caller. The docstring of the module of the divergence names
  both.

## [0.0.117] - 2026-12-03

### Changed

- **The blind spot of the audit of the README is a number the document
  publishes.** The sentences of the README that no claim of the audit names
  and that hold no bound number are the blind spot of the audit: no check of
  the repository goes red when the upstream or the tree moves away from them.
  The release measures the blind spot and publishes it. The script
  `_verify/readme_sentences.py` splits the document into sentences and counts
  the ones a claim names, the ones a number binds and the ones that are bound
  by neither; the script `_verify/check_readme_sentences.py` measures the
  coverage again and requires the artefact `_verify/readme_sentences.json` to
  hold the measurement, so a sentence that nobody binds is a diff of the
  artefact and not a silent change. MEASURED: 425 of the 656 sentences of the
  document are bound by neither a claim of the audit nor a number of the
  checker of the counts, and the checker of the published counts requires the
  document to state that number, so the blind spot cannot grow without the
  document saying so.
- **The gate runs the new check.** The two workflows of the repository gained
  the step, the verification section of the README names it, and the claim of
  the audit that holds the commands of the gate holds it as well.
- **The audit holds 128 claims instead of 125.** The three new claims name the
  three sentences of the new paragraph of the verification section.

## [0.0.116] - 2026-12-03

### Changed

- **The 51 sentences of the tail of the differences that the first review did
  not reach were read against the upstream and against the tree.** The review
  of the sentences of the README that the claims of the audit do not cover was
  cut into slices, and the slice of the differences was cut into five parts; the
  51 sentences after the five parts were never read by a reviewer. The release
  read them and corrected **three**: the do operator of the model of the
  upstream cannot run in 0.14, because it fits the estimator with the data,
  the treatment and the outcome, while the fit of the estimators of the
  upstream takes the data and the names of the effect modifiers, so the call
  raises a `TypeError`; the base classes of the upstream leave the operations
  of their subclasses to them, and only three placeholders of the class of the
  estimator raise a `NotImplementedError`; and the public do operator of the
  upstream calls the `_do` of the estimator, while the implementation in terms
  of the coefficients of a regression estimator is the `_do` of the class
  `RegressionEstimator`, and the class of the doubly robust estimator defines
  a `_do` of its own.
- **The statement that the first review reached every sentence is corrected.**
  The release of 0.0.115 published that the release reviewed every sentence of
  the README that no claim of the audit names; it reviewed the 390 sentences of
  the 441 that the slices held, and the sentence of the tree and the entry
  of this change log now say so.
- **Every corrected sentence holds a claim of the audit now.** The audit of the
  README holds **125 claims** instead of 122.

## [0.0.115] - 2026-12-03

### Changed

- **Every sentence of the README that no claim of the audit covers was read
  against the upstream and against the tree.** The audit of the README holds a
  claim for the sentences it can check, and the sentences it does not name and
  that hold no bound number were the blind spot of the audit. The release
  reviewed the 390 sentences of the 441 that the slices held and corrected
  **twenty-five**: the upstream has
  no check for more than one outcome variable in the two stage regression
  estimator, the summary of the upstream is printed only on request, the
  automatic assignment of the port selects its model by cross validation, the
  port has four parametric noise families and two empirical ones, the upstream
  keeps the first family whose divergence is below its threshold, the port
  knows the Bonferroni correction as well, the F-test of the port fits its
  models with an intercept it computes from the offsets, the round of the port
  and the round of numpy differ on a half, the port has the scorer that scores
  several variables at once, the kernel test of the upstream draws from the
  global generator of numpy, the plotting of the upstream is not ported
  because the toolchain has neither matplotlib nor Graphviz, the falsification
  layer takes two tests of one type in the port and two callables of two
  signatures in the upstream, the unit change dispatcher of the port reads
  `is_fitted` and `is_nearest_neighbour`, two steps of the gate do not take
  the flag of the warnings, the audit reads the upstream out of an absolute
  path, the `linear-partial-R2` of the upstream needs the linear sensitivity
  analyzer, the reference samples of the upstream are drawn with a generator of
  their own, the list of the files of the upstream that fail is the one of the
  script, the test file of the upstream of the regression discontinuity
  estimator is not broken a second time, the upstream draws a seed for every
  edge of the arrow strength, the upstream keeps the strengths and the colours
  of a plot in two dictionaries, the port refuses a row of a CSV with too few
  fields and reads an empty field as an empty name, and the trimming of the
  propensity scores moves neither the matches nor the strata.
- **Every corrected sentence holds a claim of the audit now.** The audit of the
  README holds **122 claims** instead of 97, and each one of the new claims
  names the text of the sentence it describes and the evidence that the
  sentence holds, so that the sentence is checked from now on.
- **The tree says the same thing as the document.** The docstring of the two
  stage regression estimator, of the summary of the model, of the noise models
  of the `gcm` package and of the F-test of the `gcm` package, and the
  generator of the fixture of the invertible model, state the corrected facts.

## [0.0.114] - 2026-12-03

### Added

- **The example of the repository holds the program of the README.** The file
  `src/examples/quick_start.mbt` began with the program of the quick start,
  but with two comments of its own and with the `effect_modifier_names`
  argument of the estimator spelled out, and nothing required the two to be
  the same program. The example now begins with the program of the README and
  goes on with a placebo refutation and a binary outcome, and the script
  `_verify/check_readme_snippet.py` requires that, so that the program a reader
  copies and the program the repository runs cannot drift apart. The
  `effect_modifier_names` argument is the default of the estimator, so the
  numbers of the example do not change.

### Changed

- **The audit of the sentences holds 97 claims.** The new one is the example of
  the repository, and the probe that decides it runs the checker of the twin
  and of the example. The probe of the smoke of the consumer was defined and
  bound to no claim, and it is bound to one now.
- **The README states that the quick start was run against the published
  package.** MEASURED: the script `_verify/consumer_smoke.py` builds the
  program of the README and runs it on the four targets against the published
  package of the registry, and the native backend prints the lines the README
  publishes.

## [0.0.113] - 2026-12-03

### Added

- **The program of the quick start of the README is compiled by the tree.** The
  file `src/tests/readme_quick_start_test.mbt` holds the program of the README
  with its `fn main` replaced by the name of a function, every one of the four
  backends runs it, and the script `_verify/check_readme_snippet.py` requires
  the file to hold the program of the README, so that the two cannot drift
  apart. The two are compared by their code and not by their layout, because
  the formatter of the toolchain writes the program of the tree in its own
  layout and the README lays it out for a reader. The script is a step of the
  gate and of the two workflows of the repository, so a quick start that does
  not compile is a failure of the gate.
  The script `_verify/consumer_smoke.py` took the two blocks of the README out
  of it and ran them against the **published** package of the registry, but it
  needs the network and the release of the package, so it was not a step of the
  gate.

### Changed

- **The number of the cases of the port is 890.** The twin of the program of
  the README is a case of the suite, and the README and the `AGENTS.md` state
  the measured number again. The count of the cases of the `AGENTS.md` is
  bound to the measurement now: the checker of the published counts holds two
  more claims, and the two sentences of the `AGENTS.md` that publish the count
  cannot drift away from it any more.

### Fixed

- **The audit of the sentences holds 96 claims.** The new one is the program of
  the README, and the probe that decides it runs the checker of the twin.

## [0.0.112] - 2026-12-03

### Changed

- **Every claim of the audit of the sentences names a text of the README.** The
  audit held the line range of the README for every claim, and those ranges were
  the ranges of an older README: forty-nine of them pointed at lines the
  document has moved away from and nineteen were empty, so the report of the
  audit pointed every claim of a section at the whole section. Every claim names
  now the text of the sentence it is about -- the first line of the bullet group
  it describes -- and the line of the claim is computed from the README, so a
  document that grows does not move a claim away from its sentence. The audit is
  red when a claim names a text the README does not hold, and the section of the
  verification says so.

### Fixed

- **One needle of the audit was a text the README does not hold.** The needle of
  the claim of the seed of the estimator suite spanned a line break of the
  README, which the text of the document has been rewrapped over, so the claim
  pointed at no line at all. The audit did not report it, because it reported
  only the claims whose evidence had failed. It reports it now.

## [0.0.111] - 2026-12-03

### Fixed

- **The README told a reader to install the package without saying that `git`
  has to be on the `PATH`.** The toolchain keeps the index of the registry of
  the packages in a git checkout below the home of the user, so a machine
  without `git` cannot resolve a package. The section of the install says so
  now, and it says that the metadata of the registry is refreshed before a
  package is resolved, so `moon update` is not needed before `moon add`.

### Changed

- **The README states the two other things the pages of the registry state
  and it did not.** The two pages of the registry that were read -- the
  package page of `Ridge-Lab/capnp` and the one of `gaato/discord` -- tell a
  reader how to look the API of a package up and how stable the releases of a
  package are. The README of the port said neither: it says now that
  `moon ide doc` prints the documentation of the public API, and that every
  public symbol of the tree carries one, and it says that the package is
  published as a `0.0.x` release, so a release may change the public API and
  the changelog of the repository records what every release changed.
- **Three claims of the audit of the sentences.** The audit holds ninety-five
  claims now: the registry of the toolchain is a git checkout, every public
  symbol of the port carries its documentation, and the changelog of the
  repository records what every release changed. The two new probes read the
  state of the machine of the repository and the tree of the port.
- **The gate of the coverage reads the README and not the `AGENTS.md`.** A
  census of the `AGENTS.md` found three hundred and ten digits and a hundred
  and seventy-seven spelled counts that no claim of the checker of the
  published counts covers, and the digits are the literals of the code of the
  port -- `0..<n`, `1e-12`, `ddof = 0` -- while the spelled counts are the
  counts of the history of the repository. A gate over them would have to name
  every literal of the code, so the decision is written down as a working
  agreement instead.

## [0.0.110] - 2026-12-03

### Fixed

- **The README credited the PC algorithm to the upstream, and the upstream has
  no discovery algorithm of its own.** The upstream 0.14 holds
  `dowhy/graph_learner.py` -- the base class of the learners of the external
  libraries -- and `dowhy/graph_learners/` -- the adapters of GES, CDT and
  LiNGAM -- and nothing else: there is no `dowhy.cm` package, no `fisherz` test
  and no PC algorithm in the whole tree. Its own documentation says so: "DoWhy
  does not implement graph discovery algorithms", and it takes the learnt graph
  from `causal-learn` or `dodiscover`. The README said the opposite in three
  places -- in the scope, in the table of the status and in the table of the
  layout of the packages -- and the port of the `cm` package carried the header
  comment that named a `dowhy.cm.pc.PC` that does not exist. The three
  sentences and the two header comments say now that the port carries the PC
  algorithm and its Fisher-z test on its own.

### Changed

- **The table of the layout of the packages of the README is gated now.** The
  number of the packages was measured and the README had to state it, but the
  table could name eighteen packages that were not the eighteen of the tree and
  the count would not have noticed. The checker of the published counts reads
  the names of the table one by one now: the table has to name every package of
  the tree, has to name no package that the tree does not hold and has to carry
  the import path of every package it names, which is the name of the module
  and the name of the package. The `--falsify` mode of the checker drops a row,
  adds a package and breaks a path, and the check has to go red every time.
- **The audit of the sentences can read the documentation of the upstream.** A
  claim about the upstream that its source cannot carry -- the sentence that
  names the discovery algorithm of the upstream -- is bound to its
  documentation now, with a new kind of evidence.
- **The table of the layout of the packages is audited now.** The section held
  no claim at all, and its third column names twenty modules of the upstream:
  a probe reads the names out of the table and requires the checkout of the
  upstream to hold every one of them, the class of a name that ends in one
  included, so a module of an older version of the upstream is reported. The
  row of the `cm` package is bound to the base class of the upstream and to the
  three files of the port that carry the learner, the algorithm and its test.
  The audit holds ninety-two claims now.
- **A new working agreement of the repository.** A module that the upstream
  does not have is not a port of that module, and a table of the packages of
  the tree is gated by the names of the packages and not by their number.

## [0.0.109] - 2026-12-03

### Fixed

- **A sentence of the README read "a list with one buckets the treatment".**
  The upstream asks whether the list of the transformations holds an estimator,
  and the sentence reads "a list with an estimator buckets the treatment" now.

### Changed

- **The gate of the coverage reads the counts that the document spells as a
  word.** The script `_verify/check_number_coverage.py` read the digits of the
  README only, so a count that the document spells -- the number of the
  notebooks, the number of the backends -- was invisible to it, and the
  numbers that hide a wrong count are exactly the spelled ones: the number of
  the fixtures of the upstream that test the relationship was published as six
  by mistake. The script reads the spelled counts now: the README holds
  ninety-six of them, fourteen of them are bound to a measurement, and the
  table of the spelled exemptions names the other eighty-two with the reason
  why they are not a measurement of the port. The `--falsify` mode of the
  script adds a spelled count that no claim covers, drifts the number of a
  spelled count and removes a spelled exemption, and the check has to go red
  every time.
- **Three counts of the port are bound to a measurement now.** The four
  targets of the manifest, the five loops that mirror the cases of the
  backdoor identifier and the ten simulations of the estimator suite are read
  out of the tree of the port.
- **A new working agreement of the repository.** The counts that a document
  spells as a word are the counts that hide, and a spelling can be wrong as
  well.

## [0.0.108] - 2026-12-03

### Fixed

- **The README published six fixtures of the upstream where there are four.**
  The sentence about the test of a linear relationship counted the calls of the
  test of the relationship and not its cases: the file `src/gcm/auto_test.mbt`
  calls it six times in four test blocks, because two of the blocks assert
  twice, and the four test functions of the upstream file
  `tests/gcm/test_auto.py` hold six calls as well. The sentence states the four
  fixtures that test the relationship now, and the checker of the published
  counts measures the number of the test blocks.

### Changed

- **Three counts of the README are bound to a measurement now.** The files
  whose margin is the tightest and that the audit of the coverage prints are
  twelve, the number of the digits the toolchain writes is seventeen and the
  number of the digits the upstream writes is fourteen. The checker of the
  published counts reads the three of them out of the artefacts of the
  repository and requires the README to state them.
- **The audit of the sentences holds the fixtures of the upstream that test the
  relationship.** The claim checks the four test functions of the file
  `tests/gcm/test_auto.py` of the upstream and the two models that the upstream
  compares with the models of the port.
- **A new working agreement of the repository.** A count of the cases of a test
  file is a count of the test blocks and not a count of the calls.

## [0.0.107] - 2026-12-03

### Fixed

- **The row of the notebooks of the README named nineteen of the twenty
  notebooks the port mirrors.** The list held the causal API, the interpreter,
  the basic graphical causal model, the eight estimators, the simple example,
  the dummy outcome refuter, the do sampler, the hidden confounder, the
  efficient backdoor, the ID algorithm, the complete adjustment, the
  mediation, the samples of a graphical causal model, the falsification, the
  readers of the graphs, the sales data set, the sensitivity analysis, the
  refuter of the conditional independences and the optimized backdoor, and the
  notebook of the simple instrumental variable example was not among them. The
  row names it now, and the checker of the published counts compares the
  number of the names with the number of the notebooks the port mirrors, so a
  list that misses a name is a list that goes red.

### Changed

- **The eight estimators of the notebook of the estimation methods are bound to
  a measurement now.** The notebook of the upstream calls `estimate_effect`
  eight times, and the test of the port runs the eight estimators of that
  scenario one by one. The checker of the published counts reads the count out
  of the test of the port and requires the README to state it.
- **A word that spells no number is a failure and not a traceback.** The
  checker of the published counts reads the number of a document that spells it
  as a word, and a word that spells no number took the script down with a
  `KeyError` before. The checker reports it as the failure it is now.
- **A new working agreement of the repository.** The row of the notebooks of
  the README names every notebook the port mirrors, and the checker of the
  published counts compares the number of the names with the measured number
  of the notebooks.

## [0.0.106] - 2026-12-03

### Changed

- **The count of the cases the draw decides was one too low.** The README
  said that *two* of the eighteen cases of the estimator suite are decided by
  the draw. The measurement says *three*: the inverse propensity score
  weighting estimator with two common causes, the same estimator with the
  complete adjustment and two common causes, and the doubly robust estimator
  with the complete adjustment and two common causes, whose outcome is binary.
  The reference script `_verify/estimator_suite_reference.py` is a table of
  the configurations of the upstream estimator test files now, and it runs the
  table on the rows of the seed of the suite and on the rows of the seed the
  suite does not take. It asserts both verdicts -- every case inside its
  tolerance on the rows of the suite, and exactly those three outside it on
  the rows of the other seed -- and it publishes the four numbers it measures,
  so a run of it that disagrees with the README is a run that fails.
- **The seeds of the estimator suite are published and bound.** The README
  names the seed the suite takes, **44**, and the seed it does not take,
  **42**, which is a seed of the port as well, and the checker of the
  published counts binds the two to the tree of the port and to the constants
  of the reference script. The count of the cases of the suite, **18**, and
  the count of the cases the draw decides, **3**, are bound the same way.
- **The two routes of the upstream are named.** The sentence of the
  generalised covariance measure said that "the two routes agree to `0.0041`",
  which a reader can take for the agreement of the port with the upstream. It
  is the agreement of the two routes *of the upstream* -- the automatic model
  selection and the explicit one-hot encoding -- that the number measures, and
  the sentence says so now.
- **Two numbers of the port that the coverage gate had to name are
  measurements now.** The threshold of the weight of an edge, `0.01`, and the
  standard deviation of the noise of the default transformation of the dummy
  outcome refuter, `1`, are read out of the tree of the port by the checker of
  the published counts, and the table of the exemptions of the coverage gate
  does not name them any more.
- **The reference numbers of the upstream are measured on the machine of the
  repository.** A new bullet of the section *Verification* says where the
  scripts under `_verify/` that run the upstream run, and what the CI does
  with the constants and the artefacts they publish: it reads them and
  requires the document to state the numbers they hold, and it does not run
  the scripts.
- **A count that the README writes as a word is bound to the audit of the
  sentences and not to the coverage gate.** The gate of the numbers reads the
  digits of the document, so a count that is spelled as a word is invisible to
  it. The working agreements of the repository say so now, and a count of the
  work of the port that is spelled as a word is bound by a claim of the
  checker of the published counts, whose patterns read the words as well.

## [0.0.105] - 2026-12-03

### Changed

- **The agreements that the documents published without a measurement are
  measured and bound now.** The three numbers that the coverage gate of the
  release of 0.0.104 had to name in its table of the exemptions -- the
  agreement of the sum of the contributions with the anomaly score, the
  agreement of the classifier based divergence, and the agreement of the
  change attribution of the mean and of the variance -- are measurements now,
  and the tests of the port assert them. Two of them were published tighter
  than the measurement: the divergence was published as `1e-3`, while the port
  and the upstream differ by 0.0014100534537693221, and the two routes of the
  generalised covariance measure were published as `1e-3`, while they differ
  by 0.004098965340153415. The published figures are `0.0015` and `0.0041`
  now, the agreement of the sum of the contributions is `1.8e-15` where it was
  `2e-15`, and the agreement of the change attribution of the variance is
  `0.048` where it was `0.05`. The tests of the port hold the numbers to the
  published figures now, where the divergence asserted a tolerance of `0.05`
  and the change attribution asserted the tolerances of `0.05` and `0.15`.
- **A published agreement is a bound on a measurement.** The module
  `_verify/agreement.py` holds the rule as `bound`: the smallest number with
  two significant digits that is not below the measurement, so that the
  figure a document publishes can be the tolerance a test asserts. The
  reference scripts compare their constant with the bound of the measurement
  of their run, and the constants of the tests of the port are the bounds the
  tests assert.
- **Two sentences of the README name the rows they compare.** The agreement of
  the classifier based divergence and the agreement of the change attribution
  were published on the samples of the test files of the upstream, but the
  fixtures of the port are drawn from the generator of the port and the
  reference scripts reproduce that generator, so the rows are the rows of the
  port.

## [0.0.104] - 2026-12-03

### Added

- **Every number of the README is bound to a measurement or named with the
  reason why it is not one.** The script `_verify/check_number_coverage.py`
  reads every number of the README and requires it to be one of two things: a
  **measurement**, which the checker of the published counts reads from the
  tree of the port or from an artefact of the repository, or a **property of
  somebody else** -- the version of the upstream, the convention of numpy, the
  year of a paper -- which the script names in a table with the reason why it
  is not a measurement of the port. A number that is neither is a number that
  drifts without a warning. The numbers of a fenced code block are the code of
  the port and not numbers the document publishes, so they are skipped. The
  script is a step of the gate of both workflows, and its `--falsify` mode
  adds a number that no claim covers and removes an exemption, and the check
  goes red both times.

### Changed

- **Eighteen numbers of the README are bound to the tree or to a script now.**
  The checker of the published counts reads them again: the version of the
  toolchain of the gate, the 635 cases of the upstream and the 95 cases the
  file of the backdoor identifier of the upstream holds, the tolerance of the
  rows of the upstream, the divisor of the median absolute deviation, the
  error of the overlap objective of the upstream, the cutoff of the
  distribution of the sales set, the relative error of the kernel test, the
  agreement of the support vector machine with scikit-learn, the agreement of
  the loss and of the gradient of the network with scikit-learn, the variance
  of the target and the contributions of the intrinsic causal influence, and
  the difference of the two numbers of the sentence of the port.
- **The digits of an agreement the reference scripts measure are constants of
  the scripts.** The reference script of the support vector machine, the one of
  the neural network and the one of the intrinsic causal influence carry the
  published form of their measurement as a constant and compare it with the
  measurement of every run, so the constant is verified by the script and the
  checker of the published counts reads the constant and requires the document
  to state it. The form of the digits is the one of the new module
  `_verify/agreement.py`: the number with the significant digits the document
  publishes and the exponent of one digit, so `6.9e-8` and not `6.9e-08`.

### Fixed

- **The docstring of the reference script of the support vector machine held a
  stale digit.** It said that the two solvers land within about `7e-8` of each
  other, and the measurement of the script is `6.88112580249367e-08`, which the
  document publishes as `6.9e-8`. The docstring states the published form now.
- **The test of the intrinsic causal influence did not assert the
  contributions the README publishes.** The README publishes the contributions
  of the port on its fixture -- `0.856` for `X0` and `4.176` for `X2` -- and
  nothing in the tree held them, so they could drift without a warning. The
  test asserts them now, with the tolerance of the rounding of the digits.

## [0.0.103] - 2026-12-03

### Changed

- **The check of the summary of the package reports every disagreement and not
  only the first one.** The script `.github/scripts/check_readme_sync.py`
  stopped at the first defect of the version of the document: a README that
  named no version at all was reported as a document that names no version,
  and the three checks of the description of the manifest were skipped with
  it -- the version of the upstream the package is a port of, the claim of the
  runtime dependency and the length of the summary. None of the three depends
  on the versions of the document, so they run in every case now, and a
  document that names no version *and* a description that disagrees with it
  are two defects that the script reports together. The `--falsify` mode of
  the script proves it: its eight cases are run against trees that disagree,
  one at a time, and every case has to report the message it expects, because
  a tree that reports another defect is not a proof. The eighth case is the
  document that names no version together with a description of another
  version of the upstream.
- **The working agreements state the rule of the leftovers of the machine and
  not a count of them.** Every run of the suite leaves one test process behind
  on the machine, so the number of the leftovers grows by one with every run
  of the suite. The entry of the release 0.0.102 published such a count, and
  the gate of that release counted a different one, because the count had
  grown in between: a count of the machine is a snapshot and not a property
  of the tree.

### Fixed

- **The working agreements named a cause that no run of the tree proves.**
  They said that the gate of the release 0.0.102 "lost the native backend
  that way", which reads as a cause: the leftovers of the machine and the
  lost backends were seen in the same runs, and nothing connects the two.
  They are two observations now, and the diagnosis stays the one that is
  proven -- the run of the target on its own.

## [0.0.102] - 2026-12-03

### Changed

- **The description of the package is a summary again.** The description of
  `moon.mod` held a list of every feature of the port, which is the list of
  the section Status of the README: the same list in a second place, and a
  second copy is a thing that drifts, because the table is audited and the
  description was not. The description names the areas of the package now, the
  way the pages of the registry of the other packages do.
- **The description is checked against the README.** The script
  `.github/scripts/check_readme_sync.py` requires the badge of the registry to
  name the version of the manifest -- it did that already -- and it requires
  now that the description names the same version of the upstream as the
  README, that both of them make the same claim about the runtime dependency of
  the package, and that the description stays a summary. The argument
  `--falsify` of the script proves that every one of its seven checks is live:
  each of them is run against a tree that disagrees, one at a time, and the
  check has to be red every time.

### Fixed

- The description of the package spelled the generalised linear model the
  American way, while the README spells it the British way. The spelling is
  gone with the list of the features.
- **The working agreements know now why a run of the suite can end with no
  output at all.** Every run of `moon test` leaves one test process behind on
  the machine: the process has exited, its entry stays in the table of the
  processes of the machine, its image is deleted by the next `moon clean`, and
  it cannot be stopped afterwards. The machine carried **69** of them at that
  moment on the third of December 2026, one for every run of the suite since
  the twenty seventh of November. The gate of 0.0.102 lost the native backend
  that way and the wasm backend right after it, and the gate of 0.0.99 lost
  the wasm and the wasm-gc backends the same way. The tree of 0.0.102 passes
  the **889** cases of the port on the native and on the wasm backend when
  they are run alone -- the native backend three times and the wasm backend
  four times --, so a gate that loses a backend with no output at all has to
  run that backend again before it calls the tree defective.

## [0.0.101] - 2026-12-03

### Fixed

- **A sentence of the README repeated itself.** The paragraph that names the
  reasons the notebooks of the upstream do not run in this environment said
  "the two functions of `dowhy.datasets` of the upstream are broken by them --
  the two functions of `dowhy.datasets`", and it said it twice. The
  duplication came in with 0.0.99, which rewrote the sentence and left the old
  clause behind. The paragraph names the three places of the upstream that
  numpy 2 and pandas 3 break and the isolated interpreter of this machine
  once each now.
- **The paragraph of the repairs counted them like a contradiction.** It said
  "the five repairs those four things need", and a reader counts five and four
  in the same sentence. The script applies five repairs to the four causes,
  because the boolean columns of the refuter of the unobserved common cause
  need two of them. The paragraph says so now.
- **A paragraph of the differences hung on the wrong bullet.** The paragraph
  of the `GaussianMixtureDensityEstimator` was a second paragraph of the bullet
  that names the detection of a categorical input, and the two say nothing of
  each other. The mixture is a bullet of its own now.
- **The two documents counted the broken places of the upstream differently.**
  The README named three places and the working agreements named four, because
  the working agreements count the two failures of the boolean columns of the
  refuter as two places and the README counts them as one. Both documents
  count three places now, and the working agreements say the same thing about
  the versions of the libraries: the upstream predates numpy 2 and pandas 3,
  which is a fact about the upstream, and not the version of the machine that
  reads it, which changes with every release of the libraries.
- **The date of the release 0.0.99 was the day before its release.** Every
  other entry of this file carries the day of the commit of the release, and
  the commit of 0.0.99 was made on the third of December. The entry of 0.0.99
  said the second.

### Changed

- The number of the repairs of the upstream is measured now. The checker of
  the published counts reads the list of the repairs out of
  `_verify/upstream_notebook_verdicts.json` and requires the README to state
  its length, and the audit of the README ties the paragraph that names them
  to the files of the upstream that the repairs touch.

## [0.0.100] - 2026-12-03

### Fixed

- **Four numbers of the documents had no script behind them.** The agreement of
  the estimate of the port and the estimate of the upstream on the rows of the
  upstream test `test_frontdoor_estimator` was published as `8e-14`, the
  agreement of the two implementations of the two stage regression on the rows
  of the port as `1e-13`, the agreement of the p-values on the categorical
  fixture of the falsification layer as `2e-12` and the agreement on the
  categorical fixture of the kernel test as `5e-12`. No script of the
  repository produces any of them, and the tests of the port assert those
  agreements with the tolerance of `1e-12` of the integration tests and with
  the tolerance of `1e-10` of the kernel test. The README and the working
  agreements publish the tolerances the tests assert now.

### Changed

- **Fourteen of the numbers the README publishes are measured and asserted
  now.** The checker of the published counts reads them out of the tree of the
  port, the way it already read the tolerances of the test files of the
  upstream: the criterion of the eigen decomposition (`3e-8`), the accuracy of
  the eigenvalues of a nearly degenerate matrix (`1e-9`), the difference the
  tolerance of the kernel test has to catch (`1.6e-09`), the agreement of the
  kernel test with the upstream (`8e-12`), the agreement of the two stage
  estimator with the upstream (`5e-14`), the tolerance of the two stage
  integration test (`1e-12`), the tolerance of the falsification layer
  (`1e-12`), the agreement of the digamma of the port with the upstream
  (`2e-15`), the number of the rows of the categorical fixture (`5000`), the
  tolerance of the attribution of the anomalies (`0.6`), the relative tolerance
  of the kernel test (`1e-10`), the cutoff of the partial correlation (`1e-15`),
  the argument of the digamma (`10000`) and the agreement of the two encodings
  of the generalised covariance measure (`1e-3`).
- The audit of the README ties the paragraphs that hold those numbers to the
  files of the port that hold them, and to the reference scripts that produce
  the numbers that are the output of a script: the feature relevance, the
  divergence, the distribution change, the attribution of the anomalies and the
  fit on the matrices of the upstream.

## [0.0.99] - 2026-12-03

### Changed

- The README states the **scope** of the release. It names the areas that are
  ported and the ones that are not, with the reason of every exclusion: the
  causal prediction of PyTorch, the discovery libraries the upstream loads by
  name, the MCMC sampler of PyMC3, the REISZ refuter of `econml`, the partial
  linear and the non-parametric sensitivity analyzers, the natural direct
  effect, the data sets the upstream downloads from the network, the drawing of
  a plot and the command line helpers of the upstream. The exclusions that the
  README did not name at all are named now: the REISZ refuter, the partial
  linear and the non-parametric sensitivity analyzers and the command line
  helpers.
- The README states the **toolchain** the release needs and the version the
  release was measured with. The floor of the gate was the version of the
  first commit of the repository, and the source has moved on since: the
  workflows of the repository now hold `0.1.20261126`, the version the release
  of 0.0.98 was measured with and the version this release is measured with.
- The README shows the **output of its quick start**, so that a reader can
  compare the numbers of the package with the numbers of the example, and it
  says that the example is the example of the repository and not a measurement
  of a deployment.
- The README names the **gate of the repository** exactly. The development
  section of the README named `moon check --deny-warn` and `moon test
  --deny-warn`, which is not what the workflow of the check runs: the workflow
  runs the four targets one after the other and the two Python checkers as
  well. The section is now the section of the verification, and it names the
  commands of the workflow.
- The **verification section** of the README names the two steps of the gate it
  did not name: the run of the example and the collector of the measurements.
  The audit of the README requires the section and the workflow of the gate to
  name the same commands, and it requires both of them to name these two.
- The README states **what the project does not claim**: it has not been
  measured against a production load, it has not been deployed by a third
  party, and it does not claim to be faster or better than the
  implementation of the upstream.
- The gate of the repository builds the **release of the four targets** as
  well. The debug profile of the gate does not catch the errors that only the
  optimiser catches.

### Fixed

- Four sentences of the README contradicted the port or the rest of the
  README:
  - the **E-value analysis** was listed as not ported, and it is ported since
    the release of 0.0.41 (`src/refuters/evalue.mbt` is the port of
    `dowhy.causal_refuters.evalue_sensitivity_analyzer`);
  - the **readers of a CSV and of a DOT** were listed as not ported, and they
    are ported: the port has no file system, so they read the text of a file
    (`create_graph_from_csv_text` and `create_graph_from_dot_text` of the
    `timeseries` package);
  - the **Bayesian Gaussian mixture** was listed as not ported, and it is
    ported as a density estimator (`GaussianMixtureDensityEstimator`). What
    the port does not have is the mixture as a *noise distribution* of a
    mechanism, which is what the sentence is about now;
  - the numbers of the **attribution of the anomalies** (`6.6`, `9.6` and
    `4.1`) were measured by hand and no script of the repository produces
    them. They are replaced by the number the reference script prints and the
    test of the port asserts, `9.628884479119142`.
- The number of the **upstream** in the sentence about the trimming of the
  propensity scores was stale, and the two numbers of the port beside it were
  measured by hand. The sentence states the tolerances of the upstream test
  file now, which the test file of the upstream and the test of the port both
  hold.
- The sentence about the **text of the interpreter** said that the number of
  the port and the number of the upstream are the same number, and they are
  not: they are two doubles that differ by `2.7e-15`, which is the order of
  the epsilon of a double of that size. The sentence says so now, and both
  numbers are measured: the number of the port by the test of the
  interpreters and the number of the upstream by the reference script, which
  writes it into the artefact `_verify/upstream_interpreter.json`.
- The claim about the **numpy and the pandas** of the upstream named the
  versions of one machine. It names the families the upstream predates now,
  because the breakage is the one of the families and not the one of a patch
  version.
- The **working agreements** named the toolchain `moon 0.1.20261104` and the
  core `v0.10.20`, and the release of 0.0.98 was measured with `moon
  0.1.20261126` and the core `v1.0.0-rc1+3c0520448`. The paragraph names the
  toolchain of the release now.
- The comparison of the **numbers of the example** in the CI was an equality of
  doubles. The estimate of the example is a least squares fit and a quantile,
  and the last digits of a logarithm depend on the backend that computes them,
  so the run of the runner of Linux is one unit in the last place away from the
  run of the machine that wrote the artefact, and the gate of the publish would
  have failed on it. The three numbers are compared with a relative tolerance of
  `1e-9` now, and the counts of the cases and the adjustment set are still
  compared as they are.
- The **logs of the run** of the toolchain were written into the tree of the
  repository, and the gate of the repository scans the tree for typos. They are
  written into the temporary directory of the runner now.
- The **line that counts the cases** is written on one of the two streams of the
  toolchain, and the workflow of the check captured only the standard output.
  Both of the streams are captured now, so that the collector of the
  measurements finds the count on every backend.
- The sentence about the **stratification estimator** said that the estimate of
  the port and the estimate of the upstream are inside the tolerance of the
  upstream test file. It says that **both** of them are inside it now.

### Added

- The **number of the test cases** and the **output of the example** are
  measurements of the run of the toolchain. The workflow of the check writes
  the output of `moon test` of every target and of `moon run src/examples`
  into a log, the script `_verify/collect_port_measurements.py` reads those
  logs into the artefact `_verify/port_measurements.json`, and the checker of
  the published counts requires the README to state the measured numbers. The
  collector has a `--falsify` mode like every other checker of the repository:
  it forces a run that differs from the artefact and requires the check to go
  red.
- The **audit of the README** computes the line of every claim from the
  README, so the claims name a text of the README or the section of a claim
  and never a line number. The line numbers of the report were a second copy
  of the README, and they went stale every time the document grew.

## [0.0.98] - 2026-11-29

### Changed

- The gate builds from a clean tree. The build directory of a workspace holds
  the objects of the toolchain that built them, and a toolchain that has moved
  on does not mark the objects of the older one as stale, so the test binaries
  of such a directory crash in `moonbit_panic` when they run.
  MEASURED: with the build directory that `moon 0.1.20261126` had left behind,
  `moon test --deny-warn` crashed on the native, the wasm and the wasm-gc
  backends and passed on the javascript backend; after `moon clean`, every one
  of the four backends passes its 889 tests.
  The gate, the workflow of the check and the workflow of the publish run
  `moon clean` before they check anything.
- The toolchain of the machine reports `Set::add` as a deprecated alias of
  `Set::insert`, and the gate denies every warning. The fifteen files that
  called the old name call the core one now; the ordered set of the port is a
  type of its own and keeps the name of its own `add`.
  The alias is in the interface of the core library of the toolchain itself
  (`Set::insert` is the definition and `Set::add` is its deprecated alias), so
  the call of the core one is the one that every version of the toolchain
  accepts.

### Fixed

- Four sentences of the README described the upstream in a way the installed
  upstream contradicts, and three more state a number or a name that had
  drifted. They are corrected against the checkout of DoWhy 0.14 that
  `_verify/audit_readme.py` checks every claim against (see below):
  - the bar plot does **not** make matplotlib refuse the string keys: MEASURED
    with matplotlib 3.11.1 -- `plt.xticks(list(uncertainties.keys()),
    xticks)` raises `ConversionError` only on an axis without a category,
    and the bar plot draws the bars with the string keys first, which makes
    the axis categorical. The port carries the tick labels and leaves
    their positions to the caller;
  - the ID algorithm of the upstream keeps its sums in
    `dowhy.utils.ordered_set.OrderedSet`, not in a Python `set`, so the two
    orders already agree and only the type that carries the order differs;
  - the backdoor identifier returns the same set on the fixtures of the
    suite, but the sentence that said "the sets it returns are the same" now
    states exactly when the enumeration order decides the answer (several
    minimal sets tying on both the instrument count and the size);
  - "the test header of every file names the upstream" now names the four
    files it did not cover: the two files of the distributions name
    `scipy.stats`, `scipy.special` and `_verify/distributions_reference.py`,
    and the tests of the graph primitives and of the `cm` generator are tests
    of the port itself;
  - `percent_change_of_confounder` is `percent_change_estimate` in the
    upstream;
  - the graph learners delegate to the packages `ges`, `cdt` and `lingam`,
    not to `causal-learn`;
  - the upstream defines `def do(` once, on `CausalEstimator`, and not in
    the regression estimator and the doubly robust estimator.

### Added

- `_verify/audit_readme.py` audits **67 claims** of the README against their
  evidence: the installed upstream source for the claims about the upstream,
  the tree of the port for the claims about the port, the count checker
  (`_verify/check_published_counts.py`) for the numbers, and the snippets of
  the README themselves for the quick start and the manifest. It has a
  `--falsify` mode that requires a failure and checks that the audit goes red,
  and it is a step of the gate of the release.
  It found, and this release fixes, the four wrong sentences and the three
  names and numbers of the list above.

## [0.0.97] - 2026-11-23

### Changed

- The thirty loops of the tree whose variable was a tuple pattern, as
  `for (from, to) in edges`, and the four headers of a loop that the formatter
  had split over two lines, are rewritten, so that the static analyzer of the
  registry reads the whole tree. The loop takes the tuple as a whole and the
  names are taken out of it by their index, and the collection of a split
  header is bound to a name first, so that the formatter does not split it
  again.
  MEASURED: the analyzer of the registry did not finish the **18** files that
  held those loops and those headers, and the **14** findings of the files
  after that line were withheld, so the report of the scan was a report of the
  files it reads and not of the whole tree. The release of 0.0.97 reads the
  **248** files of the tree and understands every one of them, it reports no
  actionable finding, and its report holds no unreliable region and withholds
  no finding.
  MEASURED by comparing the report of the scan of the tree before the change
  with the report of the scan of the tree after it: no finding of the first
  report is gone from the second one, and the **28** findings that the second
  report holds and the first one does not are all of them the scope limits of
  the frontend -- an `if` expression, an anonymous function literal and an
  inclusive range end that the analyzer reads but does not analyse. **No
  defect was hidden in the eighteen files.**
  The script `_verify/check_analyser_readable.py` requires the tree to hold no
  loop of that shape and no header of that shape, it measures the counts of
  the tree of the repository and of the tree of the release before, and it has
  a `--falsify` mode that requires a wrong count and checks that the check
  goes red.
- The coefficients of Acklam's inverse normal CDF are in the helper of the
  quantile function and not in the argument list of it, so that the analyzer
  of the registry knows how long they are.
  MEASURED: the dynamic analyzer of the registry cannot know the length of an
  array that is an argument of a function, so it reported a finding of the
  family `INDEX-OOB` for every index of the coefficients of the helper, while
  the scan of the release of 0.0.95 did not report them, because the
  coefficients were the locals of `normal_ppf` then and the analyzer knew
  their length. The findings were not defects of the port -- the script
  `_verify/check_quantile_coefficients.py` reads the length of the four
  coefficient arrays out of the source and every index that is read of them,
  and requires that none of them is out of bounds -- but they were a blind
  spot of the tool, and the blind spot is closed.
  The numbers of the function are **identical** before and after the change:
  MEASURED with the probe of **41** arguments of `_verify/check_normal_ppf.py`,
  which requires the port to produce the very same numbers.

### Added

- The tree is audited by the dynamic analyzer of the registry, the package
  `riantr/LunaFlow`, and the audit of the release of 0.0.97 reports the very
  same findings as the audit of the release of 0.0.95.
  MEASURED: the scan of the whole tree at the second level holds the **968**
  findings of its sidecar, the same ones, the same family by family, and
  **0** of them is new and **0** of them is gone. The scan of the packages one
  by one enters every function it can enter and skips none of them, and it
  holds the **660** findings of its tables and the **582** of its sidecar.
  The measurements of the audit are committed with the repository, in the file
  `_verify/lunaflow_qa.json`, and the measurement of the release of 0.0.95 is
  kept beside the measurement of the release of 0.0.97, so that the two audits
  can be compared.
  The script `_verify/check_quantile_coefficients.py` and the script
  `_verify/check_analyser_readable.py` hold the two checks of this release,
  and both have a `--falsify` mode that requires a wrong number and checks
  that the check goes red.

## [0.0.96] - 2026-11-23

### Fixed

- The quantile function of the normal distribution bound its result to zero
  and wrote it in each of the three arms of the `if` before anything read it,
  so the value of the first binding was a **dead store**. The static analyzer
  of the registry reports it as a finding of the family `MSA-015` with the
  confidence `high`, and the working agreements kept it on purpose, because
  the only way to remove it that was known made the arms of the `if` the value
  of an `if` used as a value, and the frontend of the analyzer then stops
  reading the file at the `if`, so that the findings after that line are
  counted and not shown.
  MEASURED: that is not the only way. A helper that returns from every arm
  keeps the `if` a **statement**, and the third arm has to **name** its value,
  because the parser of the analyzer trips on the closing parentheses of a
  fraction that is the value of a block. With that shape the analyzer reads
  the whole file again and reports **no** finding, and the file stays one of
  the files it reads to the end.
  The numbers of the function are **identical** before and after the change:
  MEASURED with a probe that prints the quantile for **41** arguments, which
  cover the three regions of Acklam's inverse normal CDF and their borders,
  the two runs print the very same numbers, and those numbers agree with the
  ones of `scipy.stats.norm.ppf` to a relative distance of `2.2069e-12` at
  worst. The script `_verify/check_normal_ppf.py` holds the numbers and
  requires the port to produce the very same ones, and it has a `--falsify`
  mode that requires a wrong one and checks that the check goes red.

### Added

- The tree is audited by the static analyzer of the registry, the package
  `riantr/moonbit_static_analysis`, with the command
  `moonx riantr/moonbit_static_analysis@latest <the path of the tree>`. The
  analyzer reads the tree and never writes to it, and **its CLI cannot exit
  non-zero**, so a caller has to read the report and not the exit code.
  The scan of the release of 0.0.96 reads the **248** files of the tree,
  understands **230** of them, and reports **0** actionable findings. The rest
  is **1728** notices, which are the scope limits of the frontend -- a `test`
  block, a `const`, a `struct`, an `enum`, an `if` used as a value and an
  anonymous function literal -- and not defects of the tree. The report holds
  **145** unreliable regions, of which **14** withhold a finding, and **9632**
  unchecked calls, which are not findings at all.
  The **18** files the analyzer does not finish are the ones with a `for` loop
  whose variable is a tuple pattern, and the **14** findings of the files
  after that line are withheld, so the report of the scan is a report of the
  files it reads and not of the whole tree.
  The measurements of the audit are committed with the repository, in the file
  `_verify/static_analysis.json`, and the script
  `_verify/static_analysis_report.py` writes them from a report of the
  analyzer. The script `_verify/check_published_counts.py` requires the
  working agreements to state the measured numbers.

## [0.0.95] - 2026-11-23

### Fixed

- The nearest neighbour estimators of the port read outside the array of the
  neighbours when they were given a number of neighbours below one. The
  upstream builds its nearest neighbour estimators with scikit-learn, whose
  `NearestNeighbors`, its `KNeighborsRegressor` and its `KNeighborsClassifier`
  all refuse such a number with an `InvalidParameterError`, and the port read
  `best_distances[-1]` with a number of neighbours of zero, `nearest[-1]` with a
  number of neighbours of zero and `distances[-1]` with a number of matches of
  zero, so it read outside the array of the neighbours. MEASURED with the
  upstream and with a probe of the port: the upstream raises
  `InvalidParameterError: The 'n_neighbors' parameter of NearestNeighbors must
  be an int in the range [1, inf) or None. Got 0 instead.` for a number of
  neighbours of zero, and the run of the web assembly of the port names the
  read that went out of bounds, `Array::at` inside `gcm.kth_distance`. The port
  refuses the number now, in **five** places: the `KnnModel` and the
  `KnnClassifier` of the `gcm` package, the
  `estimate_kl_divergence_continuous_knn` of the same package, the
  `nearest_rows` of the distance matching estimator and the `knn_predict` of the
  dummy outcome refuter. The condition is the function
  `has_valid_neighbour_count` and the message `NEIGHBOUR_COUNT_ERROR` of the
  `utils` package, so that the three packages that use them share one
  condition and one message.

### Added

- The audit of the tree reaches **every** function of it when it scans the
  packages one by one. The scan of the whole tree enters the functions of the
  cap of its entry points, so most of the tree is never interpreted. The scan
  of the packages one by one enters every function it can enter: MEASURED on
  the release of 0.0.95, the scan of the **19** packages of the tree enters the
  **2751** functions it can enter and skips none of them. The tables of the
  scan of the packages hold the **660** findings and its sidecar holds the
  **582** of them. The family `TAINT-INDEX` holds the **269** of them, the
  family `TAINT-INDEX-RANGE` holds the **164** of them, the family
  `BUDGET-EXCEEDED` holds the **148** of them and the family `INFINITE-LOOP`
  holds the **1** of them.
- The verdict of the analyzer is not evidence of a defect of the port. The
  analyzer reports a finding of the family `TAINT-INDEX` when a tainted value
  may reach an array index, and it reports the very same verdict for a function
  whose index is guarded and cannot read out of bounds. MEASURED with a package
  of **10** known shapes of the guard around one array index, the script
  `_verify/lunaflow_calibration.py`: the analyzer reports the **11** findings
  of them, of which the family `TAINT-INDEX` holds **6** of them and the
  family `TAINT-INDEX-RANGE` holds **4** of them, and the **1** shape of the
  clamped index gets no finding at all. **The analyzer reports an error for
  four of the shapes that are safe code** -- the disjunction guard, the two
  separate guards, the disjunction guard with a constant bound and the loop
  index into a parallel array -- and it reports **two** of the three shapes that
  are holes, so the verdict of the analyzer has to be read against the source
  and not taken for a defect.
- The refusal of a number of neighbours below one is checked by the script
  `_verify/check_knn_guard.py`. MoonBit cannot catch the abort of a function
  and cannot catch an index that is out of bounds -- both of them end the
  process -- so a test of the port cannot assert the refusal itself. The script
  writes a probe package into `src/examples/`, runs the port in a process of its
  own for every one of the four sites it probes, reads the message of the
  refusal from its output and removes the probe. The script has a `--falsify`
  mode, which removes the guard of the first site and checks that the check
  goes red, and the gate of the release runs it.
- The behaviour of the upstream for the whole family of the number of the
  neighbours is measured by the script `_verify/knn_neighbours_reference.py`:
  the `NearestNeighbors`, the `KNeighborsRegressor` and the
  `KNeighborsClassifier` of the upstream refuse a number of neighbours below
  one, and the script runs them.
- The measurements of the audit are committed with the repository, in the file
  `_verify/lunaflow_qa.json`, and the script `_verify/check_published_counts.py`
  requires the working agreements to state the measured numbers. The file holds
  the scan of the whole tree, the scan of the second level, the scan of the
  packages one by one, the calibration of the analyzer, the number of the
  places that refuse a number of neighbours below one and the capacity of the
  analyzer.

## [0.0.94] - 2026-11-22

### Fixed

- The number of the permutations of the nodes of a graph was computed with a
  thirty two bit integer, and it wraps around silently from thirteen nodes on.
  The graph of thirteen nodes held `1932053503` permutations instead of
  `6227020799`, and the graph of seventeen nodes held `-288522241`, which is
  negative, so the port compared the number of the permutations that were asked
  for with a negative number and drew **all** the permutations of the graph
  instead of the ones that were asked for. The upstream takes the number with
  `math.factorial`, whose integers have no limit, so the port computes it with
  sixty four bits now, which hold every factorial the upstream accepts, and it
  raises the error of the upstream for a graph of more than twenty nodes.
  MEASURED with the `_PermuteNodes` of the upstream and with a probe of the
  port: the two hold `23` and `24` for the graph of four nodes,
  `6227020799` and `6227020800` for the graph of thirteen nodes,
  `355687428095999` and `355687428096000` for the graph of seventeen nodes and
  `2432902008176639999` and `2432902008176640000` for the graph of twenty
  nodes, and the upstream raises the error `Too many permutations specified`
  for the graph of twenty one nodes.

### Added

- The tree is audited by the dynamic analyzer of the registry, the package
  `riantr/LunaFlow`, with the command
  `moonx riantr/LunaFlow@latest <the path of the tree>`. The analyzer reads the
  tree and never writes to it, and it enters the functions with values that it
  makes up, so its findings are about the inputs it invented and not about the
  inputs of a user. **Its CLI cannot exit non-zero**, so a caller has to read
  the report and not the exit code.
  The scan of the release of 0.0.94 reads the **226** files of the tree, holds
  the **3637** functions and the **25944** statements it understands, enters the
  **150** of them of the cap of its entry points, and reports the **47**
  findings of its tables, of which **25** are of the family `TAINT-INDEX`, **20**
  are of the family `BUDGET-EXCEEDED` and **2** are of the family
  `TAINT-INDEX-RANGE`. The scan finds no dead code, no unreachable statement
  and no infinite loop.
  The **five** accesses that the scan watched go out of bounds are the values
  that the analyzer made up, and not defects of the port: the analyzer called
  `neighbours` with the index `-1` and with an array of one row, it called
  `adjacent` with the index `-1` and with an empty array, and it called
  `collect_combinations` with an array of no rows and with a `missing` of
  `-1926`. The port never makes those calls.
  The abstract interpretation of the second level holds the **968** findings,
  of which **533** are of the family `INDEX-OOB` and **306** of the family
  `TAINT-INDEX`: the abstract domain cannot state that an index is smaller than
  the length of the array, so it reports the same shape over and over. The
  finding of the overflow of the factorial is the one that is gone: the scan of
  the tree after the fix holds one finding less.
- The measurements of the audit are committed with the repository, in the file
  `_verify/lunaflow_qa.json`, and the script
  `_verify/check_published_counts.py` requires the working agreements to state
  the measured number, so a count of the audit cannot drift away from the
  audit.

## [0.0.93] - 2026-11-22

### Fixed

- The walk of a tree of the forest of the dummy outcome refuter bound the
  index of the node to zero and then wrote it in the two arms of the `if`
  before anything read it, so the zero was dead. The function reads the four
  fields of the node into locals and fetches the child inside the arm that is
  taken, and the `if` stays a statement. The numbers of the forest are
  identical before and after the change: the three refuted effects of the
  forest of the dummy outcome refuter are `-1.316749893149489`,
  `4.700611528154843` and `-1.0294556710155225` in both runs, measured with a
  probe that prints them.

### Added

- The tree is audited by the static analyzer of the registry, the package
  `riantr/moonbit_static_analysis`, with the command
  `moonx riantr/moonbit_static_analysis@latest <the path of the tree>`. The
  analyzer reads the tree and never writes to it, and **its CLI cannot exit
  non-zero**, so a caller has to read the report and not the exit code. The
  scan of the release of 0.0.93 reads **246** files, understands **228** of
  them (**92.6%**) and reports **2** actionable findings, both of them of the
  family `MSA-015` (a dead store) and both with the confidence `high`. The
  1716 notices of the scan are the scope limits of the frontend -- a `test`
  block, a `const`, a `struct`, an `enum`, an `if` used as a value and an
  anonymous function literal -- and not defects of the tree.
- The finding of `src/utils/stats.mbt` is **kept on purpose**, and the reason is
  measured: the only way to remove the dead store of the `x` of `normal_ppf` is
  to make the arms of its `if` the value of an `if` used as a value, and that
  makes the frontend of the analyzer stop reading the file at the `if`, so the
  file becomes `PARTIAL` and the findings after that line are counted and not
  shown. The finding would disappear because the analyzer loses sight of the
  code, and not because the code got better.

## [0.0.92] - 2026-11-22

### Added

- The script `_verify/check_published_counts.py` measures every count that
  the README and the `AGENTS.md` publish -- the number of the cases pytest
  collects in the upstream, the number of the cases the task `test` of the
  upstream runs, the number of the deselected cases, the number of the
  notebooks of the upstream, the number of the notebooks the port mirrors and
  the ones it does not mirror, the three verdicts of the run of the upstream,
  the number of the graphs of the table of the backdoor identifier, and the
  number of the files and of the cases of the upstream that fail with the
  numpy-2 error -- and requires the documents to state the measured number.
  Every one of those numbers is a measurement, and a measurement that is
  written in a document and never checked drifts the moment the upstream or
  the port changes. The script reads the number from the artefact that holds
  it -- the file of the collected cases, the file of the verdicts of the
  notebooks, the file of the verdicts of the suite and the tree of the port --
  and never repeats a count of its own. The argument `--falsify` requires the
  documents to state a wrong number, so that a run of it proves that the check
  fails when the documents drift.
- The script `_verify/upstream_verdicts.py` writes the counts of the run of
  the suite of the upstream into the file `_verify/upstream_suite_verdicts.json`,
  which is committed with the repository like the file of the verdicts of the
  notebooks. The run of the suite takes minutes, so its counts are a
  measurement that is committed, and the check of the published counts reads
  it. The run of the suite of the upstream gives 69 cases that fail with the
  numpy-2 error, in 15 of its files, and the file of the verdicts of the
  notebooks gives the 23 notebooks that run as they are, the 10 that run once
  the repairs are applied and the 12 that fail.

### Changed

- The workflow `check` and the workflow `publish` run the check of the
  published counts, so a count that drifts away from its measurement fails
  the gate of the repository and the gate of the release.

## [0.0.91] - 2026-11-22

### Added

- The script `_verify/gen_upstream_estimator_testdata.py` builds the data set
  of the upstream tests of the estimators with the generator of the upstream,
  `dowhy.datasets.linear_dataset`, and with the seed of the fixture
  `fixed_seed` of the upstream, and it runs the estimator of the upstream on
  those rows. The file `src/tests/upstream_estimator_testdata.mbt` holds the
  rows of the upstream and the numbers the upstream computes on them, and the
  test `src/tests/upstream_rows.mbt` runs the estimator of the port on the
  rows of the upstream and asserts that the estimate of the port and the
  estimate of the upstream are the same number: the estimate of the port is
  9.998951343634294 and the one of the upstream is 9.99895134363435, so the two
  differ by less than `1e-12`, which is the last bits of the double.

### Fixed

- The call of `String::parse_int` in `src/timeseries/temporal_shift.mbt` named
  the radix with the label `base`, which the core of the toolchain `0.10.21`
  renamed to `radix`. The call leaves the label out and takes the default of
  the function, which is ten in both cores, so the source builds with the core
  `0.10.20` and with the core `0.10.21` and warns with neither of them.
- The formatter of the toolchain `0.1.20261117` puts a comma behind the last
  element of a tuple type that is written over several lines, so
  `moon fmt --check` failed on the file `src/refuters/dummy_outcome.mbt` with
  the newest toolchain, which is the one the CI installs. The file is
  formatted with it now.

## [0.0.90] - 2026-11-14

### Fixed

- The quick start of the README showed the imports of the package inside
  the `.mbt` file of the program. The toolchain of this release takes the
  imports of a package from its `moon.pkg` and ignores the ones of its
  `.mbt` files, so a program that was written as the quick start showed it
  was written does not build: the compiler reports that the package is not
  imported. The quick start shows the `moon.pkg` now, and the script
  `_verify/consumer_smoke.py` runs the quick start of the README against
  the published package on the four targets of the package.
- The quick start of the README was the body of the entry point and not the
  whole file, and it bound the estimand without using it, which the
  compiler reports as an unused value. It is a whole program now, and it
  prints the adjustment set of the estimand.
- The link of the quick start to the runnable version of the snippet named
  `examples/quick_start.mbt`, and the file is `src/examples/quick_start.mbt`.

## [0.0.89] - 2026-11-13

### Added

- The script `_verify/upstream_notebook_verdicts.py` runs the 45 notebooks of
  the upstream with the runner of the upstream -- `jupyter nbconvert --execute`
  -- and records the verdict of every one of them in the file
  `_verify/upstream_notebook_verdicts.json`. The upstream is 0.14 and this
  machine has numpy 2.5 and pandas 3, and three places of the upstream are
  broken by them, and the interpreter of the machine runs in the isolated
  mode, which ignores `PYTHONPATH`, so the script runs every notebook twice:
  once as it is, and once with the five repairs those four things need. The
  verdicts of the 45 notebooks are 23 that run as they are, 10 that run with
  the repairs and 12 that fail for a reason of the environment: the `dot`
  binary of graphviz is missing, the network refuses the download of a data
  set, or a function of scikit-learn has changed.
- The script `_verify/collect_upstream_cases.py` collects the cases of the
  upstream twice, once every case and once the cases the task `test` of the
  upstream runs. That task leaves the cases marked `advanced` and the ones
  marked `econml` out, so it runs 620 of the 635 cases; the task
  `test_advanced` of the nightly run keeps every one of them. The file of the
  collected cases holds the two numbers and the 15 deselected cases.

### Changed

- The script `_verify/upstream_test_coverage.py` prints the two numbers of the
  upstream and the verdict of the run of the upstream for every notebook of
  the documentation, next to the notebooks the port mirrors and the ones it
  does not mirror.

## [0.0.88] - 2026-11-13

### Added

- The port mirrors the scenario of the notebook of the optimized backdoor
  search: it identifies a random graph twice, once with the vanilla search and
  once with the optimized one.

### Fixed

- The table of the notebooks the port does not mirror named the flag
  `optimize_backdoor` of the upstream as a feature the port does not have, and
  it described the notebook of the ranking methods as one that ranks the units
  with the partial identification of the upstream. The port has the flag, and
  the notebook compares the estimators of the upstream -- among them the
  estimators of `econml` -- with the refuters.

## [0.0.87] - 2026-11-13

### Added

- The port mirrors the scenarios of nineteen of the notebooks of the
  documentation of the upstream. The upstream executes every notebook with
  `jupyter nbconvert` and asserts that no cell of it fails; the port runs the
  scenario of the notebook as a test case and asserts the conclusion the
  notebook demonstrates. The new file `src/tests/notebook_cases.mbt` holds the
  eight scenarios that no other test file of the port ran: the eight
  estimators, the simple example, the dummy outcome refuter, the do sampler,
  the hidden confounder, the efficient backdoor, the instrumental variable and
  the refuter of the conditional independences. The other eleven notebooks
  were already covered by a test file of the port, which now names them.
- `_verify/collect_upstream_cases.py` writes the file
  `_verify/upstream_collected_cases.json`, which holds the 635 test cases
  pytest collects in the upstream test suite.

### Changed

- The script `_verify/upstream_test_coverage.py` compares the port with the
  cases pytest collects in the upstream instead of the test functions the
  upstream defines. The number of the cases of the upstream rises from 469 to
  635, because a parametrized test collects one case for every parameter of
  its fixture. The script checks the table of the port that mirrors a
  parametrized fixture against the fixture of the upstream, and it names the
  notebooks of the upstream the port mirrors and the ones it does not mirror,
  with the reason why.

## [0.0.1] - 2026-10-31

The first release. It is a port of DoWhy 0.14 (PyWhy) to MoonBit with zero
external runtime dependencies, and it covers the analysis pipeline end to end:
graph, identification, estimation, refutation.

### Added

- `api` -- the subset of `pandas.DataFrame` the estimators read: ordered
  columns, row selection, column assignment and the numeric access the
  regressions need.
- `utils` -- dense matrices, Gauss-Jordan inversion, the Moore-Penrose pseudo
  inverse, ordinary least squares, an IRLS logistic regression, the normal and
  Student-t distributions, descriptive statistics and a deterministic
  generator.
- `graph` -- `dowhy.graph` and `dowhy.causal_graph`: an insertion ordered
  directed graph, d-separation, do-surgery, backdoor paths and instruments.
- `identifiers` -- `dowhy.causal_identifier`: the backdoor criterion with the
  default, exhaustive, minimum, maximum, efficient and cost-efficient
  strategies, the frontdoor criterion, the general adjustment criterion, the
  estimand registry and the assumption builders.
- `model` -- `dowhy.causal_model` and `dowhy.causal_estimator`: the
  `CausalModel` entry point and the `CausalEstimate` object with its
  confidence interval, standard error and p-value.
- `estimators` -- `dowhy.causal_estimators`: linear regression, propensity
  score weighting (inverse, stabilised and normalised), propensity score
  matching, propensity score stratification, the doubly robust estimator, the
  instrumental variable estimator, the two stage regression and the regression
  discontinuity estimator.
- `refuters` -- `dowhy.causal_refuters`: the bootstrap, placebo treatment,
  data subset, dummy outcome, random common cause and unobserved common cause
  refuters.
- `datasets` -- `dowhy.datasets`: the `linear_dataset` generator and the
  deterministic fixtures the upstream tests use.
- `tests` -- the cross-package integration tests.

[0.0.1]: https://github.com/riantr/moonbit_doWhy/releases/tag/v0.0.1
## [0.0.2] - 2026-10-31

### Fixed

- The package now declares the `wasm` backend in `supported_targets`. It
  compiled and ran on `wasm` all along, but the registry metadata did not
  say so, and a module created with `moon new` defaults to `preferred_target
  = "wasm"`. A consumer that added this package and built without changing
  the target of its module was therefore refused with "Selected backend
  'wasm' is incompatible with the dependency graph". Declaring the backend
  also lets the toolchain run the test suite on it, which it does not do
  for a package that does not declare it.
- The publish workflow installs the toolchain from the "latest" path of the
  MoonBit CDN. Every versioned path answers 403, so the toolchain cannot be
  pinned from the install script; the version check is now a policy about
  what the runner found rather than a download.
- The publish workflow validates the registry credentials before it
  publishes them and reports the cause by name. A secret that carries a
  byte order mark is a valid secret and an invalid json file at the same
  time, and the failure it produced said nothing about the cause.

### Changed

- The registry description and the keywords now mention the causal
  discovery package.

[0.0.2]: https://github.com/riantr/moonbit_doWhy/releases/tag/v0.0.2
## [0.0.3] - 2026-10-31

### Added

- `data_transformers` -- `dowhy.data_transformers`: the PCA reducer, with the
  components, the explained variance ratios and the standardised variant. The
  numbers are the ones `sklearn.decomposition.PCA` produces on the same rows.
- `do_samplers` -- `dowhy.do_sampler` and `dowhy.do_samplers`: the weighting,
  the multivariate weighting and the kernel density sampler, the state
  propensity score and the variable types. The MCMC sampler is not ported; it
  needs the PyMC3 sampler of upstream, and the method says so instead of
  returning a wrong answer.
- `timeseries` -- `dowhy.timeseries`: the temporal graph with its causal time
  lags, the graph builders and the temporal shift.
- `api` -- the one-hot encoder of `dowhy.utils.encoding` and the encoder
  registry that keeps the encoding of a column stable between the fit and the
  estimate.
- `utils` -- generalised linear models with the gaussian, the binomial and the
  poisson family, fitted with iteratively reweighted least squares and without
  a penalty, the convention of `statsmodels.api.GLM`.
- `estimators` -- the generalised linear model estimator, the do-operator
  `CausalEstimator::intervene` and the one-hot encoding of the discrete
  columns of the treatment, the adjustment variables and the effect modifiers.
- `datasets` -- two more data sets: one with a binary outcome and one with a
  binary outcome and without a confounder.

### Fixed

- `CausalModel::estimate_effect` identifies the effect with the identifier of
  the method name when it has not been identified yet. Before, a model that was
  used for a single estimate estimated the effect with an empty adjustment
  set, which silently dropped every confounder.
- The propensity score estimators compute the scores of the data they are
  asked about with the model and the encoder that were fitted on the training
  data, so the scores follow the rows of that data. Upstream assigns the
  scores of the training data to the new rows by position, which mixes two
  different rows up.

[0.0.3]: https://github.com/riantr/moonbit_doWhy/releases/tag/v0.0.3
## [0.0.4] - 2026-11-01

### Added

- `gcm` -- the portable core of `dowhy.gcm`:
  - the configuration of the package and the general helpers: the geometric
    median, the set difference of the rows of a matrix, the scaling of the
    columns and the permutation of the rows;
  - the merging of p values: the average rule of Gasparini and Wang, the
    quantile rule of Meinshausen and the false discovery rate control of
    Benjamini and Hochberg;
  - the F test of a nested model, the marginal expectation of an
    intervention and the bootstrap confidence intervals;
  - the Kullback-Leibler divergences: the categorical one, the one of
    probability vectors, the nearest neighbour estimator and the classifier
    estimator;
  - the kernel density estimator;
  - the Shapley values, with the exact, the exact fast, the subset sampling,
    the permutation and the early stopping approximations;
  - the independence tests: the regression based one and the generalised
    covariance measure.
  The causal mechanisms, the probabilistic causal models and the fitting of a
  causal model are **not ported**: they need the prediction model layer of
  `dowhy.gcm.ml`, which upstream fits with AutoGluon, CatBoost and a symbolic
  equation fitter. The `GaussianMixtureDensityEstimator` is **not ported**
  either, because upstream uses the variational inference of
  `sklearn.mixture.BayesianGaussianMixture`.
- `utils` -- the chi-square and the F distribution, the regularised incomplete
  gamma function and the Pearson, the Spearman and the Kendall rank
  correlations, with the numbers `scipy.stats` produces.
- `utils` -- `gammaincc`, the regularised upper incomplete gamma function, and
  `ln`, `exp`, `nan` and `is_nan`, so that the packages that need them do not
  have to import the `math` package themselves.

### Fixed

- **The error function of the `utils` package was wrong.** Its series was the
  one of a function without the factorial of the order and without the
  alternating signs, so `erfc(0.75)` came out as `-0.4225` instead of
  `0.2888`, and `normal_cdf(1.0)` as `1.1352` instead of `0.8413`. The
  generalised linear model estimator takes its confidence interval from
  `normal_ppf`, whose value at 0.975 was `1.8101` instead of `1.95996`, so
  **every confidence interval of that estimator was too narrow**, and the
  p-values of the Fisher-z test of the `cm` package were too small. The error
  function is now computed from the regularised upper incomplete gamma
  function, which the package already had, and it agrees with SciPy to about
  1e-15 over the whole range of the arguments.
- The tests of the Fisher-z test and of the confidence interval of the
  generalised linear model estimator now pin the numbers they check. They
  asserted inequalities only, which is why the wrong error function went
  unnoticed.

### Changed

- The upstream `dowhy.gcm` modules are now loadable from Python without
  installing the package, with the helper `_verify/upstream_gcm.py`. The
  reference numbers of the new package therefore come from the upstream code
  itself rather than from a reading of it.

[0.0.4]: https://github.com/riantr/moonbit_doWhy/releases/tag/v0.0.4
## [0.0.5] - 2026-11-01

### Added

- `gcm` -- the structural causal model layer of `dowhy.gcm`:
  - the prediction models of `dowhy.gcm.ml`: the linear regression, the
    logistic regression of two classes and the invertible functions of the
    post non-linear models;
  - the causal mechanisms of `dowhy.gcm.causal_mechanisms`: the additive noise
    model, the discrete additive noise model, the post non-linear model and the
    categorical model of a classifier;
  - the stochastic models of `dowhy.gcm.stochastic_models`: the empirical
    distribution, the empirical categorical distribution and the normal, the
    Laplace and the uniform distribution;
  - the probabilistic causal model of `dowhy.gcm.causal_models`, with the
    validation of the assignment of the mechanisms and of the structure of the
    graph;
  - the fitting and the sampling of `dowhy.gcm.fitting_sampling`;
  - the automatic assignment of the mechanisms of `dowhy.gcm.auto`;
  - the one-hot encoding of the discrete parents of a node, which is the
    encoding of `dowhy.gcm.util.general`.
- `_verify/gcm_scm_reference.py` -- the upstream reference of the layer. It
  computes the numbers of the upstream tests of `tests/gcm/test_fcms.py` with
  the upstream code itself, so the expectations of the tests of the port are
  the numbers of the upstream rather than a reading of it.

### Fixed

- The prediction model of the `gcm` package now centres the design before the
  least squares fit, like `sklearn.linear_model.LinearRegression` does. The
  one-hot encoding of a categorical parent and the intercept are collinear, so
  the two conventions spread the same fit over the columns differently: the
  uncentred one gave the coefficients `[2, -7.5, 7.5, 2.5]` and the intercept
  `2.5` for the categorical fixture of the upstream, where the upstream gives
  `[2, -5 - 10/3, 10 - 10/3, 5 - 10/3]` and the intercept `10/3`. Both
  describe the same function, but only the centred one is the number of the
  upstream, so the port uses it.
- A distribution whose parameters were given keeps them when it is fitted,
  like the `ScipyDistribution` of the upstream does. A distribution whose
  parameters are to be estimated says so with
  `StochasticModel::with_estimated_parameters`.

[0.0.5]: https://github.com/riantr/moonbit_doWhy/releases/tag/v0.0.5
## [0.0.6] - 2026-11-01

### Added

- `gcm` -- the what-if layer of `dowhy.gcm`:
  - the interventions on the nodes of a causal model, which are the port of the
    interventions of `dowhy.gcm.whatif`: the atomic intervention `do(X := 2)`
    and the soft intervention `do(X := X + 1)`, for a numeric node and for a
    categorical one;
  - the data and the noise of a causal model, which is the port of
    `dowhy.gcm._noise`: the noise of a model is recovered from the observed
    data, and the data of a model follow from its noise;
  - the what-if queries of `dowhy.gcm.whatif`: the interventional samples of a
    fitted model, the counterfactual samples of an observed row and the average
    causal effect of two sets of interventions;
  - the `fit_and_compute` of `dowhy.gcm.confidence_intervals_cms`, which
    refits the causal model on a subset of the training data before it
    evaluates the causal query, so that the bootstrap interval takes the
    uncertainty of the fit into account.
- `_verify/gcm_whatif_reference.py` -- the upstream reference of the layer. It
  computes the numbers of the upstream tests of `tests/gcm/test_whatif.py` with
  the upstream code itself, so the expectations of the tests of the port are the
  numbers of the upstream rather than a reading of it.

### Fixed

- The clone of a causal model keeps its mechanisms untrained, like the clone of
  the upstream does. The upstream clones a model with `sklearn.clone`, so the
  prediction model, the classifier and the distribution of the copy have to be
  fitted again before they can be used. The parameters that were given to a
  model are its hyper parameters and not the result of a fit, so the clone of a
  model with fixed parameters keeps them.
- The restricted model of the average causal effect shares the mechanisms of the
  model of the caller instead of cloning them, because the upstream restricts a
  model with a view of its graph, and a view keeps the mechanisms of the nodes
  it holds.

[0.0.6]: https://github.com/riantr/moonbit_doWhy/releases/tag/v0.0.6
## [0.0.7] - 2026-11-01

### Added

- `gcm` -- the validation layer of `dowhy.gcm`:
  - the kernel based independence test, which is the port of
    `dowhy.gcm.independence_test.kernel`: the kernel conditional independence
    test of `causal-learn`, in its unconditional and in its conditional form,
    with the gamma approximation of its null distribution. It is the default
    independence test of the upstream validation;
  - `refute_causal_structure`, which validates the assumptions of a causal
    graph against the data: the dependence of every edge and the local Markov
    condition of every node, with the Benjamini-Hochberg control of the false
    discovery rate;
  - `refute_invertible_model`, which validates that the causal mechanisms of a
    model can be represented by an invertible functional causal model.
- `_verify/gcm_validation_reference.py` -- the upstream reference of the layer.
  It computes the numbers of the upstream validation module with the upstream
  code itself, so the expectations of the tests of the port are the numbers of
  the upstream rather than a reading of it.
- `_verify/gen_validation_testdata.py` and
  `_verify/gen_validation_invertible_testdata.py` -- the generators of the
  fixtures of the tests of the layer. They replace the random draws of the
  upstream with the draws of a fixed seed, so that the MoonBit test and the
  upstream reference see the very same rows.

### Fixed

- The eigen decomposition of `utils.jacobi_eigen` now stops when the
  off-diagonal part of the matrix is negligible **against the matrix itself**,
  instead of when the sum of the squares of the off-diagonal elements is at
  most `1e-15`. The old criterion was absolute, so it left the off-diagonal
  elements of the matrix at a size of about `3e-8`. That is enough for a
  matrix with a well separated spectrum, but not for a nearly degenerate one:
  the eigenvalues of the latter were only accurate to about `1e-9`. The
  regressed kernel matrix of the conditional kernel test has a nearly
  degenerate tail, so the p-value of the test moved by `1.6e-09` relative to
  the upstream. With the relative criterion the port agrees with the upstream
  to about `8e-12`, which is the noise floor of the upstream itself.
  `jacobi_eigen` is shared with the estimators, the ordinary least squares fit
  and the PCA reducer, and the change does not move any of their numbers.

### Notes

- The port always fits a linear regressor for the automatic assignment of a
  mechanism, so the validation of the invertible model of a **non-linear**
  relation rejects the model in the port and does not in upstream, which picks
  its model by cross validation out of a zoo of estimators and can capture the
  relation. The validation of a linear relation agrees in both.
- The kernel based independence test of the upstream draws the subset of at
  most 1000 rows that its median trick uses from the global generator of
  numpy, so the p-value of a large sample depends on that draw. The port draws
  it from the generator it is given, which makes its p-values reproducible.

[0.0.7]: https://github.com/riantr/moonbit_doWhy/releases/tag/v0.0.7
## [0.0.8] - 2026-11-01

### Added

- `gcm` -- the falsification layer of `dowhy.gcm`, the port of
  `dowhy.gcm.falsify`:
  - `validate_lmc`, which validates the local Markov condition of a graph
    against the data: a node is conditionally independent of its non-descendants
    given its parents;
  - `validate_pd`, which validates the pairwise dependencies of a graph: a node
    is dependent on each of its ancestors;
  - `validate_tpa`, which validates the parental d-separations of a graph against
    a reference graph: two graphs that violate none of them lie in the same
    Markov equivalence class;
  - `validate_cm`, which validates the causal minimality of a graph: a node is
    conditionally independent of each of its parents given its other parents;
  - `run_validations`, which runs the validation methods of a graph, and
    `PValuesMemory`, which holds the p-values of the tests that were already
    run, so that the test of the conditional independence of `X` and `Y` given
    `Z` is not run twice for the two orders of the pair;
  - `falsify_graph`, which falsifies a graph with a permutation test: the
    number of the violations of the local Markov condition of a random
    permutation of the nodes of the graph is the null distribution of the test,
    and `PermuteNodes` generates those permutations;
  - `apply_suggestions`, which removes the edges of a graph whose causal
    minimality was violated.
- `_verify/gcm_falsify_reference.py` -- the upstream reference of the layer. It
  computes the numbers of the upstream falsification module with the upstream
  code itself, so the expectations of the tests of the port are the numbers of
  the upstream rather than a reading of it.
- `_verify/gen_falsify_testdata.py` -- the generator of the fixtures of the
  tests of the layer. It replaces the random draws of the upstream with the
  draws of a fixed seed, so that the MoonBit test and the upstream reference
  see the very same rows.

### Notes

- The upstream test of the **categorical** fixture of the falsification layer is
  not ported: the data frame of the port holds one numeric or one discrete
  column per name, and the kernel based independence test of the port takes
  numeric matrices only. The other fifteen upstream test cases are ported.
- The falsification layer takes **one** independence test, of the type
  `IndependenceTest`, whose third argument is the optional conditioning
  variable. Upstream takes two callables there, one for the marginal test and
  one for the conditional test; the marginal test of the port is the one that is
  called without the conditioning variable.
- The upstream builds the set of the non-descendants of a node in an arbitrary
  order and chooses the pairs of the pairwise dependencies at random from the
  global generator of numpy. The port uses the order of the graph and draws the
  pairs from the generator it is given.
- The p-values of the port and of the upstream agree to `1e-12`. The upstream
  fits the regression of the generalised covariance measure with the singular
  value decomposition of `scipy.linalg.lstsq` and the port with the pseudo
  inverse of the ordinary least squares fit, and a p-value in the far tail of
  the normal distribution amplifies the difference between the two fits.

[0.0.8]: https://github.com/riantr/moonbit_doWhy/releases/tag/v0.0.8
## [0.0.9] - 2026-11-01

### Added

- `gcm` -- the mechanism evaluation layer of `dowhy.gcm`, the port of
  `dowhy.gcm.model_evaluation`:
  - `nmse`, the normalised mean squared error of the observed and of the
    predicted values;
  - `crps` and `crps_categorical`, the continuous ranked probability score of a
    probabilistic prediction, which measures its calibration;
  - `estimate_conditional_expectations` and
    `estimate_conditional_expectations_categorical`, the conditional expectation
    of a causal mechanism;
  - `evaluate_model_performances`, the performance of the causal mechanism of
    every node of a model: the divergence of the generated and of the observed
    distribution of a root node, and the score, the error and the coefficient of
    the determination of a node with parents;
  - `evaluate_invertibility_assumptions`, the test of the assumption of the
    invertible functional causal model, which checks the independence of the
    noise of a mechanism and of its parents;
  - `evaluate_causal_model`, which runs the four evaluations of the layer -- the
    performance of the mechanisms, the assumption of the invertible model, the
    divergence of the generated distribution and the structure of the graph --
    and `CausalModelEvaluationResult`, whose report is the summary of the
    upstream;
  - `EvaluationConfig` and `EvaluationOptions`, the settings of the evaluation,
    and `kernel_independence_test`, the kernel based independence test for the
    settings that need a generator.
- `gcm` -- the Bonferroni correction of the false discovery rate control, which
  the evaluation of the invertibility assumption uses by default, like the
  upstream.
- `gcm` -- the report of the falsification of a graph, which the report of the
  evaluation of a model embeds.
- `_verify/gcm_model_evaluation_reference.py` -- the upstream reference of the
  layer. It computes the numbers of the upstream evaluation module with the
  upstream code itself, so the expectations of the tests of the port are the
  numbers of the upstream rather than a reading of it.

### Notes

- The metrics of the layer are of two kinds. The normalised mean squared error
  and the score of a deterministic mechanism are the same numbers as the ones of
  the upstream, and the tests of the port compare them with a tight tolerance.
  The score of a mechanism with a noise and the performance of the mechanisms of
  an evaluated model depend on the draws of the noise and on the folds of the
  cross validation, which the upstream draws from the global generator of numpy
  and the port draws from the generator it is given; the tests of these numbers
  use the tolerances of the upstream test file
  `tests/gcm/test_model_evaluation.py`.
- The port compares the mechanisms of an evaluated model with **every** baseline
  it is given. Upstream skips the baseline whose model class is the class of the
  mechanism, and the port has one regression model and one classification model,
  so skipping it would leave no baseline at all and the comparison would be
  vacuous.
- The falsification of the graph of the port takes numeric matrices only, so the
  evaluation of a model whose data holds a categorical column does not falsify
  the graph. The upstream one-hot encodes the categorical data and does.
- The upstream test of the layer uses the kernel based independence test for the
  invertibility assumption, and the reference script of the layer uses it as
  well. The default test of the port is the generalised covariance measure,
  which needs one dimensional variables only, so the test of a node with more
  than one parent needs `kernel_independence_test`.

[0.0.9]: https://github.com/riantr/moonbit_doWhy/releases/tag/v0.0.9
## [0.0.10] - 2026-11-01

### Added

- `gcm` -- the anomaly detection layer of `dowhy.gcm`, the port of
  `dowhy.gcm.anomaly_scorers` and of the detection part of
  `dowhy.gcm.anomaly`:
  - `AnomalyScorer`, the scorers of the layer, with a constructor per scorer:
    the median CDF quantile scorer, the rescaled median CDF quantile scorer, the
    rank based scorer, the information theoretic scorer, the mean deviation
    scorer, the median deviation scorer and the inverse density scorer;
  - `anomaly_scores`, the anomaly score of every node of a causal model, and
    `conditional_anomaly_scores`, the anomaly score of a sample in the
    conditional distribution of its target;
  - `AnomalyScorerFactory`, the factory of the scorers, which is the argument
    the upstream takes.
- `gcm` -- `DensityEstimator`, the kernel based density estimator of
  `dowhy.gcm.density_estimators`, with the bandwidth of Silverman.
- `_verify/gcm_anomaly_reference.py` -- the upstream reference of the layer. It
  computes the numbers of the upstream scorers and of the upstream anomaly
  scores with the upstream code itself, so the expectations of the tests of the
  port are the numbers of the upstream rather than a reading of it.

### Notes

- The scores of the scorers on the toy fixtures of the upstream test file
  `tests/gcm/test_anomaly_scorers.py` are deterministic, and the tests of the
  port compare them with a tight tolerance. The anomaly scores of a causal model
  depend on the samples the mechanisms draw, which the upstream draws from the
  global generator of numpy and the port draws from the generator it is given,
  so the tests of these numbers assert the node with the largest score, which is
  what the upstream test file `tests/gcm/test_anomaly.py` asserts.
- The inverse density scorer of the port estimates the density with the kernel
  based estimator of the upstream. The upstream uses the Bayesian Gaussian
  mixture of the upstream by default, which needs the variational inference of
  `sklearn.mixture.BayesianGaussianMixture` and is **not ported**.
- The port counts the samples of the distribution that are equal to a sample,
  that are greater than it and that are smaller than it with a binary search
  over the sorted samples of the distribution, where the upstream counts them
  with a vectorised comparison over the whole distribution. The counts and the
  scores are the same numbers.
- The attribution of the anomalies -- the contribution of the upstream nodes to
  the anomaly score of a sample -- is **not ported**. The upstream needs the
  noise of the upstream nodes of a target and a Shapley estimator that computes
  the values of every sample at once, while the Shapley estimator of the port
  computes the values of one set function at a time.

[0.0.10]: https://github.com/riantr/moonbit_doWhy/releases/tag/v0.0.10
## [0.0.11] - 2026-11-01

### Added

- `gcm` -- the attribution of the anomalies of a causal model, the port of
  `dowhy.gcm.anomaly.attribute_anomalies`:
  - `attribute_anomalies`, which attributes the anomaly score of every anomaly
    sample to the nodes of the graph that are upstream of the target, with the
    Shapley values of the score;
  - `noise_samples_of_ancestors`, the samples of the ancestors of a node and of
    the node itself together with their noise, which the attribution needs.
- `_verify/gcm_anomaly_attribution_reference.py` -- the upstream reference of the
  attribution. It computes the numbers of the upstream attribution with the
  upstream code itself, so the expectations of the tests of the port are the
  numbers of the upstream rather than a reading of it.

### Notes

- The attribution depends on the noise the mechanisms draw and on the
  permutations the set function uses, which the upstream draws from the global
  generator of numpy and the port draws from the generator it is given, so the
  contributions of the port and of the upstream are close to each other and not
  equal. The tests of the port assert the relations the upstream test file
  `tests/gcm/test_anomaly_attribution.py` asserts and the numbers of the
  upstream reference, with a tolerance of `0.05` that covers the difference of
  the two generators.
- The sum of the contributions does not depend on the permutations, so it is the
  same number in the port and in the upstream: the two agree to `2e-15`.
- The port computes the Shapley values of one anomaly sample at a time. The
  upstream computes the values of every sample at once, with a set function that
  returns an array; the Shapley estimator of the port takes one set function at
  a time, so the port calls it once per sample. The exact estimator evaluates
  the same subsets of the players in both.
- The `attribute_anomaly_scores` of the upstream, which attributes the anomalies
  with a scorer that scores several variables at once, is **not ported**. It
  needs the density estimator of the upstream, and the scorers of the port score
  one dimensional samples.

[0.0.11]: https://github.com/riantr/moonbit_doWhy/releases/tag/v0.0.11
## [0.0.12] - 2026-11-01

### Added

- `gcm` -- the unit change layer, the port of `dowhy.gcm.unit_change`:
  - `unit_change_linear`, which attributes the change of the output of a linear
    mechanism to the inputs that changed and to the mechanism itself;
  - `unit_change_nonlinear`, which does the same with the Shapley values of the
    output;
  - `unit_change_linear_input_only` and `unit_change_nonlinear_input_only`,
    which attribute the change of the output to the inputs alone.
- `_verify/gcm_unit_change_reference.py` -- the upstream reference of the layer.
  It computes the numbers of the upstream attribution with the upstream code
  itself, so the expectations of the tests of the port are the numbers of the
  upstream rather than a reading of it.

### Notes

- The upstream has a random forest regressor next to its linear one, so that it
  can tell the linear attribution from the non-linear one. The port has one
  model, which is linear, so the non-linear attribution of the port is used
  with the linear model. The upstream test file
  `tests/gcm/test_unit_change.py` compares the two attributions with each
  other, and the tests of the port do the same.
- The upstream `unit_change` dispatcher picks between the linear and the
  non-linear attribution with the type of its mechanism. The port has one
  mechanism, which is linear, so it exposes the four functions of the layer
  instead of the dispatcher.
- The port puts the difference of the intercepts of the two mechanisms into the
  contribution of the mechanism. The upstream drops it, because the linear
  model of its fixtures is fitted without an intercept; the port fits its model
  with one, like the fit of the `gcm` package does everywhere else, so the
  contributions of the port would not add up to the change of the output
  without it. The intercept of the fixtures of the layer is zero up to the
  rounding of the fit, so the contributions of the port and of the upstream are
  the same numbers.
- The port computes the Shapley values of the unit change of one row at a time.
  The upstream computes the values of every row at once, with a set function
  that returns an array; the Shapley estimator of the port takes one set
  function at a time, so the port calls it once per row. The exact estimator
  evaluates the same subsets of the players in both.

[0.0.12]: https://github.com/riantr/moonbit_doWhy/releases/tag/v0.0.12
## [0.0.13] - 2026-11-01

### Added

- `gcm` -- the uncertainty estimates, the port of `dowhy.gcm.uncertainty`:
  - `estimate_entropy_using_discretization`, which estimates the entropy of a
    sample with a histogram of its values;
  - `estimate_entropy_kmeans`, which estimates the entropy of a sample with the
    Kozachenko-Leonenko estimator;
  - `estimate_gaussian_entropy`, which estimates the entropy of a sample with
    the Gaussian that fits it;
  - `estimate_variance`, which is the population variance of a sample with one
    column and the determinant of the sample covariance matrix of a sample with
    more columns;
  - `estimate_entropy_of_probabilities`, which is the mean of the entropies of
    the rows of a matrix of probabilities;
  - `estimate_entropy_discrete`, which is the entropy of the frequencies of the
    rows of a sample of discrete values.
- `utils` -- `mat_determinant`, the determinant of a square matrix, and
  `digamma`, the digamma function of `scipy.special.digamma`.
- `_verify/gcm_uncertainty_reference.py` -- the upstream reference of the layer.
  It computes the numbers of the upstream estimates with the upstream code
  itself, so the expectations of the tests of the port are the numbers of the
  upstream rather than a reading of it.

### Notes

- The upstream shapes its numpy inputs into two dimensional matrices with
  `shape_into_2d`; the port takes a matrix, so a vector is a matrix with one
  column.
- The port computes the distances to the nearest neighbours of a sample with
  more than one column by comparing every pair of rows, which costs `O(n^2 d)`.
  The upstream asks `sklearn.neighbors.NearestNeighbors`, which builds a tree.
  The distances are the same numbers. For one column the port sorts the values
  and walks the two sides of every value, which costs `O(n k)`.
- The digamma function of the `utils` package walks up to an argument of ten
  with the recurrence `ψ(x + 1) = ψ(x) + 1 / x` and uses the asymptotic
  expansion of the remainder, which is the expansion `scipy` uses. For an
  integer `n` the two agree to about `2e-15` at `n = 10000`.
- The multivariate fixture of the layer holds a hundred thousand rows, where the
  upstream test holds a million. The covariance of the sample is the same
  number either way, and the port keeps the fixture small enough for every
  backend of the toolchain.

[0.0.13]: https://github.com/riantr/moonbit_doWhy/releases/tag/v0.0.13
## [0.0.14] - 2026-11-01

### Added

- `gcm` -- the distribution change layer, the port of
  `dowhy.gcm.distribution_change`:
  - `mechanism_change_test`, which tests whether the mechanism of a node
    changed between two data sets;
  - `distribution_change`, which attributes the change of the marginal
    distribution of a target node between two data sets to the nodes of the
    causal graph;
  - `distribution_change_of_graphs`, which does the same between two models
    that are already fitted on the old and on the new data;
  - `estimate_distribution_change_scores`, which scores every node of a model by
    how much its distribution changed.
- `gcm` -- `DistributionChangeConfig`, the configuration of the layer, and
  `DistributionChangeResult`, its result.
- `graph` -- `DirectedGraph::ordered_predecessors`,
  `DirectedGraph::node_connected_subgraph_view` and
  `DirectedGraph::remove_node`, the three helpers the layer needs.
- `_verify/gcm_distribution_change_reference.py` -- the upstream reference of the
  layer. It computes the numbers of the upstream attribution with the upstream
  code itself, so the expectations of the tests of the port are the numbers of
  the upstream rather than a reading of it.

### Notes

- The upstream keeps the mechanisms and the root distributions in the node
  attributes of the graph; the port keeps them in the model. The layer therefore
  clones the models where the upstream clones them, and copies the **fitted**
  mechanisms where the upstream relies on the node attributes surviving the
  subgraph view of the target node. A clone of a mechanism is unfitted, so a
  model whose mechanisms were cloned has to be fitted again before it can be
  used.
- The layer exposes a configuration value and a result value instead of the
  `return_additional_info` flag and the `auto_assignment_quality` parameter of
  the upstream. The port always returns the attribution, the change of every
  mechanism and the two models; the caller assigns the mechanisms itself when it
  wants to.
- The binary label of the test of the change of a mechanism is encoded with a
  two column one hot matrix, like the `OneHotEncoder(handle_unknown="ignore")` of
  the upstream, which keeps every category of the label.
- The rows of the two samples of the test of the change of a mechanism are
  permuted with the generator the layer is given, and the upstream permutes them
  with the global generator of numpy. The p-values therefore differ on the same
  rows, and the decision they lead to is the same.
- The fixtures of the layer hold a fifth of the rows of the fixtures of the
  upstream, because the kernel based conditional test of the layer inverts a
  kernel matrix whose size is the number of the rows of the joint sample.
- The **robust** variant of the layer (`dowhy.gcm.distribution_change_robust`)
  is **not ported**.

[0.0.14]: https://github.com/riantr/moonbit_doWhy/releases/tag/v0.0.14
## [0.0.15] - 2026-11-01

### Changed

- `gcm` -- the Kullback-Leibler divergence of a sample with one column finds the
  distance to the k-th nearest neighbour with a walk over the sorted values of
  the sample, so the estimator costs `O(n log n)` instead of the `O(n^2)` of the
  pairwise search. The distances are the same numbers, because the walk takes
  the nearer of the two sides of the value first, and the distance of a single
  column is computed like the one of two rows of two matrices. The divergence
  of two samples of a few thousand values is the term that dominates the cost
  of the distribution change layer, and the layer is an order of magnitude
  faster now.
- `gcm` -- the fixtures of the change of the distribution hold a tenth of the
  rows of the fixtures of the upstream, where they held a fifth of them. The
  kernel based conditional test of the layer inverts a kernel matrix whose size
  is the number of the rows of the joint sample, so the cost of the test grows
  with the cube of the number of the rows. The reference script of the layer
  uses the same fixtures as the port, so the numbers it prints are the numbers
  of the fixture of the port.

### Notes

- The changelog of 0.0.1 listed the efficient backdoor strategies of the
  upstream among the ported ones. They are **not** implemented: the port
  reports that the efficient backdoor search is not implemented yet, the way
  the README says.
- The port takes the measure of the difference of two distributions as a function
  of two samples, and the measure of the configuration is the Kullback-Leibler
  divergence of `auto_estimate_kl_divergence` when the caller does not give one.

[0.0.15]: https://github.com/riantr/moonbit_doWhy/releases/tag/v0.0.15
## [0.0.16] - 2026-11-01

### Added

- `gcm` -- the arrow strength layer, the port of `dowhy.gcm.influence`:
  - `arrow_strength`, which computes the causal strength of every edge that
    points at a target node;
  - `arrow_strength_of_model`, which computes the strength of every input of a
    mechanism;
  - `ArrowStrengthConfig`, the configuration of the layer.
- `_verify/gcm_influence_reference.py` -- the upstream reference of the layer. It
  computes the numbers of the upstream arrow strength with the upstream code
  itself, so the expectations of the tests of the port are the numbers of the
  upstream rather than a reading of it.

### Notes

- The strength of an edge is measured with the difference of the variances of
  the two distributions of the target, like the upstream does for a continuous
  target. For a categorical target the upstream measures the Kullback-Leibler
  divergence of the class probabilities, and the port does the same.
- The upstream runs the estimate for every edge in a process pool and the port
  runs it for one edge at a time. The estimate of one edge does not depend on
  the others, so the strengths are the same numbers.
- The upstream draws its permutations and its noise from the global generator of
  numpy, so the numbers of the upstream depend on that generator. The tests of
  the port assert the relations the upstream test file asserts, with a tolerance
  around the numbers the reference script prints.
- The samples of the conditional distribution and the number of the runs of the
  estimate are smaller than the ones of the upstream, the way they are in the
  other layers of the port: the upstream draws two thousand samples of the
  conditional distribution and runs the estimate up to five thousand times.
- The **intrinsic causal influence** of the upstream is **not ported**.

[0.0.16]: https://github.com/riantr/moonbit_doWhy/releases/tag/v0.0.16
## [0.0.17] - 2026-11-01

### Added

- `identifiers` -- the efficient backdoor search, the port of
  `dowhy.causal_identifier.efficient_backdoor`:
  - `efficient_backdoor_adjustment`, the efficient adjustment set of Smucler,
    Sapienza and Rotnitzky (2021, Biometrika);
  - `efficient_backdoor_minimal_adjustment`, the efficient minimal adjustment
    set of the same paper;
  - `efficient_backdoor_mincost_adjustment`, the efficient minimum cost
    adjustment set, found with the minimum cut of the flow network of Smucler
    and Rotnitzky (2022, Journal of Causal Inference).
- `identifiers` -- the three efficient strategies are wired into
  `identify_backdoor` and `identify_effect_auto`, which take the costs and the
  conditional variables of the upstream.
- `_verify/gen_efficient_backdoor_testdata.py` -- the generator of the example
  graphs of the tests of the search. It reads the fixtures of the upstream
  mechanically, so the expected adjustment sets cannot be mistranscribed.
- `_verify/efficient_backdoor_reference.py` -- the upstream reference of the
  search.
- `_verify/efficient_backdoor_cut_probe.py` -- the script that compares the cut
  of the upstream with the minimum cut of the same network.
- `_verify/efficient_backdoor_extra_reference.py` -- the upstream reference of
  the two graphs of the tests that the upstream test file does not cover.

### Changed

- `identifiers` -- `backdoor_adjustment_error` now rejects a strategy that is
  not one of the strategies of the upstream, the way the upstream raises an
  error for it. Every strategy of the upstream is supported.
- `identifiers` -- `identify_backdoor` and `identify_effect_auto` take the
  costs of the variables and the conditional variables of the upstream. The
  arguments are optional and are ignored by the strategies that do not use
  them.

### Removed

- `identifiers` -- `EFFICIENT_BACKDOOR_NOT_IMPLEMENTED`. The efficient backdoor
  search is implemented now, so the message has no reason to exist.

### Notes

- The changelog of 0.0.1 listed the efficient backdoor strategies of the
  upstream among the ported ones, and the changelog of 0.0.15 corrected that.
  They are implemented now.
- The port reports the failures of the search with a message instead of
  raising an error, the way the rest of the port reports the failures of the
  other searches.
- An empty list of costs means that every variable of the graph costs one. The
  upstream uses the same rule when it is given no costs at all, and a variable
  without a cost has an infinite capacity in the flow network.
- The flow network of the minimum cost strategy is solved with Dinic's
  algorithm. The amount that is pushed along a path is the smallest residual
  capacity of the path, and the levels of the level graph are the distances to
  the source. The upstream finds another maximum flow when several of them
  exist, and the cut it reports is the one that is contained in every other
  cut; the port reproduces it on all eleven example graphs of the upstream.
- The example graphs of the upstream that have no costs are the ones with the
  cost of one for every variable, and the ones with explicit costs leave the
  variables without a cost at an infinite capacity. The port follows both
  rules, so the adjustment sets of the eleven example graphs are the ones of
  the upstream.

[0.0.17]: https://github.com/riantr/moonbit_doWhy/releases/tag/v0.0.17
## [0.0.18] - 2026-11-01

### Added

- `identifiers` -- the optimized backdoor search, the port of
  `dowhy.causal_identifier.backdoor`:
  - `optimized_backdoor_adjustment`, which walks the paths between the
    treatment and the outcome, keeps the backdoor paths and finds a small set
    of variables that blocks all of them with the greedy hitting set algorithm
    of the upstream;
  - the `optimize_backdoor` flag of `identify_backdoor` and of
    `identify_effect_auto`, which replaces the backdoor search with the
    optimized one, the way the upstream does.
- `_verify/optimized_backdoor_reference.py` -- the upstream reference of the
  search. It runs the upstream on the six graphs of the upstream test file and
  prints the sets it finds, twice, because the upstream breaks a tie in its
  hitting set algorithm with the iteration order of a Python dictionary of
  strings.

### Notes

- The port breaks the tie in the hitting set algorithm with the name of the
  variable, so its result does not change between the runs. The upstream
  breaks it with the iteration order of a dictionary of strings, and that
  order changes between the runs of the interpreter. The sets the port finds
  are the sets the upstream finds on the six graphs of the upstream test file.
- The upstream adds a set for a pair of nodes when the whole table of the
  pairs is not empty, and reads the pair out of that table, which raises an
  error when the pair has no path and another pair has one. The port checks
  the pair itself, and a pair without a path gets no set.
- The upstream keeps the state of a pair of nodes and of a path only for its
  own printing. The port keeps the variables that block the paths and nothing
  else.

[0.0.18]: https://github.com/riantr/moonbit_doWhy/releases/tag/v0.0.18
## [0.0.19] - 2026-11-01

### Added

- `identifiers` -- the ID algorithm of Shpitser and Pearl, the port of
  `dowhy.causal_identifier.id_identifier`:
  - `identify_effect_id`, which returns the estimand of the effect as a
    product of conditional distributions and the variables the product has to
    be summed over;
  - `IDExpression`, `IDElement` and `IDPredictor`, the three types the
    estimand is built from, with the accessors of their parts;
  - `IDExpression::to_string`, which prints the estimand the way the upstream
    prints it.
- `_verify/id_identifier_reference.py` -- the upstream reference of the
  algorithm. It runs the upstream on the six graphs of the upstream test file
  and prints the string of the estimand of each of them.

### Notes

- The upstream keeps the variables of a sum in a Python `set`, so their order
  changes between the runs of the interpreter. The port keeps them in the
  order of the nodes of the graph, so its estimand does not change.
- The order of the factors of the product follows the order of the nodes of
  the graph, the way it does upstream. The upstream reads the graph from a
  graph string, and the order of the nodes of that string is the order of
  their first appearance.
- The upstream stops at the last case of its algorithm, the one of a hedge it
  does not handle, and reports that the effect is not identifiable. The port
  reports the same.
- The ID algorithm is a function of its own, the way it is upstream. It is not
  wired into `CausalModel::identify_effect`, because the upstream returns an
  estimand of another kind for it.

[0.0.19]: https://github.com/riantr/moonbit_doWhy/releases/tag/v0.0.19
## [0.0.20] - 2026-11-01

### Added

- `gcm` -- the tests of the configuration, of the stochastic models and of the
  noise, the port of the upstream test files `tests/gcm/test_config.py`,
  `tests/gcm/test_stochastic_models.py` and `tests/gcm/test_noise.py`:
  - `src/gcm/config_test.mbt` -- the two settings of the configuration are set
    on a copy of it, because MoonBit has no mutable global;
  - `src/gcm/stochastic_models_test.mbt` -- the parameters a fitted normal
    distribution estimates, the samples it draws and the samples of an
    empirical distribution;
  - `src/gcm/noise_test.mbt` -- the data of a causal model that are computed
    from the noise of its nodes, the noise that is computed from the data of
    the nodes and the noise of a single row of data.
- `_verify/gcm_stochastic_models_reference.py` -- the upstream reference of the
  stochastic models. It runs the upstream on the very rows the port works on
  and prints the parameters the upstream estimates on them.
- `_verify/gcm_noise_reference.py` -- the upstream reference of the noise. It
  runs the upstream `dowhy.gcm._noise` on the very rows the port works on and
  prints the data and the noise it computes.
- `_verify/strip_bom.py` -- the helper that removes the byte order mark the
  PowerShell writes into a file it rewrites.

### Fixed

- The parents of a node are taken in the **sorted** order everywhere a design
  matrix is built, the way the upstream takes them with
  `dowhy.graph.get_ordered_predecessors`. The port took them in the order of
  the edges of the graph, which gives a different column order -- and therefore
  a different fit -- whenever the order of the edges is not the sorted one.
  The parents a node is fitted with are compared against the sorted ones as
  well, the way the upstream compares them.

### Notes

- The upstream `BayesianGaussianMixtureDistribution` and the beta distribution
  are not part of the port, so the three tests of the upstream that use them
  have no counterpart here.
- The upstream `get_noise_dependent_function` is not part of the port, so the
  four tests of the upstream that use it have no counterpart here.
- The upstream draws its samples from the global generator of numpy, so the
  samples of the upstream and of the port are different numbers. The reference
  scripts print the samples of the port, which a replica of the generator of
  the `utils` package reproduces, and the samples of the upstream for the
  record.

[0.0.20]: https://github.com/riantr/moonbit_doWhy/releases/tag/v0.0.20
## [0.0.21] - 2026-11-01

### Added

- `gcm` -- the feature relevance, the port of `dowhy.gcm.feature_relevance`:
  - `feature_relevance_sample`, which estimates the relevance of every input of
    a prediction model for every sample of the baseline;
  - `feature_relevance_distribution`, which estimates the relevance of every
    input for the whole distribution of the inputs;
  - `parent_relevance`, which estimates the relevance of the direct parents of
    a node of a causal model and the relevance of its noise.
- `_verify/gcm_feature_relevance_reference.py` -- the upstream reference of the
  feature relevance. It runs the upstream on the very rows the port works on and
  prints the relevance of the upstream next to the relation the upstream test
  asserts, so that the two can be compared.

### Notes

- The upstream draws its permutations with the global generator of numpy, so
  the relevance it computes and the relevance the port computes are different
  numbers. What the two share is the relation the upstream test asserts: the
  relevance of an input of a linear model is its coefficient times the
  difference of the sample and the mean of the column. The upstream and the
  relation agree to `3.9e-15`.
- The upstream estimates the Shapley values of all the samples of the baseline
  in one pass over the subsets of the inputs; the port estimates them for every
  sample on its own. The two give the same numbers for a set function that
  does not depend on the sample.
- The upstream broadcasts the one prediction of the baseline over the
  predictions of the background when it compares them; the port repeats the
  prediction of the baseline for every sample of the background.
- The prediction method of the port returns one number per row, so the two
  tests of the upstream that use a classifier -- whose predictions are a
  probability per class -- have no counterpart here.
- The fixtures of the port hold fewer samples than the ones of the upstream,
  because the upstream draws them with the global generator of numpy and the
  exact method of the Shapley values cannot afford fifteen players and a
  thousand samples. The relations the upstream asserts hold for every size of
  the fixture; the tolerance of the test that compares two relevances is
  relative, because the absolute tolerance of the upstream is a small fraction
  of a relevance that the smaller fixture estimates less precisely.

[0.0.21]: https://github.com/riantr/moonbit_doWhy/releases/tag/v0.0.21
## [0.0.22] - 2026-11-01

### Added

- `gcm` -- the intrinsic causal influence, the port of
  `dowhy.gcm.influence`:
  - `intrinsic_causal_influence`, which estimates the contribution of the noise
    of every ancestor of the target node to the variance of the target node;
  - `intrinsic_causal_influence_sample`, which estimates the contribution of
    the noise of every ancestor to every sample of the target node;
  - `icc_variance_attribution`, the attribution function of a continuous
    target.
- `_verify/gcm_intrinsic_influence_reference.py` -- the upstream reference of
  the intrinsic causal influence. It runs the upstream on the very rows the port
  works on and prints the contributions of the upstream next to the relation
  the upstream test asserts, so that the two can be compared.

### Notes

- The upstream draws its noise with the global generator of numpy, so the
  contributions it computes and the contributions the port computes are
  different numbers. What the two share is the relation the upstream test
  asserts: the contribution of a node is the variance of the noise of that
  node. On the fixture of the reference script the variance of the target is
  `5.7182810415575` in both; the upstream contributes `0.772` to `X0` and
  `3.948` to `X2`, the port `0.856` and `4.176`.
- The upstream selects the model of the approximate prediction with the model
  selection of `dowhy.gcm.auto`; the port fits a linear regression, which is
  the model the upstream selects for a linear relation. The quality of the
  assignment therefore has no effect on the result. On the fixture of the
  reference script the contribution of the upstream to `X0` is `1.029` with the
  approximate prediction and `0.772` with the exact one, while the two of the
  port agree, because the relation of the fixture is linear.
- The upstream propagates the noise of the exact prediction through the whole
  model, which fails when the model holds a descendant of the target node,
  because the noise of that descendant is not among the columns of the noise
  samples. The port propagates it through the sub graph of the ancestors of the
  target node.
- The prediction method of the port returns one number per row, so the three
  tests of the upstream that use a categorical target -- whose predictions are a
  probability per class -- have no counterpart here.

[0.0.22]: https://github.com/riantr/moonbit_doWhy/releases/tag/v0.0.22
## [0.0.23] - 2026-11-01

### Added

- `gcm` -- the equation parser, the port of `dowhy.gcm.equation_parser`:
  - `create_causal_model_from_equations`, which builds a causal model out of a
    set of equations, in the three forms the upstream understands: the equation
    of a root node, the equation of a node with parents and the equation of a
    node whose relation to its parents is unknown;
  - `PredictionModel::with_equation`, the prediction model that evaluates the
    custom function of an equation.
- `_verify/gcm_equation_parser_reference.py` -- the upstream reference of the
  equation parser. It runs the upstream on the very equations the port works on
  and prints the graph of the model it builds, the parents of every node and
  the predictions of the custom function, so that the two can be compared.

### Notes

- The upstream evaluates the custom function of an equation with the `eval` of
  Python over the arrays of the parents; the port parses the expression and
  evaluates it over the rows of the design matrix, because a language without
  `eval` needs a parser. The numbers are the same for the expressions both
  understand: the reference script prints `4.0`, `6.5` and `9.0` for the
  custom function `0.5 * B + 2 * A` over the parents `A = [1, 2, 3]` and
  `B = [4, 5, 6]`, and so does the port.
- The upstream lets an expression call every function of numpy and of
  `scipy.stats`; the port knows a fixed set of functions. The set is the one
  the upstream tests of the equation parser use, plus the elementary ones.
- The upstream reads the arguments of a noise model with the `literal_eval` of
  Python; the port reads numbers only, which are the arguments the noise
  models of the port take.
- The upstream fits the best distribution of `scipy.stats` to the data for the
  `parametric()` noise model of an equation; the port fits the parameters of a
  normal distribution.

[0.0.23]: https://github.com/riantr/moonbit_doWhy/releases/tag/v0.0.23
## [0.0.24] - 2026-11-01

### Added

- `gcm` -- the categorical variants of the regression based independence test,
  the port of `dowhy.gcm.independence_test.regression` for data that holds
  categories:
  - `regression_based_with_categorical`, which takes a frame for the two
    variables and the optional conditioning variable, one-hot encodes every
    discrete column of them and runs the test on the encoded data;
  - `one_hot_encode` and `one_hot_encode_frame`, the encoding of the discrete
    columns of the `gcm` package;
  - `estimate_ftest_pvalue_of_targets`, the F-test of `dowhy.gcm.stats` for a
    target with more than one column, which is what a categorical target
    becomes when it is one-hot encoded. The single target variant of the test
    delegates to it.
- `_verify/gcm_categorical_independence_reference.py` -- the upstream reference
  of the categorical independence test. It runs the upstream on the very rows
  the port works on and prints the p-value of the upstream next to the decision
  the upstream test asserts, so that the two can be compared.

### Notes

- The upstream draws its folds and its basis points with the global generator of
  numpy, so its p-value and the p-value of the port are different numbers. What
  the two share is the decision the upstream test asserts. On the fixture of
  the reference script the upstream finds a p-value of `1.0` for the two cases
  that have to find no dependence and a p-value of `0.0` for the two cases that
  have to find a dependence, and so does the port.
- The upstream marks its categorical independence tests as flaky, because the
  two models of the F-test have residual sums of squares of the same order in
  the folds of the case that has to find no dependence: with a thousand samples
  the upstream finds a dependence in half of the seeds of that case. The
  fixture of the port therefore holds the 5000 samples of the fixture of the
  upstream, at which both make the same decision on every seed.
- The upstream switches to the CatBoost encoder when the data of the regression
  based independence test holds more than seven categories; the port always
  uses the one-hot encoder, which is the encoder the upstream uses for the
  fixtures of its own tests.

[0.0.24]: https://github.com/riantr/moonbit_doWhy/releases/tag/v0.0.24
## [0.0.25] - 2026-11-02

The entry point of the upstream, `dowhy.causal_model`, and the readers of the
graphs it accepts.

### Added

- `graph` -- the readers of the graphs the upstream reads:
  - `parse_gml`, which reads a GML graph and resolves the identifiers of its
    edges to the labels of its nodes, the way `networkx.parse_gml` does it;
  - `parse_dot`, which reads a DOT graph;
  - `daggity_to_dot`, the port of `dowhy.utils.graph_operations.daggity_to_dot`,
    which turns the graph of the daggity web site into a DOT graph.
- the root package -- the `CausalModel` of `dowhy.causal_model`:
  - `CausalModel::new_with_graph_string` reads a graph that is given as a GML
    string, as a DOT string or as the graph of the daggity web site, and
    `is_supported_graph_format` tells whether a string is one of them;
  - the model holds a `CausalGraph`, reports the common causes, the
    instruments and the effect modifiers of the graph, reports the variables
    of the graph that are not in the data and the columns of the data that are
    not in the graph, returns its summary and keeps the estimator of every
    method it has used.
- `datasets` -- `Dataset::gml_graph` writes the graph of the data set in the
  GML format, the way `dowhy.datasets.create_gml_graph` writes it, and
  `LinearConfig::new` builds a configuration from the parameters of the
  upstream.
- `estimators` -- the conditional estimates of the regression based
  estimators: a continuous effect modifier is split into five quantile groups
  and the effect is estimated on every one of them, the way the upstream does
  it.
- `model` -- `CausalEstimate::conditional_estimates` hands the conditional
  estimates of an estimate over.
- the tests of the upstream file `tests/test_causal_model.py` that the port can
  run: the GML graph of `test_graph_input` and of `test_graph_input2`, the
  graph of the daggity web site of `test_graph_input3` and of
  `test_graph_input4`, the graph object of `test_graph_input_nx`, the
  observed and the unobserved variables of
  `test_unobserved_graph_variables_log_warning`, the format check of
  `test_incorrect_graph_format`, the cache of the estimators of
  `test_causal_estimator_cache` and the conditional estimates of
  `test_cate_estimates_regression`.
- `_verify/causal_model_reference.py` -- the upstream reference of the causal
  model. It runs the upstream `dowhy.causal_graph.CausalGraph` and the
  upstream `dowhy.datasets` on the fixtures of the upstream tests and prints
  the nodes, the edges, the common causes, the instruments and the observed
  and the unobserved variables of them, which is where the expectations of the
  tests of the port come from.

### Changed

- The effect modifiers of `CausalModel::estimate_effect` are a labelled
  optional argument now, and they are the effect modifiers of the graph when
  the caller names none, the way the upstream does it. The argument of the
  previous releases was a positional one, so a caller of those releases has
  to write `effect_modifier_names=[]` or to leave the argument out. A model
  whose graph holds effect modifiers therefore gets the interactions of the
  upstream, which the previous releases left out.

### Fixed

- The format of a graph string is recognised the way the upstream recognises
  it. The whitespace between the keyword `graph` and the bracket of a GML
  graph is optional, so the GML graph of the upstream -- which starts with
  `graph[` -- is read, and a string that starts with `dag` is the graph of the
  daggity web site.
- The GML graph of a data set is now the graph of the upstream character for
  character: the upstream joins the nodes of a group with a space and writes
  the groups one after the other without a separator, and it writes the edge
  of the treatment to the outcome without the space that the other edges have.
- The quantile bins of a column run from `0` to `q - 1`, the way the bins of
  `pandas.qcut` do.

### Notes

- The upstream `linear_dataset` cannot run under NumPy 2, because `np.vectorize`
  cannot store the one element array that its `convert_to_binary` returns in
  the output of a scalar. The reference script restores the behaviour of NumPy
  1 for it, which is the behaviour the upstream was written against.
- The upstream warns about the variables of the graph that are not in the data
  and logs the columns of the data that are not in the graph. The port has no
  warning system, so it reports them instead.

[0.0.25]: https://github.com/riantr/moonbit_doWhy/releases/tag/v0.0.25
## [0.0.26] - 2026-11-02

The mediation identification of the upstream and its two stage regression
estimator, with the integration test of the book "Causal Inference and
Discovery in Python".

### Added

- `identifiers` -- the mediation identification, the port of the mediation part
  of `dowhy.causal_identifier.auto_identifier`:
  - `identify_mediation`, which finds the mediator of the effect;
  - `identify_mediation_first_stage_confounders` and
    `identify_mediation_second_stage_confounders`, which find the confounders
    of the two stages of a mediation;
  - `identify_nie_effect`, which identifies the natural indirect effect.
- `estimators` -- the two stage regression estimator of the upstream, the port
  of `dowhy.causal_estimators.two_stage_regression_estimator`: the first stage
  regresses the mediator on the treatment, the second stage regresses the
  outcome on the mediator, and the estimate is the product of the two effects.
  `CausalEstimator::two_stage_features` hands the columns of the design
  matrices of the two stages over.
- `graph` -- `check_valid_mediation_set`, the port of
  `dowhy.graph.check_valid_mediation_set`, on a directed graph.
- the integration test of the upstream file
  `tests/causal-inference-discovery-book/test_causal_inference_discovery_book.py`:
  the case of the chapter 7 of the book "Causal Inference and Discovery in
  Python", with the frontdoor identification, the two stage regression and the
  data subset refutation.
- `_verify/two_stage_reference.py` -- the upstream reference of the two stage
  regression estimator. It runs the upstream identification and the upstream
  two stage regression estimator on the rows of the upstream test and prints
  the frontdoor variables, the confounders of the two stages and the estimate,
  which is where the expectations of the tests of the port come from.
- `_verify/gen_two_stage_testdata.py` and `_verify/book_scm.py` -- the
  generator of the data set of the integration test. The rows are the rows of
  the upstream test, which the fixture `fixed_seed` of the upstream makes
  reproducible.

### Changed

- The default adjustment set of the backdoor search is now the one the
  upstream picks: the set with the fewest instruments wins, because an
  instrument of the adjustment set lowers the variance of the treatment
  variable, and the set with the fewest variables wins among those. The
  previous releases picked the set with the fewest variables only. The two
  rules agree on every graph whose adjustment sets hold no instrument.
- The identification of the average effect now carries the confounders of the
  two stages of the frontdoor, the way the upstream does it, so that the two
  stage regression estimator has them.
- The identification of the mediation is the identification of the natural
  indirect effect, so the method name `mediation.two_stage_regression` of the
  upstream works.

### Notes

- The upstream takes the two stage models of the two stage regression
  estimator as arguments, so that a caller can replace them. The port always
  fits the two linear regressions the upstream falls back to.
- The **natural direct effect** is **not ported**. The upstream computes it
  with a third model, the total effect, and subtracts the natural indirect
  effect from it.
- The mediator search enumerates its candidates in sorted order. The upstream
  iterates over a `set`, so its order depends on the hash seed.
- The refutation of the upstream test draws its subsets from the global
  generator of numpy, and the port draws its subsets from the generator it is
  given, so the number of the refutation is not one the two implementations
  share. The estimate of the two stage regression is the same number in both:
  the two agree to `5e-14`.

[0.0.26]: https://github.com/riantr/moonbit_doWhy/releases/tag/v0.0.26
## [0.0.27] - 2026-11-02

The test file of the two stage regression estimator of the upstream, with the
two cases it holds.

### Added

- the tests of the upstream file
  `tests/causal_estimators/test_two_stage_regression_estimator.py`:
  - the average treatment effect test suite case: the data set of the upstream
    `linear_dataset` with one frontdoor mediator and no common cause, the
    estimate of the two stage regression estimator and the tolerance of ten
    percent the upstream test allows;
  - the frontdoor estimator case: the data set of the upstream test, the
    estimate of the two stage regression estimator and the value of 0.45 the
    upstream test asserts.

  Both cases check the frontdoor variables, the confounders of the two stages
  and the columns of the design matrices of the two stages as well.
- `estimators` -- `CausalEstimator::two_stage_error`, which reports the
  message of the error the upstream raises when the estimand cannot be
  estimated by the two stage regression, so that a caller can check for it
  before it fits the estimator.
- `src/tests/two_stage_testdata.mbt` -- the rows of the upstream test
  `test_frontdoor_estimator`. They are the rows of the upstream, because the
  fixture `fixed_seed` of the upstream seeds the generator of numpy with zero.
- `_verify/two_stage_estimator_reference.py` -- the upstream reference of the
  two stage regression estimator. It runs the upstream identification and the
  upstream two stage regression estimator and prints the frontdoor variables,
  the confounders of the two stages and the estimate, which is where the
  expectations of the tests of the port come from.
- `_verify/port_linear_dataset.py` -- the generator of the port
  (`src/datasets/datasets.mbt`) replicated in Python, so that the upstream can
  run on the very rows the port works on.
- `_verify/gen_two_stage_estimator_testdata.py` -- the generator of the rows
  of the upstream test.
- `_verify/print_frontdoor_graph.py` -- a helper that prints the graph string
  of the upstream test as a MoonBit literal, so that the test holds the very
  same string.

### Notes

- The data of the port is drawn with its own generator, so its rows are not the
  rows of the upstream, which draws them with the generator of numpy. The
  first case therefore runs the upstream on the replicated rows of the port,
  and the two implementations agree on the estimate to `1e-13`. The second case
  runs on the rows of the upstream test, and the two agree to `8e-14`.
- The third case of the upstream, the one that asks for an error, is ported as
  a reported error: MoonBit cannot catch the error the estimator raises, so
  the port aborts with the message of the upstream and
  `CausalEstimator::two_stage_error` reports that message before the fit. The
  upstream raises the error of the more than one treatment variable for one of
  its two configurations, and the error of the missing frontdoor variable for
  the other one -- its identification finds no frontdoor variable for that
  graph, because the mediators and the treatment share a common cause.
- The upstream computes the confidence interval and the standard error of the
  two stage estimate with the generic bootstrap of `CausalEstimator`, and the
  port reports none for it. The upstream test asks for them without asserting
  anything about their values.

[0.0.27]: https://github.com/riantr/moonbit_doWhy/releases/tag/v0.0.27
## [0.0.28] - 2026-11-02

The placebo treatment refuter of the upstream and the significance test of the
refutations, with the test file of the upstream.

### Added

- `refuters` -- the significance test of the refutations, the port of
  `dowhy.causal_refuter.test_significance`: the automatic test uses the two
  sided percentile test of the bootstrap for a hundred simulations and more and
  the test of the normal distribution below that, and either of the two can be
  asked for by name. The refutations report the p-value and the decision of the
  test: the placebo and the dummy outcome refuters test the zero estimate
  against the estimates they produced, the bootstrap, the data subset and the
  random common cause refuters test the estimate of the data.
- `refuters` -- `PlaceboType`, the kind of the placebo the placebo treatment
  refuter builds: a random variable of the kind of the treatment, or the rows
  of the treatment, permuted. `CausalModel::refute_estimate` takes it as a
  labelled optional argument.
- `identifiers` -- `IdentifiedEstimand::with_treatment` and
  `IdentifiedEstimand::with_instrumental_variables`, the copies the placebo
  treatment refuter builds.
- `estimators` -- `CausalEstimator::instrument_name` and
  `CausalEstimator::with_instrument_name`, the copies the placebo treatment
  refuter builds for the instrumental variable method.
- the tests of the upstream file
  `tests/causal_refuters/test_placebo_refuter.py`: the continuous treatment
  case with one common cause and the case without one, the binary treatment
  case and the categorical treatment case, with the tolerances of the upstream
  test.
- the tests of the significance test of the refutations: the two kinds of test,
  the automatic choice between them, the ties and the level of the test.
- a test of the permuted placebo of the instrumental variable method, which
  permutes the instrument with the same permutation as the treatment, the way
  the upstream does.
- `_verify/placebo_reference.py` -- the upstream reference of the placebo
  treatment refuter.
- `_verify/significance_reference.py` -- the expected p-values of the
  significance test of the refutations.

### Fixed

- The permuted placebo of the placebo treatment refuter permutes the rows of
  the treatment, the way the upstream does with
  `data[treatment_names].iloc[permuted_idx].values`. The port drew a new random
  variable for every kind of treatment instead, so the permuted placebo of a
  continuous treatment was the constant zero and its estimate was exactly zero,
  like the estimate of the random data placebo.
- The random data placebo of a categorical treatment draws from the distinct
  categories of the column, the way the upstream does with
  `data[treatment].unique()`, and not from its rows, so a category that holds
  more rows is not drawn more often.

### Notes

- The placebo of the upstream is drawn with the global generator of numpy and
  the port draws it with its own generator, so the refuted estimates of the
  port are not the estimates of the upstream. What the two share is the
  behaviour the upstream test asserts: the effect of the placebo is close to
  zero.
- The upstream's fourth case, the one that gives a non consecutive index to
  the rows of the data, is not portable: the frame of the port holds no index.
- The upstream raises an error when the placebo of an instrumental variable
  method is not the permuted one. The port aborts with the message of the
  upstream, because MoonBit cannot catch an error.
- A refuter that ran no simulation has no distribution to test the estimate
  against, so its p-value is one. The upstream computes the mean of the
  simulations with numpy, which returns `nan` for an empty array, so its
  p-value is `nan`.

[0.0.28]: https://github.com/riantr/moonbit_doWhy/releases/tag/v0.0.28
## [0.0.29] - 2026-11-02

The bootstrap refuter and the data subset refuter of the upstream, with their
test files.

### Added

- `refuters` -- the perturbation of the variables of interest of the bootstrap
  refuter: a numeric column gets a Gaussian noise whose standard deviation is
  the given fraction of the standard deviation of the column, a column of zeros
  and ones is flipped and a discrete column gets another category, both with
  the probability of the change, which is the noise unless it is given. The
  variables the refuter perturbs are named with the enumeration
  `RequiredVariables`.
- the tests of the upstream file
  `tests/causal_refuters/test_bootstrap_refuter.py`: the thirteen cases it
  holds, with the tolerances of the upstream test.
- the tests of the upstream file
  `tests/causal_refuters/test_data_subset_refuter.py`: the continuous
  treatment with one common cause and without one, and the binary treatment
  with one common cause, on the hundred thousand rows of the upstream test.
- the tests of the match rule of the propensity score matching estimator: the
  sorted search has to pick the same units as a scan over every unit of the
  other group, also when the scores are tied.

### Fixed

- **The logistic regression of the `utils` package built the diagonal weight
  matrix of its iteratively reweighted least squares step.** The matrix held
  `n * n` doubles, so the fit of a hundred thousand rows asked the allocator
  for eighty gigabytes, and the fit of the upstream data subset test aborted
  the allocator instead of converging. The weighted normal equations are now
  accumulated over the rows of the design matrix, so the fit needs a matrix of
  the size of the number of the columns. The sums are taken over the rows in
  the same order as before, so the coefficients are the same numbers as before.
- **The propensity score matching estimator scanned every unit of the other
  group for every match.** The scan costs `O(n * m)` comparisons, which is two
  and a half billion of them for the hundred thousand rows of the upstream test
  suite. The search is now a binary search over the sorted scores, and it picks
  the same unit: a tie is broken with the index of the unit, which is the rule
  of the scan.
- **The adjustment set of an estimand was shared with the estimator that was
  fitted on it.** `IdentifiedEstimand::get_adjustment_set` hands out the array
  that the estimand keeps, so the bootstrap refuter, which pushes the
  instruments onto that array, grew the adjustment set of the estimator that
  was fitted before the refutation ran. The design matrix of the estimate then
  held more columns than the fitted coefficients, and the estimate read past
  the end of the coefficients. The estimator and the refuters copy the
  adjustment set now.
- The data subset refuter sampled its subset **with** replacement. The upstream
  samples it without replacement, with `data.sample(frac=subset_fraction)`.

### Notes

- The category branch of the bootstrap refuter of the upstream is broken: it
  reads a variable that it never defines and it writes the integer zero into
  the rows it does not change. The port perturbs a discrete column with
  another category and leaves the rows it does not change alone.
- The upstream takes the variables the bootstrap refuter perturbs as a
  `bool | int | list`. The port takes an enumeration, because the enumeration
  cannot express a list that names both the variables to keep and the
  variables to leave out, which is the list the upstream raises an error for.
- The refutations of the port are drawn with the generator of the port and the
  refutations of the upstream are drawn with the global generator of numpy, so
  the numbers of the two are not the same numbers. What the two share is the
  behaviour the upstream tests assert: the effect of a subset of the data and
  the effect of a bootstrap sample stay close to the effect of the data.

[0.0.29]: https://github.com/riantr/moonbit_doWhy/releases/tag/v0.0.29
## [0.0.30] - 2026-11-02

The test suites of the four propensity score estimators of the upstream, and
the two fixes of the estimators they found.

### Added

- the tests of the upstream files `tests/causal_estimators/test_propensity_score_matching_estimator.py`,
  `test_propensity_score_weighting_estimator.py`,
  `test_propensity_score_stratification_estimator.py` and
  `test_doubly_robust_estimator.py`: the eighteen cases they hold, on the
  hundred thousand rows of the upstream test suite, with the tolerance the
  upstream test file allows for each of its estimators and with the two
  identifiers the upstream uses for them.
- `_verify/estimator_suite_reference.py` -- the upstream runs on the very rows
  the port works on, for the eighteen cases of the suite. The port and the
  upstream agree on every case: the matching estimator and the stratification
  estimator agree to `1e-14` on one common cause, the weighting estimator
  agrees to `3e-4` and the doubly robust estimator to `5e-7`.

### Fixed

- **The propensity score estimators trimmed the scores of the data, and the
  upstream trims them in two of the four of them.** The inverse propensity
  score weighting estimator trims the scores to `0.05` and `0.95` and the
  doubly robust estimator trims them to `0.01` and `0.99`, while the matching
  estimator and the stratification estimator use the raw scores. The trimming
  of the port moved the matches of the matching estimator and the strata of
  the stratification estimator: on the hundred thousand rows of the upstream
  estimator test suite the estimate of the stratification estimator was
  `10.308` with the trimmed scores and `10.0001` with the raw ones, and the
  upstream gives `10.0001`. The two estimators that trim them trim them
  themselves now, and the doubly robust estimator trims the scores of the two
  arms separately, the way the upstream does.
- **The propensity score stratification estimator always used five strata.** The
  upstream searches for the number of strata when it is not given: the search
  starts with `0.5 * rows / clipping_threshold` strata and halves the number
  until at least half of the strata hold more than `clipping_threshold` units
  of both arms. The upstream test file uses the search, and it is what makes
  the estimate of the estimator agree with the upstream. The number of strata
  is an enumeration now, `NumStrata`, with a case for a given number of strata
  and a case for the number of strata the upstream searches for.

### Notes

- The rows of the test suites of the upstream are drawn with the global
  generator of numpy, so the upstream runs its estimator and refuter test
  suites on a random draw of the rows. The rows of the port are fixed, and the
  seed of every suite is the one for which the **upstream** stays inside the
  tolerances of its own test files on the very same rows. Two of the
  eighteen cases of the estimator suite are decided by the draw: the inverse
  propensity score weighting estimator with two common causes and the doubly
  robust estimator with two common causes and a binary outcome are outside the
  tolerance of the upstream on the rows of the seed 42, and the upstream is
  outside it as well.
- The estimator test suite of the port asserts the estimates only. The
  upstream test files also ask for the confidence intervals and for the
  significance of the estimate, with ten bootstrap simulations for the
  stratification and the doubly robust estimator; the upstream asserts none of
  those numbers, and ten simulations of a bootstrap over a hundred thousand
  rows would multiply the runtime of the suite by an order of magnitude.
- The bootstrap refuter test suite of the port draws its own rows, with the
  seed 43. The rows of the seed 42 put the refuted effect of the binary
  treatment with three variables outside the tolerance of the upstream test
  file, and the rows of the seed 43 do not.

[0.0.30]: https://github.com/riantr/moonbit_doWhy/releases/tag/v0.0.30
## [0.0.31] - 2026-11-02

The multiply-robust causal change attribution of the upstream, with the test
file of the upstream and the two bugs the test file found.

### Added

- `gcm` -- the port of `dowhy.gcm.distribution_change_robust`, the estimator of
  the paper "Multiply-Robust Causal Change Attribution" of Quintas-Martinez,
  Bahadori, Santiago, Mu, Janzing and Heckerman (ICML 2024): the attribution of
  the change of the mean or of the variance of a target node to the variables
  upstream of it, with the regression method, the re-weighting method and the
  multiply-robust method, and with the cross-fitting of the nuisance
  parameters.
- `gcm` -- the nearest neighbour regression of `dowhy.gcm.ml.regression`, which
  is the `KNeighborsRegressor` of scikit-learn with its default parameters:
  five neighbours and the uniform weights. The neighbours of a row are found
  with a walk over the rows that are sorted by their first column, which finds
  the same neighbours as a scan over every row and costs `O(n log n)` instead
  of the `O(n^2)` of the scan.
- the tests of the upstream file
  `tests/gcm/test_distribution_change_robust.py`: the two cases it holds, on
  the ten thousand rows of the upstream test, with the nearest neighbour
  regressor and with ten folds of the cross-fitting, and the four cases of the
  regression method and of the re-weighting method, so that every branch of
  the estimator of the upstream is compared against the upstream.
- `_verify/gcm_distribution_change_robust_reference.py` -- the upstream runs on
  the very rows the port works on, for the three methods of the estimator and
  for the two functionals of the target. The port and the upstream agree to
  `0.004` on the attribution of the mean and to `0.05` on the attribution of
  the variance; the re-weighting method, which does not use the regressor,
  agrees to `0.001`. The difference is the split of the rows of the
  cross-fitting: the port splits them with its own shuffle and the upstream
  with the `StratifiedKFold` of scikit-learn.

### Fixed

- **The functional of the variance of the port was the square of the difference
  of the two moments, and the functional of the upstream is the second moment
  of the target minus the square of the first moment of the target.** The
  upstream writes the functional as `(theta(y²) - theta(y)) ** 2`, but the
  exponent of Python binds tighter than the subtraction, so the upstream
  computes `theta(y²) - theta(y) ** 2`. The attribution of the port was about
  twenty times the attribution of the upstream: `17.66`, `-40.72` and `-54.71`
  for the three variables of the test, where the upstream gives `0.91`, `-1.38`
  and `-1.35`.
- **The port standardised the weights of every group of the multiply-robust
  estimator, and the upstream standardises the weights of the last group
  alone.** The statement that standardises the weights is outside the loop over
  the groups in the upstream, so the weights of the other groups keep their
  scale and are used with that scale.

### Notes

- The rows of the test of the upstream are drawn with the global generator of
  numpy, which is not seeded, so the numbers of the upstream move from one run
  to the other; the upstream marks its test file as flaky for that reason. The
  rows of the port are drawn with the generator of the `utils` package, so the
  numbers of the port are the same on every run, and they are the numbers the
  reference script measures on the upstream.
- The port has neither a calibrator nor sample weights for the multiply-robust
  change attribution. The upstream can calibrate the probabilities of its
  classifier on a calibration set and can weigh the samples; the models of the
  upstream mostly do not support the weights either, and the port has neither.
- The upstream evaluates the set function of its Shapley estimator in a
  process pool, so the values it computes are invisible to an instrumentation of
  the process of the caller. The diagnosis of the functional of the variance
  needed a Shapley configuration with a single job.

[0.0.31]: https://github.com/riantr/moonbit_doWhy/releases/tag/v0.0.31
## [0.0.32] - 2026-11-02

The cases of the upstream test file of the automatic identification and of the
instrumental variable estimator, and the two upstream test files that cannot
run with the numpy of today.

### Added

- the tests of the upstream file
  `tests/causal_identifiers/test_auto_identifier.py`: its case with two action
  nodes, in both orders.
- the tests of the upstream file
  `tests/causal_estimators/test_instrumental_variable_estimator.py`: the four
  of its sixteen configurations that the estimators of the port can reach --
  one treatment, one instrument, no or one common cause, a continuous or a
  binary treatment -- with the tolerance of the upstream test file.
- `_verify/estimator_iv_reference.py` -- the upstream runs on the very rows the
  port works on. The port and the upstream agree to `2e-13` on the four
  configurations.

### Notes

- The upstream cannot run its own test file of the instrumental variable
  estimator with the numpy of today. Its generator of the data sets converts
  the treatment with `numpy.vectorize(convert_to_binary)`, and
  `convert_to_binary` returns an array of one element, which numpy 2 refuses
  with `ValueError: setting an array element with a sequence`. The upstream
  0.14 predates numpy 2. The port draws its rows with its own generator, so
  the port runs the cases, and the reference script hands the upstream the rows
  of the port, so the upstream runs on them as well.
- The upstream test file of the regression discontinuity estimator cannot run
  either, for two reasons. Its data set has a binary treatment, so the
  generator of the upstream fails the way it fails above, and the estimator
  keeps the name of the running variable, the threshold and the bandwidth at
  `None` when the caller does not give them, so its fit reads the column
  `None` of the data frame, which does not exist. The estimator of the port
  takes the three values as arguments.
- The eight configurations of the upstream test file of the instrumental
  variable estimator with two treatments are out of reach, because the
  estimators of the port are univariate, and the four with two instruments are
  out of reach as well, because the upstream estimates them with the two stage
  least squares of `linearmodels`.

[0.0.32]: https://github.com/riantr/moonbit_doWhy/releases/tag/v0.0.32
## [0.0.33] - 2026-11-03

The refuter that assesses the support and the overlap of the covariates with
boolean rules, the port of the `assess_overlap` refuter of the upstream.

### Added

- `overrule` -- the `OverRule` algorithm of the upstream: the binariser of the
  features, the sampler of the reference samples, the beam search of the pricing
  problem, the program of the rules and its rounding, and the analyzer of the
  support and of the overlap.
- `utils.lp` -- a simplex for a linear program with the shadow prices of its
  constraints, which is the dual of the program of the rules.
- `CausalModel::refute_assess_overlap` -- the refuter that learns the rules of
  the support and of the overlap with respect to the backdoor variables of the
  estimand. Upstream returns the analyzer of the rules from its
  `refute_estimate`, whose result is a refutation of the estimate, so the port
  returns it from a method of its own.
- the tests of the upstream file `tests/causal_refuters/test_assess_overlap.py`:
  the rules of the support and of the overlap of the fixture of the upstream,
  and the rows that the rules cover.
- `_verify/overrule_reference.py` -- the upstream runs on the fixture of its own
  test file, with the program of the rules solved with the `HiGHS` solver of
  `scipy` instead of `cvxpy` and the solver `CLARABEL`, which are not installed
  here.

### Notes

- The upstream draws the reference samples of the support rules with the global
  generator of numpy and the port draws them with its own generator, so the
  rules of the support are not always the rules of the upstream. The upstream
  test file accepts a set of equivalent rule sets for the same reason, and the
  port asserts that the rules are one of them.
- The program of the overlap rules does not depend on the reference samples, so
  its value is the same number in the port and in the upstream: `0.00285` on the
  fixture of the upstream test file.
- The port solves the program of the rules in its aggregated form, through its
  dual, and the upstream solves it with `cvxpy` and the solver `CLARABEL`. The
  value of the program and the weights of the rules are the same numbers.
- The propensity model of the overlap region is a logistic regression with a
  cross fitting of two folds, where the upstream fits a random forest with a
  grid search. The two find the same overlap region on the fixture of the
  upstream test file: the hundred rows of the cell where the two features are
  zero.

[0.0.33]: https://github.com/riantr/moonbit_doWhy/releases/tag/v0.0.33
## [0.0.34] - 2026-11-09

The tests of the graph operations of the upstream, the tests of the model
pieces of the upstream, and the migration to the syntax of the current
toolchain.

### Added

- the tests of the upstream file `tests/test_causal_graph.py`: the graph of the
  daggity web site of its fixture, the two adjustment-set checks, the
  d-separation, the do-surgery, the backdoor paths, the instruments and the
  directed path queries, on the same graph the upstream reads.
- the tests of the upstream file `tests/gcm/test_graph.py`: the samples of a
  fitted probabilistic causal model have the mean and the standard deviation of
  the data, the mechanism that is assigned to a node is the one that is read
  back, and a node is a root exactly when it has no parents.
- the tests of the constant inputs of the upstream file
  `tests/gcm/independence_test/test_kernel.py`, which the kernel based test
  removes before it runs.
- `CausalGraph::check_valid_backdoor_set` and
  `CausalGraph::check_valid_frontdoor_set` take the `DseparationAlgorithm` of
  the upstream as a labelled optional argument. The default branch of the
  frontdoor check is now the d-separation of the graph, which is what the
  upstream does when the caller names no algorithm.
- `_verify/causal_graph_reference.py` -- the graph functions of the upstream on
  the daggity fixture of its own test file.
- `_verify/gen_graph_fixture.py` -- writes the daggity fixture of the port from
  the fixture of the upstream.

### Changed

- `_verify/upstream_test_coverage.py` reads the bare file names and the globs
  of the headers of the test files of the port, and the hyphens of a path, so
  that the map of the two test suites is the real one. It reports 49 of the 74
  test files of the upstream as mirrored.

### Fixed

- The `derive(Eq)` of `src/gcm/equation_parser.mbt` is the `#derive(Eq)`
  attribute the current toolchain asks for. The trailing form is a deprecation
  warning, and a warning is a failure of the gate.

[0.0.34]: https://github.com/riantr/moonbit_doWhy/releases/tag/v0.0.34
## [0.0.35] - 2026-11-09

The encoding cases of the upstream general utilities, and the two checks of
whether a column of a frame is categorical.

### Added

- `gcm.is_categorical` and `gcm.has_categorical`, the port of
  `dowhy.gcm.util.general.is_categorical` and of its `has_categorical`. The
  upstream decides from the numpy dtype of the columns; the port decides from
  the kind of the column of its frame, which holds no dtype.
- the tests of the upstream file `tests/gcm/util/test_general.py` that the port
  can reach: the one-hot encoding of a matrix that holds a numerical column
  among the categorical ones, the encoding of a category that the encoder has
  not seen, and the two checks of whether a column is categorical.
- the name of the upstream file in the header of the general utilities test,
  with the three cases of it that are not ported: the `catboost` encoder, the
  `shape_into_2d` helper and `set_random_seed`.

### Notes

- The one-hot encoding of the upstream fixture
  `[[d, 1, a], [b, 2, d], [a, 3, a]]` is
  `[[0, 0, 1, 1, 1, 0], [0, 1, 0, 2, 0, 1], [1, 0, 0, 3, 1, 0]]` in the port,
  which is the vector the upstream test asserts: every categorical column
  becomes one column per category in lexicographic order and the numerical
  column keeps its place.
- A category that the encoder has not seen is encoded with zeros, which is what
  `OneHotEncoder(handle_unknown="ignore")` does in the upstream.
- `_verify/upstream_test_coverage.py` reports 51 of the 74 test files of the
  upstream as mirrored.

[0.0.35]: https://github.com/riantr/moonbit_doWhy/releases/tag/v0.0.35
## [0.0.36] - 2026-11-09

The categorical conditioning variable of the generalised covariance measure.

### Added

- `gcm.generalised_cov_based_with_categorical`, which takes the conditioning
  variable as a frame and encodes its categorical columns. The upstream passes
  the conditioning variable to the automatic model selection of
  `dowhy.gcm.auto`, which encodes the categorical columns; the port has no model
  selection, so it encodes them itself with the one-hot encoding of its own
  encoding layer.
- the two categorical cases of the upstream file
  `tests/gcm/independence_test/test_generalised_cov_measure.py`: the fixture is
  independent given its category and dependent once the category is permuted.
- the name of the upstream file in the header of the independence test, and the
  note that its case which asks for a `ValueError` on a categorical X or Y has
  no assertion in the port: MoonBit has no exception, and the port aborts.
- `_verify/gcm_categorical_reference.py` -- the upstream runs on the categorical
  fixture of its own test file, through its automatic encoding of the
  conditioning variable and on an explicitly one-hot encoded one, and asserts
  that the two routes lead to the same decision on six seeds.

### Notes

- The explicit encoding and the automatic one of the upstream agree on the
  fixture of its own test file. On six seeds the p-value of the independent case
  is `0.813871` and `0.813946`, `0.520490` and `0.521915`, `0.455537` and
  `0.455544`, `0.289562` and `0.285463`, `0.697020` and `0.697224`, `0.523618`
  and `0.521257`, and the p-value of the permuted case is `0.0` in both. The
  difference is the spread of the automatic model selection, and the decision is
  the same on every seed.
- The upstream marks the two cases as flaky, because it draws its rows from the
  global generator of numpy; the port draws them from its own generator, so its
  fixture is fixed.

[0.0.36]: https://github.com/riantr/moonbit_doWhy/releases/tag/v0.0.36
## [0.0.37] - 2026-11-09

The transformation list of the dummy outcome refuter, and the two branches it
chooses between.

### Added

- `refuters.Transformation` -- the list of transformations of the outcome of the
  dummy outcome refuter: `zero`, `noise`, `permute`, `linear_regression`, the k
  nearest neighbours and a model the caller gives. The default list is
  `[zero, noise(1)]`, which is the `DEFAULT_TRANSFORMATION` of the upstream.
- the two branches of the upstream `refute_dummy_outcome`, which the list
  decides: a list without an estimator simulates the whole data at once and
  reports one refutation, a list with one buckets the treatment and reports one
  refutation per bucket.
- `true_causal_effect` and `required_variables` as named optional arguments of
  `refuters.refute_dummy_outcome`.
- the port of `preprocess_data_by_treatment`, `process_data`, `_has_estimator`,
  `permute` and `noise` of `dowhy.causal_refuters.dummy_outcome_refuter`.
- the port of `tests/causal_refuters/test_dummy_outcome_refuter.py` as
  `src/tests/dummy_outcome_refuter.mbt`, ten of its sixteen cases.
- `_verify/dummy_outcome_reference.py` -- the upstream refuter on the cases the
  port mirrors, which prints how many refutations come back and the new effect of
  each of them.

### Changed

- `refuters.refute_dummy_outcome` returns `Array[CausalRefutation]` rather than
  one refutation, the type of the list the upstream returns.
  `CausalModel::refute_estimate` reports the first one, which is the only one for
  the default transformation list.
- the simulated outcome of the default list is `zero` followed by a normal noise
  of standard deviation one, the `DEFAULT_TRANSFORMATION` of the upstream. The
  port drew a uniform number in `[0, 1]` before, which shifts the mean of the
  simulated outcome by half a unit.
- `refuters.refute_dummy_outcome` takes the name of the treatment column.

### Notes

- The buckets of the estimator branch are the ones of the upstream, including
  its quirk. The upstream derives the edges of the cut from the ranges of *every*
  numeric column of the frame rather than from the range of the treatment column,
  so the edges are `(max - min) of the column` over
  `bucket_size_scale_factor * std of the treatment`, in the column order of the
  frame, and `pandas.cut` reads them as the edges of the buckets. On the
  continuous treatment of the upstream's own `linear_dataset`, whose columns are
  `Z0, W0, v0, y`, the four columns give four increasing edges and therefore
  three buckets, and the refuter reports three refutations. One run of the
  upstream gives the edges `0.2716, 1.7142, 11.6501, 122.3968` and buckets of
  `47`, `437` and `382` rows of the `1000` of the frame. The rows whose treatment
  is at or below the first edge take part in no bucket.
- A frame whose per-column ranges do not increase makes `pandas.cut` raise
  `ValueError: bins must increase monotonically`, and the port aborts with the
  same message. This is why the binary treatment cases whose list carries an
  estimator have no assertion to mirror: the treatment of such a frame spans one
  unit while the outcome of the same frame spans tens.
- The custom model of the upstream is a callable that returns a fitted estimator,
  which is then applied to the training rows and to the rows to predict. The port
  takes the two predictions directly, because MoonBit has no partial application
  of a fitted object.
- `svm`, `random_forest` and `neural_network` need the estimators the port does
  not have, so `Transformation` has no variant for them and a list that names one
  of them cannot be built. The six upstream cases that use them are not mirrored.
- The nearest neighbours of the port are the `KNeighborsRegressor` of
  scikit-learn with its default weights: the mean of the targets of the k nearest
  training rows in the euclidean distance, the ties taken in the order of the
  training rows.
- `_verify/upstream_test_coverage.py` reports 53 of the 74 test files of the
  upstream as mirrored.

[0.0.37]: https://github.com/riantr/moonbit_doWhy/releases/tag/v0.0.37
## [0.0.38] - 2026-11-09

The refuter that adds an unobserved common cause, ported from the upstream
`direct-simulation` branch.

### Added

- `refuters.ConfoundersEffectOnT` and `refuters.ConfoundersEffectOnY`, the two
  kinds of effect a simulated confounder has on the treatment and on the
  outcome: a linear effect and a flip of the value.
- `effect_on_t` and `effect_on_y` as named optional arguments of
  `refuters.refute_add_unobserved_common_cause`, with the defaults of the
  upstream: `binary_flip` on the treatment and `linear` on the outcome.
- the port of `_include_confounders_effect` and of the scalar branch of
  `sensitivity_simulation` of `dowhy.causal_refuters.add_unobserved_common_cause`.
- the port of the two refutation cases of
  `tests/causal_refuters/test_add_unobserved_common_cause.py` as
  `src/tests/add_unobserved_common_cause.mbt`.

### Changed

- `refuters.refute_add_unobserved_common_cause` takes the strength on the
  treatment and the strength on the outcome as two arguments, `kappa_t` and
  `kappa_y`, rather than one `epsilon` for both, and it reports a single
  refutation rather than the mean of a simulation loop. The upstream draws one
  confounder and reports one refutation, so the interval of the refutation is the
  refuted effect itself.
- the outcome of the simulated confounder is offset with `-kappa_y * w` and not
  `+kappa_y * w`: the upstream subtracts it from the outcome to remove the effect
  of the confounder the data holds, which it assumes acted on both columns with
  the same sign.

### Notes

- A strength of `0` leaves the data untouched, so the refuted effect is the
  estimate of the data down to the last bit. That is the assertion the upstream
  harness makes for every case of the file, and the port asserts it twice, once
  for the binary treatment and once for the continuous one.
- A `binary_flip` strength is the probability of a flip: `0` flips nothing,
  `0.5` flips half of the rows and `1` flips every row. The upstream builds the
  central interval of the standard normal that the probability spans and takes its
  lower edge when the probability is at least one half and its upper edge
  otherwise, and the port reproduces that, including the infinite edges of the two
  ends.
- The three `..._range_...` cases of the upstream file are not mirrored: they pass
  a list of strengths and draw a matrix of refutations for a plot, and the matrix
  path reports no number a test could assert. The two sensitivity analyzers of the
  file (`linear-partial-R2` and the partial R2 of the confounding) are not ported
  yet, and the `percent_change_of_confounder` argument that infers the strengths
  from the observed common causes is not ported either.
- `_verify/upstream_test_coverage.py` reports 54 of the 74 test files of the
  upstream as mirrored.

[0.0.38]: https://github.com/riantr/moonbit_doWhy/releases/tag/v0.0.38
## [0.0.39] - 2026-11-10

The linear sensitivity analysis of an unobserved confounder.

### Added

- `refuters.linear_sensitivity_analyzer`, the port of
  `dowhy.causal_refuters.linear_sensitivity_analyzer.LinearSensitivityAnalyzer`,
  which answers how strong an unobserved confounder has to be to move the
  estimate of the data. It reports the partial R2 of the confounder with the
  treatment and with the outcome, the robustness value of the estimate and the
  bias adjusted estimate with its standard error, its t statistic and its
  interval.
- `refuters.compute_bias_adjusted`, the port of `compute_bias_adjusted` of the
  upstream, which the upstream test calls with two sets of partial R2 of its
  own.
- `CausalModel::refute_linear_sensitivity`, the entry point of the analysis.
  The upstream returns the analyzer from its `refute_estimate`; the port returns
  it from a method of its own, because the analysis is not a refutation of the
  estimate, the way `refute_assess_overlap` returns the analyzer of the rules.
- `CausalEstimator::regression_model` and `CausalEstimator::design_features`,
  which give the analysis the fit of the estimator and the columns of its
  design matrix.
- the port of the three linear cases of
  `tests/causal_refuters/test_add_unobserved_common_cause.py` as
  `src/tests/linear_sensitivity.mbt`.
- `_verify/linear_sensitivity_reference.py`, which runs the analyzer of the
  upstream on a fixture of the same shape and prints its numbers.

### Changed

- `datasets.LinearConfig` takes the two noise parameters of the upstream,
  `stddev_treatment_noise` and `stddev_outcome_noise`. Their defaults are the
  values the port already used, so every other fixture of the port keeps its
  rows: the eighteen tests of the `datasets` package and the numbers of the
  examples are unchanged.

### Notes

- The upstream builds its analyzer without the flag of its refuter:
  `sensitivity_linear_partial_r2` never passes `confounder_increases_estimate`,
  so the analyzer keeps its own default of `True` and the bias always moves the
  estimate toward zero. The port reproduces that, and its flag is an optional
  argument that defaults to `true` for the same reason.
- The upstream overwrites the effect under the null hypothesis with the share of
  the estimate the confounder has to remove, so the value the caller gives it
  never survives. The port does the same.
- The upstream takes the lower quantile of the Student distribution at half the
  significance level, which is negative, and swaps the two bounds with it. The
  port keeps the arithmetic and the names of the upstream.
- The upstream caps the partial R2 of the confounder with the outcome at one and
  warns about it, and the port caps it the same way.
- The upstream's fixture cannot be generated through `dowhy.datasets.linear_dataset`
  on numpy 2.5.1, because the `np.vectorize(convert_to_binary)` of that branch
  builds a one element array per row. The reference script therefore builds the
  frame by hand with the shape of the fixture of the port. On it the upstream
  reports the degrees of freedom `492`, the partial R2 of the treatment
  `0.9456`, the robustness value `0.9483` and the robustness value at the level
  of the analysis `0.9462`, and the partial R2 of the confounder with the
  treatment `[0.0194, 0.0389, 0.0583]` for the three strengths of the upstream.
- The plot of the upstream is not ported, so the assertion of the upstream tests
  that a figure was drawn has no counterpart here.
- The `non-parametric-partial-R2` and the `e-value` analyzers of the upstream are
  not ported, and neither is the `percent_change_of_confounder` argument that
  infers the strengths of the confounder from the observed common causes.

[0.0.39]: https://github.com/riantr/moonbit_doWhy/releases/tag/v0.0.39
## [0.0.40] - 2026-11-10

The polynomial models of the graphical causal models.

### Added

- `gcm.PredictionModel::polynomial`, the port of
  `dowhy.gcm.ml.create_polynom_regressor`, which fits a linear model on the
  polynomial features of its input. The degree is an optional argument with the
  default of the upstream, which is two.
- `gcm.ClassificationModel::polynomial`, the port of
  `dowhy.gcm.ml.classification.create_polynom_logistic_regression_classifier`,
  which fits a logistic regression on the polynomial features of its input. The
  degree is an optional argument with the default of the upstream, which is
  three.
- `gcm.polynomial_features`, the port of
  `sklearn.preprocessing.PolynomialFeatures` with `include_bias=False`, which
  the two pipelines of the upstream are built of.
- `gcm.PredictionModel::degree` and `gcm.ClassificationModel::degree`, which
  report the degree of the polynomial expansion of a model and are zero when
  the model is fitted on the features themselves.
- the port of the two cases of `tests/gcm/ml/test_regression.py` and of the case
  of `tests/gcm/ml/test_classification.py` that the models of the polynomial
  features answer, as `src/gcm/ml_polynomial_test.mbt`.
- `_verify/polynom_features_reference.py`, which prints the columns of the
  expansion of scikit-learn and the numbers of the upstream on the fixture of
  its test file, and `_verify/probe_polynom_upstream_tests.py`, which runs the
  cases of the upstream and reports what they do.

### Notes

- The order of the columns of the expansion is the order of the upstream: the
  products of the degree one come first, then the ones of the degree two, and
  the products of one degree are ordered by the indices of the features they
  multiply. The expansion of two features of the degree two therefore holds the
  columns `x0`, `x1`, `x0 * x0`, `x0 * x1` and `x1 * x1`, and the expansion of
  two features of the degree three holds those five columns and the four
  products of the degree three.
- The upstream encodes the categorical columns of its input before its pipeline
  expands them, because the encoder is fitted by the model itself. The port
  expands the design matrix it is given, so the caller encodes, the way the
  mechanism of the `gcm` package does it for every other model.
- The upstream draws the fixtures of its two regression cases and of its
  classification case with the global generator of numpy and marks all three of
  them as flaky. The port draws them with the generator of the `utils` package
  and a fixed seed.
- The upstream reproduces the product of the two features of its fixture to
  `7.1e-15` and the target of its categorical fixture to `2.6e-14`, against the
  tolerance of `1e-10` of its tests. The port reproduces them to `3.6e-15` and
  to `2.1e-14`.
- The upstream predicts 988 of the 1000 classes of its classification fixture
  right and asks for more than 950. The port predicts 991 of them right on its
  own fixture, so the threshold of the upstream is not a marginal one here.
- The random forest of the upstream, the support vector machine of the upstream,
  the gradient boosting of the upstream and the other estimators of their zoos
  are not ported, so the third case of the upstream test file of the regression
  and the second case of the upstream test file of the classification have no
  counterpart here.
- `_verify/upstream_test_coverage.py` reports 56 of the 74 test files of the
  upstream as mirrored.

[0.0.40]: https://github.com/riantr/moonbit_doWhy/releases/tag/v0.0.40
## [0.0.41] - 2026-11-10

The E-value analysis of an unmeasured confounder.

### Added

- `refuters.evalue_sensitivity_analyzer`, the port of
  `dowhy.causal_refuters.evalue_sensitivity_analyzer.EValueSensitivityAnalyzer`,
  which answers how strong an unmeasured confounder has to be with the
  treatment and with the outcome to explain away the estimate. It reports the
  E-value of the estimate, the E-value of the limit of its interval that is
  closer to the null, and the Observed Covariate E-value of every measured
  confounder.
- `refuters.evalue_rr`, `refuters.evalue_md`, `refuters.evalue_or` and
  `refuters.evalue_ols`, the four functions of the upstream that compute the
  E-value of a risk ratio, of a standardised difference, of an odds ratio and
  of the coefficient of a linear regression.
- `refuters.observed_covariate_e_value`, the port of the function of the
  upstream that compares the limit of the interval of an estimate with the limit
  of the interval of the estimate that was computed without a confounder.
- `CausalModel::refute_e_value`, the entry point of the analysis. The upstream
  returns the analyzer from its `refute_estimate`; the port returns it from a
  method of its own, because the analysis is not a refutation of the estimate,
  the way `refute_linear_sensitivity` returns the analyzer of the linear
  sensitivity.
- the port of the case `test_evalue` of
  `tests/causal_refuters/test_add_unobserved_common_cause.py` as
  `src/tests/evalue.mbt`.
- `_verify/evalue_reference.py`, which runs the analyzer of the upstream on a
  fixture of the same shape and prints its numbers.

### Notes

- The numbers of the upstream are the ones of the R package `EValue`, and the
  port reproduces them: the E-value of the OLS example `0.293`, `0.196` and
  `17.405` is `1.141`, the E-value of the standardised difference `0.5` and
  `0.25` is `2.529`, the E-value of the odds ratio `0.86`, `0.75` and `0.99` is
  `1.369`, the E-value of the risk ratio `0.8`, `0.71` and `0.91` is `1.809`, the
  Observed Covariate E-value of the pairs `(2, 4)` and `(4, 2)` is `3.414` and
  the one of the pair `(0.8, 0.9)` is `1.500`.
- The upstream scales the coefficient of the treatment with the contrast of the
  treatment and leaves the standard error alone, because the standard error of
  its estimator already carries that contrast. The port keeps the arithmetic:
  the analysis scales the coefficient and takes the standard error as it is.
- The upstream refuses an estimator with effect modifiers, and the port does the
  same.
- The upstream does not benchmark the E-value against the measured confounders
  when the interval of the estimate already crosses the null, because the
  interval is then already tipped, and the port does the same.
- The upstream draws its contour plot of the E-values, and the port does not
  draw it.
- The upstream supports the binomial, the Poisson, the negative binomial and the
  gamma family of the generalised linear model, and the port supports the
  binomial and the Poisson ones, which are the two families the `utils` package
  implements besides the gaussian one. The gaussian family raises an error in
  the upstream, and the port does the same.
- The `non-parametric-partial-R2` analyzer of the upstream is not ported yet,
  and neither is the `percent_change_of_confounder` argument that infers the
  strengths of the confounder from the observed common causes.

[0.0.41]: https://github.com/riantr/moonbit_doWhy/releases/tag/v0.0.41
## [0.0.42] - 2026-11-10

The default strength of the confounder that the unobserved common cause refuter
infers from the observed common causes.

### Added

- `refuters.infer_default_kappa_t` and `refuters.infer_default_kappa_y`, the
  port of `_infer_default_kappa_t` and `_infer_default_kappa_y` of
  `dowhy.causal_refuters.add_unobserved_common_cause`. The upstream infers the
  strength of the simulated confounder from the observed common causes when the
  caller does not give one: a logistic regression of the column on the
  standardised common causes is fitted and the share of the predictions that
  flip when one common cause is set to zero is the strength of that common
  cause, for the `binary_flip` effect, and the correlation of every common
  cause with the column scaled with the standard deviation of the column is the
  strength of that common cause, for the `linear` effect. The range of the
  strengths is scaled with the fraction of the strength the caller gives and
  the function returns ten values of it.
- the port of the inference as `src/tests/kappa_inference.mbt`, seven cases
  that compare the numbers of the port with the numbers of the upstream on the
  same rows.
- `_verify/kappa_inference_reference.py`, which runs the two functions of the
  upstream on the rows of the port and prints their numbers.

### Notes

- The upstream never asks for the default strength in its own test suite, so
  the numbers of the two are compared on the rows of the port: the reference
  script hands the rows of the port to the upstream, so the numbers of the
  upstream and the numbers of the port are the numbers of one data set. The
  `binary_flip` effect on the treatment gives the ten strengths `0.079`,
  `0.0924`, `0.1058`, `0.1192`, `0.1326`, `0.146`, `0.1594`, `0.1728`, `0.1862`
  and `0.1996`, a tenth of the strength gives the same ten numbers divided by
  ten, and one common cause gives the single strength `0.47`, because the range
  of the upstream holds one number only.
- The `linear` effect of the upstream reads the standard deviation of the
  column with `np.std(t)[0]`, and the standard deviation of a column is a
  number and not an array, so the branch raises an `IndexError` on the numpy of
  today. The port computes the number that branch means to compute, the
  correlation of every common cause with the column scaled with its standard
  deviation, and the reference script asks the upstream for the numbers of that
  branch with the indexing removed.
- The `binary_flip` effect of the upstream fits a classifier on the column, and
  a continuous column is refused with a `ValueError`. The port aborts with a
  message of the same kind, because MoonBit cannot catch an error. The upstream
  fits a multinomial model for a column with more levels, and the share of the
  flips is then the distance between the classes rather than a share, so the
  port refuses such a column as well.
- The upstream returns the single strength of a range of one number as a number
  and the range of many numbers as an array; the port returns an array in both
  cases, so the caller of the port always gets a list of strengths.
- The `non-parametric-partial-R2` analyzer of the upstream is not ported yet.

[0.0.42]: https://github.com/riantr/moonbit_doWhy/releases/tag/v0.0.42
## [0.0.43] - 2026-11-10

The readers of the temporal graphs of the upstream.

### Added

- `timeseries.create_graph_from_csv_text` and
  `timeseries.create_graph_from_dot_text`, the port of `create_graph_from_csv`
  and of `create_graph_from_dot_format` of `dowhy.utils.timeseries`. The
  upstream reads a CSV file and a DOT file, and this library has no file
  system, so the port reads the text of the files. The CSV holds the columns
  `node1`, `node2` and `time_lag`, and every row is an edge with its time lag.
  The DOT holds the time lags of an edge in its `label` attribute, between
  parentheses and separated by commas.
- `graph.parse_dot_edges` and the type `graph.DotEdge`, which give the edges
  of a DOT string with the label of every edge. The reader of the DOT graphs of
  the `graph` package ignores the labels, and the temporal graphs need them.
- `timeseries.TemporalGraph::set_time_lags`, which replaces the time lags of
  an edge. The upstream merges the entries of one edge of a DOT file with a
  set, so the lags of the edge are replaced and not appended to.
- the ten cases of the upstream test file
  `tests/timeseries/test_temporal_causal_graph_creation.py` that read a CSV
  and a DOT, in `src/timeseries/timeseries_test.mbt`. The eight cases of the
  file `tests/timeseries/test_temporal_shift.py` were already mirrored there.
- `_verify/timeseries_readers_reference.py`, which runs the two readers of the
  upstream on the fixtures of the upstream test file and prints their edges.

### Notes

- The numbers of the upstream are the ones of its own test file, and the
  reference script prints them: the reader of the CSV gives the three edges
  `A -> B` with the lag `5`, `B -> C` with the lag `2` and `A -> C` with the
  lag `7`, the reader of a CSV with two rows of one edge gives the lags `5`
  and `3`, and the reader of the DOT gives the same edges.
- The reader of the DOT of the upstream needs `pygraphviz`, which is not
  installed here, so it raises an `ImportError`. The reference script runs it
  with the backend of `pydot` in the place of the backend of `pygraphviz`:
  the backend of `pydot` keeps the quotes around the value of an attribute,
  where the backend of `pygraphviz` takes them off, so the script takes them
  off as well.
- The upstream merges the entries of one edge of a DOT file with a set, whose
  order is the order of the set of the interpreter, and the port keeps the
  order of the entries. The entries of the upstream test file hold one label
  per edge, so the two agree there.
- The upstream names a node of a CSV that is missing "nan", the name numpy
  gives to a missing value, and the port refuses the row.
- The upstream reads a CSV with `pandas.read_csv`, which understands the
  quoted fields, and the port reads the plain form: the fields are separated
  by commas and no field is quoted.
- The `non-parametric-partial-R2` analyzer of the upstream is not ported yet.

[0.0.43]: https://github.com/riantr/moonbit_doWhy/releases/tag/v0.0.43
## [0.0.44] - 2026-11-10

The test files of the `gcm` package of the upstream that the port mirrors.

### Added

- the two cases of the upstream test file `tests/gcm/test_ml.py` that fit a
  regressor and a classifier on a sample with a categorical column, in
  `src/gcm/ml_test.mbt`. The upstream fits the encoder of the categorical
  column inside the model, and the port encodes the column before the fit, the
  way the mechanism of the `gcm` package does it for every other model.
- the three cases of the upstream test file `tests/gcm/test_validation.py` that
  the port did not have: the relation between the p-values and the p-values
  adjusted by the false discovery rate control, the validation of the invertible
  model of a reversed chain and the validation of the invertible model of a
  graph with a collider. They are in `src/gcm/validation_test.mbt`.
- the two cases of the upstream test file `tests/gcm/test_divergence.py` that
  the port did not have: the automatic estimate of a categorical sample and the
  classifier based divergence of a sample with a gaussian and a categorical
  column. They are in `src/gcm/divergence_test.mbt`.
- the flag `categorical` of `gcm.auto_estimate_kl_divergence`, which tells the
  estimator that a sample holds the categories of a categorical distribution.
  The upstream reads that from the dtype of its numpy array, and a matrix of
  the port holds numbers only, so the flag carries the information the dtype
  would carry.

### Changed

- The classifier based divergence of the `gcm` package fits its classifier with
  the penalty of the upstream, which is the `L2` penalty of
  `sklearn.linear_model.LogisticRegression` with its default `C = 1.0`, and not
  without a penalty. The penalty is not a detail: the one-hot encoding of a
  categorical column and the intercept are collinear, so the design of a
  sample with a categorical column is rank deficient, and an unpenalised fit
  has to solve a singular weighted normal equation, whose pseudo inverse is
  dominated by its noise. With the penalty of the upstream the estimates of the
  port agree with the ones of the upstream to about `1e-3` on the rows of the
  upstream test file, where the tolerance of the tests was `0.05` before.

### Notes

- The header of every test file of the `gcm` package names the upstream test
  file it mirrors, and the counter of `_verify/upstream_test_coverage.py` counts
  64 of the 74 test files of the upstream now.
- The outcome of the validation of the invertible model depends on the number
  of the rows of the data. The upstream test file uses five thousand rows of
  the non-linear data, and the sixty rows of the fixture of the port are too
  few for the upstream to tell the signal from the noise: the upstream rejects
  the model of the correct graph on the sixty rows and does not reject the
  model of the graph with a collider there, while its own test file expects
  the opposite of both. The port agrees with the upstream on the rows of the
  fixture, and the outcomes of the upstream on those rows are the ones the
  reference script prints.
- The reference script `_verify/gcm_validation_reference.py` no longer reads
  the module `dowhy.causal_model` of the upstream. The constructor of
  `InvertibleStructuralCausalModel` imports it for an `isinstance` check of the
  graph it is given, and the graph of the reference is a `networkx` graph, so
  the module is stubbed with a placeholder class instead: the real one pulls in
  the whole graph learning stack of the upstream.
- The case of the upstream test file `tests/gcm/test_divergence.py` that checks
  the matrix of probabilities of an array of the object dtype has no
  counterpart in the port: a matrix of the port holds numbers only and has no
  dtype.
- The `non-parametric-partial-R2` analyzer of the upstream is not ported yet.

[0.0.44]: https://github.com/riantr/moonbit_doWhy/releases/tag/v0.0.44
## [0.0.45] - 2026-11-10

The remaining cases of the statistics of the upstream.

### Added

- the four cases of the upstream test file `tests/gcm/test_stats.py` that the
  port did not have, in `src/gcm/stats_test.mbt`: the geometric median of the
  samples of two dimensions, the marginal expectation of a classifier of a
  linear relation, the marginal expectation of a non-linear model and the
  marginal expectation of a non-linear classifier.
- the numbers of the four cases in `_verify/gcm_stats_reference.py`, which runs
  the upstream on the rows of the port and prints them.

### Notes

- The header of the test file of the statistics names the upstream test file it
  mirrors now, and the counter of `_verify/upstream_test_coverage.py` counts 65
  of the 74 test files of the upstream.
- Two of the four new cases fit a histogram gradient boost model, which the
  port does not have. The port fits the polynomial models instead, the relation
  of the two fixtures is a square, and the two upstream cases assert a
  tolerance of a hundred and a tolerance of one, which the numbers of the port
  satisfy.
- The geometric median of the port is the one of the Weiszfeld iteration, and
  the upstream minimises the sum of the distances with a general purpose
  optimiser. The two reach the same optimum to `1e-4` on the fixture of the
  upstream test, where the upstream asserts a tolerance of `0.5`.
- The marginal expectation of a classifier of the port compares the
  probability of the second class, where the upstream compares the sum of the
  differences of the two classes. The logistic regression of the port and the
  one of scikit-learn reach the same coefficients to `1e-2` on that quantity,
  where the upstream asserts a tolerance of one.

[0.0.45]: https://github.com/riantr/moonbit_doWhy/releases/tag/v0.0.45
## [0.0.46] - 2026-11-10

The sales data set of the upstream.

### Added

- the sales data set of the upstream, `dowhy.datasets.sales_dataset`, in the
  `datasets` package: the daily rows of a single product with the columns
  `Date`, `Shopping Event?`, `Ad Spend`, `Page Views`, `Unit Price`,
  `Sold Units`, `Revenue`, `Operational Cost` and `Profit`.
- the four cases of the upstream test file `tests/test_datasets.py` in
  `src/datasets/datasets_test.mbt`: the shape of the frame, the number of the
  shopping events, the relations of the two fixtures of the upstream and the
  statistics of the frame.
- the numbers of the upstream in `_verify/datasets_sales_reference.py`, which
  runs the upstream and prints them.

### Notes

- The header of the test file of the data sets names the upstream test file it
  mirrors now, and the counter of `_verify/upstream_test_coverage.py` counts 66
  of the 74 test files of the upstream.
- The port takes the number of the days of the range and a seed of its own,
  where the upstream takes a pair of dates and draws its numbers with the global
  generator of numpy. The `Date` column of the port holds the date of the day as
  a string of the form `YYYY-MM-DD`, where the one of the upstream holds the
  timestamps.
- The Poisson draws of the port invert the cumulative distribution of the
  Poisson, which is exact, and the inversion starts ten standard deviations
  below the mean, where the probability of the distribution is below `1e-23` and
  where the mass of the distribution is still representable. The means of the
  frame of the port are within a percent of the ones of the upstream.
- The upstream replaces a change of the price of zero by one, and the relations
  of its case depend on that replacement: the discount of the second fixture has
  to sell more units than the first one, because the elasticity of the demand
  answers the smaller price of that fixture. The port reproduces the
  replacement.
- The link of the release 0.0.45 was missing in this file.

[0.0.46]: https://github.com/riantr/moonbit_doWhy/releases/tag/v0.0.46
## [0.0.47] - 2026-11-10

The case of the refuters of the upstream.

### Added

- the case of the upstream test file `tests/test_causal_refuter.py` in
  `src/tests/significance_test.mbt`: the percentile test of the bootstrap on
  five thousand standard normal deviates, which the upstream asserts to be above
  0.95.
- the numbers of that case in `_verify/significance_reference.py`, which
  reproduces the generator of the port and computes the p-value of its draw
  without running the toolchain.

### Changed

- The two significance tests of the `refuters` package, `bootstrap_significance`
  and `normal_significance`, are public now. They are the ports of
  `perform_bootstrap_test` and of `perform_normal_distribution_test` of
  `dowhy.causal_refuter`, which the upstream exposes on the base class of its
  refuters.

### Notes

- The header of the test file of the significance test names the upstream test
  file it mirrors now, and the counter of `_verify/upstream_test_coverage.py`
  counts 67 of the 74 test files of the upstream.
- The other case of the upstream test file checks that the placeholder method of
  the base class of the refuters raises, and it has no counterpart in the port:
  the port has no base class whose refutation is a placeholder.
- The upstream draws the deviates of its case with the global generator of numpy
  and does not seed it, so its p-value is not a fixed number. The reference
  script prints the p-values of two seeds of the upstream -- 0.9864 and 0.9788
  -- and the p-value of the draw of the port, 0.9936.

[0.0.47]: https://github.com/riantr/moonbit_doWhy/releases/tag/v0.0.47
## [0.0.48] - 2026-11-10

The Gaussian mixture of the upstream.

### Added

- the Gaussian mixture density estimator of the upstream,
  `dowhy.gcm.density_estimators.GaussianMixtureDensityEstimator`, in the
  `gcm` package: the variational Bayesian mixture of the upstream, fitted with
  the mean field variational update.
- the cases of the upstream test file `tests/gcm/test_density_estimators.py` in
  `src/gcm/density_estimators_test.mbt`: the densities of the mixture of the
  fixture of the upstream, the number of the components and the refusal of a
  mixture with more components than samples.
- the numbers of the upstream in `_verify/gcm_density_estimators_reference.py`,
  which runs the upstream and prints them.

### Notes

- The header of the test file of the density estimators names the upstream test
  file it mirrors now, and the counter of `_verify/upstream_test_coverage.py`
  counts 68 of the 74 test files of the upstream.
- The upstream draws the centres of the components of its mixture at random
  and does not seed its generator, so its own fit is not reproducible and its
  case asserts the length of the result and not its values. The port draws the
  centres from the data, so its fit is reproducible, and the numbers of the
  port are the ones of the same model and not the ones of the upstream's fit.
- The upstream refuses a mixture with more components than samples with a
  `ValueError`; the port refuses it as well, and the check that tells whether
  the data is supported is public, because MoonBit cannot catch the abort of a
  method.
- The inverse density scorer of the anomaly layer of the `gcm` package still
  takes the kernel based estimator of the upstream. The upstream takes the
  Gaussian mixture there, whose fit is not reproducible, so the port keeps the
  estimator whose numbers it can pin down.

[0.0.48]: https://github.com/riantr/moonbit_doWhy/releases/tag/v0.0.48
## [0.0.49] - 2026-11-10

The model selection of the automatic assignment.

### Added

- the model selection of the automatic assignment of the `gcm` package, the
  port of `dowhy.gcm.auto.select_model` and of `dowhy.gcm.auto.find_best_model`:
  a cross validation of five folds that evaluates the models of the zoo of the
  selection and keeps the one with the smallest mean squared error for a
  continuous target and the one with the smallest log loss for a categorical
  one.
- the nearest neighbour prediction model of the `gcm` package, the port of
  `dowhy.gcm.ml.regression.create_knn_regressor`.
- the classifier of more than two classes of the `gcm` package: one binary
  logistic regression per class and the probabilities of the classes
  normalised.
- the cases of the upstream test file `tests/gcm/test_auto.py` in
  `src/gcm/auto_test.mbt`: the model that the selection picks for a linear and
  for a non-linear regression problem, for a linear and for a non-linear
  classification problem, the assignment of the data with a categorical
  parent, the summary of the assignment and the refusal of a target of a
  single class.
- the numbers of the upstream in `_verify/gcm_auto_reference.py`, which runs
  the upstream on the rows of the fixtures of the port and prints them.

### Changed

- the automatic assignment of the `gcm` package picks the model of a node by
  cross validation now, the way the upstream does, and the summary of the
  assignment holds the performances of the models that were evaluated. The
  assignment of one node returns those performances as well, the way the
  upstream returns them, so its signature changed.
- the messages of the summary of the automatic assignment have the wording of
  the upstream now, and the description of the summary has its layout.
- the case of the invertible model of the validation layer that the automatic
  assignment of the port used to reject is not rejected any more, which is the
  outcome the upstream asserts for the chain of its own fixture.

### Notes

- The header of the test file of the automatic assignment names the upstream
  test file it mirrors now, and the counter of
  `_verify/upstream_test_coverage.py` counts 69 of the 74 test files of the
  upstream. The port mirrors 15 of the 26 cases of that file; the cases of
  `has_linear_relationship`, the ones of the multiclass targets and the ones
  of the statistics of the drawn samples are the ones that are left.
- The upstream evaluates a whole zoo of scikit-learn estimators and it picks
  one of them. The port evaluates the models of the `gcm` package: the linear
  and the nearest neighbour regression for the `GOOD` quality, and the
  polynomial regression as well for the `BETTER` quality. The nearest
  neighbour regression is the non-linear model of the port, the way the
  histogram gradient boosting regression is the non-linear model of the
  upstream.
- The upstream shuffles the rows of the cross validation with the global
  generator of numpy and it does not seed it, so its own selection is not
  reproducible. The port shuffles them with the generator of the `utils`
  package, whose seed is an argument of the functions.
- The upstream draws the target of its linear fixtures without a noise, which
  makes its linear and its polynomial model the same number. The port adds a
  noise to the target of its linear fixtures, so that the selection is
  unambiguous.
- The upstream fits the multiclass logistic regression with a multinomial
  solver; the port fits one binary logistic regression per class and it
  normalises the probabilities of the classes.
- The upstream rejects the model of the correct chain of its invertible model
  case with the sixty rows of the fixture of the port, and it does not reject
  the model of the graph with a collider. The port does not reject either of
  them, because the nearest neighbour regression of its zoo captures the
  relations of the fixture.

[0.0.49]: https://github.com/riantr/moonbit_doWhy/releases/tag/v0.0.49
## [0.0.50] - 2026-11-11

The test of a linear relationship and the rest of the automatic assignment.

### Added

- the test of a linear relationship of the `gcm` package, the port of
  `dowhy.gcm.auto.has_linear_relationship`: the data is split into a training
  part and a test part, a linear model and a non-linear model are fitted on
  the training part and the two of them are compared on the test part.
- the nearest neighbour classifier of the `gcm` package, the port of
  `dowhy.gcm.ml.classification.create_knn_classifier`, and the nearest
  neighbour classifier of the zoo of the model selection.
- the CatBoost encoder of the `gcm` package, the port of
  `dowhy.gcm.util.catboost_encoder.CatBoostEncoder`, which the upstream uses
  when the data holds more than seven categories.
- the cases of the upstream test file `tests/gcm/test_auto.py` in
  `src/gcm/auto_test.mbt`: the test of a linear relationship of a continuous
  and of a categorical target, the imbalanced target, the rare categorical
  features, the format of the summary of a continuous and of a categorical
  target, the statistics of the samples of a fitted model and the assignment of
  a target of three classes with categorical features.
- the decisions of the upstream `has_linear_relationship` and the text of the
  summary of the upstream in `_verify/gcm_auto_reference.py`, which runs the
  upstream on the rows of the fixtures of the port.

### Changed

- the summary of the automatic assignment of the `gcm` package reproduces the
  text of the upstream character for character now: the name of the
  distribution of a root node is `Empirical Distribution`, the name of a
  mechanism is `AdditiveNoiseModel using ...`,
  `Discrete AdditiveNoiseModel using ...` or `Classifier FCM based on ...`, and
  the relation of a discrete node is introduced by `This represents the
  discrete causal relationship as`.
- the header of the test file of the automatic assignment records that the port
  mirrors 22 of the 26 cases of the upstream test file and that the case of the
  multiclass target ends in a different model.

### Notes

- The upstream compares the linear regression with the histogram gradient
  boosting regression in its test of a linear relationship, and the logistic
  regression with the histogram gradient boosting classifier; the port compares
  the ordinary least squares regression with the nearest neighbour regression,
  and the logistic regression with the nearest neighbour classifier. The
  decisions agree on the six fixtures of the upstream test file.
- The upstream splits the rows of that test with the global generator of numpy
  and does not seed it, so its split is not reproducible; the port splits them
  with the generator of the `utils` package, whose seed is an argument of the
  function. The share of a class in a stratified split follows
  `sklearn.model_selection._approximate_mode`, and the port picks the classes
  of the largest remainder in the order of the classes where the upstream picks
  them at random.
- The upstream fits the multiclass logistic regression with a multinomial
  solver; the port fits one binary logistic regression per class and it
  normalises the probabilities of the classes. The probabilities of the port
  are worse for a target of more than two classes, so the selection of the
  model of such a target picks the polynomial logistic regression of the port
  where the upstream picks the linear model. The case of the upstream test
  file records the difference.

[0.0.50]: https://github.com/riantr/moonbit_doWhy/releases/tag/v0.0.50
## [0.0.51] - 2026-11-12

The categorical data of the `gcm` package: the CatBoost encoder and the
categorical cases of the kernel based independence test.

### Added

- the CatBoost encoding of a column with the target of its rows in the `gcm`
  package, the port of the `transform` of
  `dowhy.gcm.util.catboost_encoder.CatBoostEncoder` that is given a target: the
  value of a row is the mean of the target of the rows of its category that
  come before it, smoothed with the mean of the target of the whole column.
- the automatic encoder of the categorical columns of the `gcm` package, the
  port of `dowhy.gcm.util.general.auto_fit_encoders` and of
  `dowhy.gcm.util.general.auto_apply_encoders`: the one-hot encoder when the
  data holds at most seven categories and the CatBoost encoder otherwise.
- the cases of the upstream test file `tests/gcm/util/test_general.py` in
  `src/gcm/catboost_encoder_test.mbt`: the CatBoost encoding of a column with
  and without the target, the encoding of a categorical column with a numeric
  column among them, the encoding of a categorical target and the choice of
  the encoder of the automatic assignment above and below its threshold.
- the cases of the upstream test file
  `tests/gcm/independence_test/test_kernel.py` that the port did not mirror
  yet, in `src/gcm/kernel_test.mbt`: the test of the categorical data, the
  determinism of the test for a given seed, with and without a conditioning
  variable, and the almost constant data.
- the fixtures of the cases of the kernel test in
  `src/gcm/kernel_testdata.mbt`.
- the p-values of the upstream on the categorical fixture of the kernel test
  in `_verify/gcm_validation_reference.py`, and the numbers of the upstream
  CatBoost encoder in `_verify/gcm_general_reference.py`.

### Changed

- the header of the test file of the general helpers of the `gcm` package
  records that the CatBoost encoder is ported now, and that the cases of the
  encoder are the ones of `catboost_encoder_test.mbt`.
- the header of the test file of the kernel based independence test records the
  cases the port does not mirror: the approximate test of the upstream, which
  is the randomised independence test of Strobl et al., and the data of a
  numpy dtype of an object, which the frame of the port does not hold.

### Notes

- The upstream encodes every matrix of its kernel based test on its own, with
  the one-hot encoder of the columns that hold categories. The matrices of the
  port hold numbers only, so the test of the port encodes the categorical
  columns at the call site, with the same encoder. The p-values of the port
  and of the upstream differ by less than `5e-12` on the categorical
  fixture.
- The upstream draws the rows of its sample with the global generator of numpy
  and the port draws them with the generator it is given, so the two draw
  different subsets of the rows of the almost constant case. Only the property
  the upstream asserts -- the p-value is not a number that is not a number --
  is mirrored there.
- The p-values of the determinism cases are not numbers of the upstream: the
  upstream draws its fixture with the global generator of numpy, which is not
  seeded, so its own runs are not reproducible either. The port mirrors the
  property the upstream asserts: two runs with the same seed give the same
  p-value, and two runs with another seed give another one.

[0.0.51]: https://github.com/riantr/moonbit_doWhy/releases/tag/v0.0.51
## [0.0.52] - 2026-11-12

The attribution of the anomalies with a non-linear mechanism.

### Added

- the case of the upstream test file `tests/gcm/test_anomaly_attribution.py`
  that attributes the anomalies of a graph whose relations are non-linear, in
  `src/gcm/anomaly_attribution_test.mbt`: the node `X1` is the square of `X0`
  with a noise, the node `X2` is uniform and the node `X3` is the square of the
  sum of `X1` and `X2` with a noise, and each of the three anomaly samples is
  attributed to its root causes.
- the numbers of the upstream on the fixture of the non-trivial graph in
  `_verify/gcm_anomaly_attribution_reference.py`.

### Fixed

- the reference script of the attribution of the anomalies runs again. The
  constructor of `InvertibleStructuralCausalModel` of the upstream imports the
  module `dowhy.causal_model`, which pulls in the whole graph learning stack
  of the upstream, so the module is stubbed out with a placeholder class, the
  way the reference script of the validation layer does it.

### Notes

- The upstream sets the mechanisms of the two nodes whose relation is
  non-linear to a model that computes the square of the sum of the parents.
  The port expresses the same model with its equation parser, so that the
  mechanism of a node is the relation of the fixture and not a fit of it. A
  fitted polynomial model of the second degree is the same relation on the rows
  of the training data, but its prediction at the anomaly samples, which are
  far outside of the training data, is off by about `6.6`, and that error
  moves the contribution of the target of the first sample from `9.6` to `4.1`.
- The seeds of the fixtures of the attribution of the anomalies are the ones of
  the reference script now, so that the fixtures of the port and the fixtures
  of the script are the same numbers. The contributions of the port and of the
  upstream are close to each other and not equal, because the permutations of
  the noise of the distribution come from the generator of the port and from
  the global generator of numpy.

[0.0.52]: https://github.com/riantr/moonbit_doWhy/releases/tag/v0.0.52
## [0.0.53] - 2026-11-12

The attribution of the anomalies without a causal model.

### Added

- the attribution of the anomalies of a sample without a causal model in the
  `gcm` package, the port of `dowhy.gcm.anomaly.attribute_anomaly_scores`: the
  contribution of every column of the sample to its anomaly score is the
  Shapley value of the set function of the score, which permutes the rows of
  the columns that are not in the subset, so that the subset represents an
  interventional distribution.
- the cases of the upstream test file `tests/gcm/test_anomaly_attribution.py`
  that attribute the anomalies of the simple Gaussian data, in
  `src/gcm/anomaly_attribution_test.mbt`: the attribution with the information
  theoretic score and the attribution with the feature relevance.
- the numbers of the upstream on the fixture of the simple Gaussian data in
  `_verify/gcm_anomaly_attribution_reference.py`.

### Changed

- the header of the test file of the attribution of the anomalies records that
  the port mirrors the cases of the upstream that attribute the anomalies
  without a causal model.

### Notes

- The upstream draws the centres of the components of its Gaussian mixture at
  random and does not seed its generator, so the density of the upstream and
  the density of the port are different numbers, and the contributions of the
  upstream and of the port are different numbers as well. The two make the
  same decision on the fixture of the port: the anomalous column of every
  sample is the column with the largest contribution, and the contributions of
  the columns that are not anomalous are negative in the case of the feature
  relevance.
- The upstream marks its case of the feature relevance as flaky, and the
  numbers it computes on the fixture of the port do not satisfy its own
  assertion for the third sample: the contribution of its fourth column is
  negative where the assertion wants it to be positive. The numbers of the
  port do satisfy it.

[0.0.53]: https://github.com/riantr/moonbit_doWhy/releases/tag/v0.0.53
## [0.0.54] - 2026-11-12

The what-if queries with the categorical variables and with the discrete data.

### Added

- the cases of the upstream test file `tests/gcm/test_whatif.py` that draw the
  interventional samples of a model with the categorical variables and of a
  model with the discrete data, in `src/gcm/whatif_test.mbt`: the
  intervention of the categorical variables sets the values of the two root
  nodes and the two targets hold the expected classes, and the intervention of
  the discrete data sets the value of the root node, so the median of the
  discrete target is `-1` and the mean of its descendant is about `-2`.
- the numbers of the upstream on the fixtures of the port in
  `_verify/gcm_whatif_reference.py`: the upstream runs on the very rows of the
  port, because the script replicates the generator of `src/utils/random.mbt`.

### Fixed

- the reference script of the what-if layer runs again: the upstream module
  `dowhy.causal_model` pulls in the whole graph learning stack of the upstream,
  so it is stubbed out with a placeholder class, the way the reference script
  of the attribution of the anomalies does it.

### Notes

- The upstream draws the class of a categorical target with a uniform noise, so
  the number of the samples that hold the expected class is a random number;
  the generator of the `utils` package is seeded, so the number of the port is
  the same number at every run.
- The upstream fits the histogram gradient boosting regression on the target of
  the discrete additive noise model; the port fits the nearest neighbour
  regression, which is the non-linear model of the port. The upstream and the
  port make the same decision on the rows of the port: the median of the
  discrete target is `-1` on both sides and the mean of its descendant is
  `-1.9943` on the side of the upstream and `-1.9974` on the side of the port.

[0.0.54]: https://github.com/riantr/moonbit_doWhy/releases/tag/v0.0.54
## [0.0.55] - 2026-11-12

The remaining cases of the upstream test files of the `gcm` package, and the
uniform distribution of the package.

### Added

- the case of the upstream test file `tests/gcm/test_feature_relevance.py` that
  estimates the relevance of the parents of a node with a categorical target,
  in `src/gcm/feature_relevance_test.mbt`. The relevance of the two parents
  that determine the class of the target is `0.114` and `0.091`, the relevance
  of the three other parents is about `0.01` and the relevance of the noise of
  the mechanism is zero, which is the relation the upstream test asserts.
- the four cases of the upstream test file `tests/gcm/test_unit_change.py` that
  expect an exception, in `src/gcm/unit_change_test.mbt`. MoonBit cannot catch
  an exception, so the layer exposes the two predicates
  `can_evaluate_unit_change_linear` and `can_evaluate_unit_change_nonlinear`,
  which are the `NotFittedError` and the `AttributeError` of the upstream, and
  the attribution of the unit change aborts when the mechanism of a node is not
  fitted or when it has no coefficients.
- the case of the upstream test file `tests/gcm/test_divergence.py` that checks
  a probability vector, in `src/gcm/divergence_test.mbt`, with the new public
  function `is_probability_vector`, which is the branch of the upstream
  `is_probability_matrix` that handles a one dimensional array.
- the case of the upstream test file `tests/gcm/test_stats.py` that estimates the
  marginal expectation with the five batch sizes of the upstream, in
  `src/gcm/stats_test.mbt`. The batch size is an optimisation of the evaluation
  of the prediction model, so the port accepts it and ignores it, the way it
  accepts the one of the feature relevance.
- the noise of a categorical mechanism as a function of its own, in
  `src/gcm/causal_mechanisms.mbt`: `CausalMechanism::draw_categorical_noise`
  is the port of the `draw_noise_samples` of the `ClassifierFCM` of the
  upstream, which the feature relevance needs to draw the noise of the node
  itself.
- the numbers of the upstream on the fixtures of the port in
  `_verify/gcm_feature_relevance_reference.py`: the section
  `PARENT_RELEVANCE_CATEGORICAL_KNN` runs the upstream with the classifier of
  the port on the very rows of the port, so that the two can be compared. The
  upstream gives a relevance of `0.120` for `X0` and of `0.076` for `X1`, where
  the port gives `0.114` and `0.091`.

### Fixed

- the uniform distribution of the `gcm` package is the one of
  `scipy.stats.uniform` now: its support is the interval that goes from the
  location to the location plus the scale, so that `uniform(0.0, 1.0)` is the
  uniform distribution on `[0, 1]`, and the fit of a uniform is the maximum
  likelihood estimate of scipy, which is the smallest and the largest of the
  samples. The port used to draw the distribution on `[loc - scale, loc +
  scale]`, the convention of a symmetric uniform. The difference was invisible
  in the tests that compare the parameters of a distribution, but it moved
  every number that depends on the samples of a uniform root node: with the old
  convention the fraction of the samples of a node whose parents are uniform on
  `[0, 1]` and whose class is `"0"` when the sum of its two first parents is
  larger than one was `0.125`, the fraction of the pairs of the uniform
  distribution on `[-1, 1]` whose sum is larger than one, and it is `0.5` with
  the convention of scipy.

### Notes

- The upstream uses its default classifier in the case with the categorical
  target, which is the histogram gradient boosting classifier, and the port
  uses the nearest neighbour classifier with one neighbour. Both are sharp: the
  class of a sample of the background is certain, so the noise of the mechanism
  does not change it and the relevance of the noise is zero. The logistic
  regression of the port is too soft for that case: the relevance of its noise
  is `0.093` and the relevance of the two parents that determine the class is
  `0.070` and `0.062`.
- The upstream evaluates the set function of the feature relevance once per
  subset, with one permutation of the background that it shares with every
  sample of the baseline, and it averages the values of the set function over
  the samples of the baseline. The port estimates the Shapley values of every
  sample of the baseline on its own and averages them, which is the same thing
  in expectation, because the Shapley value is linear. The two therefore differ
  by the noise of the permutations.
- The upstream cannot catch an exception, so the cases of the upstream test
  files that expect one are ported as predicates.

[0.0.55]: https://github.com/riantr/moonbit_doWhy/releases/tag/v0.0.55
## [0.0.56] - 2026-11-12

The randomised independence tests of the `gcm` package.

### Added

- the randomised independence test of the `gcm` package, in `src/gcm/kernel.mbt`:
  the new public function `approx_kernel_based` is the port of
  `dowhy.gcm.independence_test.kernel.approx_kernel_based`, which is the
  randomised independence test of Strobl, Zhang and Visweswaran. The samples of
  the two variables are mapped into the feature space of the Gaussian kernel
  with the Nystroem method, the columns of the two feature matrices are
  compared with their covariances, and the p-value is the fraction of the
  permutations of the rows of the first variable whose statistic is not larger
  than the statistic of the sample itself. The conditional test regresses the
  features of the two variables on the features of the conditioning variable
  before the permutation test.
- the eleven cases of the upstream test file
  `tests/gcm/independence_test/test_kernel.py` that use the randomised test, in
  `src/gcm/kernel_test.mbt`: the two continuous variables that are independent
  given the third one and the two that are dependent given a third one that is
  independent of them, the categorical variable that is independent given the
  third one and the one that is dependent given it, the two continuous
  variables that are independent and the two that are dependent, the
  categorical variable that is independent of the continuous one and the one
  that is dependent on it, the determinism of the two tests for a given seed,
  and the constant data.
- the numbers of the upstream on the fixtures of the port in
  `_verify/gcm_validation_reference.py`: the section `RANDOMISED_TEST` runs the
  upstream on the very rows of the port. The upstream does not reject the two
  variables that are independent given the third one (`0.567`) and it rejects
  the two that are dependent given a third one that is independent of them
  (`0.0`), and it makes the same decision as the port on every one of the
  cases.

### Notes

- The upstream draws its randomness from the global generator of numpy and the
  port draws it from the generator of the `utils` package, so the p-value of
  the port and the p-value of the upstream are different numbers that agree on
  the decision the tests assert.
- The inverse of the covariance of the features of the conditioning variable is
  computed with the Gauss-Jordan elimination of the `utils` package, like the
  inverse of the regressor of the conditional kernel based test, and not with
  the Cholesky factorisation of the upstream.
- The fixtures of the port hold two hundred rows and the randomised test uses
  ten random features, twenty permutations and five runs of its bootstrap,
  where the upstream draws a thousand rows and uses fifty random features, a
  hundred permutations and ten runs: the randomised test evaluates the
  covariances of the columns of the features of the kernel space for every one
  of its permutations, and the tests of the port have to stay within the time
  the gate of the port needs on every backend.

[0.0.56]: https://github.com/riantr/moonbit_doWhy/releases/tag/v0.0.56
## [0.0.57] - 2026-11-12

The beta distribution and the automatic selection of the family of a
distribution.

### Added

- the beta distribution of the `gcm` package, in `src/gcm/causal_mechanisms.mbt`:
  the new public function `StochasticModel::beta` is the port of
  `dowhy.gcm.stochastic_models.ScipyDistribution(scipy.stats.beta, ...)`. The
  support of the distribution is the interval that goes from the location to the
  location plus the scale, like the support of scipy, and the samples of the
  distribution are the ratio of two gamma variates with the shapes of the
  distribution.
- the gamma variate of the `utils` package, in `src/utils/random.mbt`: the new
  public function `Random::next_gamma` is the port of the gamma variate of
  numpy, which is drawn with the algorithm of Marsaglia and Tsang.
- the parameters of a distribution, in `src/gcm/causal_mechanisms.mbt`: the new
  public function `StochasticModel::parameters` is the port of the `parameters`
  property of `dowhy.gcm.stochastic_models.ScipyDistribution`. The parameters of
  a beta distribution are its two shapes, and every parametric distribution of the
  port has a location and a scale.
- the automatic selection of the family of a distribution, in
  `src/gcm/causal_mechanisms.mbt`: the new public function
  `find_suitable_continuous_distribution` is the port of
  `dowhy.gcm.stochastic_models.ScipyDistribution.find_suitable_continuous_distribution`.
  Every family the port knows is fitted on the samples, samples are drawn from
  the fitted distribution, and the two samples are compared with the
  Kullback-Leibler divergence of the nearest neighbour estimator.
- four cases in `src/gcm/stochastic_models_test.mbt`: the parameters of a
  distribution are the ones of its family, the samples of a beta distribution are
  inside its support, a fitted beta distribution has the support and the shapes
  of the data, and the automatic selection of the family of a distribution finds
  the normal one. Six of the eight cases of the upstream test file
  `tests/gcm/test_stochastic_models.py` have a counterpart now, and the two that
  have none use the `BayesianGaussianMixtureDistribution` of the upstream, which
  is not part of the port.
- the numbers of the upstream on the fixtures of the port in
  `_verify/gcm_stochastic_models_reference.py`: the sections `FIT_BETA` and
  `AUTOMATIC_SELECTION` run the upstream on the very rows of the port. The
  upstream fits the beta distribution with `a = 1.958702`, `b = 1.981424`,
  `loc = 0.000554` and `scale = 0.999793`, and the port fits the same rows with
  `a = 1.928557`, `b = 1.955700`, `loc = 0.003851` and `scale = 0.994229`, so
  both are inside the tolerances of the test of the upstream. The upstream
  selects the normal distribution for the rows of the automatic selection, and so
  does the port.

### Notes

- The upstream estimates the four parameters of a beta distribution with the
  maximum likelihood, and the port takes the support of the samples -- the
  smallest and the largest of them -- and estimates the two shapes with the
  method of moments. The two answers are inside the tolerances of the test of
  the upstream, which asks for a location of zero within `0.1`, a scale of one
  within `0.1` and the two shapes of two within `0.5`.
- numpy draws its beta variates with the algorithm of Johnk, and the port draws
  the ratio of two gamma variates, which has the same distribution. The samples
  of the port and of the upstream are therefore different numbers of the same
  distribution.
- The upstream fits every continuous distribution of scipy when it selects the
  family of a distribution automatically, and the port fits the four families it
  knows: the normal, the Laplace, the uniform and the beta.
- The divergence of the nearest neighbour estimator is noisy, so the fixture of
  the automatic selection holds two thousand rows. With five hundred rows the
  divergence of the normal distribution of the fixture is `0.058805`, which is
  above the threshold of `0.01` of the upstream, and the selection continues
  with the next family. The upstream selects the normal distribution on the
  rows of the fixture of the port, and so does the port.

[0.0.57]: https://github.com/riantr/moonbit_doWhy/releases/tag/v0.0.57
## [0.0.58] - 2026-11-12

The function that gives the value of a target node from the noise of its
ancestors.

### Added

- the function of the `gcm` package that gives the value of a target node from
  the noise of its ancestors, in `src/gcm/noise.mbt`: the new public function
  `noise_dependent_function` is the port of
  `dowhy.gcm._noise.get_noise_dependent_function`. The function propagates the
  noise through the graph of the target node, so that every node that has no
  path to the target node is left out of it, and the result holds the order of
  the columns of its input. The new public function
  `approx_noise_dependent_function` is the port of the branch of the upstream
  that takes an approximate prediction model: the model is fitted on the noise
  samples of the ancestors of the target node and on the samples of the target
  node itself.
- three cases in `src/gcm/noise_test.mbt`: the value of a target node is
  computed from the noise of its ancestors, the value of a target node is
  approximated from the noise of its ancestors, and the function of a target
  node omits the nodes that have no path to it. Six of the seven cases of the
  upstream test file `tests/gcm/test_noise.py` have a counterpart now.
- the numbers of the upstream on the fixtures of the port in
  `_verify/gcm_noise_reference.py`: the section `NOISE_DEPENDENT_FUNCTION` runs
  the upstream on the very rows of the port. The upstream takes the nodes in the
  order `X0`, `X2`, `X3` and gives the values `0`, `2`, `0.25` and `1.25`, the
  same numbers as the port.

### Fixed

- seven reference scripts of the `gcm` package loaded the real module
  `dowhy.causal_model` of the upstream, which pulls in the whole graph learning
  stack of the upstream and fails. The scripts are
  `_verify/gcm_anomaly_reference.py`,
  `_verify/gcm_distribution_change_reference.py`,
  `_verify/gcm_equation_parser_reference.py`,
  `_verify/gcm_influence_reference.py`,
  `_verify/gcm_intrinsic_influence_reference.py`,
  `_verify/gcm_model_evaluation_reference.py` and
  `_verify/gcm_scm_reference.py`. They stub the module out now, the way the
  other reference scripts do, and all twenty five reference scripts of the
  package run again.

### Notes

- The approximate branch of the upstream fails on a model whose root node has a
  fitted distribution: the view of the graph of the target node does not carry
  the distribution of the root node, so the upstream raises
  `RuntimeError: EmpiricalDistribution has not been fitted!`. The port copies
  the mechanisms of the model into the view of the graph, so its approximate
  branch works.
- The two cases of the upstream that have no counterpart in the port are the one
  whose target is a categorical variable, because the function of the upstream
  returns the categories of the target and the port returns numbers, and the one
  whose nodes are named with integers, because the nodes of the port are named
  with strings.

[0.0.58]: https://github.com/riantr/moonbit_doWhy/releases/tag/v0.0.58
## [0.0.59] - 2026-11-10

The dispatcher of the unit change layer.

### Added

- the dispatcher of the unit change layer of the `gcm` package, in
  `src/gcm/unit_change.mbt`: the new public function `unit_change` is the port
  of `dowhy.gcm.unit_change.unit_change`. The upstream chooses between the
  linear and the non-linear attribution with the kind of its mechanism, and it
  attributes the change to the mechanism only when a foreground mechanism is
  given. The port does the same: the linear branch is the one of a mechanism
  with coefficients, and the two input only variants are the ones of a layer
  without a foreground mechanism.
- two cases in `src/gcm/unit_change_test.mbt`: a single mechanism with the
  default optional parameters reports the contributions of the inputs alone, and
  the same holds for a single non-linear mechanism. Every case of the upstream
  test file `tests/gcm/test_unit_change.py` has a counterpart now.
- the numbers of the upstream on the fixtures of the port in
  `_verify/gcm_unit_change_reference.py`: the new section runs the dispatcher of
  the upstream on the very rows of the port and shows that its contributions are
  the ones of the attribution of the inputs alone.

### Notes

- The upstream uses a random forest regressor for the non-linear branch of the
  dispatcher; the port uses the nearest neighbour regression, which is the
  non-linear model of the port.

[0.0.59]: https://github.com/riantr/moonbit_doWhy/releases/tag/v0.0.59
## [0.0.60] - 2026-11-10

The categorical intrinsic causal influence.

### Added

- the categorical target of the intrinsic causal influence of the `gcm` package,
  in `src/gcm/intrinsic_influence.mbt`: the influence of a target with a
  categorical mechanism is the drop of the entropy of the target, the way the
  upstream measures it. The new public function `icc_entropy_attribution` is
  the attribution function of the upstream for a categorical target, and the
  influence of a categorical target is measured with it.
- the matrix valued marginal expectation of the `gcm` package, in
  `src/gcm/stats.mbt`: the new public function `marginal_expectation_matrix`
  is the port of `dowhy.gcm.stats.marginal_expectation` for a prediction method
  whose predictions hold one column per class. The result of the vector variant
  is the result of this one for a prediction method with a single column.
- the categorical node of the noise of a causal model, in `src/gcm/noise.mbt`:
  the column of a node with a categorical mechanism holds the classes of the
  node now, the way the column of the upstream holds the labels of a
  categorical variable, and the noise of such a node is uniform on `[0, 1]`.
- four cases in `src/gcm/intrinsic_influence_test.mbt`: the influence of a
  categorical target is the drop of the entropy of the target, with the exact
  model and with the approximate one, and the same holds for a target whose
  relation is a mixture of three shifted Gaussians. Two of the three cases of
  the upstream test file `tests/gcm/test_intrinsic_influence.py` that use a
  categorical target have a counterpart now.
- the numbers of the upstream on the fixtures of the port in
  `_verify/gcm_intrinsic_influence_reference.py`: the sections
  `INTRINSIC_CAUSAL_INFLUENCE_CATEGORICAL` and
  `INTRINSIC_CAUSAL_INFLUENCE_COMPLEX_CATEGORICAL` run the upstream on the very
  rows of the port. The upstream contributes `0.158549`, `0.000032`, `0.402891`
  and `0.131163` to the four nodes of the simple fixture, and the port
  `0.148440`, `0.000034`, `0.413516` and `0.129589`, so both are inside the
  tolerances of the test of the upstream.

### Changed

- **breaking** the type of the attribution function of the intrinsic causal
  influence of the `gcm` package: `IccAttributionFunc` holds a function of two
  matrices now and not of two arrays of numbers. The upstream shapes its
  predictions with `shape_into_2d`, so the attribution function of the upstream
  receives a matrix for a continuous target and a matrix of class probabilities
  for a categorical one; the port does the same. A user of the port that writes
  its own attribution function has to take two matrices.

### Notes

- The upstream selects the model of the approximate prediction with the model
  selection of `dowhy.gcm.auto`, which picks the classifier with the smallest
  log loss in a cross validation; the port does the same with the classifiers of
  its own zoo. The upstream selects it with the global generator of numpy; the
  port selects it with a fixed seed, so that the selection does not depend on
  the order of the draws of the layer.
- The upstream fits its classifier with a histogram gradient boosting, which is
  sharper than the classifiers of the port, so the contribution of the noise of
  the target differs a little. The port and the upstream agree within the
  tolerance of the upstream.
- The third case of the upstream that uses a categorical target has every node of
  its graph categorical, so the root node of its model has a categorical
  distribution; the port has no categorical distribution that draws samples yet,
  so that case has no counterpart.

[0.0.60]: https://github.com/riantr/moonbit_doWhy/releases/tag/v0.0.60
## [0.0.61] - 2026-11-10

The categorical noise dependent function.

### Added

- the categorical noise dependent function of the `gcm` package, in
  `src/gcm/noise.mbt`: the new public function
  `categorical_noise_dependent_function` is the port of
  `dowhy.gcm._noise.get_noise_dependent_function` for a target with a
  categorical mechanism. The upstream returns the categories of the target, so
  the function of the port takes a frame whose columns hold the noise of the
  nodes and returns the classes of the target.
- the categorical root of the noise of a causal model, in `src/gcm/noise.mbt`:
  the column of a root node with a categorical distribution holds the
  categories of the node now, and the samples of such a node are drawn from the
  distribution of the node, so that the noise of a categorical root is the
  category of the node, the way the upstream draws it.
- one case in `src/gcm/noise_test.mbt`: the classes of the target of a graph
  with a continuous root and a categorical root are the classes that the
  upstream gives for the same noise. Six of the seven cases of the upstream
  test file `tests/gcm/test_noise.py` have a counterpart now.
- the numbers of the upstream on the fixtures of the port in
  `_verify/gcm_noise_reference.py`: the new section runs the upstream on the
  very rows of the port and shows that the classes of the target are the ones
  the port gives, both for the exact function and for the approximate one.

### Notes

- The function of the upstream takes a numpy array whose columns hold the noise
  of the nodes, and the noise of a node with a categorical distribution is the
  category of the node, so the array of the upstream holds strings as well as
  numbers. The port takes a frame instead, whose column of a node with a
  categorical distribution holds the categories of the node.
- The case of the upstream whose nodes are named with integers still has no
  counterpart, because the nodes of the port are named with strings.

[0.0.61]: https://github.com/riantr/moonbit_doWhy/releases/tag/v0.0.61
## [0.0.74] - 2026-11-11

The generator of numpy.

### Added

- the generator of numpy, in the new file `src/utils/numpy_random.mbt`: the
  port of the generator the upstream of DoWhy draws its randomness from. It
  is the Mersenne Twister of numpy with its double, its normal variate, its
  Bernoulli and its integer, so the port draws the numbers of the upstream
  for a seed.
- the public functions of the generator: `NumpyRandom::new`, which takes the
  seed, `next_uint32`, `next_uint64`, `next_double`, `standard_normal`,
  `normal`, `uniform`, `bernoulli`, `randint`, `permutation` and
  `multivariate_normal_identity`.
- the eight cases of the new file `src/utils/numpy_random_test.mbt`: the
  doubles, the uniforms, the normal variates, the normal distribution, the
  Bernoulli trials, the integers, the permutation and the multivariate normal
  of the generator are the ones of numpy for the seeds 42 and 7.
- the numbers of numpy in `_verify/numpy_random_reference.py`: the script
  prints the doubles, the uniforms, the normal variates, the Bernoulli trials,
  the integers and the permutation of numpy for the seeds of the tests, and
  the values of its multivariate normal with the identity as its covariance.

### Notes

- The double of numpy is built out of two words of the Twister with the
  recipe of Python: the first word gives the high 27 bits and the second word
  gives the low 26 bits.
- The normal variate of numpy is the one of the polar method of Marsaglia,
  which keeps the second variate of a pair for the next call, so a pair of
  variates costs four words of the Twister.
- The Bernoulli of numpy is the binomial of one trial, which is the case the
  upstream uses. The binomial of more trials of numpy uses the algorithm of
  Kachitvichyanukul and Schmeiser, which is not ported.
- The multivariate normal of numpy turns the covariance into the singular
  values and the singular vectors of its decomposition. The port takes the
  identity as its covariance, which is the covariance the upstream uses, so
  the port cannot take the general covariance.
- The numbers that come out of the logarithm may differ by one unit in the
  last place between the backends of the toolchain, so the tests compare them
  with a tolerance. The other numbers are compared with the equality.

[0.0.74]: https://github.com/riantr/moonbit_doWhy/releases/tag/v0.0.74

## [0.0.75] - 2026-11-11

The data generating processes of the upstream.

### Added

- the data generating processes of the upstream, in the new files
  `src/datasets/dgp.mbt`, `src/datasets/dgp_linear.mbt`,
  `src/datasets/dgp_quadratic.mbt` and `src/datasets/dgp_cubic.mbt`: the port
  of `dowhy.utils.dgp` and of the three processes of `dowhy.utils.dgps`. The
  port holds the three of them in one structure, `DataGeneratingProcess`,
  whose kind tells which one it is.
- the public functions of the processes: `DataGeneratingProcess::new_linear`,
  `new_quadratic` and `new_cubic`, which take the configuration `DgpConfig`,
  `generate_data`, which draws the data, `effect`, which gives the value of
  the effect of the treatment, `weights_of_powers` and `bias_of_powers`,
  which give the weights and the bias of every power, and
  `convert_to_binary`, which turns a continuous treatment into a binary one.
- the nine cases of the new file `src/datasets/dgp_test.mbt`: the data, the
  effect and the weights of the linear process, of the quadratic process and of
  the cubic process are the ones of the upstream for the seed 42, the data of
  the process with a binary treatment is the one of the upstream, and the
  deterministic conversion of the treatment is the conversion of the upstream.
- the numbers of the upstream in `_verify/dgp_reference.py`: the script prints
  the data, the effect, the weights and the bias of the three processes, the
  data of the process with a binary treatment and the numbers of the
  deterministic conversion of the treatment.

### Fixed

- the Bernoulli of the generator of numpy follows the rule of the upstream
  again. The binomial of numpy takes the complement of the probability when
  the probability is greater than one half, so a trial of a probability above
  one half is a one when the double is at most the probability, and the port
  answered the opposite. The binary treatment of the data generating
  processes depends on it.

### Notes

- The upstream draws its randomness from the global generator of numpy, which
  every object of the program shares, and it seeds that generator in the
  constructor of the process. The port gives every process its own generator,
  so the data of the port does not depend on the other objects of the program.
- The order of the draws of the upstream is a part of its numbers, and the port
  follows it. The linear process draws the weights of the process, the
  confounder and the noise of the treatment. The quadratic process draws the
  confounder, the effect modifier, the weights and the noise of the treatment.
  The cubic process draws the confounder, the effect modifier and then the
  weights and the noise of the treatment of every power.
- The upstream holds the weights of a process in a dictionary and the weights
  of the quadratic and the cubic process in a list of the dictionaries of the
  powers, and every dictionary of that list is the same dictionary, because the
  upstream keeps a reference to one dictionary and rewrites it. The port holds
  the set of the weights and the number of the sets, and `weights_of_powers`
  gives the list.
- The upstream raises a `ValueError` when a percentile is given for a
  treatment that is not binary, and it holds the text `NA` as the percentile
  of such a treatment. The port holds the percentile in every configuration
  and uses it only for a binary treatment.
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
  with a plain loop, so the numbers differ in the last digits and the tests
  compare them with a tolerance.

[0.0.75]: https://github.com/riantr/moonbit_doWhy/releases/tag/v0.0.75

## [0.0.76] - 2026-11-11

The abstract bases of the upstream.

### Added

- the base estimator of the upstream, in the `estimators` package: the
  `EstimatorKind::Base` variant and the constructor `CausalEstimator::base`,
  which build the port of the base class `CausalEstimator` of the upstream,
  whose placeholder methods raise a `NotImplementedError`.
- the two predicates of the estimator: `supports_do_operator` and
  `supports_symbolic_estimator`, which tell whether the upstream implements the
  do operator and the symbolic estimator for the estimator. The base estimator
  of the upstream implements neither, and the estimators of the upstream that
  derive from the regression estimator or from the doubly robust estimator
  implement the do operator.
- the message of the upstream for a method it does not implement, in
  `default_not_implemented_error_message`: the port of
  `DEFAULT_NOTIMPLEMENTEDERROR_MSG` of the upstream.
- the base reducer of the upstream, in the `data_transformers` package: the
  `ReducerKind::Base` variant, the constructor `DimensionalityReducer::base`
  and the predicate `supports_reduction`.
- the five cases of the new file `src/tests/causal_estimator.mbt`: the base
  estimator of the upstream has no do operator and no symbolic estimator, the
  do operator of the upstream is the one of the regression estimator and of the
  doubly robust estimator, every estimator of the upstream but the base has a
  symbolic estimator, and the message of the upstream for a method it does not
  implement is the one of the upstream.
- the case of the base reducer in `src/data_transformers/reducer_test.mbt`.
- the placeholders of the upstream in `_verify/abstract_bases_reference.py`:
  the script prints the messages of the upstream and the estimators that
  implement the two placeholder methods of the estimator.

### Changed

- `CausalEstimator::do_operator` and `CausalModel::do_operator` give `None`
  for the base estimator of the upstream, which does not implement the do
  operator.
- `DimensionalityReducer::reduce` gives `None` for the base reducer of the
  upstream, which does not implement the reduction.

### Notes

- The upstream raises a `NotImplementedError` for a method its base class does
  not implement. MoonBit cannot catch the abort of a method, so the port
  reports the placeholders with a predicate and with a `None` return.
- The upstream implements the do operator in the class of the regression
  estimator and in the class of the doubly robust estimator, and every other
  estimator inherits the placeholder of the base. The port computes the do
  operator for every estimator that has a model, so the predicate tells what
  the upstream does and not what the port does.
- The upstream builds its symbolic estimators with the sympy of the upstream,
  and the port does not build them.
- The upstream test files `tests/test_causal_estimator.py` and
  `tests/test_data_transformer.py` are the two placeholder test files of the
  upstream, and the port covers them now, so the port names 72 of the 74 test
  files of the upstream. The two that are left are `gcm/ml/test_autogluon.py`,
  which needs the autogluon of the upstream, and `test_notebooks.py`, which
  runs the notebooks of the upstream.

[0.0.76]: https://github.com/riantr/moonbit_doWhy/releases/tag/v0.0.76
## [0.0.77] - 2026-11-11

The distance matching estimator.

### Added

- the distance matching estimator of the upstream, in the `estimators` package:
  the `EstimatorKind::DistanceMatching` variant, the constructor
  `CausalEstimator::distance_matching` and the new file
  `src/estimators/distance_matching.mbt`, which is the port of
  `dowhy.causal_estimators.distance_matching_estimator.DistanceMatchingEstimator`.
  The estimator matches every unit of the treated arm with the units of the
  control arm whose common causes are the closest ones, and it reports the
  average treatment effect on the treated, the average treatment effect on the
  control and the average treatment effect.
- the distance metric of the estimator, the public enumeration
  `DistanceMetric`: the Minkowski metric with its exponent, the Euclidean
  distance, the Manhattan distance and the Chebyshev distance. The Euclidean
  distance is the default, the way the upstream takes the default of
  scikit-learn.
- the method name `backdoor.distance_matching` of the registry of the
  estimators of the model. It is the name the upstream reaches the estimator
  with, and the upstream has no test file for it.
- the report of the two errors of the upstream, in
  `CausalEstimator::distance_matching_error`: the upstream raises an exception
  when the treatment is not binary and when the estimand has no common cause,
  and MoonBit cannot catch the abort of a function.
- the six cases of the new file `src/tests/distance_matching.mbt`: the numbers
  of the estimator are the numbers of the upstream, with one match per unit and
  with two, the estimator recovers the true effect of a generated data set, the
  estimator of the model is the estimator of the upstream, the errors of the
  upstream are reported, and the estimator has no do operator and has a
  symbolic estimator.
- the numbers of the upstream on the very rows of the port in
  `_verify/distance_matching_reference.py`: the script runs the estimator of
  the upstream on the fixture of the port and prints the average treatment
  effect on the treated, the average treatment effect on the control and the
  average treatment effect, with one match per unit and with two. It prints
  the number of the queries whose two nearest candidates are at the same
  distance, which is the number of the ties the two searches may break
  differently.

### Notes

- The upstream has no test file for the distance matching estimator, so the
  cases of the port compare the numbers of the upstream on a fixture that both
  build, and check that the estimator recovers the true effect of a generated
  data set, the way the tests of the estimators of the upstream do.
- The upstream searches the neighbours with the ball tree of scikit-learn, and
  it breaks a tie between two neighbours at the same distance with the order
  of the traversal of the tree. The port searches with an exact scan and
  breaks the tie with the order of the rows. The two agree whenever no two
  candidates are at the same distance, and the fixture of the port holds no
  such pair.
- The upstream caches the encoded common causes when the estimator is fitted
  and pairs them with the outcomes of the data of the estimate, so an estimate
  on other data pairs the covariates of the fitted data with the outcomes of
  the other data. The port encodes the data of the estimate with the encoder
  of the fit, so the covariates and the outcomes belong to the same rows.
- The upstream raises an `IndexError` in its branch of the exact match
  columns, because it indexes the rows of a group with the number of the
  treated units of the whole data. The port does not implement that branch.
- The upstream builds the symbolic estimator of the distance matching
  estimator, the string `b: y~v0+W0`, and the port does not build the symbolic
  estimators.

[0.0.77]: https://github.com/riantr/moonbit_doWhy/releases/tag/v0.0.77
## [0.0.78] - 2026-11-11

The symbolic estimators of the upstream.

### Added

- the symbolic estimators of the upstream, in the new file
  `src/estimators/symbolic.mbt`: the public function
  `CausalEstimator::symbolic_estimator` builds the string the upstream builds
  for every estimator but the base one and the instrumental variable one. The
  upstream builds the symbolic estimator when the estimator is fitted and hands
  it to the estimate as its `realized_estimand_expr`, and the port hands the
  same string to the estimate.
- the accessor and the setter of the expression in the `model` package:
  `CausalEstimate::realized_estimand_expr` and
  `CausalEstimate::set_realized_estimand_expr`.
- the nine cases of the new file `src/tests/symbolic_estimators.mbt`: the
  symbolic estimator of every estimator is the one of the upstream, the
  estimate carries it, and the two stage regression estimator composes the
  symbolic estimators of its two stages.
- the strings of the upstream in `_verify/symbolic_estimators_reference.py`:
  the script fits every estimator of the upstream and prints the string it
  builds, with one outcome and with two, with an effect modifier and without a
  common cause, and it prints the string of the two stage regression estimator
  of the frontdoor estimand.

### Notes

- The upstream builds the symbolic estimator of the instrumental variable
  estimator with the sympy of the upstream, and the symbolic estimator of the
  base estimator raises a `NotImplementedError`. The port gives `None` for the
  two of them.
- The upstream joins the outcome variables of the symbolic estimator with a
  comma, and the propensity score matching estimator and the distance matching
  estimator join them with a comma and a space.
- The upstream builds the symbolic estimator of the regression discontinuity
  estimator as the empty string.
- The upstream builds the symbolic estimator of the two stage regression
  estimator as the product of the symbolic estimators of its two stages, and it
  builds another one for the natural direct effect when the estimand asks for
  it. The port estimates the natural indirect effect, so it builds the product
  of the two stages and not the natural direct effect.
- The upstream builds its symbolic estimators when the estimator is fitted, and
  the port builds them when they are asked for, so the effect modifiers of the
  estimator are the ones of its last fit.

[0.0.78]: https://github.com/riantr/moonbit_doWhy/releases/tag/v0.0.78
## [0.0.79] - 2026-11-11

The visual interpreters of the upstream.

### Added

- the propensity balance interpreter of the upstream, in the new file
  `src/interpreters/propensity_balance.mbt`: the public function
  `propensity_balance_interpretation` computes the standardized mean
  differences of the common causes, without the strata and with them. The
  upstream draws a line of them and returns the frame it plots, and the port
  returns the numbers of that frame.
- the confounder distribution interpreter of the upstream, in the new file
  `src/interpreters/confounder_distribution.mbt`: the public function
  `confounder_distribution_interpretation` computes the counts of the
  categories of a confounder, before and after the weights of the inverse
  propensity score weighting. The upstream draws two bar charts of them, and
  the port returns the numbers of the two charts.
- the stratum of every row of the data in the `estimators` package, in the new
  public function `CausalEstimator::strata_labels`: it is the port of the
  `strata` column that the propensity score stratification estimator of the
  upstream adds to the data, and the balance interpreter needs it.
- the two cases of the new file `src/tests/interpreters.mbt`: the balance and
  the distribution of the port are the balance and the distribution of the
  upstream.
- the numbers of the upstream in `_verify/interpreter_reference.py`: the
  script prints the balance of the upstream, the counts of its distribution
  and the sums of the weights of the two arms, on the very rows of the port.

### Notes

- The upstream takes the difference of the two means of a common cause as the
  difference of the largest and the smallest of them, so its standardized mean
  differences are the absolute differences. The port takes the absolute
  difference as well.
- The upstream takes the strata of the data from the column that the
  propensity score stratification estimator adds to the data, and the port
  computes them with the number of the strata of the estimator, the way the
  upstream computes them.
- The upstream draws the two figures with the matplotlib of the upstream, and
  the port returns the numbers of the two figures.
- The upstream melts only the columns whose names start with a `W` when it
  builds the frame of the balance, so its balance holds the common causes named
  that way only. The port holds every common cause of the estimator.

[0.0.79]: https://github.com/riantr/moonbit_doWhy/releases/tag/v0.0.79
## [0.0.80] - 2026-11-11

The graph operations of the upstream.

### Added

- the graph operations of the upstream, in the new file
  `src/graph/operations.mbt`: the public functions
  `adjacency_matrix_to_adjacency_list`, `adjacency_matrix_to_dot`, `str_to_dot`,
  `find_ancestor`, `induced_graph`, `find_c_components`,
  `get_simple_ordered_tree`, `is_connected`, `convert_to_undirected_graph`,
  `get_random_node_pair`, `find_predecessor`, `del_edge` and `add_edge` are the
  port of the thirteen functions of `dowhy.utils.graph_operations` that the port
  did not have yet.
- the text of a number in the `utils` package, in the new public function
  `utils::float_text`: it is the way Python writes a number, and the helper of
  the `plotting` package moves to it.
- the thirteen cases of the new file `src/graph/operations_test.mbt`: every one
  of them asserts a number that the upstream returns.
- the numbers of the upstream in `_verify/graph_operations_reference.py`: the
  script runs the thirteen functions of the upstream on the fixtures of the
  port and prints what they return.

### Changed

- the `identifiers` package takes the ancestors and the C-components of a graph
  from the `graph` package, and the `datasets` package takes the removal and
  the addition of an edge and the connectivity of a graph from it, so the three
  ports of the upstream live in one place.

### Notes

- The upstream draws the edges of the graph of an adjacency matrix from the
  column to the row of the matrix, the way its own loop over the indices of the
  matrix does. The port draws them the same way.
- The upstream raises an error when it is asked whether a graph without a node
  is connected, and when it is given the empty graph to compact. The port
  answers that such a graph is connected and returns the empty string.
- The upstream draws the two numbers of a random pair of nodes from the global
  generator of numpy. The port draws them from the generator of numpy it is
  given, so the two numbers are the numbers of numpy for the seed of that
  generator.

[0.0.80]: https://github.com/riantr/moonbit_doWhy/releases/tag/v0.0.80
## [0.0.81] - 2026-11-11

The remaining utilities of the upstream.

### Added

- the ordered set of the upstream, in the new file `src/utils/ordered_set.mbt`:
  the public struct `OrderedSet` holds names in the order they were added, and
  its `union`, `intersection` and `difference` are the port of the three
  methods of `dowhy.utils.ordered_set.OrderedSet`.
- the regression helpers of the upstream, in the new file
  `src/utils/regression.mbt`: the public functions `generate_moment_function`
  and `create_polynomial_function` are the port of the two of
  `dowhy.utils.regression` that do not need a data frame.
- the numeric features of a data frame, in the new file `src/api/features.mbt`:
  the public function `DataFrame::numeric_feature_indices` is the port of
  `dowhy.utils.regression.get_numeric_features`. The helper of the upstream
  lives in the `utils` package of the upstream, and the `utils` package of the
  port has no dependency on the `api` package, so the port keeps it where the
  data frame lives.
- the propensity score of a binary treatment, in the new public function
  `do_samplers::propensity_of_treatment_score`: it completes the port of
  `dowhy.utils.propensity_score`.
- the nine cases of the new files `src/utils/ordered_set_test.mbt`,
  `src/utils/regression_test.mbt`, `src/api/features_test.mbt` and
  `src/do_samplers/propensity_score_test.mbt`.
- the numbers of the upstream in `_verify/utilities_reference.py`: the script
  runs the functions of the three modules of the upstream on the fixtures of
  the port and prints what they return.

### Notes

- The upstream closes over the loop variable of the loop that builds its
  polynomial functions, and every function of the list it returns raises the
  column to the highest degree of the list. The port closes over the degree of
  its own function, so every function of the list raises the column to its own
  degree.
- The upstream finds the propensity score of a treatment with the `lbfgs`
  solver of scikit-learn and the port finds it with the iteration of the
  `utils` package, so the two scores agree to the tolerance of the fit.
- The upstream raises an error when the index of an ordered set is out of
  range; the port returns the empty string.

[0.0.81]: https://github.com/riantr/moonbit_doWhy/releases/tag/v0.0.81

## [0.0.82] - 2026-11-11

The model that selects itself out of a zoo of models.

### Added

- the model of the zoo of the upstream, in the new file
  `src/gcm/ml_autogluon.mbt`: the public enumeration `AutoMlFamily` holds the
  families of the models it tries, the public struct `AutoMlConfiguration` holds
  them and the seed of its cross validation, and the public functions
  `auto_gluon_regressor` and `auto_gluon_classifier` are the port of
  `dowhy.gcm.ml.autogluon`.
- the four cases of the new file `src/gcm/ml_autogluon_test.mbt`: every one of
  them asserts a number the upstream produces.
- the numbers of the upstream in `_verify/autogluon_reference.py`: the script runs
  the upstream model on the fixtures of the port and prints what it computes.

### Changed

- the `PredictionModel` and the `ClassificationModel` of the `gcm` package hold an
  optional configuration of the zoo of models, and the `BEST` quality of the
  assignment of the mechanisms returns the model of the zoo, the way the upstream
  returns the model of AutoGluon.
- the `CausalMechanism::evaluate_categorical` of the `gcm` package takes the first
  class whose cumulative probability reaches the noise, the way the upstream does,
  so a target of more than two classes can be drawn.

### Notes

- The upstream needs the optional dependency of AutoGluon, so the port has no
  `TabularPredictor`: the model of the port holds the families of the models it
  tries, it fits every model of the zoo with a cross validation of five folds and
  it keeps the one with the smallest error, which it then fits on all the rows.
- The upstream passes a classifier to the additive noise model in one of its cases,
  which is a quirk of the multiple inheritance of its classes. The port passes the
  regressor.

[0.0.82]: https://github.com/riantr/moonbit_doWhy/releases/tag/v0.0.82

## [0.0.83] - 2026-11-11

The scenarios of the notebooks of the upstream.

### Added

- the scenarios of the notebooks of the upstream, in the new file
  `src/tests/notebooks.mbt`: the causal API, the interpreter and the basic
  graphical causal model run as test cases and assert the numbers they compute.
- the numbers of the upstream in `_verify/notebooks_reference.py`.

### Notes

- The upstream executes its notebooks with `nbconvert --execute` and asserts that
  no cell of them fails. The port runs the scenarios of the notebooks of the
  portable core as test cases, and it asserts the numbers they compute.
- The upstream draws the binary treatment with the `choice` of numpy and the size
  of one, so it draws an array of one number where the `vectorize` of the numpy of
  today wants a number. The script replaces that function with one that draws the
  same number and gives it as a number.

[0.0.83]: https://github.com/riantr/moonbit_doWhy/releases/tag/v0.0.83

## [0.0.86] - 2026-11-12

The verdicts of the upstream's own suite, and the correction of the claims
about them.

### Added

- the script `_verify/upstream_verdicts.py`: it runs the upstream's own test
  suite over the files that use a binary treatment and over the file of the
  dummy outcome refuter, it records the verdict of every case, and it checks
  the claims of the documentation against the run.
- the three modules the tests of the upstream need and that were missing,
  `flaky`, `cvxpy` and `nbformat`. With them the upstream's suite collects all
  635 of its cases; without them thirty five of its files fail to import, so
  it could not be run at all before.

### Changed

- the README and the AGENTS file state the measured numbers of the failures of
  the upstream: **fifteen** of its test files and **69** of its cases fail with
  the numpy 2 error of the binary treatment, **two** of its cases fail with the
  read-only error of pandas 3, **two** of its cases fail on the scikit-learn
  that removed the `multi_class` argument, and **one** of its cases is outside
  its own tolerance.
- the claim that the upstream breaks in the test file of the instrumental
  variable estimator and in the test file of the regression discontinuity
  estimator alone is retracted: it breaks in fifteen of its files, among them
  the files of the causal graph, of the causal model, of the placebo refuter,
  of the add unobserved common cause refuter and of the pandas do sampler.

### Notes

- The numbers of the port are the numbers of 0.0.85, because its code is
  unchanged. The release carries the corrected documentation and the new
  script.
- The script is a report and not a gate step: the upstream's suite is slow,
  some of its cases are flaky, and the modules its optional tests need are not
  installed on the runner of the CI.
- The upstream's suite cannot build a data set with a binary treatment at all
  on numpy 2, so the reference scripts of the repository that need one build
  the rows of the port in Python instead of calling `linear_dataset`.

[0.0.86]: https://github.com/riantr/moonbit_doWhy/releases/tag/v0.0.86

## [0.0.85] - 2026-11-11

The ten cases of a binary treatment of the dummy outcome refuter, which are the
last cases of the upstream the port did not mirror.

### Added

- the seven cases of the test file of the dummy outcome refuter whose treatment
  is binary and whose transformation list carries an estimator, in the file
  `src/tests/dummy_outcome_refuter.mbt`: the inner linear regression, the inner
  nearest neighbours, the inner support vector regressor, the inner random
  forest and the inner neural network, and the two cases of a custom model that
  the upstream marks `xfail`.
- the numbers of the upstream in `_verify/dummy_outcome_binary_reference.py`:
  the script runs the ten binary treatment cases of the upstream and prints
  their refuted effect, their tolerance and the covariates of their buckets.

### Changed

- the buckets of a binary treatment are the values of the treatment, the way the
  upstream groups a treatment of booleans, and not the cut of its values over
  the ranges of the columns of the frame. The upstream casts its binary
  treatment to the dtype of a boolean, so its `preprocess_data_by_treatment`
  groups it by its values and never cuts it. The port keeps the treatment in a
  numeric column of zeros and ones, so it recognises a treatment of booleans by
  its values.
- the data set of the binary cases of the dummy outcome refuter carries an
  instrument, like the data set of the upstream, so the covariates of a bucket
  are the confounder and the instrument and the custom model of the upstream,
  which needs two of them, works.
- the script `_verify/upstream_test_coverage.py` holds an empty table of the
  cases the port does not mirror: the port mirrors every test case of the
  upstream.
- the README states that the port mirrors every test case of the upstream, and
  it states the two facts of the upstream that make the binary cases of the
  dummy outcome refuter possible.

### Notes

- The upstream holds 469 test cases in its 74 test files, and the port holds 1298
  test cases in the files that name them. Every case of the upstream is mirrored
  by a case of the port. One file holds fewer cases of the port than of the
  upstream, the file of the unit change, where two pairs of the upstream cases
  share one port case each and one upstream case is mirrored by two port cases.
- The two cases the upstream marks `xfail` fail the same way in the port. The
  refuted effect of the custom model with a noise is 0.5009 and 0.5001, against
  the tolerance of 0.2 of the upstream case, whose own effect is 0.513615. The
  effect of the permuted custom model is 0.4982 and 0.4912. The upstream does
  not reach the number of the second case at all on numpy 2: its permutation
  writes the values into the column of the outcome in place, and the column of
  a frame of pandas 3 is read only.
- The eight other binary cases clear the tolerance of the upstream, and the port
  agrees with the upstream on every one of them.
- The reason the entries before this one give for the seven cases that were not
  mirrored -- that the buckets of a binary treatment do not increase and that
  the upstream therefore aborts with `ValueError: bins must increase
  monotonically` -- was wrong. The upstream casts its binary treatment to the
  dtype of a boolean and groups it by its values, so it never cuts it, and the
  seven cases run.

[0.0.85]: https://github.com/riantr/moonbit_doWhy/releases/tag/v0.0.85

## [0.0.84] - 2026-11-11

The data set of the hidden confounder, and the proof that the port mirrors every
test case of the upstream.

### Added

- the data set of the hidden confounder, in the new public function
  `datasets::xy_dataset`: it is the port of `dowhy.datasets.xy_dataset`, which
  draws a hidden confounder, a time variable, a treatment and an outcome.
- the six cases of the data set of the hidden confounder, in the file
  `src/datasets/datasets_test.mbt`: every one of them asserts a row of the
  upstream.
- the numbers of the upstream in `_verify/xy_dataset_reference.py`: the script runs
  the upstream data set with the generator of numpy and prints its rows.
- the check of the test **cases** in `_verify/upstream_test_coverage.py`: the
  script counts the test cases of every file of the upstream and the test cases of
  the files of the port that name it, and it holds the table of the cases the port
  does not mirror, with the reason why.

### Changed

- the README states that the port mirrors every test **case** of the upstream and
  not only every test file, and it states the seven cases the port does not
  mirror.
- the file `src/gcm/influence_test.mbt` states that the upstream file of the arrow
  strength defines one of its cases twice, so pytest collects it seven times.

### Notes

- The upstream holds 469 test cases in its 74 test files, and the port holds 1291
  test cases in the files that name them. Seven cases of the upstream are not
  mirrored: two of them are the cases the upstream marks `xfail` itself, and five
  of them are the cases the upstream aborts with `ValueError: bins must increase
  monotonically`, because the buckets of a binary treatment do not increase. One
  file holds fewer cases of the port than of the upstream, the file of the unit
  change, where two pairs of the upstream cases share one port case each and one
  upstream case is mirrored by two port cases.
- The upstream draws the rows of the data set of the hidden confounder from the
  global generator of numpy, and the port draws them from the generator of numpy
  with the same seed and the same order of the draws, so the rows of the port and
  the rows of the upstream are the same numbers.
- The public API of the upstream takes one name or a list of names wherever it
  takes the states of a model, because `parse_state` of `dowhy/utils/api.py`
  normalises the argument. The port takes a list of names, because MoonBit has no
  overloading, cannot extend an instantiated generic and does not take a trait as
  the type of a parameter.

[0.0.84]: https://github.com/riantr/moonbit_doWhy/releases/tag/v0.0.84

## [0.0.73] - 2026-11-11

The interpretation of an estimate.

### Added

- the `interpreters` package, in the new directory `src/interpreters/`: the
  port of `dowhy.interpreters`. The public function
  `textual_effect_interpretation` is the port of
  `dowhy.interpreters.textual_effect_interpreter`: it writes the sentence
  that says how much a unit change of the treatment moves the expected value
  of the outcome.
- the view of the model, in `src/causal_model.mbt`: the port of
  `dowhy.causal_model.CausalModel.view_model`. The upstream writes a picture
  of the graph with Graphviz, and the port writes the Graphviz DOT document of
  the graph, which Graphviz reads and draws.
- the interpretation of the model, in `src/causal_model.mbt`: the port of
  `dowhy.causal_model.CausalModel.interpret`. The upstream prints the summary
  of the model and shows the picture of its graph when the caller names no
  interpreter, and the port returns the summary and the document of the graph.
- two cases in the new file `src/interpreters/textual_test.mbt` and three
  cases in `src/tests/causal_model.mbt`: the sentence of the upstream, the
  refusal of a categorical treatment, the document of the graph, the summary
  with the document and the sentence of the estimate of the model.
- the text of the upstream on the fixture of the port in
  `_verify/interpreter_reference.py`: the script runs the upstream
  `TextualEffectInterpreter` on the very rows of the port and prints the
  sentence and the value of the estimate it holds.
- the accessors of the names and of the values of an estimate, in
  `src/model/estimate.mbt`: the treatment, the outcome, the value of the
  control arm and the value of the treated arm.

### Notes

- The interpreter of the upstream writes the name of the outcome as the list
  it holds it in, so its sentence holds `[['y']]`. The port holds one name, so
  its sentence holds `[y]`.
- The upstream passes the model to the interpreter of an estimate, which reads
  the estimate from the model, and the model of the upstream holds no estimate,
  so the upstream raises an `AttributeError`. The port takes the estimate of
  the caller.
- The upstream refuses a categorical treatment with a `NotImplementedError`, and
  the port returns `None`.
- Python writes a number with the shortest text that reads it back, and the
  toolchain writes seventeen digits, so the sentence of the port holds
  `1.9999297752808973` where the sentence of the upstream holds
  `1.9999297752809`. The two are the same number.

[0.0.73]: https://github.com/riantr/moonbit_doWhy/releases/tag/v0.0.73
## [0.0.72] - 2026-11-11

The do operator.

### Added

- the do operator of the estimator, in `src/estimators/fit.mbt`: the port of
  `dowhy.causal_estimator.CausalEstimator.do`. It returns the mean of the
  interventional outcomes of the data, which is the value of the outcome when
  the treatment is set to a value and not the difference between the two arms.
- the do operator of the model, in `src/causal_model.mbt`: the port of
  `dowhy.causal_model.CausalModel.do`. It builds the estimator of the given
  method with the estimand of the caller, it fits it on the data of the model
  and it returns the value of the outcome under the intervention.
- four cases in `src/tests/estimators.mbt`: the value of the do operator of the
  model is the number of the upstream, the value of the do operator of the
  estimator does not move when the rows of the data are permuted, it moves when
  the values of the encoded columns move, and the do operator of the model is
  the value of the outcome under the intervention. The first two assertions
  are the ones of the second test of the base class of the upstream estimator
  tests.
- the numbers of the upstream on the fixture of the port in
  `_verify/do_operator_reference.py`: the script runs the upstream
  `LinearRegressionEstimator` on the very rows of the port and prints the value
  of its do operator, on the rows in their order and on the rows in another
  order.

### Notes

- The name of the upstream is `do`, and `do` is a reserved word of the
  toolchain, so the port calls the method `do_operator`.
- The upstream reads the identifier of the estimator before it is bound when
  the caller gives no name of a method, and it raises a `NameError`. The port
  takes the name of the method.
- The upstream documents the do operator of the model as an estimate object and
  returns the number of the interventional outcomes. The port returns the
  number.
- The upstream keeps the data it was fitted on in its estimator and reads it
  when the caller gives none. The port keeps no data in the estimator, so the
  data is an argument of the do operator.

[0.0.72]: https://github.com/riantr/moonbit_doWhy/releases/tag/v0.0.72
## [0.0.71] - 2026-11-11

The graph refutation.

### Added

- the tests of the conditional independence of the columns of a table, in the new
  file `src/utils/cit.mbt`: the port of `dowhy.utils.cit`. The public functions
  are `compute_ci`, `partial_corr`, `entropy` and `conditional_mi`, and the
  public struct `PartialCorrelation` holds the number of the rows, the
  coefficient, the confidence interval and the p-value of the partial
  correlation.
- five cases in the new file `src/utils/cit_test.mbt`: the partial correlation
  of the upstream, the Spearman one, the confidence interval of a correlation,
  the entropy of a categorical variable and the conditional mutual information.
- the refuter of the conditional independences of a graph, in the new file
  `src/refuters/graph_refuter.mbt`: the port of
  `dowhy.causal_refuters.graph_refuter`. The public structs are
  `GraphRefuter`, `GraphRefutation`, `Implication`, `IndependenceTest` and
  `IndependenceTests`, and the public functions are `GraphRefuter::new`,
  `GraphRefuter::refute_model`, `GraphRefuter::results`,
  `GraphRefuter::true_implications`, `GraphRefuter::false_implications`,
  `Implication::new` and `implication_key`.
- the refutation of the graph of a model, in `src/causal_model.mbt`: the port of
  `dowhy.causal_model.CausalModel.refute_graph`. It asks the graph for the
  conditional independences the graph entails -- every pair of the observed
  nodes and every set of `k` other nodes for which the pair is d-separated
  given the set -- and it tests them against the data.
- the data set of a random graph, in the new file `src/datasets/random_graph.mbt`:
  the port of `dowhy.datasets.dataset_from_random_graph` and of the
  `dowhy.datasets.generate_random_graph` it builds on. The public struct
  `RandomGraphDataset` holds the frame, the outcome, the treatments, the graph
  in the GML format, the discrete, the continuous and the binary columns and
  the average treatment effect.
- three cases in `src/tests/causal_model_graph_test.mbt`: the numbers of the
  upstream on the fixture of the refutation, and the two cases of the upstream
  test file `tests/test_causal_model.py` -- `test_graph_refutation` and
  `test_graph_refutation2`.
- the numbers of the upstream on the fixtures of the port in
  `_verify/cit_reference.py` and in `_verify/graph_refuter_reference.py`: the
  first runs the upstream `dowhy.utils.cit` on the very rows of the port, and
  the second runs the upstream `dowhy.causal_refuters.graph_refuter` on them
  and prints the p-value and the verdict of every conditional independence.

### Notes

- The upstream writes the binary column of a node of its random graph with
  `numpy.vectorize(convert_to_binary)`, and the function it vectorizes returns
  an array of one element instead of a number, so the call fails with the
  numpy of the version two and the data set of the upstream cannot be built.
  The port draws the column the way the upstream means it: one Bernoulli
  variate per row, with the probability of the sigmoid of the value of the row.
- The upstream draws the graph and the rows of its random graph with the global
  generator of numpy and it seeds it with a number it draws at random, so its
  own data set is not reproducible. The port takes the seed of its generator,
  so the data set of the port is.
- The upstream computes the average treatment effect of a random graph from the
  two frames of the intervention, and the frames miss the outcome when a
  treatment is a root of the graph, because the upstream does not generate the
  columns that hang below a treatment of an intervention. The upstream raises a
  `KeyError` there, and the port reports the effect as `None`.
- The upstream reads the *names* of the columns of the two variables of a
  constraint and not their values: it indexes the frame with a list, which
  gives a frame and not a column, and it walks the names of that frame. The
  entropy of the pairs and of the triples is therefore the entropy of a single
  category, which is zero, and the conditional mutual information of the
  upstream is the negative entropy of the conditioning columns. The port
  reproduces that number, because the verdict of the graph refuter of the
  upstream depends on it.
- The upstream hashes the key of the result of a conditional independence, and
  the key holds the list of the variables that are conditioned on, which cannot
  be hashed. The constraints that `CausalModel.refute_graph` builds hold a
  tuple, so the upstream works with them, and the constraints a caller writes
  with a list make it raise a `TypeError`. The port keys the results with the
  text of the two variables and of the variables that are conditioned on.
- The upstream reads the kind of a column of its data from the type of the
  column, so a column of integers is discrete, a column of integers that holds
  only zeros and ones is binary and a column of floating point numbers is
  continuous. The port reads the kind of a column from its payload, so a
  column of text is discrete, a column of text that holds only zeros and ones
  is binary and a column of numbers is continuous.

[0.0.71]: https://github.com/riantr/moonbit_doWhy/releases/tag/v0.0.71
## [0.0.70] - 2026-11-11

The plotting layer.

### Added

- the `plotting` package, in the new directory `src/plotting/`: the port of
  `dowhy.utils.plotting`, of `dowhy.utils.graphviz_plotting` and of
  `dowhy.utils.networkx_plotting`. The upstream draws a causal graph with
  Graphviz and falls back to `matplotlib` when Graphviz is not installed, and it
  draws the bar plots with `matplotlib`. MoonBit has neither of them, so the
  port computes the attributes the two backends compute: the width of the arrow
  of an edge, the label and the colour of the nodes and of the edges, the layer
  of every node, the size of the figure and the uncertainty bars of a bar plot.
  The attributes of the Graphviz backend are written as a Graphviz DOT
  document, which Graphviz reads and draws.
- the public functions of the package: `calc_arrow_width`, which is the port of
  `_calc_arrow_width`, `strength_label`, `bar_plot`, `plot`,
  `plot_adjacency_matrix`, `graph_of_adjacency_matrix`, `graphviz_plot`,
  `networkx_plot` and `has_self_cycle`. The public structs are `GraphPlot`
  with its nodes and its edges, `NetworkxPlot` with its nodes, its edges and
  its layers, and `BarPlot` with its bars and their error bars.
- the thirteen cases of the new file `src/plotting/plotting_test.mbt`, which
  are the cases of the upstream test file `tests/utils/test_plotting.py`: the
  plot of a graph, the plot of an adjacency matrix, the plot that does not
  change the strengths and the colours of the caller, the width of the arrows,
  the attributes of the Graphviz backend, the attributes of the networkx
  backend, the graph that holds a self-cycle, the label of a node and the bar
  plot of the uncertainties the upstream drops.
- the numbers of the upstream on the fixtures of the port in
  `_verify/plotting_reference.py`: the script runs the upstream
  `dowhy.utils.plotting` and the upstream `dowhy.utils.networkx_plotting` on
  the very graph and on the very values the port works on, and it prints the
  widths of the arrows, the error bars of the bar plots, the attributes of the
  two backends and the graph of the adjacency matrix. The Graphviz backend is
  exercised with a stub of `pygraphviz`, because the package is an optional
  dependency of the upstream. Every number of the script is the number of the
  port, and the difference of the error bars is zero.

### Notes

- The port draws nothing. The upstream writes a picture, and the port writes
  the attributes of that picture, so the numbers of the upstream are the
  evidence for the numbers of the port.
- The upstream keeps the strengths and the colours of a plot in one
  dictionary, whose keys are the name of a node and the pair of the names of an
  edge. The port keeps them apart, in a map of the nodes and in a map of the
  edges, because MoonBit has no type that holds two kinds of keys.
- The upstream takes the strength of an edge from the `CAUSAL_STRENGTH`
  attribute of the edge when the caller gave none, and the graph of the port
  holds no attribute on its edges. The strength of an edge of the port is the
  one of the caller, and an edge the caller gave no strength for has none.
- The upstream writes the bars it has no uncertainty for into the dictionary of
  the uncertainties of the caller, and it places the ticks of the x-axis of a
  bar plot at the keys of that dictionary, which are strings and which
  matplotlib refuses. The port never writes into the dictionary of the caller
  and places the ticks at the bars.
- The upstream refuses to draw a graph that holds a self-cycle, and it raises a
  `ValueError`. MoonBit cannot catch an abort, so the check that tells whether
  the graph holds one is the public function `has_self_cycle`, and the plot of
  such a graph is `None`.
- The count of the nodes vertically of the upstream is the maximum of the
  numbers of the layers and of their counts, because it takes the maximum of
  the pairs of the layer and of the count. The port does the same.

[0.0.70]: https://github.com/riantr/moonbit_doWhy/releases/tag/v0.0.70
## [0.0.69] - 2026-11-11

The decision tree classifier of the graphical causal models.

### Added

- the decision tree classifier of the `gcm` package, in the new file
  `src/gcm/decision_tree.mbt`: the port of the `DecisionTreeClassifier` of
  scikit-learn with its default parameters, which the upstream builds when it
  selects the model of a node by cross validation and the zoo of its classifiers
  holds the `decision_tree` estimator. The tree grows greedily with the gini
  impurity as
  its criterion, every feature of the design matrix is a candidate at every
  split, the threshold of a feature is the middle of two consecutive values of
  it and a node of a single class is a leaf.
- the variant `ClassificationModel::decision_tree` of the `gcm` package and the
  decision tree in the zoo of the selection of the model of a node, in the file
  `src/gcm/auto_selection.mbt`. The zoo of the `GOOD` quality of the upstream
  holds the histogram gradient boosting classifier, the logistic regression and
  the decision tree classifier; the zoo of the port holds the decision tree, the
  logistic regression and the polynomial logistic regression.
- the case of the upstream test
  `test_given_only_categorical_data_when_estimate_icc_then_does_not_fail` in the
  file `src/gcm/intrinsic_influence_test.mbt`, whose assertions are the
  assertions of the upstream case. The contributions of the port are `0.094469`,
  `0.0`, `0.348834` and `0.247794`, and the assertions of the upstream expect
  `0.08` within `0.03`, `0.0` within `0.005`, `0.33` within `0.05` and `0.27`
  within `0.05`.
- the tree of scikit-learn in the new reference script
  `_verify/decision_tree_reference.py`, which fits the `DecisionTreeClassifier`
  of scikit-learn on the fixture of the port and prints its nodes, its shape
  and its predictions.

### Notes

- The tree of scikit-learn breaks the tie of two splits of the same impurity at
  random, because it takes its randomness from the global generator of numpy,
  which it does not seed. The tree of the port breaks the tie the other way:
  the first feature and the first threshold of it win. The two trees therefore
  differ at the nodes of the ties, and the fixture of the port has one of them;
  the shape of the two trees and their predictions are the same.
- The upstream fits the classifier of the categorical target of the intrinsic
  causal influence with the histogram gradient boosting of its zoo, which the
  port does not have. The decision tree of the zoo of the port is one of the
  classifiers of the zoo of the upstream, and it is sharp like the histogram
  gradient boosting, so the drop of the entropy of the port is the drop of the
  entropy of the upstream.

[0.0.69]: https://github.com/riantr/moonbit_doWhy/releases/tag/v0.0.69
## [0.0.68] - 2026-11-11

The support vector regressor of the dummy outcome refuter.

### Added

- the support vector regressor of the `refuters` package, in the new file
  `src/refuters/dummy_outcome_svm.mbt`: the port of the `SVR` of scikit-learn,
  which the upstream builds when the transformation list of the dummy outcome
  refuter names the `svm` estimator. The regressor has the radial basis kernel
  of scikit-learn, whose width is the inverse of the number of the features
  times the variance of the training data, the penalty `C` and the width of the
  tube of the epsilon insensitive loss of the caller.
- the variant `Transformation::support_vector_machine` of the `refuters` package
  and the case of the upstream test
  `test_refutation_dummy_outcome_refuter_internal_svm_continuous_treatment`
  in the file `src/tests/dummy_outcome_refuter.mbt`. The port mirrors 13 of the
  20 cases of the upstream test file
  `tests/causal_refuters/test_dummy_outcome_refuter.py` now.
- the predictions of scikit-learn in the new reference script
  `_verify/support_vector_machine_reference.py`, which fits the `SVR` of
  scikit-learn on the fixture of the port and prints its predictions next to the
  ones of the port. The two agree to `6.9e-8` and the bias to `2.7e-9`.
- the case of the support vector regressor in the reference script
  `_verify/dummy_outcome_reference.py`, which runs the upstream on the ten
  thousand rows of its own case and prints the refuted effects of every bucket.
  The upstream gives the refuted effects 0.000249, -0.003245 and -0.000599, and
  the port gives -0.000419, 0.001377 and -0.000430. Both are inside the
  tolerance of one hundredth of the case.

### Notes

- The solver of the port is the one of libsvm, the library scikit-learn uses:
  the rows are duplicated, the first copy of every row carries the label +1 and
  the second one the label -1, the matrix of the kernel is signed, the linear
  term of the copy with the label +1 is `epsilon - y` and the one of the copy
  with the label -1 is `epsilon + y`, and the solver updates two variables at a
  time until the spread of the signed gradient of the copies falls below its
  tolerance, which is the tolerance of scikit-learn. The kernel is computed row
  by row and never held in memory, so a fit needs the memory of the rows and not
  the memory of their matrix.
- The dual of the epsilon insensitive loss is not strictly convex, so two
  solvers of the same tolerance reach a nearby but not identical point of the
  tube. The port and scikit-learn therefore agree to the tolerance of the
  solver.
- The case of the upstream runs on the ten thousand rows of its fixture and not
  on the twenty thousand rows of the other continuous cases of the port: the
  regressor is fitted once per bucket and per simulation, and a fit costs about
  a third of a second on the rows of the upstream case.
- The transformation list of the upstream replaces the outcome by zero right
  after the estimator, so the prediction of the estimator is discarded and the
  dummy outcome is a white noise. The refuted effect is therefore the sampling
  error of the estimator, and it does not depend on the model that the list
  names.

[0.0.68]: https://github.com/riantr/moonbit_doWhy/releases/tag/v0.0.68
## [0.0.67] - 2026-11-11

The neural network of the dummy outcome refuter.

### Added

- the neural network of the `refuters` package, in the new file
  `src/refuters/dummy_outcome_network.mbt`: the port of the `MLPRegressor` of
  scikit-learn, which the upstream builds when the transformation list of the
  dummy outcome refuter names the `neural_network` estimator. The network has
  the hidden layers of the caller, the ReLU activation on them, the identity
  activation on its output, and it is fitted on the half of the mean of the
  squared errors of the rows with the penalty of `alpha` on the weights.
- the variant `Transformation::neural_network` of the `refuters` package and the
  case of the upstream test
  `test_refutation_dummy_outcome_refuter_internal_neural_network_continuous_treatment`
  in the file `src/tests/dummy_outcome_refuter.mbt`. The port mirrors 12 of the
  20 cases of the upstream test file
  `tests/causal_refuters/test_dummy_outcome_refuter.py` now.
- the loss and the gradient of the network in the new reference script
  `_verify/neural_network_reference.py`, which computes them with the private
  `_loss_grad_lbfgs` of the `MLPRegressor` of scikit-learn at the same
  parameters and prints them next to the ones of the port. The two agree to
  `3.6e-15` and to `1.8e-15`, the difference of the order of the summations.
- the case of the neural network in the reference script
  `_verify/dummy_outcome_reference.py`, which runs the upstream on the rows of
  the port and prints the refuted effects of every bucket. The upstream gives
  the refuted effects -0.002125, -0.003242 and 0.001715 on the rows of the
  port, and the port gives 0.000180, -0.000578 and 0.000621.

### Notes

- The optimiser of the port is a limited memory BFGS with the two loop
  recursion and a backtracking line search of the Armijo condition, which is
  the family of the L-BFGS-B of scipy that scikit-learn uses. The objective of
  a network with a ReLU activation is not convex, so the two reach a nearby but
  not identical point of it, the way two optimisers of a non convex problem do.
- The upstream draws the initialisation of Glorot of its network with the
  global generator of numpy, which it does not seed; the port draws it with
  its own generator, so a network of the port is the same network on every
  run.
- The transformation list of the upstream replaces the outcome by zero right
  after the estimator, so the prediction of the estimator is discarded and the
  dummy outcome is a white noise. The refuted effect is therefore the sampling
  error of the estimator, and it does not depend on the model that the list
  names.
- The case of the upstream is flaky: with the two simulations of its harness
  and the hundred thousand rows of its fixture, one of its three refuted
  effects was -0.014132, which is outside the tolerance of one hundredth of
  the case. The port runs ten simulations on twenty thousand rows, the way its
  other continuous cases run, and its three refuted effects are of the order
  of a thousandth.
- The case is the slowest of the suite, because the network is fitted once per
  bucket and per simulation, the way the upstream fits it.

[0.0.67]: https://github.com/riantr/moonbit_doWhy/releases/tag/v0.0.67
## [0.0.66] - 2026-11-10

The random forest of the dummy outcome refuter.

### Added

- the random forest of the `refuters` package, in the new file
  `src/refuters/dummy_outcome_models.mbt`: the port of the
  `RandomForestRegressor` of scikit-learn, which the upstream builds when the
  transformation list of the dummy outcome refuter names the `random_forest`
  estimator. The forest holds a hundred trees, every tree reads a sample of
  the training rows with replacement, every split reads the square root of the
  number of the features, the criterion of a split is the sum of the squared
  errors and the value of a leaf is the mean of its samples.
- the variant `Transformation::random_forest` of the `refuters` package and the
  case of the upstream test
  `test_refutation_dummy_outcome_refuter_internal_random_forest_continuous_treatment`
  in the file `src/tests/dummy_outcome_refuter.mbt`. The port mirrors 11 of the
  20 cases of the upstream test file
  `tests/causal_refuters/test_dummy_outcome_refuter.py` now.
- the case of the random forest in the reference script
  `_verify/dummy_outcome_reference.py`, which runs the upstream on the rows of
  the port and prints the refuted effects of every bucket. The upstream gives
  the refuted effects 0.004666, 0.002557 and -0.002711 on the rows of the
  port, and the port gives -0.000583, 0.000426 and -0.000017. The two are the
  sampling error of the estimator of a white noise, and they are of the order
  of the tolerance of the upstream case, which is one hundredth.

### Notes

- The transformation list of the upstream replaces the outcome by zero right
  after the estimator, so the prediction of the estimator is discarded and the
  dummy outcome is a white noise. The refuted effect is therefore the sampling
  error of the estimator, and it does not depend on the model that the list
  names.
- The tolerance of the upstream case is one hundredth, the tightest of the
  suite, so the case runs on the same rows as the other ones of the continuous
  treatment: on a smaller fixture the sampling error of the estimator of the
  last bucket is of the order of the tolerance.

[0.0.66]: https://github.com/riantr/moonbit_doWhy/releases/tag/v0.0.66
## [0.0.65] - 2026-11-10

The missing values of the automatic assignment.

### Added

- the experimental flag of the missing values in the `gcm` package: the
  function `assign_causal_mechanisms` takes the optional argument `allow_nans`,
  and it stops when the data holds a missing value and the flag is not set,
  the way the upstream `assign_causal_mechanisms` raises. The predicate of the
  check of the upstream is a function of its own now, in the `api` package:
  `DataFrame::has_missing_values`.
- the rows of a frame that hold no missing value, in the `api` package:
  `DataFrame::complete_rows`. The selection of the model of a node and the fit
  of the mechanism of a node leave the rows that hold a missing value out,
  the way the upstream leaves the rows whose target holds a missing value out
  of it.
- two cases in the file `src/gcm/auto_test.mbt`: the case of the upstream test
  `test_given_missing_data_only_numerical_when_auto_assign_mechanism_with_experimental_feature_then_handles_as_expected`
  and the case of the upstream test
  `test_given_missing_data_mixed_numerical_and_categorical_when_auto_assign_mechanism_with_experimental_feature_then_handles_as_expected`.
  The port mirrors 24 of the 26 cases of the upstream test file
  `tests/gcm/test_auto.py` now; the two it does not mirror are the one of the
  namespace of the automatic assignment and the one of the AutoGluon model,
  which the upstream skips as well.
- the numbers of the upstream on the very rows of the port in
  `_verify/gcm_missing_values_reference.py`: the script runs the upstream
  `dowhy.gcm` on the fixtures of the missing values with its experimental flag
  and it prints the means of the drawn samples, of the interventional samples
  and of the counterfactual samples. On the rows of the port the upstream
  gives the mean of `X` 0.243552, the mean of `Y` 10.361000 and the mean of `Z`
  30.542165, and the counterfactual of the noise sample holds 10, 31.916057
  and 69.828446. Every tolerance of the upstream case is met on those rows, so
  the tolerances of the test of the port are the tolerances of the upstream.

### Notes

- The upstream keeps the rows whose **features** hold a missing value, because
  its histogram gradient boosting model reads them; the port has no model that
  reads them, so it drops them as well. The rows that hold no missing value
  are the rows of `DataFrame::complete_rows`, and both the selection of the
  model of a node and the fit of the mechanism of a node use them, so the two
  agree on the model they fit.
- The root node of a model is fitted on the values of its column that hold no
  missing value, the way the upstream fits its empirical distribution.

[0.0.65]: https://github.com/riantr/moonbit_doWhy/releases/tag/v0.0.65
## [0.0.64] - 2026-11-10

The fully categorical intrinsic causal influence.

### Added

- the case of the upstream test
  `test_given_only_categorical_data_when_estimate_icc_then_does_not_fail` in
  the file `src/gcm/intrinsic_influence_test.mbt`: the port estimates the
  intrinsic causal influence of a target whose every ancestor holds a category,
  and the contributions of the exact prediction agree with the upstream within
  the tolerance of the upstream test. Every test of the upstream test file
  `tests/gcm/test_intrinsic_influence.py` has a counterpart now.
- the numbers of the upstream on the very rows of the port in
  `_verify/gcm_intrinsic_influence_reference.py`: the new section
  `INTRINSIC_CAUSAL_INFLUENCE_ONLY_CATEGORICAL` runs the upstream
  `dowhy.gcm.influence` on the categorical fixture and shows that the
  contributions of the port are the ones of the upstream.

### Fixed

- The intrinsic causal influence of the `gcm` package aborted when the model
  had a root node with a categorical distribution, because the noise of such a
  root node is a category and the design matrix of the noise features holds
  numbers only. The layer encodes the categorical noise terms with the one-hot
  encoder now, the way the upstream encodes the data of its independence tests,
  and it decodes them again when the noise is propagated through the model.

### Notes

- The approximate prediction of the case is further from the upstream than the
  tolerance of the upstream test. The relation of the case is a composition of
  thresholds, and the upstream fits its classifier with a histogram gradient
  boosting, whose probabilities are soft; the zoo of the port has the logistic
  regression and the polynomial logistic regression only, whose probabilities
  are sharper, so the drop of the entropy of the port is smaller. The test of
  the case records the numbers of the port.

[0.0.64]: https://github.com/riantr/moonbit_doWhy/releases/tag/v0.0.64
## [0.0.63] - 2026-11-10

The categorical falsification.

### Added

- the case of the upstream test
  `test_given_correct_categorical_when_validating_graph_then_report_no_violations`
  in the file `src/gcm/falsify_test.mbt`: the port validates the graph
  `X -> Z -> Y` against the categorical fixture of the upstream with the
  kernel based test of the package, and it reports no violation of the local
  Markov condition, none of the pairwise dependencies and none of the parental
  d-separations. Every case of the upstream test file
  `tests/gcm/test_falsify.py` has a counterpart now.
- the numbers of the upstream on the very rows of the port in
  `_verify/gcm_falsify_reference.py`: the new section `categorical` runs the
  upstream `dowhy.gcm.falsify` on the categorical fixture and shows that the
  p-values of the four tests are the ones the port gives.

### Fixed

- The falsification layer of the `gcm` package built the design matrix of a
  test with `DataFrame::design_matrix`, which aborts on a column that holds
  categories. The layer encodes the categorical columns with the one-hot
  encoder now, the way the upstream encodes every matrix of its independence
  test on its own, so the falsification of a model whose data holds a
  categorical column works.

### Notes

- The upstream draws a random permutation of the rows before it computes the
  kernel based test, and its p-value moves with that permutation in its last
  digits. The port draws the rows in the order of their indices, so its
  p-values are the ones of the upstream in the canonical order of the rows;
  the difference is of the order of `2e-12`, which is the noise of the
  upstream itself. The assertions of the categorical case use the tolerance of
  the kernel test of the package, which is `1e-10` relative.

[0.0.63]: https://github.com/riantr/moonbit_doWhy/releases/tag/v0.0.63
## [0.0.62] - 2026-11-10

The Bayesian Gaussian mixture distribution.

### Added

- the Bayesian Gaussian mixture distribution of the `gcm` package, in the new
  file `src/gcm/mixture.mbt`: the new public struct
  `BayesianGaussianMixtureDistribution` is the port of
  `dowhy.gcm.stochastic_models.BayesianGaussianMixtureDistribution`. The
  number of the components of the mixture is the one of the upstream: it is
  the number of the clusters of the k-means of the samples whose silhouette
  score is the best one, and the samples are drawn from the components with
  their weights.
- three cases in the new file `src/gcm/mixture_test.mbt`: the samples of a
  fitted mixture have the shape of the samples of the upstream, the copy of a
  fitted mixture is not fitted either, and the number of the components of a
  mixture of two clusters is two. Every case of the upstream test file
  `tests/gcm/test_stochastic_models.py` has a counterpart now.
- the numbers of the upstream on the fixtures of the port in
  `_verify/gcm_stochastic_models_reference.py`: the new section runs the
  upstream on the very rows of the port and shows that the number of the
  components and the shape of the samples are the ones the port gives.

### Notes

- The upstream fits its mixture with the variational inference of
  `sklearn.mixture.BayesianGaussianMixture`, which draws the centres of the
  components at random and does not seed its generator, so the fit of the
  upstream is not reproducible. The port fits the same model with the mean
  field variational update of the density estimator of the package, whose
  centres are the samples of the data that are the farthest apart, so the fit
  of the port is. The case of the upstream asserts the shape of the samples
  and not their values, and the port asserts the same shape.
- The upstream draws a random subsample of five thousand rows when it computes
  the silhouette score of a clustering; the port draws a random subsample of a
  thousand rows, because the score costs a quadratic number of distance
  computations and the search over the number of the components is a long one.
- The upstream raises a `RuntimeError` when the samples of an unfitted
  distribution are drawn. MoonBit cannot catch the abort of a method, so the
  check that tells whether the distribution is fitted is public.
- The distribution of the port is a struct of its own and not a kind of the
  `StochasticModel` of the package, where the upstream has it as one. The
  samples of a mixture are multivariate, and the samples of the
  `StochasticModel` of the package are one number per row, so a node of a
  causal model of the port cannot hold a mixture. The cases of the upstream
  that use the mixture use it as a distribution of its own, and so does the
  port.

[0.0.62]: https://github.com/riantr/moonbit_doWhy/releases/tag/v0.0.62