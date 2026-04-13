# Standard Analytic Project Structure

> A reference scaffold for building a SOC analytic. This is one example of a layout that works. It is not the only valid layout, and your team should adapt it to fit your tooling, your platform, and your conventions. The point is to commit to a single shape and reuse it. Not to follow this one to the letter.
>
> A worked example of this scaffold filled in for a real analytic lives in [`../../examples/standard_analytic_project_structure/`](../../examples/standard_analytic_project_structure/).

## Why a Standard Scaffold

Every analytic the team builds should look roughly the same from the outside. When a teammate opens a project, they should know where to find the configuration, where the detection logic lives, how to run it, and how to test it. If those answers change from project to project, you are paying a tax every time someone new touches the code.

The scaffold below tries to enforce a few principles:

- Logic is separated from configuration.
- Inputs and outputs are explicit.
- There is one entry point.
- Tests exist, even if they are minimal.
- Documentation lives next to the code.

You will notice this is not a framework. There are no abstract base classes or plugin systems. That is on purpose. Build the first analytic the simple way, and pull common code into shared modules later when you have evidence that it should be shared.

## Layout

```
analytic_name/
├── README.md                  # What this analytic is, how to run it
├── requirements.txt           # Pinned dependencies
├── config/
│   └── config.yaml            # Thresholds, windows, paths, population filters
├── src/
│   ├── __init__.py
│   ├── config.py              # Loads config.yaml and environment variables
│   ├── data.py                # Pulls input data from SIEM / data lake
│   ├── features.py            # Feature engineering
│   ├── detection.py           # Core detection logic
│   ├── output.py              # Output schema and formatting
│   └── pipeline.py            # Orchestrates data → features → detection → output
├── scripts/
│   └── run_analytic.py        # Single entry point. Imports from src/.
├── tests/
│   └── test_pipeline.py       # Integration test on sample data
├── notebooks/                 # Exploration only. Not production.
└── docs/
    ├── analytic_design_doc.md
    ├── analytic_profile.md
    └── validation_plan.md
```

## What Goes Where

### `README.md`

The project README is short. It should answer: what this analytic detects, how to run it, what the inputs and outputs are, and where the detailed docs live. Two paragraphs and a code block. If a new teammate cannot run the analytic from a fresh clone using only this README, fix the README.

### `requirements.txt`

Pinned dependencies with major versions bounded. Do not let an unpinned dependency change the behavior of a production detection without anyone noticing.

### `config/config.yaml`

Everything the analytic might want to tune lives here. Thresholds, time windows, population filters, output destinations, schedule. If you find yourself editing source code to change a number, that number belongs in config instead.

A reasonable starting structure:

```yaml
analytic:
  name: analytic_name
  version: 0.1.0

inputs:
  source_table: source.table_name
  baseline_window_days: 30
  detection_window_days: 1

filters:
  exclude_subnets:
    - 10.99.0.0/16
  exclude_hostnames: []

detection:
  score_threshold: 0.83
  min_event_count: 100

output:
  destination: alerts.analytic_name
  alert_volume_cap: 50
```

### `src/`

Source code, kept small and flat. One responsibility per file. Resist the urge to create deep package hierarchies for an analytic that has six functions in it.

- **`config.py`** loads `config.yaml` and any environment variables. Do not scatter `os.getenv` calls across the codebase. One module owns config loading.
- **`data.py`** pulls input data. The function signature should make the source obvious. If the analytic queries a SIEM, this is where the query lives.
- **`features.py`** computes features. Each feature is a function. Reference the Phase 01 feature catalog where features are shared.
- **`detection.py`** is the actual detection logic. Counting, thresholds, models, whatever the method justification said. This is the only file that should know about the algorithm.
- **`output.py`** formats the output. The schema lives here and matches what the design doc says it should produce.
- **`pipeline.py`** chains the above together: load data, compute features, run detection, format output. It should be readable top to bottom in 30 lines.

### `scripts/run_analytic.py`

The single entry point. Reads config, runs `pipeline.run()`, writes output. No business logic in this file. If somebody asks "how do I run this analytic" the answer is always `python scripts/run_analytic.py`.

### `tests/test_pipeline.py`

At least one integration test. Feed sample input through the pipeline and assert that the output has the expected shape, types, and required fields. The bar is not test coverage. The bar is "this breaks loudly when something is wrong." Add regression tests when something does break.

### `notebooks/`

For exploration. Anything in here is allowed to be messy. Nothing in here is allowed to be production. If a notebook is producing alerts that anyone acts on, it has earned the right to be promoted to a real project and rebuilt against this scaffold.

### `docs/`

The Phase 03 artifacts live with the code, not in a separate wiki. When the code changes, the docs are right there to change with it. When somebody opens the project, the docs are the first thing they see. Detached documentation rots almost immediately. Co-located documentation has a fighting chance.

## Two Archetypes

Most SOC analytics fall into one of two shapes, and this scaffold should support both.

**Model-based analytics.** Anything with a trained model. The scaffold above already covers this. The model itself lives in `src/detection.py` (or in a `model.py` if it gets large enough to deserve its own file). Training and inference share the same data and feature modules, which is the whole point.

**Query or pipeline analytics.** ETL, SQL, heuristics, rule-derived. There is no trained model, but the same standards apply. The query lives in `src/detection.py` (or in a `queries/` subfolder if there are several). Configuration is still external. The integration test still feeds sample data through the pipeline and checks the output. Documentation is still co-located.

The shape is the same. The implementation is different. That is the point of having a standard scaffold instead of two separate ones.

## What Not to Do

- Do not skip the design doc or the profile because the analytic is "small." Small analytics are the ones that get inherited with no context.
- Do not put production logic in a notebook.
- Do not hardcode thresholds, paths, or schedules in source code.
- Do not invent a new project layout for every analytic.
- Do not build abstractions before you have built at least three analytics. Wait until you can see what is actually shared.
