# Data Schema for IoT IDS Benchmark

To enable consistent training and evaluation across heterogeneous datasets, we
define a **common schema** to which all data are converted.  This schema
captures per‑flow or per‑session attributes and labels while retaining
metadata necessary for time‑aware splits and cross‑dataset analysis.

## Core fields

The following table lists the required fields in the normalised tabular
format.  Additional protocol‑specific features (e.g. HTTP headers) may be
included as optional fields.

| Field            | Type        | Description                                        |
|------------------|------------|----------------------------------------------------|
| `timestamp`      | datetime64 | Start time of the flow or event                    |
| `src_ip`         | string     | Source IP address (anonymised if required)         |
| `dst_ip`         | string     | Destination IP address (anonymised if required)    |
| `src_port`       | int        | Source port                                        |
| `dst_port`       | int        | Destination port                                   |
| `protocol`       | category   | Transport protocol (e.g. TCP, UDP, ICMP)          |
| `duration`       | float      | Duration of the flow in seconds                   |
| `bytes_in`       | int        | Bytes received from source to destination         |
| `bytes_out`      | int        | Bytes sent from destination to source             |
| `packets_in`     | int        | Packet count from source to destination           |
| `packets_out`    | int        | Packet count from destination to source           |
| `label`          | category   | Ground truth label (e.g. normal, DoS, scan, etc.) |
| `dataset`        | category   | Identifier of the originating dataset             |

### Notes

* IP addresses may be hashed or replaced with surrogate identifiers to
  respect privacy and licensing constraints.
* Additional features derived from payloads (e.g. entropy, protocol
  semantics) should be stored in separate columns with clear naming.
* The schema is extensible; optional fields should be documented in the
  dataset’s README and accompanied by feature extraction code under
  `src/data/`.

## Storage format

Processed datasets are stored in **Parquet** or **Feather** format under
`data/processed/` with filenames of the form `dataset_name_version.parquet`.
Metadata (e.g. feature definitions, licensing notes) are stored in JSON
alongside the data.  Synthetic datasets follow the same structure and
include a generator configuration for reproducibility.