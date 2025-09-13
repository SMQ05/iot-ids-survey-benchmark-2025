# Beyond Surveys: An Open Benchmark and Taxonomy for IoT Intrusion Detection

Welcome to the **iot‑ids‑benchmark‑2025** project.  This repository contains the
drafts, code and data needed to build a reproducible, open benchmark and
systematic review of intrusion detection systems (IDS) for the Internet of
Things (IoT).  The project builds upon and significantly extends the survey
of Khraisat and Alazab (2021)【790770928264352†L1400-L1510】 by providing an
actionable taxonomy, reproducible benchmark suite, and a collection of
baseline models spanning classical machine learning, deep learning, and
online/streaming methods.

## Contents

This repository is organised as follows:

- **paper/** – LaTeX sources for the manuscript, including figures, tables and
  supplementary material.
- **src/** – Python source code implementing data loaders, models, evaluation
  harness, simulators and utilities.
- **data/** – Scripts to obtain public datasets (with checksums), legally
  redistributable subsets, processed data in a normalised schema and
  synthetic traffic generators. Raw data are not tracked; see
  `data/README.md` for details.
- **results/** – Machine‑readable results (JSON/CSV) and generated figures.
- **scripts/** – Helper scripts to download and prepare datasets, run
  benchmarks and export tables/figures for the paper.
- **docs/** – Source for a MkDocs website that documents how to reproduce the
  study, use the benchmark harness and understand the taxonomy.
- **notebooks/** – Jupyter notebooks for exploratory data analysis and
  literature screening.
- **.github/workflows/** – Continuous integration configuration that runs
  linting, unit tests, builds the documentation and regenerates results.

## Quickstart

This project targets **Python 3.11** and does not require a GPU (all
experiments are CPU‑friendly by default).  To set up a development
environment, clone the repository and create a virtual environment.  For
example:

```bash
git clone https://github.com/SMQ05/iot-ids-benchmark-2025.git
cd iot-ids-benchmark-2025
python -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
```

All code is deterministic.  To reproduce the paper’s tables and figures from
scratch, run:

```bash
make all  # or python scripts/run_benchmarks.py --all
```

See `docs/` for more detailed usage instructions, including how to run
individual baselines, how to add new datasets, and how to interpret the
taxonomy.

## Project scope and motivation

The IoT ecosystem exposes a vast attack surface; devices are often
resource‑constrained and operate in dynamic environments.  Numerous IDS
approaches have been proposed, but past surveys often suffer from
incompleteness and lack of reproducibility.  In particular, Khraisat and
Alazab’s 2021 survey highlighted several gaps: a need for up‑to‑date
datasets, consistent evaluation protocols and lightweight models suitable for
edge devices【790770928264352†L1553-L1600】.  This project addresses those
gaps by providing:

1. A **living benchmark suite** with scripts to download or synthesise
   datasets, preprocess them into a common schema and evaluate models under
   unified metrics.  Baselines include classical (e.g. random forest,
   SVM), deep learning (e.g. CNN, LSTM) and online/streaming methods.  The
   evaluation harness supports time‑aware splits, cross‑dataset
   generalisation and drift scenarios.
2. An **expanded taxonomy** covering detection technique (signature vs.
   anomaly), deployment strategy (edge, gateway, cloud), validation
   strategy, attack class, data modality, edge constraints and drift
   setting.  We provide heatmaps showing research coverage and gaps
   relative to public datasets and attack classes.
3. Tools for **evaluation correctness**, including leakage and duplication
   detectors inspired by known issues with popular datasets【790770928264352†L1475-L1484】.
4. A **repository of synthetic generators** that mimic common IoT attack
   behaviours (e.g. flooding, spoofing, scanning, botnet C2) with
   parameterised scenarios suitable for stress testing models.
5. A **systematic literature review (SLR)** protocol (see
   `docs/protocol.md`) with PRISMA‑style diagrams, CSVs of screened
   papers and automated LaTeX tables summarising extracted data.

Please note that redistribution of certain datasets is restricted.  For
those cases, this repository provides download scripts that retrieve the
original data from official sources and verify their integrity via
checksums.  The synthetic generators can be used in lieu of restricted
datasets for testing purposes.

## How to contribute

Contributions are welcome!  Please see the `CONTRIBUTING.md` file in the
root of this repository (to be added in a later stage) for guidelines on
bug reports, feature requests, and pull requests.  By contributing, you
agree to release your contributions under the MIT licence for code and
CC BY‑4.0 for text and figures.

## Citing this work

If you use this benchmark or taxonomy in your own research, please cite the
accompanying paper.  Citation details will be included in
`CITATION.cff` once the DOI has been minted.
