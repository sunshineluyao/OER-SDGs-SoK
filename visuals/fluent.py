"""Build editable, palette-matched illustrations from Microsoft's original vector paths."""
import json
import math
from pathlib import Path
from xml.etree import ElementTree as ET

from scene import DARK_TEAL, INK, WHITE, add_geometry, blend, el

HERE = Path(__file__).resolve().parent
NAMESPACE = "{http://www.w3.org/2000/svg}"

def sample(source):
    from svgpathtools import parse_path
    document = ET.parse(source).getroot()
    _, _, width, height = map(float, document.get("viewBox").split())
    layers = []
    for path in document.findall(NAMESPACE + "path"):
        rings = []
        for contour in parse_path(path.attrib["d"]).continuous_subpaths():
            points = []
            for segment in contour:
                steps = 1 if type(segment).__name__ == "Line" else max(3, math.ceil(segment.length() / 0.8))
                for i in range(steps):
                    p = segment.point(i / steps)
                    points.append([round(p.real * 100 / width, 3), round(p.imag * 100 / height, 3)])
            if len(points) > 2:
                rings.append(points)
        layers.append({"fill": path.get("fill", "#000000"), "rings": rings})
    return layers

def miniature(scene, slug, x, y, size, accent):
    layers = json.loads((HERE / "fluent-vectors" / (slug + ".json")).read_text())
    group = el(scene.svg, "g", **{"aria-label": slug.replace("-", " "), "data-artwork": "Fluent Emoji " + slug})
    parent = scene.cell("group;", key="Fluent Emoji " + slug)
    add_geometry(parent, x, y, size, size)
    def face(rings, shade, depth=0):
        # Both the SVG and the movable diagrams.net group use the same local coordinates.
        contours = [[[p[0] * .92 + 1 + depth, p[1] * .92 + 1 + depth] for p in r] for r in rings]
        scene.faces(contours, shade, parent=parent.get("id"), loc=(x, y, size, size), group=group)
    for layer in layers:
        face(layer["rings"], blend(INK, accent, .32), 4)
    for layer in layers:
        rgb = {"white": "ffffff", "black": "000000"}.get(layer["fill"].lower(), layer["fill"].lstrip("#"))
        if len(rgb)==3:
            rgb = "".join(k*2 for k in rgb)
        luminance = sum(weight*int(rgb[i:i+2],16)/255 for i,weight in [(0,.2126),(2,.7152),(4,.0722)])
        shade = blend(INK, accent, min(1, .12 + luminance*1.55)) if luminance <= .55 else blend(accent, WHITE, (luminance-.55)*1.75)
        face(layer["rings"],shade)

if __name__ == "__main__":
    directory = HERE / "fluent-vectors"
    directory.mkdir(exist_ok=True)
    for source in sorted((HERE / "fluent-originals").glob("*.svg")):
        (directory / (source.stem + ".json")).write_text(json.dumps(sample(source),separators=(",",":"))+"\n")
