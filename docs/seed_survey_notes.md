# Seed Survey Notes: Khraisat & Alazab (2021)

These notes summarise the key ideas from the survey by Khraisat and Alazab,
“A critical review of intrusion detection systems in the Internet of Things:
techniques, deployment strategy, validation strategy, attacks, public
datasets and challenges” (Cybersecurity, 2021).  The full article is
available open access via SpringerOpen.  Wherever possible we extract
quantitative details and cite using Vancouver style; line numbers refer to
the open‑access HTML version.

## Goals and scope of the survey

The survey aims to provide an up‑to‑date taxonomy and critical review of
intrusion detection systems (IDS) tailored for the Internet of Things (IoT).
Past surveys often focused on a subset of detection techniques or ignored
datasets and deployment strategies.  The authors argue that a holistic
view—covering detection methods, validation strategies, deployment
strategies, attacks and datasets—is essential for researchers to make
progress【790770928264352†L120-L139】.

## Taxonomy of IoT IDS

The paper classifies IDS into two main categories: **signature‑based
(SIDS)** and **anomaly‑based (AIDS)**【790770928264352†L222-L236】.  SIDS relies on
pattern matching against a database of known attack signatures; it offers
high accuracy for known intrusions but fails to detect zero‑day attacks and
requires frequent updates【790770928264352†L241-L276】.  AIDS constructs a model
of normal behaviour and flags deviations as potential intrusions; it can
detect unknown attacks but may suffer from high false positive rates and
requires careful feature engineering【790770928264352†L291-L321】.

Within AIDS, the authors identify five subclasses based on the technique
used: **statistics‑based**, **pattern‑based**, **rule‑based**, **state‑based**
and **heuristic‑based** methods【790770928264352†L328-L333】.  They further
categorise AIDS techniques into supervised, unsupervised, reinforcement
learning and deep learning approaches【790770928264352†L342-L349】.

## Public IDS datasets

Evaluation datasets are critical for assessing IDS methods.  The survey
reviews several widely used datasets and highlights their characteristics and
limitations:

* **DARPA/KDD Cup ‘99** – Collected by MIT Lincoln Labs in 1998 to model a
  US Air Force LAN; contains ~4.9 million records but is now outdated and
  criticised for unrealistic scenarios【790770928264352†L1420-L1452】.
* **NSL‑KDD** – Derived from KDD ‘99 by removing duplicate records to
  mitigate bias; consists of 125,973 training and 22,544 test records with
  41 features【790770928264352†L1475-L1492】.
* **CAIDA** – Provides traces from a DDoS attack in 2007; lacks diversity
  in attack types and does not capture full network features【790770928264352†L1455-L1465】.
* **ISCX 2012** – Captures realistic traffic for multiple protocols and
  includes labelled attacks (HTTP, SMTP, SSH, IMAP, POP3 and FTP)【790770928264352†L1493-L1498】.
* **ADFA‑LD/WD** – System‑call‑based datasets collected in 2014 for Linux
  and Windows; include traces of zero‑day malware and normal user
  activities【790770928264352†L1500-L1517】.
* **CICIDS 2017** – Contains benign behaviour and diverse attacks (brute
  force, DoS, Heartbleed, infiltration, botnet) captured in a realistic
  network topology with 80 flow features【790770928264352†L1519-L1528】.
* **Bot‑IoT** – IoT‑specific dataset with normal and malicious traffic
  covering DDoS, DoS, scanning, keylogging and data exfiltration
  behaviours【790770928264352†L1530-L1541】.

The authors note that many popular datasets (e.g. KDD ‘99) were designed for
wired networks and do not reflect IoT traffic; they contain duplicates and
do not model contemporary malware【790770928264352†L1544-L1549】.  Newer
datasets such as CICIDS 2017 and Bot‑IoT offer more realistic IoT
scenarios but remain relatively underutilised.

## Challenges and open problems

Several research challenges are identified:

* **Feature engineering** – IDS performance is highly sensitive to the choice
  of network‑traffic features; there is no consensus on the optimal feature
  set for IoT【790770928264352†L1566-L1573】.
* **Device limitations** – IoT devices have constrained memory, computing
  power and energy, making it difficult to deploy heavyweight IDS models;
  lightweight detectors and efficient feature selection are required【790770928264352†L1574-L1604】.
* **Smart device problems** – Default passwords and poorly configured
  firmware create vulnerabilities; many devices expose services to the
  external network【790770928264352†L1609-L1618】.
* **Overhead traffic** – High‑speed networks can overwhelm IDS processing
  capabilities, causing packet drops and lowering detection quality【790770928264352†L1620-L1627】.
* **Dataset scarcity** – Most IoT traffic datasets are proprietary and
  unavailable to researchers; public datasets may not cover diverse attack
  families or realistic usage patterns【790770928264352†L1555-L1566】.

The survey concludes that no single IDS covers all detection techniques,
deployment contexts and attack types; thus there is a pressing need for
comprehensive evaluations on modern datasets【790770928264352†L185-L194】.
The authors call for the development of new datasets, lightweight IDS
architectures and standardised evaluation protocols.

## Implications for this project

These findings motivate the goals of our benchmark.  We address the need
for unified evaluation by providing a living benchmark suite with
time‑aware splits, cross‑dataset generalisation and drift scenarios.  Our
taxonomy expands on the signature/anomaly dichotomy to include deployment
constraints, validation strategies, data modalities and drift settings.  We
also build synthetic generators to simulate modern IoT attacks and provide
leakage detection tools to avoid pitfalls like duplicate records in KDD and
NSL‑KDD【790770928264352†L1475-L1484】.  By openly releasing code, processed
data schemas and baseline models, we aim to make IoT IDS research more
reproducible and comparable.