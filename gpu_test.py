"""GPU Verification Script for ClearSight.

Run this script to verify CUDA availability and GPU detection.
"""

import logging

import torch

logging.basicConfig(level=logging.INFO, format="%(levelname)s: %(message)s")
logger = logging.getLogger(__name__)


def verify_gpu() -> bool:
    """Verify GPU availability and run a test computation.

    Returns:
        True if GPU is available and computation succeeds, False otherwise.
    """
    if not torch.cuda.is_available():
        logger.error("CUDA is not available. Check PyTorch installation.")
        return False

    device = "cuda"
    logger.info("GPU: %s", torch.cuda.get_device_name(0))

    # Test computation
    x = torch.rand(5000, 5000, device=device)
    y = torch.rand(5000, 5000, device=device)
    z = torch.matmul(x, y)
    torch.cuda.synchronize()

    logger.info("Device: %s", z.device)
    logger.info("Computation successful!")
    return True


if __name__ == "__main__":
    verify_gpu()
