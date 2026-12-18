"""Recalculate comparisons from source-transcribed CSVs."""
import csv
from decimal import Decimal
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
CELL = ROOT / "studies/standard-cell-characterization"
STA = ROOT / "studies/multi-corner-sta"
BASELINE = "fast_vdd1v0_basicCells_hvt"


def load(study, dataset):
    with (study / "results" / f"{dataset}.csv").open(encoding="utf8", newline="") as source:
        return list(csv.DictReader(source))


def relative(rows, keys, fields):
    baseline = {tuple(row[k] for k in keys): row for row in rows if row["library"] == BASELINE}
    for row in rows:
        if row["library"] == BASELINE:
            continue
        ref = baseline[tuple(row[k] for k in keys)]
        yield row, [(Decimal(row[f]) / Decimal(ref[f]) - 1) * 100 for f in fields]


def main():
    sections = ["# Derived comparisons", "", "Signed change relative to the fast, lower-voltage HVT baseline. Negative delay change indicates improvement.", ""]
    for dataset, keys, fields in [
        ("area_results", ["circuit"], ["cell_area_um2"]),
        ("power_results", ["circuit"], ["leakage_nw", "total_nw"]),
        ("timing_arc_results", ["circuit", "input_pin"], ["rise_ps", "fall_ps"]),
    ]:
        headers = keys + ["library"] + [f"{f} change (%)" for f in fields]
        sections.extend(["| " + " | ".join(headers) + " |", "| " + " | ".join(["---"] * len(headers)) + " |"])
        for row, changes in relative(load(CELL, dataset), keys, fields):
            values = [row[k] for k in keys + ["library"]] + [f"{d:+.2f}" for d in changes]
            sections.append("| " + " | ".join(values) + " |")
        sections.append("")
    sections.extend(["## Corner ranking from lowest slack", ""])
    for check in ("setup", "hold"):
        rows = sorted(load(STA, f"{check}_results"), key=lambda row: Decimal(row["slack_ns"]))
        sections.extend(f"- {check.title()} {r['library']} **{r['slack_ns']} ns** ({r['status']})" for r in rows)
        sections.append("")
    (ROOT / "docs/derived-results.md").write_text("\n".join(sections), encoding="utf8")


if __name__ == "__main__":
    main()
