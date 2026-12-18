"""Generate dependency-free SVG engineering charts from the reported tables."""
from html import escape

from analyze_results import CELL, STA, ROOT, BASELINE, load

COLORS = ("#236385", "#2c8879", "#a85125", "#7055a0")
CORNERS = ("FF lower HVT", "FF lower LVT", "FF higher HVT", "SS lower HVT")
STA_CORNERS = ("Fast nominal 1.0 V", "Fast nominal 1.2 V", "Slow nominal 1.0 V", "Slow nominal 1.2 V")


def label(x, y, value, size=14, anchor="start"):
    return f'<text x="{x}" y="{y}" font-size="{size}" text-anchor="{anchor}">{escape(str(value))}</text>'


def rect(x, y, w, h, color):
    return f'<rect x="{x:.2f}" y="{y:.2f}" width="{w:.2f}" height="{h:.2f}" fill="{color}"/>'


def svg(path, title, body, width, height):
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(
        f'<svg xmlns="http://www.w3.org/2000/svg" width="{width}" height="{height}" viewBox="0 0 {width} {height}" role="img">'
        f'<title>{escape(title)}</title><rect width="100%" height="100%" fill="#f7fafc"/>'
        f'<g font-family="Arial,sans-serif" fill="#142839">{label(24, 37, title, 23)}'
        + "".join(body) + "</g></svg>\n", encoding="utf8"
    )


def bars(study, name, title, unit, groups, series, stacked=False):
    low = min(0, *(min(v) for _, v in groups))
    high = max(sum(v) if stacked else max(v) for _, v in groups)
    scale = 442 / (high - low)
    zero = 265 - low * scale
    stride = 32 if stacked else 16 * len(series) + 17
    bottom = 106 + stride * len(groups)
    body = [label(265, 91, unit), f'<path d="M{zero} 102 V{bottom}" stroke="#8396a4"/>']
    for j, key in enumerate(series):
        x = 24 + 188 * j
        body += [rect(x, 55, 12, 12, COLORS[j]), label(x + 18, 66, key, 12)]
    for i, (key, values) in enumerate(groups):
        y = 107 + stride * i
        body.append(label(205, y + 12, key, 13, "end"))
        offset = 0
        for j, value in enumerate(values):
            start = zero + offset * scale if stacked else zero
            end = start + value * scale
            yj = y if stacked else y + 16 * j
            body.append(rect(min(start, end), yj, abs(end - start), 13, COLORS[j]))
            if stacked:
                offset += value
            else:
                body.append(label(end + (5 if value >= 0 else -5), yj + 11, f"{value:g}", 11, "start" if value >= 0 else "end"))
        if stacked:
            body.append(label(zero + offset * scale + 5, y + 11, f"{offset:.4f}", 11))
    svg(study / "plots" / f"{name}.svg", title, body, 820, bottom + 15)


def diagram(name, title, nodes, arrows=True):
    width = 200 * len(nodes) + 30
    body = []
    for i, (heading, detail) in enumerate(nodes):
        x = 20 + 200 * i
        body += [rect(x, 62, 182, 70, "#e0edf4"), label(x + 10, 89, heading, 14), label(x + 10, 112, detail, 12)]
        if i and arrows:
            body.append(label(x - 17, 102, "→", 16))
    svg(ROOT / "assets/diagrams" / f"{name}.svg", title, body, width, 152)


