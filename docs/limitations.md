# Evidence and reproducibility limits

- The privately retained reports provide tabular summaries and selected screenshots. Raw EDA logs, original per-run netlists and SDF files, original testbench files, authorized Liberty/PDK files, and standard-cell Verilog models are unavailable in this workspace.
- The cell report specifies 1.10 V for both fast nominal 1.0 V libraries, 1.32 V for the fast nominal 1.2 V library and 0.90 V for slow nominal 1.0 V. The timing report uses nominal labels as voltages. Use nominal labels when interpreting the STA table and verify actual operating conditions against the authorized Liberty headers before attempting numerical replay.
- Genus reports synthesis-estimated power under default activity. The numeric activity and complete load and slew assumptions are unavailable. The power appendix uses watts and a different visible precision from the nW table. Component sums can differ from the separately rounded totals.
- Fast lower-voltage hold slack exceeds arithmetic on the displayed arrival and required time by 1 ps. The underlying full-precision Tempus values are unavailable.
- NAND baseline pin mapping and multiplexer select mapping have direct evidence. Full per-corner instance and port correspondence remains unverified. Sequential path summaries and the path diagram identify representative stages, while raw Tempus reports are unavailable.
- The analysis covers independent pre-layout timing sessions and reported register paths. Layout extraction, physical clocks, industrial MMMC sign-off and timing closure are outside its scope.
- Original screenshots and the collaborative path diagram are retained privately pending redistribution and privacy clearance. The public diagrams are independently generated from source facts.
