# Standard-cell PPA and delay characterization

Four technology-independent SystemVerilog functions are mapped separately across four gsclib045 conditions. This provides 16 synthesis configurations. The RTL is reconstructed from the documented Boolean functions. Each module drives output `y` and implements inversion of `a`, NAND or OR of `a,b`, or selection of `a` at `sel=0` and `b` at `sel=1`.

| Library | Process | Nominal label (V) | Reported characterized voltage (V) | Temperature (°C) | Comparison to baseline |
| --- | --- | ---: | ---: | ---: | --- |
| fast_vdd1v0_basicCells_hvt | FF | 1.0 | 1.10 | 0 | Baseline |
| fast_vdd1v0_basicCells_lvt | FF | 1.0 | 1.10 | 0 | Threshold flavor |
| fast_vdd1v2_basicCells_hvt | FF | 1.2 | 1.32 | 0 | Supply voltage |
| slow_vdd1v0_basicCells_hvt | SS | 1.0 | 0.90 | 125 | Coupled process, voltage and temperature |

The first two comparisons hold the other documented conditions constant. The slow comparison changes three PVT variables together. Original Liberty headers are unavailable for independently checking the reported operating conditions.

![Mapping and simulation flow](../../assets/diagrams/cell-flow.svg)

## Area and estimated power

| Circuit | Cell count per run | Cell area (µm²) | Net area (µm²) | Baseline total power (nW) |
| --- | ---: | ---: | ---: | ---: |
| not1 | 1 | 0.684 | 0.000 | 5.92740 |
| nand2 | 1 | 1.026 | 0.000 | 10.5962 |
| or2 | 1 | 1.368 | 0.000 | 17.3733 |
| mux2to1 | 1 | 2.394 | 0.000 | 36.5866 |

Equal reported areas are consistent with footprint-compatible mappings across these libraries and a flow that stops after technology mapping. The count and area establish mapped area equivalence in this matrix. Confirming pin geometry or footprint groups requires physical library views or Liberty metadata. With timing-driven post-map optimization, resizing or remapping can change the result.

Genus used default switching activity without external switching traces. Internal power includes energy dissipated inside cells, including internal-node activity and short-circuit current. Switching power accounts for driven capacitance, and leakage represents static dissipation in the model. The OR and multiplexer have higher baseline internal power than the inverter and NAND. The multiplexer internal contribution alone is 26.7772 nW. Under the fast HVT voltage increase, multiplexer switching rises from 9.68000 to 15.6816 nW. The approximation Pdynamic ≈ αCVDD²f explains why voltage matters at fixed activity, load and frequency, while library tables and tool assumptions govern the reported components.

- [Area data](results/area_results.csv) and [area chart](plots/cell_area_um2.svg)
- [Power data](results/power_results.csv), [total power](plots/total_nw.svg), [leakage](plots/leakage_nw.svg) and [component breakdown](plots/power-breakdown.svg)
- [Library metadata](results/library_conditions.csv), [comparison matrix](../../assets/diagrams/conditions.svg) and [percentage changes](../../docs/derived-results.md)

## Propagation delay and SDF annotation

The [32 arc pairs](results/timing_arc_results.csv) report output rise and fall in ps. The first SDF value is the output-rise delay, including for an inverting function. The second is the output-fall delay. The source SDF used ns, so 0.011 ns becomes 11 ps. See the [arc heatmap](plots/arc-heatmap.svg) and [worst arc comparison](plots/delay.svg).

The mapped baseline NAND connects RTL `b` to cell `A`, RTL `a` to cell `B`, and cell `Y` to RTL `y`. Its annotated waveform cursors show 7/11 ps rise/fall for cell A and 5/8 ps for B, consistent with SDF for that run. Cursor measurements use the time difference between the sensitized input transition and the corresponding output transition. The NMOS stack and internal node charging can make inputs electrically asymmetric. The multiplexer maps `sel` to `S0`. Its baseline `S0→Y` arc is 38/40 ps versus 34/36 and 34/37 ps for the data arcs. The slow lower-voltage multiplexer instead has its largest rise delay on A at 203 ps. The available evidence does not establish data-pin correspondence for every run.

RTL simulation checks the Boolean functions. Zero-delay gate simulation checks the mapped logic with timing paths disabled. Annotated gate simulation compiles the mapped netlist and matching standard-cell models, annotates the DUT from SDF, and writes a VCD and annotation log. Inspect the log for unmatched instances or arcs before interpreting cursor deltas. Supplementary testbenches exercise truth tables and support waveform capture. Their vector sequence can change multiple inputs at once, so dedicated single-input sensitization is needed for arc measurement.

[Run instructions](../../docs/reproducibility.md)
