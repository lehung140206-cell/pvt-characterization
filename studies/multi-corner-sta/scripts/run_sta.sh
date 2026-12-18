#!/usr/bin/env bash
set -euo pipefail
: "${LIB_DIR:?Set LIB_DIR to an absolute Liberty directory}"
: "${STA_NETLIST:?Set STA_NETLIST to the absolute path of an authorized fixed netlist}"
[[ -r "$STA_NETLIST" ]]
export LIB_DIR STA_NETLIST
here=$(cd -- "$(dirname -- "$0")" && pwd)
root=$(cd "$here/../../.." && pwd)
for LIB in fast_vdd1v0_basicCells_hvt fast_vdd1v2_basicCells_hvt slow_vdd1v0_basicCells_hvt slow_vdd1v2_basicCells_hvt; do
    export LIB
    dir="$root/runs/sta/$LIB"
    mkdir -p "$dir"
    tr -d '\r' < "$here/../constraints/baseline.sdc" > "$dir/baseline.sdc"
    (cd "$dir" && tempus -stylus -files "$here/sta.tcl")
done
