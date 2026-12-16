#!/usr/bin/env python3
import json, statistics
from collections import Counter
from pathlib import Path

rows = json.loads((Path(__file__).resolve().parents[1] / "data/ai_agent_privacy_index_2026_12.json").read_text())
sub_counts = [r["subprocessor_count"] for r in rows if isinstance(r["subprocessor_count"], int)]
print(f"Vendors: {len(rows)}")
print("SOC 2 Type II:", dict(Counter(r["soc2_type2"] for r in rows)))
print("ISO 27001:", dict(Counter(r["iso27001"] for r in rows)))
print("Public subprocessor list:", dict(Counter(r["public_subprocessor_list"] for r in rows)))
print(f"Subprocessors (n={len(sub_counts)}): min={min(sub_counts)}, median={statistics.median(sub_counts)}, mean={statistics.mean(sub_counts):.1f}, max={max(sub_counts)}")
print("Free/Starter default training:", dict(Counter(r["trains_on_data_default_free_or_starter"] for r in rows)))
print("Paid/Business default training:", dict(Counter(r["trains_on_data_default_paid_business"] for r in rows)))
print("GDPR DPA self-serve:", dict(Counter(r["gdpr_dpa_self_serve"] for r in rows)))
print("EU data residency:", dict(Counter(r["eu_data_residency"] for r in rows)))
