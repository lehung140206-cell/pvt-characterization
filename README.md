# PVT Characterization, Standard Cell Analysis and Multi-Corner Static Timing Analysis

This 45 nm CMOS investigation connects standard-cell power and propagation delay to timing robustness in a separate sequential design. It combines 16 independently mapped combinational configurations with four timing analyses of one fixed sequential netlist.

![Two-scale characterization methodology](assets/diagrams/methodology.svg)

| Study | Experimental design | Principal result |
| --- | --- | --- |
| [Standard-cell characterization](studies/standard-cell-characterization/README.md) | Genus maps an inverter, NAND, OR and multiplexer against four gsclib045 library conditions. Xcelium provides SDF-annotated timing evidence. | Each circuit maps to one cell with invariant reported area. The fast LVT inverter lowers both SDF delays from 4 to 3 ps while estimated leakage increases from 0.02723 to 0.39078 nW. |
| [Multi-corner STA](studies/multi-corner-sta/README.md) | Tempus checks register-to-register setup and hold with the same mapped netlist and 1.0 ns clock across four HVT libraries. | Slow nominal 1.0 V fails setup by 0.621 ns. Fast nominal 1.2 V has the smallest hold margin at +0.083 ns. |

![Setup and hold margins by corner](studies/multi-corner-sta/plots/robustness.svg)

The setup-critical path stays on `data_r_reg[0]` → `result_r_reg[3]` in all four analyses. The hold-critical path changes from `data_r_reg[0]` → `result_r_reg[0]` to `data_r_reg[2]` → `result_r_reg[3]` at slow nominal 1.0 V. In the cell study, the fast 1.32 V HVT multiplexer reduces its worst reported arc from 40 to 29 ps and increases its Genus total power estimate from 36.5866 to 54.7016 nW.

![SDF arc delay heatmap](studies/standard-cell-characterization/plots/arc-heatmap.svg)

## Engineering capabilities

| Capability | Repository evidence |
| --- | --- |
| Logic synthesis and technology mapping | Four SystemVerilog functions, parameterized Genus Tcl, and Bash isolation of each synthesis session |
| Cell PPA and timing models | Area, Genus power components, pin-level SDF arcs and annotated simulation methodology |
| Static timing analysis | Baseline SDC, fixed-netlist corner loop, signed slack, critical-path tracing and path migration |
| Data engineering | CSV transcription, Python validation, baseline-relative comparisons and reproducible SVGs |

## Reproduce and explore

Run `python scripts/analyze_results.py`, `python scripts/generate_plots.py`, and `python scripts/validate_results.py` from the repository root. Python 3.10+ and its standard library are sufficient.

- [Methodology and source provenance](docs/methodology.md)
- [PVT fundamentals](docs/pvt-fundamentals.md) and [Liberty timing models](docs/liberty-and-timing-models.md)
- [Engineering interpretation](docs/engineering-findings.md) and [derived comparisons](docs/derived-results.md)
- [Licensed EDA workflow](docs/reproducibility.md) and [evidence limitations](docs/limitations.md)

The numerical results come from collaborative academic engineering work. This portfolio reorganizes those results and adds derived analysis, explanatory figures and portable workflow adaptations. The scope is mapping, gate-level simulation and pre-layout corner STA. Exact EDA replay requires authorized libraries, models and the original fixed sequential netlist.
