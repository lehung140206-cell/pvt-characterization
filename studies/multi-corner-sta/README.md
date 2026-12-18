# Multi-corner setup and hold analysis

The `sequential_timing` design computes a 4-bit add, XOR, AND or OR selected by `S`. A first register stage latches the data and select. A central ALU computes increment, decrement, XOR with 1010, or rotation. The second stage latches the result, and an output adder adds three. Tempus uses register-output to register-data filters to inspect internal paths through the central logic.

![Sequential circuit architecture](../../assets/diagrams/architecture.svg)

One synthesized netlist and one baseline SDC are used in each of four independent Tempus sessions. Resynthesis by corner would change the experiment by allowing instance selection and topology to vary. The [transcribed SDC](constraints/baseline.sdc) creates a 1.0 ns clock, constrains input arrival to 0.05 ns minimum and 0.20 ns maximum, and specifies output delays of −0.05 ns minimum and 0.30 ns maximum. The output minimum retains its external hold convention. The I/O delays model the external interface, while the clock and sequential cell timing arcs determine the internal register checks analyzed here.

## Corner results

All times are in ns. Voltage labels are nominal filename labels.

| HVT library | Setup arrival | Setup required | Setup slack | Hold arrival | Hold required | Hold slack |
| --- | ---: | ---: | ---: | ---: | ---: | ---: |
| fast_vdd1v0_basicCells_hvt | 0.253 | 0.968 | +0.715 | 0.106 | −0.011 | +0.118 |
| fast_vdd1v2_basicCells_hvt | 0.177 | 0.982 | +0.805 | 0.076 | −0.007 | +0.083 |
| slow_vdd1v0_basicCells_hvt | 1.385 | 0.764 | **−0.621** | 0.405 | −0.162 | +0.567 |
| slow_vdd1v2_basicCells_hvt | 0.602 | 0.917 | +0.315 | 0.238 | −0.028 | +0.266 |

Setup slack equals required minus arrival. Hold slack equals arrival minus required. The fast lower-voltage hold row reports 0.118 ns, while subtraction using the displayed inputs gives 0.117 ns. Independent rounding is consistent with the 1 ps discrepancy. The CSV preserves the original reported slack.

Compared with the fast lower-voltage condition, slow lower-voltage setup arrival increases by 1.132 ns while required time decreases by 0.204 ns. Both reduce margin. Increasing the period from 1.000 to approximately **1.621 ns** would remove the reported violation if the arrival time and the setup offset stayed fixed. This is an analytical estimate from the reported path.

Setup ranking from smallest margin is slow lower, slow higher, fast lower, fast higher. Hold ranking is fast higher, fast lower, slow higher, slow lower. Every reported hold check passes. The fastest-arriving corner has the least hold margin because the new data arrives closer to the active capture edge.

- [Setup CSV](results/setup_results.csv), [slack chart](plots/setup.svg) and [arrival versus required](plots/setup-budget.svg)
- [Hold CSV](results/hold_results.csv), [slack chart](plots/hold.svg) and [corner robustness](plots/robustness.svg)

## Critical-path identity and migration

| Condition | Setup launch → capture | Hold launch → capture |
| --- | --- | --- |
| Fast lower | data_r_reg[0] → result_r_reg[3] | data_r_reg[0] → result_r_reg[0] |
| Fast higher | data_r_reg[0] → result_r_reg[3] | data_r_reg[0] → result_r_reg[0] |
| Slow lower | data_r_reg[0] → result_r_reg[3] | data_r_reg[2] → result_r_reg[3] |
| Slow higher | data_r_reg[0] → result_r_reg[3] | data_r_reg[0] → result_r_reg[0] |

At slow lower voltage, the migrated hold path has 0.567 ns slack versus 0.575 ns for the usual path. This is direct evidence of path reordering. Differences in arc-level slew and load response, sequential timing checks and edge direction can produce such reordering. Per-stage slew and load reports would be needed to attribute the observed migration to specific arcs.

### Representative fast lower-voltage paths

The setup path starts with 68 ps clock-to-Q at `data_r_reg[0]`. Five stages add 17, 35, 42, 43 and 48 ps, reaching `result_r_reg[3]/D` at 253 ps. Required time is 968 ps and slack is 715 ps.

![Five-stage setup critical path](../../assets/diagrams/critical-setup.svg)

The hold path starts with 63 ps clock-to-Q at the same launch register. One OAI222 stage adds 43 ps through C1→Y and reaches `result_r_reg[0]/D` at 106 ps. Required time is −11 ps and reported slack is 118 ps. The two paths illustrate why the longest combinational route can govern setup while a short route governs hold.

![One-stage hold critical path](../../assets/diagrams/critical-hold.svg)

[Stage dataset](results/path_stages.csv) · [Delay breakdown](plots/increments.svg) · [Tempus flow](../../assets/diagrams/sta-flow.svg) · [Supporting RTL](rtl/sequential_timing.sv)