def main():
    area = load(CELL, "area_results")
    power = load(CELL, "power_results")
    arcs = load(CELL, "timing_arc_results")
    libs = [r["library"] for r in load(CELL, "library_conditions")]
    cells = list(dict.fromkeys(r["circuit"] for r in area))
    for dataset, field, title, units in [
        (area, "cell_area_um2", "Mapped cell area", "Cell area (µm²)"),
        (power, "total_nw", "Estimated total power", "Power (nW)"),
        (power, "leakage_nw", "Estimated leakage power", "Leakage (nW)"),
    ]:
        bars(CELL, field, title, units, [(cell, [float(next(r[field] for r in dataset if r["circuit"] == cell and r["library"] == lib)) for lib in libs]) for cell in cells], CORNERS)
    bars(CELL, "power-breakdown", "Estimated power by component", "Power (nW), component sums",
         [(f"{r['circuit']} · {CORNERS[libs.index(r['library'])]}", [float(r[k]) for k in ("leakage_nw", "internal_nw", "switching_nw")]) for r in power],
         ("Leakage", "Internal", "Switching"), stacked=True)
    bars(CELL, "delay", "Slowest reported arc by circuit", "Maximum of rise and fall (ps)",
         [(cell, [max(int(r[k]) for r in arcs if r["circuit"] == cell and r["library"] == lib for k in ("rise_ps", "fall_ps")) for lib in libs]) for cell in cells], CORNERS)
    body = [label(20, 65, "Output rise / fall (ps)")]
    for j, corner in enumerate(CORNERS):
        body.append(label(250 + 150*j, 95, corner, 13, "middle"))
    for i in range(8):
        rows = arcs[i*4:i*4+4]
        y = 106 + 32*i
        body.append(label(20, y+19, f"{rows[0]['circuit']} · {rows[0]['input_pin']}→Y"))
        for j, row in enumerate(rows):
            for k, field in enumerate(("rise_ps", "fall_ps")):
                v = int(row[field])
                x = 179 + 150*j + 71*k
                body += [rect(x, y, 69, 29, f"rgb({int(230-v*.57)},{int(243-v*.31)},247)"), label(x+34, y+19, v, 13, "middle")]
    svg(CELL / "plots/arc-heatmap.svg", "SDF arc delays by library", body, 800, 378)
    setup, hold = (load(STA, f"{kind}_results") for kind in ("setup", "hold"))
    for check, rows in [("setup", setup), ("hold", hold)]:
        bars(STA, check, f"Register-to-register {check} margin", "Slack (ns), zero is the pass boundary",
             [(c, [float(r["slack_ns"])]) for c,r in zip(STA_CORNERS, rows)], (check.title(),))
    bars(STA, "robustness", "Setup and hold margins by corner", "Slack (ns)", [
        (c, [float(s["slack_ns"]), float(h["slack_ns"])]) for c,s,h in zip(STA_CORNERS, setup, hold)], ("Setup", "Hold"))
    bars(STA, "setup-budget", "Setup arrival and required time", "Time (ns)",
         [(c, [float(r["arrival_ns"]), float(r["required_ns"])]) for c,r in zip(STA_CORNERS, setup)], ("Arrival", "Required"))
    stages = load(STA, "path_stages")
    bars(STA, "increments", "Representative critical-path increments", "Increment (ps), converted from ns",
         [(f"{r['check'].title()} {r['order']} · {r['cell']}", [round(float(r["increment_ns"])*1000)]) for r in stages], ("Stage delay",))
    svg(ROOT / "assets/diagrams/methodology.svg", "Two scales of characterization", [
        '<path d="M207 134 H230 V95 H255 M230 134 V168 H255 M551 95 H575 V134 H600 M551 168 H575 V134 H600" fill="none" stroke="#517183" stroke-width="2"/>',
        rect(24, 104, 183, 60, "#e0edf4"), label(36, 128, "45 nm library conditions"),
        label(36, 149, "Process, voltage, Tj, Vt", 12),
        rect(255, 67, 296, 57, "#e0edf4"), label(269, 90, "Independent cell synthesis"),
        label(269, 111, "Four Boolean circuits, area, power and SDF", 12),
        rect(255, 140, 296, 57, "#e0edf4"), label(269, 163, "Fixed-netlist STA"),
        label(269, 184, "Separate sequential circuit, early and late paths", 12),
        rect(600, 104, 196, 60, "#e0edf4"), label(613, 128, "Engineering analysis"),
        label(613, 149, "Trade-offs and robustness", 12),
    ], 820, 220)
    diagram("cell-flow", "Independent synthesis and simulation", [("Boolean RTL", "One circuit per run"), ("Genus", "Generic and map"), ("Netlist + SDF", "Mapped timing arcs"), ("Xcelium", "Models, log, waveform")])
    diagram("conditions", "Cell characterization matrix · each circuit × each library", [(k, f"{r['actual_v']} V · {r['temperature_c']} °C") for k,r in zip(CORNERS,load(CELL,"library_conditions"))], arrows=False)
    diagram("liberty", "From timing characterization to an SDF arc", [("Input slew + load", "Lookup coordinates"), ("Related pin → output", "Rise/fall delay tables"), ("Mapped instance", "SDF IOPATH A → Y")])
    diagram("architecture", "Sequential circuit · shared rising-edge clock", [("Input function", "A, B, S → data"), ("First stage", "data_r and sel_r"), ("Central ALU", "Register-to-register"), ("Second stage", "result_r"), ("Output function", "Y = result_r + 3")])
    diagram("sta-flow", "One fixed design analyzed in four sessions", [("Fixed netlist + SDC", "Same inputs each run"), ("Selected HVT library", "One condition per run"), ("Tempus", "Check and update timing"), ("Register paths", "Late setup / early hold")])
    for kind,end in [("setup",3),("hold",0)]:
        chain = [(r["cell"], f"{r['instance']} · {float(r['increment_ns'])*1000:g} ps") for r in stages if r["check"] == kind]
        diagram(f"critical-{kind}", f"Representative {kind} path · fast nominal 1.0 V HVT", chain + [("Capture D", f"result_r_reg[{end}]")])


if __name__ == "__main__":
    main()
