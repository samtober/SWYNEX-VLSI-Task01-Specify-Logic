# SWYNEX VLSI Design Internship — Task 01
## Digital Controller (Simulated): Specify Logic

**Project type:** Synthetic software simulation  
**Purpose:** Specify controller behavior, document clock/reset assumptions, and validate normal, missing-input, and invalid-input cases.

> This is a practice simulation. The task brief does not define the Boolean function or reset/clock behavior. The AND function and synchronous active-high reset below are explicit design assumptions—not official SWYNEX requirements.

## Logic specification
- `reset`: active-high, synchronous reset sampled at the rising clock edge; resets next output to `0`.
- `enable=0`: retain the previous output (`Q`).
- `reset=0` and `enable=1`: `output_next = input_a AND input_b`.
- Initial state: `Q=0`.
- `reset`, `enable`, `input_a`, `input_b` are binary (`0` or `1`).
- `expected_output` is a reference for comparison, not a logic input.
- Missing or non-binary values are rejected; no silent defaults are used.

## Repository contents
- `controller.py` — executable controller model and CSV workflow
- `truth_table.csv` — truth table and state/enable behavior
- `synthetic_demo_input.csv` — labeled synthetic examples
- `simulation_results.csv` — sample observed output
- `validation_results.csv` — three test cases and evidence
- `data-dictionary.csv` — supplied field dictionary
- `evidence/validation-log.txt` — run and validation log
- `DEMO_SCRIPT.md` — short walkthrough script
- `LINKEDIN_POST.txt` — post draft

## Run locally
Python 3.8+; no third-party dependencies.

```bash
python controller.py synthetic_demo_input.csv results.csv
```

The output CSV includes `observed_output` and `match`.

## Validation scenarios
1. Normal input (`reset=0`, `enable=1`, A=1, B=1) → output 1.
2. Missing input → reject row with an error.
3. Invalid binary value (`enable=2`) → reject row with an error.

## Limitations
- The original `practice-data.csv` was not available during preparation. Synthetic data is used and clearly labeled.
- This tests the Python model, not RTL synthesis, FPGA behavior, hardware timing, or metastability.
- The behavior must be confirmed or replaced if the task provider supplies a different controller specification.

## Reproducibility
Keep original input separate from working output. Record changes and never mark tests passed without observed evidence.
