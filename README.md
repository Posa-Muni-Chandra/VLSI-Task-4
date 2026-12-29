# VLSI Design Internship — Task 04
## Document timing and results

### Deliverables
- `simulation-report.pdf` — simulation report and timing assumptions.
- `simulation-results.csv` — supplied input rows plus observed functional output and comparison.
- `validation-results.csv` — three required validation cases.
- `validation-evidence.txt` — input, expected, observed and evidence notes.
- `waveform.png` — illustrative sampled timing diagram.
- `simulate.py` — reproducible functional model.
- `original_*.csv` — unchanged copies of supplied CSV inputs.

### Model reconstructed from supplied data
The 16-row truth table indicates that the output is 1 only for reset=0, enable=1,
input_a=1 and input_b=1. The reconstructed Boolean expression is:
`output = ~reset & enable & input_a & input_b`.

### Timing assumptions
The waveform uses an illustrative 10 ns clock period (100 MHz), with values stable
around rising-edge sample points. This is a documentation convention, not a measured
clock, timing constraint, synthesized design, or physical result. No propagation delay,
setup/hold, metastability, clock-tree, parasitic, or process-voltage-temperature analysis
is claimed.

### Validation
T01 is a supplied normal vector. T02 (missing input) and T03 (input_a=2) are clearly
labeled synthetic negative tests. Missing and non-binary values are rejected and are
not silently converted to zero. The three cases and evidence references are in
`validation-results.csv` and `validation-evidence.txt`.

### Reproduce
Requires Python 3 and pandas. From this folder run:
`python simulate.py`
The script writes `simulation-results-reproduced.csv` and prints the number of matching
source rows.

### Limitations
This is a truth-table-derived software functional model. It is not an HDL event-driven
simulation, RTL verification, gate-level simulation, static timing analysis, FPGA test,
or physical signoff. The source files do not specify reset polarity beyond what is
inferred from the supplied truth table; the expression is an explicit reconstruction
assumption. Review that assumption against the preceding task/RTL if available.
