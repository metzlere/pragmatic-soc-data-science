"""Single entry point for running the analytic.

Usage
-----
    python scripts/run_analytic.py
"""
from src.pipeline import run


def main() -> None:
    """Run the analytic and write its alerts to the configured destination."""
    alerts = run()
    print(f"Produced {len(alerts)} alerts.")
    # TODO: write alerts to the configured output destination.


if __name__ == "__main__":
    main()
