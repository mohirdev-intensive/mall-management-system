"""Reads a floor plan SVG (static/floors/floor-N.svg) and finds its shop zones.

The files are ours (made by stores/fixtures/make_floors.py), so they are inlined into the page as they are;
only the zone geometry is parsed, to put store names and links on top of the right zones.
"""
from dataclasses import dataclass
from functools import lru_cache
from pathlib import Path
from xml.etree import ElementTree

from django.conf import settings

SVG_NS = "{http://www.w3.org/2000/svg}"


@dataclass(frozen=True)
class Zone:
    id: str
    x: float
    y: float
    w: float
    h: float

    @property
    def cx(self):
        return self.x + self.w / 2

    @property
    def cy(self):
        return self.y + self.h / 2


@dataclass(frozen=True)
class FloorPlan:
    markup: str            # the whole <svg>…</svg>
    view_box: str
    zones: dict            # zone id -> Zone
    landmarks: dict        # kind ("entrance", "esc", "wc") -> Zone: what helps people find their way


def plan_path(svg_name: str) -> Path:
    return Path(settings.BASE_DIR) / "static" / svg_name


@lru_cache(maxsize=8)
def load(svg_name: str) -> FloorPlan:
    """Parsed once per process: the plan only changes with a deploy."""
    markup = plan_path(svg_name).read_text(encoding="utf-8")
    root = ElementTree.fromstring(markup)
    zones = {}
    for rect in root.iter(f"{SVG_NS}rect"):
        if "zone" in rect.get("class", "").split():
            z = Zone(rect.get("id"), *(float(rect.get(k)) for k in ("x", "y", "width", "height")))
            zones[z.id] = z
    landmarks = {}
    for group in root.iter(f"{SVG_NS}g"):
        kind, rect = group.get("data-kind"), group.find(f"{SVG_NS}rect")
        if kind and rect is not None:
            landmarks[kind] = Zone(kind, *(float(rect.get(k)) for k in ("x", "y", "width", "height")))
    return FloorPlan(markup, root.get("viewBox"), zones, landmarks)
