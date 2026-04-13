# dns_tunneling_v1

> Detect internal hosts using DNS to move data out of the environment or talk to external command-and-control infrastructure.

## What This Detects

Hosts that send sustained, high-volume DNS queries with high-entropy subdomains, heavy NXDOMAIN responses, and unusual record types to a small number of external parent domains. Replaces the older `dns_subdomain_length_threshold` rule. Full version in `docs/analytic_profile.md`.

## How to Run

```bash
pip install -r requirements.txt
python scripts/run_analytic.py
```

## Inputs

- `dns.queries` from the four corporate recursive resolvers
- 30-day rolling baseline, 1-day detection window
- Daily batch at 06:00 UTC

## Outputs

- Alerts written to `alerts.dns_tunneling_v1`
- Output schema documented in `docs/analytic_design_doc.md`
- Cap of 50 alerts per day, currently averaging ~9

## Docs

- `docs/analytic_design_doc.md`
- `docs/analytic_profile.md`
- `docs/validation_plan.md`
