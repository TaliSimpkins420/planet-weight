"""
Planet illustrations and HTML card builders.

The planet pictures are ORIGINAL vector drawings made from simple SVG shapes
(circles, ellipses, gradients) by the code below. They are stylised artwork,
not photographs, so there are no image files to download or licence. Every
card and fact panel links to NASA's page for that world, where real spacecraft
images can be viewed.

How a drawing is built
----------------------
1. A base circle filled with a radial gradient (the planet's colours).
2. Surface features (bands, craters, continents...) clipped to that circle.
3. A dark "terminator" gradient on top so the planet looks lit from the upper left.
4. Optional rings, drawn half behind and half in front of the planet.
"""

from __future__ import annotations

import html

from .calculations import Result

# ---------------------------------------------------------------------------
# SVG helpers
# ---------------------------------------------------------------------------

def _base(uid: str, c1: str, c2: str, c3: str, cx=60, cy=60, r=44) -> str:
    """Gradient definitions + base disc. `uid` keeps element ids unique."""
    return f"""
<defs>
  <radialGradient id="{uid}-g" cx="38%" cy="35%" r="70%">
    <stop offset="0%" stop-color="{c1}"/>
    <stop offset="55%" stop-color="{c2}"/>
    <stop offset="100%" stop-color="{c3}"/>
  </radialGradient>
  <radialGradient id="{uid}-shade" cx="30%" cy="28%" r="85%">
    <stop offset="45%" stop-color="#000" stop-opacity="0"/>
    <stop offset="100%" stop-color="#000" stop-opacity="0.65"/>
  </radialGradient>
  <radialGradient id="{uid}-glow" cx="50%" cy="50%" r="50%">
    <stop offset="70%" stop-color="{c2}" stop-opacity="0.35"/>
    <stop offset="100%" stop-color="{c2}" stop-opacity="0"/>
  </radialGradient>
  <clipPath id="{uid}-clip"><circle cx="{cx}" cy="{cy}" r="{r}"/></clipPath>
</defs>
<circle cx="{cx}" cy="{cy}" r="{r + 9}" fill="url(#{uid}-glow)"/>
<circle cx="{cx}" cy="{cy}" r="{r}" fill="url(#{uid}-g)"/>
"""


def _shade(uid: str, cx=60, cy=60, r=44) -> str:
    return f'<circle cx="{cx}" cy="{cy}" r="{r}" fill="url(#{uid}-shade)"/>'


def _features(uid: str, inner: str) -> str:
    return f'<g clip-path="url(#{uid}-clip)">{inner}</g>'


def _svg(inner: str, label: str) -> str:
    return (f'<svg viewBox="0 0 120 120" role="img" aria-label="Illustration of {label}" '
            f'xmlns="http://www.w3.org/2000/svg">{inner}</svg>')


# ---------------------------------------------------------------------------
# One drawing per world
# ---------------------------------------------------------------------------

def planet_img(key: str, alt: str = "") -> str:
    """An <img> tag pointing at the pre-rendered PNG of a drawing.

    Streamlit strips raw <svg> markup (and data-URI images) from HTML for
    security, so each drawing is rendered once to static/planets/<key>.png
    by scripts/render_planet_images.py. Streamlit serves the static/ folder
    at the URL path app/static/ because enableStaticServing is on in
    .streamlit/config.toml.
    """
    return (f'<img src="app/static/planets/{key}.png" '
            f'alt="{html.escape(alt or "Illustration of " + key.title())}" loading="lazy"/>')


def planet_svg(key: str, uid_suffix: str = "") -> str:
    """Return an SVG string for the given body key (see data.BODIES)."""
    uid = f"{key}{uid_suffix}"
    draw = _DRAWINGS.get(key)
    if draw is None:
        raise KeyError(f"No drawing for '{key}'")
    return draw(uid)


def _mercury(u):
    craters = "".join(
        f'<circle cx="{x}" cy="{y}" r="{r}" fill="#6f6a63" opacity="0.55"/>'
        f'<circle cx="{x - r * .25}" cy="{y - r * .25}" r="{r * .7}" fill="#a39d94" opacity="0.5"/>'
        for x, y, r in [(42, 45, 6), (70, 38, 4), (78, 70, 7), (50, 78, 5), (62, 58, 3), (35, 66, 3)]
    )
    return _svg(_base(u, "#d9d4cc", "#9c968d", "#5b5650") + _features(u, craters) + _shade(u), "Mercury")


def _venus(u):
    swirls = "".join(
        f'<ellipse cx="{x}" cy="{y}" rx="{rx}" ry="{ry}" fill="{c}" opacity="0.45" transform="rotate({a} {x} {y})"/>'
        for x, y, rx, ry, a, c in [(50, 40, 40, 7, -12, "#fff3cf"), (66, 62, 44, 8, -8, "#c98f3e"),
                                   (55, 82, 38, 6, -15, "#f7dc9e")]
    )
    return _svg(_base(u, "#fbe7b5", "#e2b866", "#9a6a2c") + _features(u, swirls) + _shade(u), "Venus")


