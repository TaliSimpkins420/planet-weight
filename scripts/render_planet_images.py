"""
Regenerate the planet PNGs in static/planets/ from the SVG drawings in
planet_weight/visuals.py.

You only need this if you change a drawing. Requires:
    pip install cairosvg
Run from the project root:
    python scripts/render_planet_images.py
"""
from pathlib import Path
import sys

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))

import cairosvg  # noqa: E402

from planet_weight.data import BODIES  # noqa: E402
from planet_weight.visuals import planet_svg  # noqa: E402

OUT = Path(__file__).resolve().parents[1] / "static" / "planets"
OUT.mkdir(parents=True, exist_ok=True)

for body in BODIES:
    target = OUT / f"{body.key}.png"
    cairosvg.svg2png(bytestring=planet_svg(body.key).encode(), write_to=str(target),
                     output_width=360, output_height=360)
    print("wrote", target)
