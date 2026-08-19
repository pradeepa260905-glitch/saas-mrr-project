"""
Pytest configuration and fixture definitions.
"""

import sys
from pathlib import Path
# pyrefly: ignore [missing-import]
import pytest

# Ensure root workspace directory is in python path
sys.path.insert(0, str(Path(__file__).resolve().parent.parent))

from src.utils import load_config


@pytest.fixture
def sample_config():
    """Provides loaded config.yaml for testing."""
    config_path = Path(__file__).resolve().parent.parent / "config" / "config.yaml"
    return load_config(config_path)
