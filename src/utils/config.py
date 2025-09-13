"""
Configuration utilities.

This module provides functions to load YAML configuration files defining
experiment settings such as model hyperparameters, dataset splits and
evaluation options.  Using configuration files encourages reproducibility
and makes it easy to run ablation studies.
"""
from pathlib import Path
from typing import Any, Dict
import yaml


def load_yaml_config(path: Path) -> Dict[str, Any]:
    """Load a YAML configuration file into a Python dictionary."""
    with path.open("r") as f:
        return yaml.safe_load(f)