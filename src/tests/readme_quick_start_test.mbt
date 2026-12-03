///|
/// The program of the quick start of the README, as a function of the tree.
///
/// The script `_verify/check_readme_snippet.py` requires this file to hold the
/// program of the README with its `fn main` replaced by the name of this
/// function, so that the quick start of the README is compiled by the tree of
/// the port and not only by a script that needs the network.
fn readme_quick_start() -> Unit {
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
    "backdoor.linear_regression", 1.0, 0.0, "ate",
  )

  println("ATE: " + estimate.estimate().to_string())
  println(
    "95% CI: [" +
    estimate.confidence_interval_lower().to_string() +
    ", " +
    estimate.confidence_interval_upper().to_string() +
    "]",
  )
}

///|
test "the quick start of the README runs" {
  readme_quick_start()
}
