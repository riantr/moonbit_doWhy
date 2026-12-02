name = "riantr/moonbit_dowhy"

version = "0.0.103"

readme = "README.mbt.md"

repository = "https://gitee.com/ren-yongxiang/moonbit_doWhy"

license = "MIT"

keywords = [
  "causal-inference",
  "dowhy",
  "causal-graph",
  "causal-discovery",
  "backdoor",
  "frontdoor",
  "propensity-score",
  "treatment-effect",
  "refutation",
  "overlap",
  "identifiers",
  "estimators",
  "shapley-values",
  "independence-test",
  "structural-causal-model",
  "causal-mechanism",
  "what-if",
  "counterfactual",
]

description = "MoonBit port of DoWhy 0.14 (PyWhy): causal graph construction, effect identification, effect estimation, refutation, intervention sampling, temporal graphs, causal discovery with the PC algorithm, and the portable core of the graphical causal models. Pure MoonBit with zero external runtime dependencies."

source = "src"

preferred_target = "native"

supported_targets = [ "js", "wasm", "wasm-gc", "native" ]
