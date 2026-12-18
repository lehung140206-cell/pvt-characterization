#!/usr/bin/env bash
set -euo pipefail
: "${LIB_DIR:?Set LIB_DIR to an absolute Liberty directory}"
here=$(cd -- "$(dirname -- "$0")" && pwd)
export RTL_DIR="$here/../rtl"
root=$(cd "$here/../../.." && pwd)
for CELL in not1 nand2 or2 mux2to1; do
    for lib in fast_vdd1v0_basicCells_hvt fast_vdd1v0_basicCells_lvt fast_vdd1v2_basicCells_hvt slow_vdd1v0_basicCells_hvt; do
        export CELL LIB_FILE="$LIB_DIR/$lib.lib"
        dir="$root/runs/synthesis/$CELL/$lib"
        mkdir -p "$dir"
        (cd "$dir" && genus -batch -f "$here/synth.tcl")
    done
done
