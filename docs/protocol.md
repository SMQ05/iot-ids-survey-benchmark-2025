# Systematic Literature Review Protocol

This document describes the planned methodology for the systematic literature
review (SLR) that accompanies this project.  The protocol is registered in
advance of the review to ensure transparency and reduce bias.  The final
article will include a PRISMA‑style flow diagram and summary tables.

## Objectives

1. Identify and catalogue research papers on intrusion detection systems (IDS)
   for the Internet of Things (IoT).
2. Extract data on detection techniques, deployment strategies, validation
   strategies, attack classes, data modalities, drift handling and
   computational constraints.
3. Analyse the coverage of the literature relative to our taxonomy and
   identify gaps for future work.

## Research questions

1. **RQ1:** What detection methodologies (signature, anomaly, hybrid) and
   algorithms have been proposed for IoT IDS?
2. **RQ2:** How are IoT IDS deployed (on device, gateway, cloud) and what
   validation strategies (offline, online, time‑aware) are used?
3. **RQ3:** Which datasets and attack classes are used for evaluation and
   what are their characteristics (size, modality, IoT relevance)?
4. **RQ4:** How do studies handle data leakage, concept drift and resource
   constraints typical of IoT devices?

## Search strategy

We will search the following databases: **IEEE Xplore**, **ACM DL**,
**SpringerLink**, **ScienceDirect** (Elsevier) and **arXiv**.  Example query
strings include:

> "IoT intrusion detection" AND (dataset OR benchmark OR real‑time OR edge)
> "Internet of Things" AND (anomaly detection OR signature detection) AND IDS

Synonyms for intrusion detection (anomaly, signature, specification‑based)
and IoT (WSN, CPS, cyber‑physical) will be included.  Searches will cover
publications from 2015 onward and will be updated periodically as the
benchmark evolves.

## Inclusion and exclusion criteria

**Inclusion:**

* Peer‑reviewed articles or preprints proposing or evaluating IDS for IoT.
* Works that present data, algorithms, validation results or discussions
  relevant to IoT IDS.
* Studies focusing on resource‑constrained devices, edge computing or
  cybersecurity in IoT networks.

**Exclusion:**

* Articles not written in English.
* Works that focus solely on general network IDS without explicit IoT
  context.
* Opinion pieces without experimental results or algorithmic proposals.

## Screening process

1. **Deduplication:** Exported records will be merged and duplicate
   references removed.
2. **Title/abstract screening:** Two reviewers will independently label
   records for inclusion/exclusion based on titles and abstracts.
3. **Full‑text screening:** Remaining papers will be read in full and
   assessed against the inclusion/exclusion criteria.
4. **Data extraction:** Structured data (datasets used, model types,
   evaluation metrics, deployment details) will be extracted into a CSV
   file for later analysis.

Disagreements will be resolved through discussion or by consulting a third
reviewer.  A PRISMA flow diagram will summarise the screening process.

## Data management

The literature search results, screening labels and extracted data will be
stored in CSV and JSON files under the `literature/` directory (to be
created).  The extraction forms and scripts will be published so others
can replicate or extend the review.

## Version control and updates

The protocol and search strategies will be version‑controlled in this
repository.  Updates to the protocol (e.g. new search terms or databases)
will be documented and justified.  Periodic updates of the review will
ensure that the benchmark stays current.