"""Deterministic SVG quadrant chart: popularity (x) vs margin (y)."""
from .core import demo

COLORS = {"star": "#a78bfa", "plowhorse": "#4ade80", "puzzle": "#38bdf8", "dog": "#f472b6"}


def grafico_svg():
    r = demo()
    dishes = r["dishes"]
    max_sold = max(d["sold"] for d in dishes) or 1
    max_margin = max(d["margin"] for d in dishes) or 1
    x0, y0, w, h = 80, 70, 560, 300
    def px(sold):
        return round(x0 + w * sold / max_sold, 1)
    def py(margin):
        return round(y0 + h - h * max(margin, 0) / max_margin, 1)
    mx, my = px(r["median_sold"]), py(r["median_margin"])
    parts = [
        '<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 720 460" role="img" '
        'aria-label="menu engineering quadrants">',
        '<rect width="720" height="460" rx="18" fill="#0b0f17"/>',
        '<text x="36" y="44" fill="#e8edf5" font-size="22" font-weight="800">'
        'ara1954 · popularity × margin (demo)</text>',
        f'<rect x="{x0}" y="{y0}" width="{w}" height="{h}" rx="12" fill="#121b2b" stroke="#26344c"/>',
        f'<line x1="{mx}" y1="{y0}" x2="{mx}" y2="{y0 + h}" stroke="#3b4c6e" stroke-dasharray="5 5"/>',
        f'<line x1="{x0}" y1="{my}" x2="{x0 + w}" y2="{my}" stroke="#3b4c6e" stroke-dasharray="5 5"/>',
        f'<text x="{x0 + w - 70}" y="{y0 + 24}" fill="#a78bfa" font-size="15" font-weight="700">STARS</text>',
        f'<text x="{x0 + 12}" y="{y0 + 24}" fill="#38bdf8" font-size="15" font-weight="700">PUZZLES</text>',
        f'<text x="{x0 + w - 110}" y="{y0 + h - 12}" fill="#4ade80" font-size="15" font-weight="700">PLOWHORSES</text>',
        f'<text x="{x0 + 12}" y="{y0 + h - 12}" fill="#f472b6" font-size="15" font-weight="700">DOGS</text>',
        f'<text x="{x0 + w // 2 - 60}" y="{y0 + h + 34}" fill="#9fb0c7" font-size="14">units sold →</text>',
        f'<text x="24" y="{y0 + h // 2}" fill="#9fb0c7" font-size="14" '
        f'transform="rotate(-90 24 {y0 + h // 2})">margin →</text>',
    ]
    for d in dishes:
        cx, cy = px(d["sold"]), py(d["margin"])
        parts.append(f'<circle cx="{cx}" cy="{cy}" r="9" fill="{COLORS[d["class"]]}" '
                     f'stroke="#0b0f17" stroke-width="2"/>')
        parts.append(f'<text x="{cx + 13}" y="{cy + 5}" fill="#c6d2e4" font-size="13">{d["name"]}</text>')
    parts.append("</svg>")
    return "\n".join(parts) + "\n"
