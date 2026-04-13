"""Integration test for the analytic pipeline.

The bar here is not test coverage. The bar is "this breaks loudly when
something is wrong." Feed sample data through the pipeline and assert
that the output has the expected shape, types, and required fields.
"""
import pandas as pd

# from src.features import compute_features
# from src.detection import score
# from src.output import format_alerts


def test_pipeline_smoke() -> None:
    """Smoke test: feed a small sample through the pipeline end to end."""
    # sample = pd.DataFrame({...})
    # features = compute_features(sample)
    # scored = score(features, config={...})
    # alerts = format_alerts(scored, config={...})
    # assert set(REQUIRED_FIELDS).issubset(alerts.columns)
    # assert len(alerts) >= 0
    raise NotImplementedError("Implement the smoke test once the pipeline exists.")