def _earth(u):
    land = """
<path d="M30 40 q8 -10 20 -6 q6 8 -2 14 q-8 4 -6 14 q-6 6 -12 -2 q-6 -10 0 -20z" fill="#3f9b4b"/>
<path d="M62 30 q14 -4 22 6 q4 8 -4 12 q-10 0 -14 8 q-6 -2 -6 -10 q-2 -10 2 -16z" fill="#5aa84f"/>
<path d="M66 64 q10 -2 14 8 q2 12 -8 18 q-8 -2 -8 -12 q-2 -8 2 -14z" fill="#8a7a46"/>
<path d="M20 58 q30 -6 80 4" stroke="#fff" stroke-width="3" fill="none" opacity="0.55" stroke-linecap="round"/>
<path d="M28 84 q24 -6 60 0" stroke="#fff" stroke-width="2.5" fill="none" opacity="0.5" stroke-linecap="round"/>
<ellipse cx="60" cy="18" rx="30" ry="6" fill="#f4f8ff" opacity="0.9"/>
"""
    return _svg(_base(u, "#7fc3ff", "#2f74c8", "#123a78") + _features(u, land) + _shade(u), "Earth")


def _moon(u):
    maria = "".join(
        f'<ellipse cx="{x}" cy="{y}" rx="{rx}" ry="{ry}" fill="#7d838c" opacity="0.6"/>'
        for x, y, rx, ry in [(46, 44, 12, 9), (68, 40, 8, 7), (60, 62, 10, 7), (40, 66, 6, 5)]
    )
    craters = "".join(
        f'<circle cx="{x}" cy="{y}" r="{r}" fill="none" stroke="#f3f5f8" stroke-width="1.2" opacity="0.6"/>'
        for x, y, r in [(78, 70, 5), (55, 84, 4), (82, 50, 3), (30, 50, 3)]
    )
    return _svg(_base(u, "#f1f3f6", "#b9bec6", "#6d727a") + _features(u, maria + craters) + _shade(u), "the Moon")


def _mars(u):
    feats = """
<ellipse cx="60" cy="19" rx="22" ry="6" fill="#fff6ee" opacity="0.95"/>
<path d="M28 52 q16 -8 30 0 q14 8 34 -2" stroke="#8c2f17" stroke-width="5" fill="none" opacity="0.55"/>
<ellipse cx="44" cy="70" rx="12" ry="6" fill="#9a3a1d" opacity="0.5"/>
<ellipse cx="76" cy="76" rx="9" ry="5" fill="#9a3a1d" opacity="0.45"/>
<circle cx="38" cy="40" r="3" fill="#f0a27f" opacity="0.8"/>
"""
    return _svg(_base(u, "#f5a173", "#d2582e", "#7a2410") + _features(u, feats) + _shade(u), "Mars")


def _jupiter(u):
    colors = ["#f3e2c6", "#c88a55", "#efd6b0", "#a8673a", "#f4e5cc", "#c58f5f", "#e9cfa7", "#9c5e34", "#f0dcbc"]
    bands = "".join(
        f'<rect x="10" y="{14 + i * 10.5}" width="100" height="10.5" fill="{c}"/>'
        for i, c in enumerate(colors)
    )
    spot = '<ellipse cx="74" cy="72" rx="10" ry="6" fill="#c0482a"/><ellipse cx="74" cy="72" rx="6" ry="3.5" fill="#d9704f"/>'
    return _svg(_base(u, "#f3e2c6", "#d4a271", "#7a4b28") + _features(u, bands + spot) + _shade(u), "Jupiter")


def _ringed(u, label, base_colors, band_colors, ring_color, tilt, r=34):
    """Planet with rings: back half of rings, planet, then front half."""
    bands = "".join(
        f'<rect x="10" y="{26 + i * 9}" width="100" height="9" fill="{c}"/>'
        for i, c in enumerate(band_colors)
    )
    ring = (
        f'<ellipse cx="60" cy="60" rx="56" ry="14" fill="none" stroke="{ring_color}" stroke-width="6" opacity="0.85"/>'
        f'<ellipse cx="60" cy="60" rx="47" ry="11" fill="none" stroke="{ring_color}" stroke-width="2.5" opacity="0.6"/>'
    )
    # Front half of the ring = the lower half of the ellipse (y > 60) in ring coordinates.
    front = f"""
<defs><clipPath id="{u}-front"><rect x="0" y="60" width="120" height="60"/></clipPath></defs>
<g transform="rotate({tilt} 60 60)"><g clip-path="url(#{u}-front)">{ring}</g></g>"""
    back = f'<g transform="rotate({tilt} 60 60)">{ring}</g>'
    body = _base(u, *base_colors, r=r) + _features(u, bands) + _shade(u, r=r)
    return _svg(back + body + front, label)


def _saturn(u):
    return _ringed(u, "Saturn", ("#fbefc8", "#e2c27f", "#8c6a33"),
                   ["#f6e6b8", "#e0c287", "#f3dfa9", "#d2b06f", "#efd9a0", "#c9a466", "#ead39a", "#bf9b5c"],
                   "#e9d9a8", -18)


