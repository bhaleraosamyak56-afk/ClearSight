"""ClearSight — Main Entry Point.

This is a placeholder for the main application entry point.
Replace with actual training/inference/evaluation scripts.
"""

import logging

logging.basicConfig(level=logging.INFO, format="%(levelname)s: %(message)s")
logger = logging.getLogger(__name__)


def main() -> None:
    """Main entry point."""
    logger.info("ClearSight v0.1.0 — Adverse Weather Road Object Detection")
    logger.info("Use scripts/ for training, evaluation, and inference commands.")


if __name__ == "__main__":
    main()
