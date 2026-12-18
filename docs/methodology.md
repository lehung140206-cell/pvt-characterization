# Methodology and provenance

The cell-level study uses the combinational characterization section on printed pages 3–11 of the collaborative synthesis report and its supporting area, power and IOPATH evidence on pages 44–45. The fixed-netlist study uses printed pages 30–36 of the timing report. The sequential architecture RTL on pages 15–16 and the documented baseline SDC command listing on page 18 supply the design prerequisites. See the study pages for the division between mapping experiments and analysis of one fixed mapping.

| Data | Source location |
| --- | --- |
| Library metadata | Synthesis report, page 3 |
| Area and Genus power | Synthesis report, page 7 and page 44 report excerpts |
| SDF arcs and representative NAND port mapping and cursors | Synthesis report, pages 7–8 and page 45 SDF extract |
| Corner slack and path identities | Timing report, page 33 |
| Representative path stages | Timing report, pages 34–35 |

The CSVs preserve the report table precision. W-to-nW scaling uses a factor of 10⁹ and ns-to-ps scaling uses 10³. The power table already applies the first conversion. The SDF screenshots corroborate the reported ps values. Python recomputes signed comparison percentages as 100 × (condition / baseline − 1). The explanatory diagrams and charts are portfolio artifacts generated from the source descriptions and CSVs.
