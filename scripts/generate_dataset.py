"""
CLI script to trigger CloudFlow Analytics dataset generation.
"""

import argparse
import sys
from pathlib import Path

# Ensure root workspace directory is in python path
sys.path.insert(0, str(Path(__file__).resolve().parent.parent))

from src.generator import SaaSDataGenerator


def main():
    parser = argparse.ArgumentParser(
        description="CloudFlow Analytics — Synthetic SaaS Dataset Generator CLI"
    )
    parser.add_argument(
        "--config",
        type=str,
        default="config/config.yaml",
        help="Path to YAML configuration file",
    )
    parser.add_argument(
        "--seed",
        type=int,
        default=None,
        help="Random seed for reproducible generation",
    )

    args = parser.parse_args()

    try:
        generator = SaaSDataGenerator(config_path=args.config, seed=args.seed)
        output = generator.run()
        print(f"Generator started successfully! Plans loaded: {len(output['plans'])}")
    except Exception as e:
        print(f"Error executing generator: {e}", file=sys.stderr)
        sys.exit(1)


if __name__ == "__main__":
    main()
