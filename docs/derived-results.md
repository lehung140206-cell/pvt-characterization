# Derived comparisons

Signed change relative to the fast, lower-voltage HVT baseline. Negative delay change indicates improvement.

| circuit | library | cell_area_um2 change (%) |
| --- | --- | --- |
| not1 | fast_vdd1v0_basicCells_lvt | +0.00 |
| not1 | fast_vdd1v2_basicCells_hvt | +0.00 |
| not1 | slow_vdd1v0_basicCells_hvt | +0.00 |
| nand2 | fast_vdd1v0_basicCells_lvt | +0.00 |
| nand2 | fast_vdd1v2_basicCells_hvt | +0.00 |
| nand2 | slow_vdd1v0_basicCells_hvt | +0.00 |
| or2 | fast_vdd1v0_basicCells_lvt | +0.00 |
| or2 | fast_vdd1v2_basicCells_hvt | +0.00 |
| or2 | slow_vdd1v0_basicCells_hvt | +0.00 |
| mux2to1 | fast_vdd1v0_basicCells_lvt | +0.00 |
| mux2to1 | fast_vdd1v2_basicCells_hvt | +0.00 |
| mux2to1 | slow_vdd1v0_basicCells_hvt | +0.00 |

| circuit | library | leakage_nw change (%) | total_nw change (%) |
| --- | --- | --- | --- |
| not1 | fast_vdd1v0_basicCells_lvt | +1335.11 | +31.64 |
| not1 | fast_vdd1v2_basicCells_hvt | +121.70 | +45.31 |
| not1 | slow_vdd1v0_basicCells_hvt | -74.81 | -32.61 |
| nand2 | fast_vdd1v0_basicCells_lvt | +775.80 | +34.47 |
| nand2 | fast_vdd1v2_basicCells_hvt | +125.36 | +45.47 |
| nand2 | slow_vdd1v0_basicCells_hvt | -77.77 | -31.98 |
| or2 | fast_vdd1v0_basicCells_lvt | +1076.47 | +28.84 |
| or2 | fast_vdd1v2_basicCells_hvt | +124.34 | +45.74 |
| or2 | slow_vdd1v0_basicCells_hvt | -76.48 | -33.95 |
| mux2to1 | fast_vdd1v0_basicCells_lvt | +995.39 | +26.12 |
| mux2to1 | fast_vdd1v2_basicCells_hvt | +124.06 | +49.51 |
| mux2to1 | slow_vdd1v0_basicCells_hvt | -76.51 | -34.51 |

| circuit | input_pin | library | rise_ps change (%) | fall_ps change (%) |
| --- | --- | --- | --- | --- |
| not1 | A | fast_vdd1v0_basicCells_lvt | -25.00 | -25.00 |
| not1 | A | fast_vdd1v2_basicCells_hvt | -25.00 | -25.00 |
| not1 | A | slow_vdd1v0_basicCells_hvt | +125.00 | +275.00 |
| nand2 | A | fast_vdd1v0_basicCells_lvt | -28.57 | -45.45 |
| nand2 | A | fast_vdd1v2_basicCells_hvt | -14.29 | -27.27 |
| nand2 | A | slow_vdd1v0_basicCells_hvt | +142.86 | +500.00 |
| nand2 | B | fast_vdd1v0_basicCells_lvt | -20.00 | -37.50 |
| nand2 | B | fast_vdd1v2_basicCells_hvt | -20.00 | -25.00 |
| nand2 | B | slow_vdd1v0_basicCells_hvt | +140.00 | +525.00 |
| or2 | A | fast_vdd1v0_basicCells_lvt | -35.29 | -41.38 |
| or2 | A | fast_vdd1v2_basicCells_hvt | -23.53 | -27.59 |
| or2 | A | slow_vdd1v0_basicCells_hvt | +352.94 | +241.38 |
| or2 | B | fast_vdd1v0_basicCells_lvt | -40.00 | -42.31 |
| or2 | B | fast_vdd1v2_basicCells_hvt | -26.67 | -26.92 |
| or2 | B | slow_vdd1v0_basicCells_hvt | +333.33 | +238.46 |
| mux2to1 | A | fast_vdd1v0_basicCells_lvt | -41.18 | -38.89 |
| mux2to1 | A | fast_vdd1v2_basicCells_hvt | -29.41 | -25.00 |
| mux2to1 | A | slow_vdd1v0_basicCells_hvt | +497.06 | +250.00 |
| mux2to1 | B | fast_vdd1v0_basicCells_lvt | -44.12 | -40.54 |
| mux2to1 | B | fast_vdd1v2_basicCells_hvt | -29.41 | -27.03 |
| mux2to1 | B | slow_vdd1v0_basicCells_hvt | +494.12 | +251.35 |
| mux2to1 | S0 | fast_vdd1v0_basicCells_lvt | -42.11 | -42.50 |
| mux2to1 | S0 | fast_vdd1v2_basicCells_hvt | -28.95 | -27.50 |
| mux2to1 | S0 | slow_vdd1v0_basicCells_hvt | +423.68 | +280.00 |

## Corner ranking from lowest slack

- Setup slow_vdd1v0_basicCells_hvt **-0.621 ns** (VIOLATED)
- Setup slow_vdd1v2_basicCells_hvt **0.315 ns** (MET)
- Setup fast_vdd1v0_basicCells_hvt **0.715 ns** (MET)
- Setup fast_vdd1v2_basicCells_hvt **0.805 ns** (MET)

- Hold fast_vdd1v2_basicCells_hvt **0.083 ns** (MET)
- Hold fast_vdd1v0_basicCells_hvt **0.118 ns** (MET)
- Hold slow_vdd1v2_basicCells_hvt **0.266 ns** (MET)
- Hold slow_vdd1v0_basicCells_hvt **0.567 ns** (MET)