def _uranus(u):
    return _ringed(u, "Uranus", ("#d6f6f8", "#8fd3dd", "#3f8a96"),
                   ["#c4eef2", "#b5e7ec", "#a8e1e8", "#9fdbe3", "#97d6df", "#90d1db", "#89ccd7", "#82c7d3"],
                   "#cfeff3", 82)


def _neptune(u):
    bands = "".join(
        f'<ellipse cx="60" cy="{y}" rx="60" ry="3" fill="{c}" opacity="0.45"/>'
        for y, c in [(34, "#9fb6ff"), (50, "#2a47b5"), (64, "#8aa4ff"), (84, "#25409f")]
    )
    spot = '<ellipse cx="48" cy="58" rx="8" ry="5" fill="#1a2b78" opacity="0.85"/><ellipse cx="52" cy="52" rx="7" ry="1.6" fill="#e6ecff" opacity="0.8"/>'
    return _svg(_base(u, "#8fb0ff", "#3f63d8", "#16286e") + _features(u, bands + spot) + _shade(u), "Neptune")


def _pluto(u):
    feats = """
<path d="M66 54 c4 -8 16 -8 16 2 c0 10 -12 16 -16 24 c-4 -8 -16 -14 -16 -24 c0 -10 12 -10 16 -2z" fill="#f4e7d8" opacity="0.92"/>
<ellipse cx="38" cy="70" rx="14" ry="8" fill="#6b4a36" opacity="0.65"/>
<ellipse cx="40" cy="40" rx="8" ry="5" fill="#a27d63" opacity="0.6"/>
"""
    return _svg(_base(u, "#ecd3bd", "#b48d70", "#5f4333") + _features(u, feats) + _shade(u), "Pluto")


_DRAWINGS = {
    "mercury": _mercury, "venus": _venus, "earth": _earth, "moon": _moon, "mars": _mars,
    "jupiter": _jupiter, "saturn": _saturn, "uranus": _uranus, "neptune": _neptune, "pluto": _pluto,
}


# ---------------------------------------------------------------------------
# HTML builders
# ---------------------------------------------------------------------------

def results_grid_html(results: list[Result], unit: str) -> str:
    """Responsive grid of result cards (one per world)."""
    max_w = max(r.weight for r in results) or 1
    cards = []
    for i, r in enumerate(results):
        b = r.body
        pct = max(2.0, 100 * r.weight / max_w)
        surface_note = (
            "Solid surface" if b.solid_surface else "No solid surface · 1-bar cloud level"
        )
        cards.append(f"""
<article class="pcard" style="--accent:{b.color}; animation-delay:{i * 60}ms">
  <div class="pcard-art">{planet_img(b.key, 'Illustration of ' + b.name)}</div>
  <div class="pcard-kind">{html.escape(b.kind)}</div>
  <h3 class="pcard-name">{html.escape(b.name)}</h3>
  <div class="pcard-weight">{r.weight:,.2f}<span>{unit}</span></div>
  <div class="pcard-bar"><div style="width:{pct:.1f}%"></div></div>
  <div class="pcard-stats">
    <div class="stat"><span class="dt">Gravity</span><span class="dd">{b.gravity:.1f} m/s²</span></div>
    <div class="stat"><span class="dt">vs Earth</span><span class="dd">×{r.multiplier:.3f}</span></div>
    <div class="stat"><span class="dt">Force</span><span class="dd">{r.newtons:,.2f} N</span></div>
  </div>
  <div class="pcard-note">{surface_note}</div>
  <a class="pcard-link" href="{b.nasa_page}" target="_blank" rel="noopener">NASA page ↗</a>
</article>""")
    return f'<section class="pgrid">{"".join(cards)}</section>'


def hero_html() -> str:
    """Top-of-page banner with a small animated orbit."""
    return f"""
<header class="hero">
  <div class="hero-text">
    <div class="eyebrow">ASTR 161 · Towson University</div>
    <h1>How Much Would You Weigh<br/><span>on Other Planets?</span></h1>
    <p>Enter your weight once and see what a scale would read on all eight planets,
       Earth's Moon, and Pluto. Every number comes from NASA's planetary gravity data.</p>
    <div class="byline">Developed by <strong>Tali Simpkins</strong> · Computer Science major, Mathematics minor</div>
  </div>
  <div class="hero-art" aria-hidden="true">
    <div class="orbit orbit-1"><div class="moonlet">{planet_img('mars')}</div></div>
    <div class="orbit orbit-2"><div class="moonlet small">{planet_img('moon')}</div></div>
    <div class="hero-planet">{planet_img('saturn')}</div>
  </div>
</header>"""


def art_html(key: str, suffix: str, size: int = 120) -> str:
    """A single planet illustration at a fixed size (used in the facts tab)."""
    return f'<div class="fact-art" style="width:{size}px;height:{size}px">{planet_img(key)}</div>'
