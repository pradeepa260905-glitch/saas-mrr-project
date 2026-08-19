"""
Utility functions for configuration loading, logging, and seed initialization.
"""

import logging
import os
import random
from pathlib import Path
from typing import Any, Dict, Union

# pyrefly: ignore [missing-import]
import numpy as np
import yaml


def setup_logger(
    name: str = "saas_generator",
    level: int = logging.INFO,
    log_file: Union[str, Path] = None,
) -> logging.Logger:
    """Configures and returns a structured logger for the project."""
    logger = logging.getLogger(name)
    logger.setLevel(level)

    if not logger.handlers:
        formatter = logging.Formatter(
            "[%(asctime)s] [%(levelname)s] [%(name)s]: %(message)s",
            datefmt="%Y-%m-%d %H:%M:%S",
        )

        console_handler = logging.StreamHandler()
        console_handler.setFormatter(formatter)
        logger.addHandler(console_handler)

        if log_file:
            os.makedirs(os.path.dirname(log_file), exist_ok=True)
            file_handler = logging.FileHandler(log_file)
            file_handler.setFormatter(formatter)
            logger.addHandler(file_handler)

    return logger


def load_config(config_path: Union[str, Path]) -> Dict[str, Any]:
    """Loads and validates the YAML configuration file."""
    path = Path(config_path)
    if not path.exists():
        raise FileNotFoundError(f"Configuration file not found at: {path.resolve()}")

    with open(path, "r", encoding="utf-8") as f:
        config = yaml.safe_load(f)

    validate_config_structure(config)
    return config


def validate_config_structure(config: Dict[str, Any]) -> bool:
    """Ensures required top-level configuration keys exist."""
    required_keys = ["simulation", "plans", "segments", "regions", "industries"]
    missing = [key for key in required_keys if key not in config]

    if missing:
        raise ValueError(f"Invalid configuration file! Missing required sections: {missing}")

    sim = config["simulation"]
    if sim.get("customer_count", 0) <= 0:
        raise ValueError("simulation.customer_count must be a positive integer.")

    return True


def set_seed(seed: int) -> None:
    """Sets deterministic random seeds for reproducible generation."""
    random.seed(seed)
    np.random.seed(seed)
