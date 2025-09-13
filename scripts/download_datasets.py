#!/usr/bin/env python3
"""
download_datasets.py

This script contains helper functions and CLI entry points to download public
intrusion detection datasets used in the IoT IDS benchmark.  Each dataset
should define its own download routine that fetches the raw data from its
official source, verifies checksums and stores the files under
`data/raw/`.

Datasets with restrictive licences are not redistributed in this
repository.  Instead, this script will download them directly from the
authoritative source.  Check the dataset documentation for licence
information.

Example usage:

```bash
python scripts/download_datasets.py --dataset cicids2017
```

TODO: implement download functions for each dataset.  See `data/README.md`
for guidance.
"""
import argparse
import hashlib
import os
from pathlib import Path
from typing import Callable, Dict


def sha256_of_file(path: Path) -> str:
    """Compute the SHA‑256 checksum of a file."""
    h = hashlib.sha256()
    with path.open('rb') as f:
        for chunk in iter(lambda: f.read(8192), b''):
            h.update(chunk)
    return h.hexdigest()


def download_cicids2017(output_dir: Path) -> None:
    """Placeholder for downloading the CICIDS2017 dataset.

    The dataset is hosted by the Canadian Institute for Cybersecurity and is
    available at <https://www.unb.ca/cic/datasets/ids.html>.  Due to
    licensing, users must register before downloading.  This function should
    download the compressed archives, verify their integrity and extract them
    into `output_dir`.

    Currently this function only emits a TODO.
    """
    print("[TODO] download_cicids2017: dataset must be downloaded manually due to licence requirements")


DOWNLOADERS: Dict[str, Callable[[Path], None]] = {
    "cicids2017": download_cicids2017,
    # Other datasets can be added here
}


def main() -> None:
    parser = argparse.ArgumentParser(description="Download IoT IDS datasets")
    parser.add_argument("--dataset", required=True, choices=DOWNLOADERS.keys(), help="Name of the dataset to download")
    parser.add_argument("--out", default="data/raw", help="Output directory for downloaded data")
    args = parser.parse_args()
    out_path = Path(args.out)
    out_path.mkdir(parents=True, exist_ok=True)
    DOWNLOADERS[args.dataset](out_path)


if __name__ == "__main__":
    main()