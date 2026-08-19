"""
Unit tests for customer dimension generation, weighted distributions, and regional integrity.
"""

from pathlib import Path
# pyrefly: ignore [missing-import]
import pytest

from src.customers import generate_customers
from src.generator import SaaSDataGenerator


def test_small_customer_generation(sample_config):
    """Test generating a small batch of 100 customers."""
    df_cust = generate_customers(sample_config, count_override=100)
    assert len(df_cust) == 100
    assert df_cust["customer_id"].nunique() == 100
    assert df_cust["customer_id"].iloc[0] == "CUST-00001"
    assert df_cust["customer_id"].iloc[-1] == "CUST-00100"


def test_country_region_mapping(sample_config):
    """Test that all countries map strictly to their valid parent region."""
    df_cust = generate_customers(sample_config, count_override=500)
    regions_config = sample_config["regions"]

    for _, row in df_cust.iterrows():
        region = row["region"]
        country = row["country"]
        valid_countries = regions_config[region]["countries"]
        assert country in valid_countries, f"Country '{country}' not valid for region '{region}'"


def test_signup_dates_validity(sample_config):
    """Test that all signup dates fall within the configured date bounds."""
    df_cust = generate_customers(sample_config, count_override=500)
    start_bound = sample_config["simulation"]["start_date"]
    end_bound = sample_config["simulation"]["end_date"]

    for date_str in df_cust["signup_date"]:
        assert start_bound <= date_str <= end_bound, f"Date {date_str} outside [{start_bound}, {end_bound}]"


def test_distributions_and_profiles(sample_config):
    """Test segment, channel, and behavior profile categorical presence."""
    df_cust = generate_customers(sample_config, count_override=1000)

    # Check segments presence
    segments = set(df_cust["customer_segment"])
    assert "SMB" in segments
    assert "Mid-Market" in segments
    assert "Enterprise" in segments

    # Check behavior profiles presence
    behaviors = set(df_cust["customer_behavior_profile"])
    assert "Stable" in behaviors
    assert "Growth" in behaviors
    assert "Churn Prone" in behaviors


def test_reproducibility(sample_config):
    """Test that setting identical seeds yields identical customer datasets."""
    config_path = Path(__file__).resolve().parent.parent / "config" / "config.yaml"

    gen1 = SaaSDataGenerator(config_path=config_path, seed=42)
    out1 = gen1.run(count_override=200)

    gen2 = SaaSDataGenerator(config_path=config_path, seed=42)
    out2 = gen2.run(count_override=200)

    pd_testing = pytest.importorskip("pandas.testing")
    pd_testing.assert_frame_equal(out1["customers"], out2["customers"])


def test_full_10k_customer_generation(sample_config):
    """Test full scale 10,000 customer generation."""
    df_cust = generate_customers(sample_config, count_override=10000)
    assert len(df_cust) == 10000
    assert df_cust["customer_id"].nunique() == 10000
    assert not df_cust.isnull().values.any()
