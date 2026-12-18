"""Validate completeness, units, rounding and artifact references."""
from decimal import Decimal
from itertools import product
import re
import xml.etree.ElementTree as ET

from analyze_results import CELL, STA, ROOT, BASELINE, load, relative


def main():
    libraries = {r["library"] for r in load(CELL, "library_conditions")}
    pins = {"not1": ["A"], "nand2": ["A", "B"], "or2": ["A", "B"], "mux2to1": ["A", "B", "S0"]}
    expected = set(product(pins, libraries))
    area = load(CELL, "area_results")
    power = load(CELL, "power_results")
    for rows in (area, power):
        assert len(rows) == len(expected) == 16
        assert {(r["circuit"], r["library"]) for r in rows} == expected
    for r in area:
        assert r["cell_count"] == "1" and Decimal(r["net_area_um2"]) == 0
    assert all(change == 0 for _, (change,) in relative(area, ["circuit"], ["cell_area_um2"]))
    for r in power:
        parts = [Decimal(r[k]) for k in ("leakage_nw", "internal_nw", "switching_nw")]
        assert all(p > 0 for p in parts) and r["activity"] == "genus_default"
        assert abs(sum(parts) - Decimal(r["total_nw"])) <= Decimal("0.0001"), r
    arcs = load(CELL, "timing_arc_results")
    assert len(arcs) == 32
    assert {(r["circuit"], r["input_pin"], r["library"]) for r in arcs} == {
        (c, p, lib) for c, pp in pins.items() for p in pp for lib in libraries
    }
    assert all(r["output_pin"] == "Y" and min(int(r["rise_ps"]), int(r["fall_ps"])) > 0 for r in arcs)
    for check, sign, minimum, violations in [("setup", 1, "-0.621", 1), ("hold", -1, "0.083", 0)]:
        rows = load(STA, f"{check}_results")
        assert len(rows) == len({r["library"] for r in rows}) == 4
        assert sum(r["status"] == "VIOLATED" for r in rows) == violations
        assert min(Decimal(r["slack_ns"]) for r in rows) == Decimal(minimum)
        for r in rows:
            delta = (Decimal(r["required_ns"]) - Decimal(r["arrival_ns"])) * sign
            error = Decimal(r["slack_ns"]) - delta
            assert abs(error) <= Decimal(".001"), r
            assert (Decimal(r["slack_ns"]) < 0) == (r["status"] == "VIOLATED")
            if error:
                print(f"{check} {r['library']} reported minus displayed arithmetic = {error} ns")
        stages = [r for r in load(STA, "path_stages") if r["check"] == check]
        assert len(stages) == (6 if check == "setup" else 2)
        arrival = next(r["arrival_ns"] for r in rows if r["library"] == BASELINE)
        assert sum(Decimal(r["increment_ns"]) for r in stages) == Decimal(arrival)

    markdown = sorted(p for p in ROOT.rglob("*.md") if "references" not in p.parts and ".git" not in p.parts)
    links = 0
    for path in markdown:
        for target in re.findall(r"\]\(([^)]+)\)", path.read_text(encoding="utf8")):
            if "://" not in target and not target.startswith("#"):
                assert (path.parent / target.split("#")[0]).exists(), (path, target)
                links += 1
    svg = list(ROOT.glob("assets/**/*.svg")) + list(ROOT.glob("studies/*/plots/*.svg"))
    for path in svg:
        assert ET.parse(path).getroot().tag == "{http://www.w3.org/2000/svg}svg"
    print(f"Validated 16 area rows, 16 power rows, 32 arc pairs, 8 slack rows, 8 path increments, {links} relative links and {len(svg)} SVGs.")


if __name__ == "__main__":
    main()
