# Standard Analytic Project Structure - Worked Example

> A filled-in version of the scaffold from `templates/standard_analytic_project_structure/`, showing what a real analytic project looks like end to end. The example continues the DNS exfiltration / C2 thread from Phase 02 and the rest of the Phase 03 examples.
>
> Read [`../../templates/standard_analytic_project_structure/README.md`](../../templates/standard_analytic_project_structure/README.md) first if you want the rationale behind the layout. This folder is the same shape with code, config, and docs in it.

## What Lives Here

```
dns_tunneling_v1/
├── README.md
├── requirements.txt
├── config/
│   └── config.yaml
├── src/
│   ├── __init__.py
│   ├── config.py
│   ├── data.py
│   ├── features.py
│   ├── detection.py
│   ├── output.py
│   └── pipeline.py
├── scripts/
│   └── run_analytic.py
├── tests/
│   └── test_pipeline.py
└── docs/
    ├── analytic_design_doc.md
    ├── analytic_profile.md
    └── validation_plan.md
```

The code here is illustrative. It is not wired to a real SIEM and the queries are placeholders. The point is to show how the pieces fit together, not to give you a working DNS tunneling detector to drop into production.

## How to Read It

Start with `README.md`, then `docs/analytic_profile.md`, then `docs/analytic_design_doc.md`. By that point you should know what the analytic does, why it exists, and what the inputs and outputs are. Then read `src/pipeline.py` to see how the modules chain together, and follow the imports from there into `data.py`, `features.py`, `detection.py`, and `output.py`.

The `docs/` directory in this example just points back to the worked examples in the parent `examples/` folder so the documentation stays in one place. In a real project the docs live in the project directory itself.
