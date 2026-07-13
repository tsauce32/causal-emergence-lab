# causal-emergence-lab

`causal-emergence-lab` is an experimental analysis library for applying Erik
Hoel's Causal Emergence 2.0 framework to discrete trajectories and large,
continuous temporal datasets. It creates evidence-linked, explicitly qualified
narrative reports rather than silently converting observational patterns into
causal claims.

The companion [Causal Emergence Zoo](https://github.com/tsauce32/causal-emergence-zoo)
remains the home for benchmark exhibits, curated fixtures, and implementation
comparisons. This repository is the analysis workbench: data ingestion, state
modeling, CE2 discovery, validation, and report generation.

## What It Does

- Estimates finite transition models from discrete trajectories or streams large
  CSV and Parquet datasets through a frozen, auditable state encoder.
- Discovers exact CE2 paths through eight states and clearly labeled bounded
  searches through sixteen states.
- Tests time permutation, grouped bootstrap, held-out trajectories, and
  multiresolution stability where the data support them.
- Produces portable JSON artifacts and self-contained HTML reports with charts,
  claims, evidence, counterevidence, and limitations.

## Interpretation Boundary

Lab reports describe a declared finite Markov model. For observational data,
they do not independently establish that one real-world variable causes another.
Every non-exhaustive search result records its search budget and coverage; it is
never presented as a global CE2 optimum.

## Repository Layout

```text
src/           Analysis library and the `cel` command-line interface
docs/          User guides, CE2 conventions, and release documentation
tests/         Regression, compatibility, and end-to-end workflow tests
examples/      Reproducible inputs and empirical-pilot scripts
```

## First Analysis in Five Minutes

Install the ordinary user package:

```bash
python -m pip install causal-emergence-lab
```

Then run one command:

```bash
cel demo
```

It writes `cel-social-demo-report.html` and `cel-social-demo-result.json` in
the current directory. Open the HTML file in a browser to inspect the learned
states, CE response chart, macro dynamics, narrative claims, caveats, and
supporting evidence. The bundled country-year example is **synthetic**; it is
for learning the workflow, not evidence about real countries, religion,
poverty, or violence. See the [first-analysis guide](docs/first-analysis.md).
For Parquet files or Pandas/Polars DataFrames later, install the optional
readers with `python -m pip install "causal-emergence-lab[tabular]"`.

## Developer Quick Start

```bash
python -m pip install -e ".[dev]"
python -m pytest
```

Run a small reference model:

```python
from causal_emergence_lab import load_system

system = load_system("two_block_noisy_4")
print(system["microscale"]["metrics"]["causal_power"])
print(system["emergent_hierarchy"]["best_partition"]["deltaCP"])
```

The compact reference fixtures remain available for regression and calibration:

```bash
cel list
cel summarize two_block_noisy_4 --notes
cel greedy two_block_noisy_4 --paths 20 --branching-factor 2
cel validate two_block_noisy_4
cel compare two_block_noisy_4 examples/implementation-result.example.json
```

Run a branching greedy search from Python:

```python
from causal_emergence_lab import branching_greedy_search, load_system

system = load_system("two_block_noisy_4")
result = branching_greedy_search(system["microscale"]["tpm"], n_paths=20, branching_factor=2)
print(result["best_partition"]["blocks"])
print(result["best_partition"]["deltaCP"])
```

## Guided Exploration

For an unfamiliar grouped numeric CSV, CSV.GZ, or Parquet path, generate a documented plan, full JSON
result, and self-contained report with SVG charts:

```bash
cel explore observations.csv \
  --entity session --time time \
  --report report.html --output result.json
```

The report includes resolution response, state support, macro dynamics,
feature-grounded state descriptions, validation evidence, and selectable
claim-level support/counterevidence. From Python, `explore()` also accepts
Pandas and Polars DataFrames; file paths preserve bounded-memory input semantics.
Install optional readers with `pip install "causal-emergence-lab[tabular]"`. See the
[guided exploration guide](docs/guided-exploration.md).

## Stable v0.2 API

The original dictionary-returning functions remain available. For new work, use
the typed v0.2 workflow, which gives each stage a versioned, serializable object:

```python
from causal_emergence_lab import explore_typed

result = explore_typed("country_year.parquet", entity="country_code", time="year")
print(result.summary())
result.export_report("report.html")
```

See the [public API contract](docs/public-api.md) and [changelog](CHANGELOG.md)
for migration and artifact details.

## Experimental CE 2.0 Narrative Workflow

For small discrete trajectory datasets, the package can estimate a first-order
Markov TPM, find dynamically consistent CE 2.0 scales, apportion CP gains along
a nested micro-to-macro path, and return an auditable narrative graph.

```bash
cel narrate examples/two-block-trajectories.example.json
cel narrate examples/two-block-trajectories.example.json --json --output narrative.json
```

```python
from causal_emergence_lab import analyze_trajectories

result = analyze_trajectories(
    [["A", "A", "B", "B", "A"], ["C", "C", "D", "D", "C"]],
    state_labels=["A", "B", "C", "D"],
)
print(result["narrative_text"])
```

This prototype follows the CE 2.0 path formulation, rather than reinterpreting
the existing best-partition hierarchy as CE 2.0. It performs exhaustive search
through eight states, then automatically uses a bounded, dynamically consistent
beam search for 9–16 states. Beam results explicitly report their budget,
coverage, and non-global-optimality; they are not exact CE 2.0 optima.
Trajectory-derived models remain labelled observational. See [the narrative API guide](docs/narrative-api.md).

## Streaming Continuous CSV Workflow

Large continuous datasets can now be streamed through a bounded-memory bridge:
a reservoir-sampled, frozen k-means encoder converts observations into 2–8
learned microstates for exact CE 2.0, or 9–16 learned microstates for the
explicitly bounded beam search. The package builds a finite TPM in either case;
this is not native continuous-state CE 2.0. Beam results report non-exhaustive
coverage and must not be interpreted as global CE 2.0 optima.

```bash
cel narrate-continuous observations.csv \
  --feature temperature --feature pressure \
  --trajectory-column session --time-column time \
  --microstates 6 --reservoir-size 100000 \
  --json --output continuous-narrative.json
```

The file is read twice but never loaded in full. Rows must be grouped by
trajectory and time ordered; arbitrary interleaved IDs are intentionally not
supported in bounded-memory mode. This is a discretized continuous-data bridge,
not native continuous-state CE 2.0. See [the continuous-data guide](docs/continuous-data.md).

## Reference-Fixture Compatibility

The Lab retains compact reference fixtures and result-comparison helpers while
the broader exhibit catalog remains in the Zoo. They are useful for regression
tests and for checking that a new CE implementation uses the declared
conventions.

1. Compare another implementation's output with
   `examples/implementation-result.example.json`.
2. Contribute a reusable exhibit to the
   [Causal Emergence Zoo](https://github.com/tsauce32/causal-emergence-zoo).

See [docs/input-format.md](docs/input-format.md) for the comparison contract.

The implementation-result format now includes an optional harmonization layer for multiple algorithm families, macro-map types, score namespaces, and comparison tiers. This lets CE 2.0, Engineering Emergence, network EI, SVD, dynamical-independence, or learned-latent methods report comparable outputs without pretending to use the same metric.

Reference fixtures are package data. A normal wheel install can load them with
`load_system()`; an editable checkout is not required.

## Design Goals

1. Make CE2 exploration practical without hiding modeling and search limits.
2. Link every narrative statement to inspectable model evidence and caveats.
3. Scale input handling by rows while reporting the finite-state search boundary.
4. Preserve reproducible, serializable analysis artifacts.
5. Use the Zoo as a companion calibration resource rather than conflating the
   analysis library with an exhibit collection.

## Documentation

- [Problem statement](docs/problem-statement.md)
- [Conventions](docs/conventions.md)
- [Input and comparison formats](docs/input-format.md)
- [Adapter guide](docs/adapter-guide.md)
- [Compatibility levels](docs/compatibility-levels.md)
- [Algorithm harmonization spec](docs/algorithm-harmonization-spec-change.md)
- [CE 2.0 narrative API](docs/narrative-api.md)
- [Hoel CE 2.0 paper reference systems](docs/ce2-paper-reference.md)
- [Streaming continuous data](docs/continuous-data.md)
- [Multiresolution CE2 improvement specification](docs/multiresolution-ce2-spec.md)
- [Five-minute first analysis](docs/first-analysis.md)
- [Guided exploration and HTML reports](docs/guided-exploration.md)
- [Continuous multiscale recovery case study](docs/continuous-recovery-case-study.md)
- [Social-system atlas workflow](docs/social-system-atlas.md)
- [Contributing](CONTRIBUTING.md)

## Roadmap

- Expand the Hoel CE 2.0 reference suite when exact paths or supplementary fixtures are published.
- Benchmark approximate CE 2.0 search on larger published and domain-specific systems.
- Add Engineering Emergence examples with branching greedy hierarchy traces for systems too large to exhaust.
- Add reference plots for each benchmark family.
- Add adapters/examples for comparing outputs from PyMergence and `einet`.

## Maintainer

Started by Thomas Hampton, `ThomasRHampton@gmail.com`.

## Contributing

Contributions should include:

- A generator or enough provenance to reproduce the benchmark
- A metadata entry explaining the conceptual role
- Expected metrics and coarse-grained outputs
- Tests that regenerated data match the stored fixture
- Notes about conventions when they differ from published terminology
