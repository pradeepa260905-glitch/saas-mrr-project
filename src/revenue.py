"""
Monthly Revenue calculation module for CloudFlow Analytics.
"""

from typing import Any, Dict
import pandas as pd


def generate_monthly_revenue(
    config: Dict[str, Any],
    df_customers: pd.DataFrame,
    df_subscriptions: pd.DataFrame,
) -> pd.DataFrame:
    """
    Placeholder generator for monthly revenue dataset (implemented in Stages 5 & 6).
    
    Args:
        config: Loaded project YAML configuration dictionary.
        df_customers: Customers DataFrame.
        df_subscriptions: Subscriptions DataFrame.
        
    Returns:
        Empty pd.DataFrame with expected monthly revenue columns.
    """
    columns = [
        "customer_id",
        "month",
        "plan_id",
        "mrr",
        "previous_mrr",
        "new_mrr",
        "expansion_mrr",
        "contraction_mrr",
        "churned_mrr",
        "reactivation_mrr",
        "active_flag",
    ]
    return pd.DataFrame(columns=columns)
