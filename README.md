# ClearSight

> Computer Vision for Adverse Weather Road Object Detection

[![Python](https://img.shields.io/badge/Python-3.12-blue.svg)](https://www.python.org/downloads/release/python-312/)
[![PyTorch](https://img.shields.io/badge/PyTorch-2.11-red.svg)](https://pytorch.org/)
[![YOLO](https://img.shields.io/badge/YOLO-Ultralytics-green.svg)](https://github.com/ultralytics/ultralytics)
[![License](https://img.shields.io/badge/License-MIT-yellow.svg)](LICENSE)

---

## Overview

**ClearSight** is a computer vision system designed to detect road objects under adverse weather conditions. The project trains an object detection model using clear daytime images and evaluates its generalization on rainy, foggy, and nighttime images.

### Target Object Classes
- **Vehicles** (cars, trucks, buses, motorcycles)
- **Pedestrians**
- **Traffic Signs**

### Technical Approach
- **Model Family**: YOLO (via Ultralytics)
- **Framework**: PyTorch 2.11+ with CUDA 12.8 support
- **Training Data**: Clear daytime images only
- **Evaluation**: Zero-shot generalization on adverse weather domains

---

## Quick Start

### Prerequisites
- **OS**: Windows 11 / Linux / macOS
- **GPU**: NVIDIA GPU with 6GB+ VRAM (RTX 4050 Laptop tested)
- **CUDA**: 12.6 or 12.8 (install matching PyTorch variant)

### 1. Clone Repository
```bash
git clone https://github.com/your-org/ClearSight.git
cd ClearSight
```

### 2. Create Environment

#### Option A: Conda (Recommended)
```bash
# Create environment from specification
conda env create -f environment.yml
conda activate ClearSight

# Install correct PyTorch for your CUDA version
# CUDA 12.8 (default in environment.yml):
conda install pytorch torchvision torchaudio pytorch-cuda=12.8 -c pytorch -c nvidia

# CUDA 12.6:
conda install pytorch torchvision torchaudio pytorch-cuda=12.6 -c pytorch -c nvidia

# CPU-only:
conda install pytorch torchvision torchaudio cpuonly -c pytorch
```

#### Option B: Pip + Virtual Environment
```bash
python -m venv .venv
source .venv/bin/activate  # Windows: .venv\Scripts\activate

# Install PyTorch first (visit https://pytorch.org/get-started/locally/)
# Example for CUDA 12.8:
pip install torch torchvision torchaudio --index-url https://download.pytorch.org/whl/cu128

# Then install project dependencies
pip install -r requirements.txt
```

### 3. Verify Installation
```bash
python verify_env.py
```
Expected output:
```
PyTorch: 2.11.0+cu128
CUDA available: True
GPU: NVIDIA GeForce RTX 4050 Laptop GPU
...
```

### 4. Install Pre-commit Hooks
```bash
pre-commit install
```

---

## Project Structure

```
ClearSight/
├── configs/              # YAML/JSON configuration files
│   ├── model/           # Model architectures (YOLO variants)
│   ├── training/        # Training hyperparameters
│   ├── data/            # Dataset paths, splits, augmentations
│   └── inference/       # Export, deployment settings
├── datasets/            # Dataset root (gitignored data)
│   ├── raw/             # Original downloads
│   ├── processed/       # Converted/preprocessed
│   ├── splits/          # Train/val/test split files
│   └── metadata/        # Statistics, class mappings
├── src/                 # Main source package
│   ├── data/            # Dataset loading, preprocessing
│   ├── training/        # Training loops, optimizers, callbacks
│   ├── evaluation/      # Metrics, benchmarking, analysis
│   ├── inference/       # Export, deployment, real-time inference
│   └── visualization/   # Plotting, dashboards
├── models/              # Model artifacts (gitignored)
│   ├── checkpoints/     # Training checkpoints
│   ├── weights/         # Final model weights
│   ├── exports/         # ONNX, TensorRT, TorchScript
│   └── architectures/   # Model definition files (tracked)
├── runs/                # Experiment tracking outputs (gitignored)
├── results/             # Aggregated results, reports (gitignored)
├── notebooks/           # Jupyter notebooks
│   ├── exploratory/     # EDA
│   ├── training/        # Training experiments
│   ├── evaluation/      # Analysis
│   └── inference/       # Demos
├── tests/               # Test suite
│   ├── unit/            # Unit tests
│   ├── integration/     # Integration tests
│   └── fixtures/        # Test data
├── docs/                # Documentation
├── scripts/             # Executable scripts
│   ├── setup/           # Environment setup
│   ├── data/            # Data processing
│   ├── training/        # Training launch
│   ├── evaluation/      # Evaluation launch
│   └── inference/       # Inference/export launch
├── requirements.txt          # Core dependencies
├── requirements-lock.txt     # Fully pinned for reproducibility
├── environment.yml           # Conda environment spec
├── pyproject.toml            # Tool config (Ruff, Black, pytest, mypy)
├── .editorconfig             # Editor settings
├── .gitignore                # Git ignore rules
├── README.md                 # This file
└── CONTRIBUTING.md           # Contribution guidelines
```

---

## Development Workflow

### Code Quality
```bash
# Format code (Black + Ruff)
ruff format src tests scripts
# or
black src tests scripts

# Lint
ruff check src tests scripts --fix

# Type check
mypy src

# Run tests
pytest tests/ -v --cov=src
```

### Branch Strategy
| Branch | Purpose |
|--------|---------|
| `main` | Production-ready, tagged releases |
| `dev` | Integration branch for features |
| `feature/*` | Feature development (data-pipeline, training, evaluation, inference) |
| `bugfix/*` | Bug fixes |
| `hotfix/*` | Urgent production fixes |

See [CONTRIBUTING.md](CONTRIBUTING.md) for detailed workflow.

---

## Hardware Requirements

| Component | Minimum | Recommended |
|-----------|---------|-------------|
| GPU VRAM | 6 GB | 12+ GB |
| System RAM | 16 GB | 32+ GB |
| Disk Space | 50 GB | 200+ GB (for datasets) |
| CUDA | 12.6 | 12.8 |

---

## Team Roles

| Role | Responsibilities | Primary Directories |
|------|------------------|---------------------|
| **Data Engineer** | Dataset acquisition, preprocessing, augmentation, splits | `src/data/`, `scripts/data/`, `configs/data/` |
| **Model/Training Engineer** | Architecture, training loops, optimization, scaling | `src/training/`, `configs/training/`, `configs/model/` |
| **Evaluation Engineer** | Metrics, benchmarking, error analysis, reports | `src/evaluation/`, `notebooks/evaluation/`, `results/` |
| **Integration/Deployment Engineer** | Export, optimization, serving, CI/CD | `src/inference/`, `scripts/inference/`, `configs/inference/` |

---

## Documentation

- [Contributing Guidelines](CONTRIBUTING.md)
- [Architecture Overview](docs/architecture/)
- [API Reference](docs/api/) (auto-generated)
- [User Guides](docs/guides/)

---

## License

MIT License — see [LICENSE](LICENSE) for details.

---

## Citation

```bibtex
@misc{clearsight2026,
  title={ClearSight: Adverse Weather Road Object Detection},
  author={ClearSight Team},
  year={2026},
  url={https://github.com/your-org/ClearSight}
}
```
