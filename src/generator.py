"""
Main Orchestration class for CloudFlow Analytics dataset generation.
"""

from pathlib import Path
from typing import Any, Dict, Optional, Union
import pandas as pd

from src.customers import generate_customers
from src.plans import generate_plans
from src.utils import load_config, set_seed, setup_logger


class SaaSDataGenerator:
    """Orchestrates synthetic SaaS dataset generation pipeline."""

    def __init__(self, config_path: Union[str, Path] = "config/config.yaml", seed: Optional[int] = None):
        self.logger = setup_logger("SaaSDataGenerator")
        self.config_path = Path(config_path)
        self.config: Dict[str, Any] = load_config(self.config_path)

        if seed is not None:
            self.config["simulation"]["seed"] = seed

        self.seed = self.config["simulation"].get("seed", 42)
        set_seed(self.seed)

        self.logger.info(f"Initialized SaaSDataGenerator for '{self.config['company']['name']}'")
        self.logger.info(f"Random seed: {self.seed} | Default target customers: {self.config['simulation']['customer_count']}")

    def run(self, count_override: Optional[int] = None) -> Dict[str, pd.DataFrame]:
        """
        Runs the generation pipeline stage by stage.
        
        Args:
            count_override: Optional integer to override configured customer count.
            
        Returns:
            Dict mapping dataset names ('plans', 'customers') to DataFrames.
        """
        self.logger.info("Generating Plans dimension...")
        df_plans = generate_plans(self.config)
        self.logger.info(f"Generated {len(df_plans)} plan definitions.")

        self.logger.info("Generating Customers dimension...")
        df_customers = generate_customers(self.config, count_override=count_override)
        self.logger.info(f"Generated {len(df_customers)} customer records.")

        return {
            "plans": df_plans,
            "customers": df_customers,
        }
