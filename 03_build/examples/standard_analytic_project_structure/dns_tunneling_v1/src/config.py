"""Configuration loading for dns_tunneling_v1."""
import os
from pathlib import Path

import yaml
from dotenv import load_dotenv

load_dotenv()

PROJECT_ROOT = Path(__file__).parent.parent


def load_config() -> dict:
    """
    Load the analytic configuration from config/config.yaml.

    Returns
    -------
    dict
        Parsed configuration dictionary.
    """
    with open(PROJECT_ROOT / "config" / "config.yaml") as f:
        return yaml.safe_load(f)


SIEM_TOKEN = os.getenv("SIEM_TOKEN")
