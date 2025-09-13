"""
Synthetic traffic and attack generators.

This module will provide functions to generate realistic IoT network traffic
and malicious behaviours such as flooding, spoofing, scanning and botnet
command‑and‑control.  Each generator should be deterministic given a random
seed and parameterised to produce flows with varying intensity and duration.

TODO: implement actual generators.  The current implementation only emits
placeholder data.
"""
from dataclasses import dataclass
from typing import List
import numpy as np
import pandas as pd


@dataclass
class SyntheticFlow:
    timestamp: float
    src_ip: str
    dst_ip: str
    src_port: int
    dst_port: int
    protocol: str
    duration: float
    bytes_in: int
    bytes_out: int
    packets_in: int
    packets_out: int
    label: str


def generate_dummy_flows(n: int = 100, seed: int = 0) -> pd.DataFrame:
    """Generate a dataframe of dummy flows for testing."""
    rng = np.random.default_rng(seed)
    flows: List[dict] = []
    for i in range(n):
        flows.append({
            "timestamp": rng.random(),
            "src_ip": f"10.0.0.{rng.integers(1, 255)}",
            "dst_ip": f"192.168.1.{rng.integers(1, 255)}",
            "src_port": int(rng.integers(1024, 65535)),
            "dst_port": int(rng.integers(1, 1024)),
            "protocol": rng.choice(["TCP", "UDP"]),
            "duration": rng.random(),
            "bytes_in": int(rng.integers(0, 10000)),
            "bytes_out": int(rng.integers(0, 10000)),
            "packets_in": int(rng.integers(1, 100)),
            "packets_out": int(rng.integers(1, 100)),
            "label": rng.choice(["normal", "attack"])
        })
    return pd.DataFrame(flows)