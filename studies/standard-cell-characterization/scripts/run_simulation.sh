#!/usr/bin/env bash
set -euo pipefail
here=$(cd -- "$(dirname -- "$0")" && pwd)
root=$(cd "$here/../../.." && pwd)
mode=${1:-sdf}
case "$mode" in rtl|zero|sdf) ;; *) echo "Expected rtl, zero, or sdf" >&2; exit 2 ;; esac
libs=(fast_vdd1v0_basicCells_hvt fast_vdd1v0_basicCells_lvt fast_vdd1v2_basicCells_hvt slow_vdd1v0_basicCells_hvt)
if [[ "$mode" == rtl ]]; then libs=(rtl); else : "${MODEL_DIR:?Set MODEL_DIR to an absolute directory containing per-library Verilog models}"; fi
for cell in not1 nand2 or2 mux2to1; do
    for lib in "${libs[@]}"; do
        args=("$here/../rtl/$cell.sv")
        out="$root/runs/synthesis/$cell/$lib"
        if [[ "$mode" != rtl ]]; then
            args=(+define+GATE_LEVEL "$out/${cell}_netlist.sv" "$MODEL_DIR/$lib.v")
        fi
        if [[ "$mode" == zero ]]; then args+=(-nospecify); fi
        if [[ "$mode" == sdf ]]; then
            args+=(+define+ANNOTATION '+define+SDF_FILE="'"${out}/delay.sdf"'"' '+define+LOG_FILE="annotate.log"')
        fi
        dir="$root/runs/simulation/$mode/$cell/$lib"
        mkdir -p "$dir"
        (cd "$dir" && xrun -sv -clean -access +r -timescale 1ns/1ps -log xrun.log "${args[@]}" "$here/../testbench/tb_$cell.sv")
    done
done
