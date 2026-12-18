# Contributing to ClearSight

Thank you for contributing to ClearSight! This guide covers everything you need to know to get started, follow our workflow, and maintain code quality.

---

## Table of Contents
1. [Getting Started](#getting-started)
2. [Environment Setup](#environment-setup)
3. [Development Workflow](#development-workflow)
4. [Branch Structure](#branch-structure)
5. [Commit Guidelines](#commit-guidelines)
6. [Pull Request Process](#pull-request-process)
7. [Code Standards](#code-standards)
8. [Testing](#testing)
9. [Resolving Merge Conflicts](#resolving-merge-conflicts)
10. [Team Roles & Responsibilities](#team-roles--responsibilities)

---

## Getting Started

### 1. Fork & Clone
```bash
# Fork the repository on GitHub, then clone your fork
git clone https://github.com/YOUR-USERNAME/ClearSight.git
cd ClearSight

# Add upstream remote
git remote add upstream https://github.com/your-org/ClearSight.git
```

### 2. Create Environment
```bash
# Using Conda (recommended)
conda env create -f environment.yml
conda activate ClearSight

# Install PyTorch for your hardware
# CUDA 12.8:
conda install pytorch torchvision torchaudio pytorch-cuda=12.8 -c pytorch -c nvidia
# CPU-only:
conda install pytorch torchvision torchaudio cpuonly -c pytorch

# Install pre-commit hooks
pre-commit install
```

### 3. Verify Setup
```bash
python verify_env.py
pytest tests/ -v
ruff check src/
```

---

## Environment Setup

### CUDA/PyTorch Compatibility Matrix
| Your CUDA Driver | PyTorch Install Command |
|------------------|-------------------------|
| 12.8 | `conda install pytorch torchvision torchaudio pytorch-cuda=12.8 -c pytorch -c nvidia` |
| 12.6 | `conda install pytorch torchvision torchaudio pytorch-cuda=12.6 -c pytorch -c nvidia` |
| 12.4 | `conda install pytorch torchvision torchaudio pytorch-cuda=12.4 -c pytorch -c nvidia` |
| CPU only | `conda install pytorch torchvision torchaudio cpuonly -c pytorch` |

**Important**: The `environment.yml` installs a CPU-only PyTorch placeholder. You **must** install the correct CUDA variant after environment creation.

### GPU Verification
```bash
python -c "import torch; print(torch.cuda.is_available(), torch.cuda.get_device_name(0))"
```
Expected: `True NVIDIA GeForce RTX 4050 Laptop GPU` (or your GPU)

### Dependency Management
- **`requirements.txt`**: Core dependencies (human-readable, flexible versions)
- **`requirements-lock.txt`**: Fully pinned for reproducible CI/CD
- **`environment.yml`**: Conda specification with channel priorities

**To update dependencies:**
```bash
# 1. Update requirements.txt with new version
# 2. Regenerate lock file
pip install pip-tools
pip-compile --output-file=requirements-lock.txt requirements.txt

# 3. Update environment.yml if conda packages changed
# 4. Test in fresh environment
conda create -n clearsight-test -f environment.yml
conda activate clearsight-test
# ... install PyTorch variant ...
pip install -r requirements-lock.txt
```

---

## Development Workflow

### 1. Start from `dev` Branch
```bash
git fetch upstream
git checkout dev
git pull upstream dev
git checkout -b feature/your-feature-name
```

### 2. Make Changes
- Write code in `src/`, `scripts/`, `tests/`, or `notebooks/`
- Add tests for new functionality
- Update documentation if needed

### 3. Quality Checks (Run Before Commit)
```bash
# Format & lint
ruff format src tests scripts
ruff check src tests scripts --fix

# Type check
mypy src

# Tests
pytest tests/ -v --cov=src --cov-report=term-missing
```

### 4. Commit & Push
```bash
git add .
git commit -m "feat(data): add YOLO-format dataset loader"
git push origin feature/your-feature-name
```

### 5. Create Pull Request
- Base: `dev` branch
- Fill out PR template
- Request reviews from relevant team members

---

## Branch Structure

```
main                    # Production releases (tagged)
  └── dev               # Integration branch
        ├── feature/data-pipeline      # Dataset loading, augmentation
        ├── feature/training           # Model training, optimization
        ├── feature/evaluation         # Metrics, benchmarking
        ├── feature/inference          # Export, deployment
        ├── bugfix/*                   # Bug fixes
        └── hotfix/*                   # Urgent production fixes
```

### Branch Naming Convention
| Type | Pattern | Example |
|------|---------|---------|
| Feature | `feature/<area>-<description>` | `feature/data-yolo-loader` |
| Bugfix | `bugfix/<area>-<description>` | `bugfix/training-lr-scheduler` |
| Hotfix | `hotfix/<critical-issue>` | `hotfix/cuda-oom-fix` |
| Docs | `docs/<description>` | `docs/api-reference-update` |

### Branch Policies
- **`main`**: Protected, requires PR + 2 approvals + CI pass
- **`dev`**: Protected, requires PR + 1 approval + CI pass
- **Feature branches**: Short-lived, delete after merge
- **Never commit directly to `main` or `dev`**

---

## Commit Guidelines

### Conventional Commits
We follow [Conventional Commits](https://www.conventionalcommits.org/):

```
<type>(<scope>): <subject>

<body>

<footer>
```

### Types
| Type | Description |
|------|-------------|
| `feat` | New feature |
| `fix` | Bug fix |
| `docs` | Documentation only |
| `style` | Formatting, no logic change |
| `refactor` | Code restructuring |
| `perf` | Performance improvement |
| `test` | Adding/updating tests |
| `chore` | Maintenance, deps, config |
| `ci` | CI/CD changes |

### Scopes
`data`, `training`, `evaluation`, `inference`, `visualization`, `configs`, `scripts`, `docs`, `tests`, `deps`, `ci`

### Examples
```bash
feat(data): add COCO to YOLO format converter
fix(training): resolve gradient accumulation bug
docs(api): update inference module docstrings
refactor(evaluation): extract metric computation to utils
test(data): add unit tests for augmentation pipeline
chore(deps): update ultralytics to 8.4.244
```

### Commit Rules
- One logical change per commit
- Subject line ≤ 50 chars, imperative mood ("add" not "added")
- Body explains *what* and *why*, not *how*
- Reference issues: `Closes #123`, `Refs #456`

---

## Pull Request Process

### PR Checklist
- [ ] Branch targets `dev` (not `main`)
- [ ] Title follows conventional commits
- [ ] Description explains motivation and changes
- [ ] All CI checks pass (lint, type, tests)
- [ ] Code formatted with Ruff/Black
- [ ] No `print()` statements in source code (use logging)
- [ ] Tests added/updated for new functionality
- [ ] Documentation updated if API changed
- [ ] No large files committed (data, weights, runs)
- [ ] Self-reviewed diff before requesting review

### PR Template
```markdown
## Summary
Brief description of changes.

## Motivation
Why is this change needed? Link to issue.

## Changes
- Change 1
- Change 2

## Testing
- [ ] Unit tests pass
- [ ] Integration tests pass
- [ ] Manual verification steps

## Screenshots/Logs (if applicable)

## Checklist
- [ ] Code formatted
- [ ] Lint passes
- [ ] Types check
- [ ] Tests added
- [ ] Docs updated
```

### Review Process
1. **Author**: Self-review, ensure CI passes
2. **Reviewer(s)**: Code review within 24-48 hours
3. **Approval**: 1 approval for `dev`, 2 for `main`
4. **Merge**: Squash and merge (default), delete branch

---

## Code Standards

### Python Style
- **Formatter**: Black (line-length=100)
- **Linter**: Ruff (with Black-compatible rules)
- **Import Sort**: isort (Black profile)
- **Types**: Type hints encouraged, mypy in CI

### Configuration Files
All tool config in `pyproject.toml` — no separate `.flake8`, `.isort.cfg`, `mypy.ini`, etc.

### Naming Conventions
| Element | Convention | Example |
|---------|------------|---------|
| Modules | `snake_case` | `data_loader.py` |
| Classes | `PascalCase` | `YOLODetector` |
| Functions | `snake_case` | `train_epoch` |
| Constants | `UPPER_SNAKE` | `DEFAULT_IMG_SIZE` |
| Variables | `snake_case` | `batch_size` |
| Type vars | `PascalCase` | `T_co` |

### Documentation
- **Docstrings**: NumPy style (enforced by Ruff)
- **Module docstring**: Required for all `src/` modules
- **Public API**: Must have docstring with args, returns, raises
- **Private methods**: Docstring optional but encouraged

```python
def train_epoch(model: nn.Module, loader: DataLoader, optimizer: Optimizer) -> dict:
    """Train for one epoch.

    Args:
        model: The model to train.
        loader: Training data loader.
        optimizer: Optimizer instance.

    Returns:
        Dict with loss and metric values.
    """
```

### Logging (No Print Statements)
```python
from python_json_logger import jsonlogger
import logging

logger = logging.getLogger(__name__)

def train():
    logger.info("Starting training", extra={"epoch": 0, "lr": 1e-3})
    # NOT: print("Starting training...")
```

---

## Testing

### Structure
```
tests/
├── unit/           # Pure unit tests (fast, no GPU)
│   ├── test_data.py
│   ├── test_augmentation.py
│   └── test_metrics.py
├── integration/    # Pipeline tests (may need GPU)
│   ├── test_training_pipeline.py
│   └── test_inference_pipeline.py
├── fixtures/       # Shared test data
│   ├── sample_images/
│   └── sample_annotations/
└── conftest.py     # Pytest config, shared fixtures
```

### Running Tests
```bash
# All tests
pytest tests/ -v

# Unit only (fast, no GPU)
pytest tests/unit/ -v

# With coverage
pytest tests/ -v --cov=src --cov-report=html

# Parallel (faster)
pytest tests/ -v -n auto

# Specific test
pytest tests/unit/test_data.py::TestDataLoader::test_batch_shape -v
```

### Test Guidelines
- **Unit tests**: Pure functions, no I/O, no GPU, < 100ms each
- **Integration tests**: Mark with `@pytest.mark.integration`, may use GPU
- **Fixtures**: Reusable in `conftest.py`, scope `session` for expensive setup
- **GPU tests**: Mark with `@pytest.mark.gpu`, skipped in CI without GPU
- **Slow tests**: Mark with `@pytest.mark.slow`, run separately

---

## Resolving Merge Conflicts

### Prevention
- Pull `dev` frequently: `git pull upstream dev`
- Keep branches short-lived (< 1 week)
- Communicate with team on overlapping work

### Resolution Steps
```bash
# 1. Update your branch
git fetch upstream
git checkout feature/your-branch
git merge upstream/dev

# 2. If conflicts, resolve in editor
#    Look for <<<<<<< HEAD ... ======= ... >>>>>>> upstream/dev

# 3. After resolving
git add <resolved-files>
git commit -m "merge(dev): resolve conflicts"

# 4. Push updated branch
git push origin feature/your-branch
```

### Conflict-Prone Files
- `pyproject.toml` (tool config)
- `requirements.txt` / `requirements-lock.txt`
- `environment.yml`
- `src/__init__.py` (version)
- `configs/` files

**Tip**: Use `git mergetool` for complex conflicts.

---

## Team Roles & Responsibilities

### Data Engineer
**Focus**: Data pipeline, quality, scalability
- Dataset acquisition, licensing, versioning
- Format conversion (COCO, VOC → YOLO)
- Augmentation strategy (Albumentations)
- Train/val/test splits, stratification
- Data validation, cleaning, statistics
- **Primary**: `src/data/`, `scripts/data/`, `configs/data/`

### Model/Training Engineer
**Focus**: Architecture, optimization, scaling
- Model selection, hyperparameter tuning
- Training loops, distributed training
- Loss functions, optimizers, schedulers
- Mixed precision, gradient accumulation
- Checkpointing, experiment tracking
- **Primary**: `src/training/`, `configs/training/`, `configs/model/`

### Evaluation Engineer
**Focus**: Metrics, analysis, reporting
- Detection metrics (mAP, AP@50, AR)
- Per-class, per-condition breakdown
- Error analysis, confusion matrices
- Benchmarking across weather domains
- Statistical significance testing
- **Primary**: `src/evaluation/`, `notebooks/evaluation/`, `results/`

### Integration/Deployment Engineer
**Focus**: Export, optimization, serving
- ONNX/TensorRT/TorchScript export
- Model quantization (INT8, FP16)
- Inference optimization, batching
- Real-time video pipeline
- Model serving (Triton, TorchServe, custom)
- CI/CD for model artifacts
- **Primary**: `src/inference/`, `scripts/inference/`, `configs/inference/`

### Cross-Cutting Responsibilities
| Area | Owner(s) |
|------|----------|
| Code quality (lint, types, tests) | All |
| Documentation | All (own modules) |
| CI/CD pipeline | Integration Engineer |
| Experiment tracking (MLflow/W&B) | Training + Evaluation |
| Security/dependency updates | All (rotate monthly) |

---

## Getting Help

- **Documentation**: `docs/` directory
- **Issues**: GitHub Issues for bugs/features
- **Discussions**: GitHub Discussions for questions
- **Slack/Discord**: #clearsight-dev (ask team lead for invite)

---

## Recognition

Contributors are recognized in:
- `AUTHORS.md` (auto-generated from commits)
- Release notes
- Project README

Thank you for making ClearSight better! 🚗🌧️🌫️🌙
