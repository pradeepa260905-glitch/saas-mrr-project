"""
Unit tests for configuration loading, validation, and generator initialization.
"""

from pathlib import Path
# pyrefly: ignore [missing-import]
import numpy as np
# pyrefly: ignore [missing-import]
import pytest
from src.generator import SaaSDataGenerator
from src.utils import load_config, validate_config_structure


def test_config_loading(sample_config):
    """Test that configuration loads properly and contains core keys."""
    assert sample_config["company"]["name"] == "CloudFlow Analytics"
    assert sample_config["simulation"]["customer_count"] == 10000
    assert len(sample_config["plans"]) == 4
    assert "segments" in sample_config
    assert "regions" in sample_config
    assert "industries" in sample_config


def test_invalid_config_validation():
    """Test that config validation catches missing sections and invalid values."""
    invalid_config = {"company": {"name": "Test"}}
    with pytest.raises(ValueError, match="Missing required sections"):
        validate_config_structure(invalid_config)

    invalid_count_config = {
        "company": {"name": "Test"},
        "simulation": {"customer_count": 0},
        "plans": [],
        "segments": {},
        "regions": {},
        "industries": {},
    }
    with pytest.raises(ValueError, match="customer_count must be a positive integer"):
        validate_config_structure(invalid_count_config)


def test_generator_initialization():
    """Test that SaaSDataGenerator initializes without error and loads plans."""
    config_path = Path(__file__).resolve().parent.parent / "config" / "config.yaml"
    gen = SaaSDataGenerator(config_path=config_path, seed=123)
    assert gen.seed == 123
    output = gen.run()
    assert "plans" in output
    df_plans = output["plans"]
    assert len(df_plans) == 4
    assert "plan_id" in df_plans.columns
    assert "monthly_price" in df_plans.columns

