"""Writes static/floors/floor-1.svg and floor-2.svg: the demo mall's floor plans.

Run: python stores/fixtures/make_floors.py
A real mall would give an architect's plan; what matters for the app is the contract:
every shop is a <rect class="zone" id="f<floor>-<name>">, the id is what Store.zone_id points to
(tests check every store's zone exists). Store names are NOT in the file: the map page draws them
from the database, so renaming a store never means editing the plan.
"""
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
W, H = 400, 300

# zone id -> (x, y, w, h); services are drawn but are not shops
FLOORS = {
    1: {
        # top row: 5 units of 68 (2026-12-17: was 4; f1-a8 is a free unit, so the admin can add a store, F11)
        "zones": {"f1-a1": (20, 20, 68, 100), "f1-a2": (93, 20, 68, 100), "f1-a3": (166, 20, 68, 100),
                  "f1-a4": (239, 20, 68, 100), "f1-a8": (312, 20, 68, 100), "f1-a5": (20, 180, 88, 100),
                  "f1-a6": (113, 180, 70, 100), "f1-a7": (219, 180, 69, 100)},
        "entrance": (183, 280, 36),
        "services": [("esc", 293, 180, 87, 48), ("wc", 293, 232, 87, 48)],
    },
    2: {
        "zones": {"f2-b1": (20, 20, 88, 100), "f2-b2": (113, 20, 85, 100), "f2-b3": (203, 20, 85, 100),
                  "f2-b4": (293, 20, 87, 100), "f2-b5": (20, 180, 63, 100), "f2-b8": (88, 180, 62, 100),
                  "f2-b6": (155, 180, 65, 100), "f2-b7": (225, 180, 63, 100)},  # b5 split: f2-b8 is free
        "entrance": None,
        "services": [("esc", 293, 180, 87, 48), ("wc", 293, 232, 87, 48)],
    },
}


def service(kind, x, y, w, h):
    cx, cy = x + w / 2, y + h / 2
    if kind == "esc":  # escalator: steps going up
        glyph = (f'<path d="M{cx - 14} {cy + 8}h6l14 -14h8" fill="none" stroke-width="2.2" stroke-linecap="round" '
                 f'stroke-linejoin="round"/><path d="M{cx + 9} {cy - 9}l5 -1 -1 5" fill="none" stroke-width="2"/>')
    else:
        glyph = (f'<circle cx="{cx - 7}" cy="{cy - 9}" r="3"/><circle cx="{cx + 7}" cy="{cy - 9}" r="3"/>'
                 f'<path d="M{cx - 7} {cy - 4}v12M{cx + 7} {cy - 4}l-4 9h8z" stroke-width="2.4" stroke-linecap="round"/>')
    # data-kind: the map page puts a translated, visible name on it (stores/floormap.py landmarks); no aria-label
    # here: a <g> without a role may not carry one (Lighthouse aria-prohibited-attr), and it would stay Uzbek on /ru/
    return (f'<g class="svc" data-kind="{kind}"><rect x="{x}" y="{y}" width="{w}" height="{h}" rx="8"/>'
            f'<g class="svc-ic">{glyph}</g></g>')


def floor_svg(n, plan):
    parts = [f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" class="floorplan" data-floor="{n}">',
             f'<rect class="wall" x="6" y="6" width="{W - 12}" height="{H - 12}" rx="16"/>',
             f'<rect class="hall" x="14" y="126" width="{W - 28}" height="48" rx="6"/>',
             f'<circle class="atrium" cx="200" cy="150" r="17"/>']
    for zid, (x, y, w, h) in plan["zones"].items():
        parts.append(f'<rect class="zone" id="{zid}" x="{x}" y="{y}" width="{w}" height="{h}" rx="8"/>')
    for s in plan["services"]:
        parts.append(service(*s))
    if plan["entrance"]:
        x, y, w = plan["entrance"]
        parts.append(f'<g class="entrance" data-kind="entrance"><rect x="{x}" y="{y - 4}" width="{w}" height="12" rx="3"/>'
                     f'<path d="M{x + w / 2} {y - 22}v14m-6 -6l6 6 6 -6" fill="none" stroke-width="2.2" '
                     f'stroke-linecap="round" stroke-linejoin="round"/></g>')
    parts.append("</svg>")
    return "\n".join(parts) + "\n"


if __name__ == "__main__":
    for n, plan in FLOORS.items():
        path = ROOT / "static" / "floors" / f"floor-{n}.svg"
        path.write_text(floor_svg(n, plan), encoding="utf-8")
        print(path.relative_to(ROOT), len(plan["zones"]), "zones")
