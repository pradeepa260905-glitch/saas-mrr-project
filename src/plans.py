"""
Plans generation module for CloudFlow Analytics.
"""

from typing import Any, Dict, List
import pandas as pd


def generate_plans(config: Dict[str, Any]) -> pd.DataFrame:
    """
    Generates the Plans dataset from configuration.
    
    Args:
        config: Loaded project YAML configuration dictionary.
        
    Returns:
        pd.DataFrame containing plan definitions.
    """
    plan_list: List[Dict[str, Any]] = config.get("plans", [])
    df_plans = pd.DataFrame(plan_list)
    return df_plans
