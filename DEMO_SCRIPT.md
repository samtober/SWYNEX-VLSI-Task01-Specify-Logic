# 2–3 minute project demonstration script

## 0:00–0:15 — Introduction
“Hello, this is my SWYNEX VLSI Design Internship Task 01, Specify Logic. I created a simulated digital controller and documented its logic assumptions and validation.”

## 0:15–0:45 — Show README and truth table
“Because the task brief did not specify the exact Boolean function or reset timing, I documented my design assumptions. Reset is synchronous and active-high. When enable is low, the controller holds its previous output. When enabled, the output is input A AND input B.”

Show `README.md` and `truth_table.csv`.

## 0:45–1:30 — Run simulation
Open a terminal in the repository and run:
`python controller.py synthetic_demo_input.csv demo_results.csv`

Show the generated `demo_results.csv` and point out `observed_output` and `match`.

## 1:30–2:10 — Show validation evidence
Open `validation_results.csv`.
“Validation includes a normal case, a missing-input case, and an invalid binary input case. Invalid or missing values are rejected rather than silently replaced.”

## 2:10–2:30 — Limitations and close
“This is a Python simulation using synthetic demonstration data. The original practice dataset was not included in my available files, and this is not FPGA or hardware verification. The source code, truth table, test results, and assumptions are available in the repository.”

## Recording tips
- Record your screen with readable text and terminal output.
- Do not claim the original 16 practice rows were tested unless you run them.
- Keep the repository public and verify the link in an incognito window.
