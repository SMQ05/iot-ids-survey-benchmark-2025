#!/usr/bin/env python3
"""
prepare_datasets.py

Convert raw intrusion detection datasets into the common schema defined in
`docs/data_schema.md`.  Each dataset should have its own parser and
preprocessor that reads the raw files, extracts relevant features and
saves them to `data/processed/` in Parquet format.

TODO: implement conversion routines for each supported dataset.  See
`src/data/` for reusable functions and the data schema for required fields.
"""
import argparse
from pathlib import Path
import pandas as pd
import sys


def prepare_cicids2017(raw_dir: Path, processed_dir: Path) -> None:
    """Placeholder for processing CICIDS2017 into the common schema."""
    print("[TODO] prepare_cicids2017: conversion logic not yet implemented")


PREPARERS = {
    "cicids2017": prepare_cicids2017,
    # Add other dataset preparers here
}


def main() -> None:
    parser = argparse.ArgumentParser(description="Prepare raw datasets into the common schema")
    parser.add_argument("--dataset", required=True, choices=PREPARERS.keys(), help="Name of the dataset to prepare")
    parser.add_argument("--raw", default="data/raw", help="Directory containing raw datasets")
    parser.add_argument("--out", default="data/processed", help="Output directory for processed datasets")
    args = parser.parse_args()
    raw_path = Path(args.raw)
    out_path = Path(args.out)
    out_path.mkdir(parents=True, exist_ok=True)
    PREPARERS[args.dataset](raw_path, out_path)


if __name__ == "__main__":
    main()