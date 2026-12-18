# Reproducibility

## Public data analysis

Use Python 3.10 or newer. The scripts use the standard library and generate Markdown and SVG directly.

```sh
python scripts/analyze_results.py
python scripts/generate_plots.py
python scripts/validate_results.py
```

The validator checks configuration coverage, arc coverage, component totals within 0.0001 nW, slack equations within 1 ps, path stage sums, relative Markdown links and SVG parsing. Re-running these scripts leaves the reported CSV inputs intact.

## Licensed EDA workflow

Use a Linux shell with authorized Cadence tools. Paths below should be absolute. Store private input artifacts under `eda-inputs/` or outside the repository. Each run uses a separate output directory under `runs/`.

```sh
export LIB_DIR=/absolute/path/to/authorized/liberty
export MODEL_DIR=/absolute/path/to/authorized/verilog-models
bash studies/standard-cell-characterization/scripts/run_synthesis.sh
bash studies/standard-cell-characterization/scripts/run_simulation.sh rtl
bash studies/standard-cell-characterization/scripts/run_simulation.sh zero
bash studies/standard-cell-characterization/scripts/run_simulation.sh sdf
export STA_NETLIST=/absolute/path/to/original_fixed_netlist.sv
bash studies/multi-corner-sta/scripts/run_sta.sh
```

Genus uses a fresh session for each cell and library pair. It elaborates RTL, runs generic synthesis and technology mapping at medium effort, and writes area, power and QoR reports, netlist and ns-scale SDF. The source procedure stops at mapping with no additional timing constraints. This isolates session state and reproduces the documented command sequence with adapted paths.

For simulation, place each matching cell model at `$MODEL_DIR/<library>.v`. The wrapper selects the DUT implementation and defines annotation macros when running in SDF mode. The testbench calls `$sdf_annotate` for maximum data and writes `wave.vcd`. Review the Xcelium and annotation logs for unresolved model references, timescale issues, missing arcs and annotation coverage. Tool releases and model `specify` behavior affect the simulation. The reconstructed harness has not been executed with Xcelium.

Tempus uses the Stylus Common UI as documented for the 23.1 interface. The legacy interface can reject `read_libs`. The loop normalizes the SDC to LF to avoid the CRLF issue reported on Linux. Inspect each `check_timing` report for missing clocks, unresolved references and unconstrained timing before comparing the ten early and late register paths. The Bash wrappers and Tcl are adaptations. The exact original port bindings and hardware constraints should be confirmed using the authorized inputs and installed tool release. For example, a reconstructed netlist synthesized from the supplied sequential RTL can demonstrate the procedure, while numerical replay requires the original fixed netlist. Licensed EDA tools were unavailable during repository construction.
