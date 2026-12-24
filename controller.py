#!/usr/bin/env python3
"""Synthetic digital controller model for SWYNEX Task 01.
Logic assumptions are documented in README.md. This is a software simulation,
not RTL synthesis or hardware verification.
"""
import csv, sys

FIELDS = ["case_id", "reset", "enable", "input_a", "input_b", "expected_output"]

def parse_bit(value, field):
    if value is None or str(value).strip() == "":
        raise ValueError(f"{field}: missing input")
    try:
        bit = int(value)
    except (TypeError, ValueError):
        raise ValueError(f"{field}: must be 0 or 1")
    if bit not in (0, 1):
        raise ValueError(f"{field}: must be binary 0 or 1")
    return bit

def step(reset, enable, input_a, input_b, q):
    """One rising-edge update; synchronous active-high reset."""
    if reset:
        return 0
    if not enable:
        return q
    return input_a & input_b

def run_csv(input_path, output_path):
    q = 0
    with open(input_path, newline="", encoding="utf-8") as f:
        reader = csv.DictReader(f)
        if reader.fieldnames != FIELDS:
            raise ValueError(f"Expected columns exactly: {FIELDS}")
        results = []
        for row in reader:
            try:
                reset = parse_bit(row["reset"], "reset")
                enable = parse_bit(row["enable"], "enable")
                a = parse_bit(row["input_a"], "input_a")
                b = parse_bit(row["input_b"], "input_b")
                expected = parse_bit(row["expected_output"], "expected_output")
                observed = step(reset, enable, a, b, q)
                q = observed
                results.append({**row, "observed_output": observed,
                                "match": "PASS" if expected == observed else "FAIL"})
            except ValueError as e:
                results.append({**row, "observed_output": f"ERROR: {e}", "match": "REJECTED"})
    cols = FIELDS + ["observed_output", "match"]
    with open(output_path, "w", newline="", encoding="utf-8") as f:
        writer = csv.DictWriter(f, fieldnames=cols)
        writer.writeheader()
        writer.writerows(results)
    print(f"Results written to {output_path}")

if __name__ == "__main__":
    if len(sys.argv) != 3:
        print("Usage: python controller.py input.csv output.csv")
        sys.exit(2)
    run_csv(sys.argv[1], sys.argv[2])
