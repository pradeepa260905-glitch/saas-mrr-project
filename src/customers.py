"""
Customer dimension generator for CloudFlow Analytics.
Generates realistic, weighted B2B customer demography and behavioral profiles.
"""

from datetime import datetime, timedelta
from typing import Any, Dict, List, Optional
# pyrefly: ignore [missing-import]
import numpy as np
import pandas as pd


# Corporate name generation components
COMPANY_PREFIXES = [
    "Apex", "Nexus", "Vanguard", "Summit", "Quantum", "Horizon", "Pinnacle", "Synergy",
    "Velocity", "Starlight", "Beacon", "Crestview", "Dynamic", "Elevate", "Frontier",
    "Global", "Integrity", "Lucid", "Matrix", "Nova", "Omni", "Prism", "Radiant",
    "Solaris", "Titan", "Unity", "Vertex", "Zenith", "Aegis", "Catalyst", "Evergreen",
    "Fortress", "Hyperion", "Infinity", "Kinetix", "Lumina", "Meridian", "Nimbus",
]

COMPANY_CORES = [
    "Tech", "Data", "Cloud", "Analytics", "Systems", "Networks", "Logistics", "Health",
    "Media", "Finance", "Labs", "Digital", "Software", "Solutions", "Capital", "Bio",
    "Pay", "Commerce", "Cyber", "Energy", "Robotics", "Ventures", "Mobility", "Insights",
]

COMPANY_SUFFIXES = [
    "Inc", "Corp", "LLC", "Ltd", "Group", "Holdings", "Technologies", "Global",
    "International", "Partners", "Enterprises", "Solutions", "Services",
]

SIZE_MAP = {
    "SMB": ["1-10", "11-50"],
    "Mid-Market": ["51-200", "201-500"],
    "Enterprise": ["501-1000", "1000+"],
}


def generate_company_name(idx: int) -> str:
    """Generates a deterministic corporate company name based on index."""
    prefix = COMPANY_PREFIXES[idx % len(COMPANY_PREFIXES)]
    core = COMPANY_CORES[(idx // len(COMPANY_PREFIXES)) % len(COMPANY_CORES)]
    suffix = COMPANY_SUFFIXES[(idx // (len(COMPANY_PREFIXES) * len(COMPANY_CORES))) % len(COMPANY_SUFFIXES)]
    return f"{prefix} {core} {suffix}"


def sample_signup_date(start_date_str: str, end_date_str: str, n: int, q1_boost: float = 0.15) -> List[str]:
    """
    Samples signup dates between start_date and end_date with slight Q1 seasonal weighting.
    """
    start_dt = datetime.strptime(start_date_str, "%Y-%m-%d")
    end_dt = datetime.strptime(end_date_str, "%Y-%m-%d")
    total_days = (end_dt - start_dt).days + 1

    # Daily weight probabilities
    day_weights = np.ones(total_days)
    for day_idx in range(total_days):
        current_dt = start_dt + timedelta(days=day_idx)
        # Q1 boost (Jan-Mar)
        if current_dt.month in [1, 2, 3]:
            day_weights[day_idx] += q1_boost
        # Weekend reduction (SaaS B2B signups lower on weekends)
        if current_dt.weekday() >= 5:
            day_weights[day_idx] *= 0.4

    day_probs = day_weights / day_weights.sum()
    sampled_offsets = np.random.choice(total_days, size=n, p=day_probs)

    signup_dates = []
    for offset in sampled_offsets:
        dt = start_dt + timedelta(days=int(offset))
        signup_dates.append(dt.strftime("%Y-%m-%d"))

    return signup_dates


def generate_customers(config: Dict[str, Any], count_override: Optional[int] = None) -> pd.DataFrame:
    """
    Generates realistic customer dimension records according to YAML configuration.
    
    Args:
        config: Loaded project configuration dictionary.
        count_override: Optional integer to override default simulation customer count.
        
    Returns:
        pd.DataFrame containing customer dimension records.
    """
    sim_config = config["simulation"]
    n_customers = count_override if count_override is not None else sim_config.get("customer_count", 10000)

    # 1. Customer IDs & Names
    customer_ids = [f"CUST-{i+1:05d}" for i in range(n_customers)]
    customer_names = [generate_company_name(i) for i in range(n_customers)]

    # 2. Customer Segments & Company Sizes
    segments_config = config["segments"]
    segment_names = list(segments_config.keys())
    segment_weights = [segments_config[seg]["weight"] for seg in segment_names]
    segment_weights = np.array(segment_weights) / sum(segment_weights)

    sampled_segments = np.random.choice(segment_names, size=n_customers, p=segment_weights)
    company_sizes = [
        np.random.choice(SIZE_MAP[seg]) for seg in sampled_segments
    ]

    # 3. Regions & Countries
    regions_config = config["regions"]
    region_names = list(regions_config.keys())
    region_weights = [regions_config[reg]["weight"] for reg in region_names]
    region_weights = np.array(region_weights) / sum(region_weights)

    sampled_regions = np.random.choice(region_names, size=n_customers, p=region_weights)
    sampled_countries = []
    for reg in sampled_regions:
        countries_list = regions_config[reg]["countries"]
        sampled_countries.append(np.random.choice(countries_list))

    # 4. Industries
    industries_config = config["industries"]
    industry_names = list(industries_config.keys())
    industry_weights = np.array(list(industries_config.values()))
    industry_weights = industry_weights / industry_weights.sum()

    sampled_industries = np.random.choice(industry_names, size=n_customers, p=industry_weights)

    # 5. Acquisition Channels
    channels_config = config["acquisition_channels"]
    channel_names = list(channels_config.keys())
    channel_weights = np.array(list(channels_config.values()))
    channel_weights = channel_weights / channel_weights.sum()

    sampled_channels = np.random.choice(channel_names, size=n_customers, p=channel_weights)

    # 6. Behavior Profiles
    behavior_config = config["behavior_profiles"]
    behavior_names = list(behavior_config.keys())
    behavior_weights = [behavior_config[b]["weight"] for b in behavior_names]
    behavior_weights = np.array(behavior_weights) / sum(behavior_weights)

    sampled_behaviors = np.random.choice(behavior_names, size=n_customers, p=behavior_weights)

    # 7. Signup Dates & Timestamps
    start_date = sim_config.get("start_date", "2024-01-01")
    end_date = sim_config.get("end_date", "2025-12-31")
    q1_boost = config.get("seasonality", {}).get("q1_signup_boost", 0.15)
    signup_dates = sample_signup_date(start_date, end_date, n_customers, q1_boost=q1_boost)

    created_at_list = []
    for s_date in signup_dates:
        hour = np.random.randint(8, 18)
        minute = np.random.randint(0, 60)
        second = np.random.randint(0, 60)
        created_at_list.append(f"{s_date} {hour:02d}:{minute:02d}:{second:02d}")

    # Build DataFrame
    df_customers = pd.DataFrame({
        "customer_id": customer_ids,
        "customer_name": customer_names,
        "industry": sampled_industries,
        "country": sampled_countries,
        "region": sampled_regions,
        "company_size": company_sizes,
        "customer_segment": sampled_segments,
        "signup_date": signup_dates,
        "acquisition_channel": sampled_channels,
        "customer_behavior_profile": sampled_behaviors,
        "created_at": created_at_list,
    })

    return df_customers
