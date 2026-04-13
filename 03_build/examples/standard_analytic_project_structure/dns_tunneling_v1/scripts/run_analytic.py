"""Single entry point for dns_tunneling_v1.

Usage
-----
    python scripts/run_analytic.py
"""
from src.pipeline import run


def main() -> None:
    """Run the analytic and report how many alerts were produced."""
    alerts = run()
    print(f"dns_tunneling_v1 produced {len(alerts)} alerts.")
    # In production, hand `alerts` off to the team's alert sink here.


if __name__ == "__main__":
    main()
