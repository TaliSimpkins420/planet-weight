"""
How Much Would You Weigh on Other Planets?
ASTR 161, Towson University. Developed by Tali Simpkins.

Run locally with:   streamlit run app.py

Page structure (each section is a tab):
  1. Home              project introduction
  2. Calculator        weight input + one card per world
  3. Comparison Chart  bar chart of all results
  4. Planet Facts      educational panel for every world
  5. Science & Math    gravity, mass vs. weight, the equations
  6. About             the developer and how the code is organised
  7. References        NASA sources with clickable links
"""

from pathlib import Path

import altair as alt
import pandas as pd
import streamlit as st

from planet_weight import content
from planet_weight.calculations import (
    LB_TO_KG,
    WeightInputError,
    calculate_all,
    predicted_gravity_ratio,
    round2,
    validate_weight,
)
from planet_weight.data import (
    BODIES,
    BODY_BY_KEY,
    EARTH_GRAVITY,
    FACTSHEET_METRIC,
    FACTSHEET_NOTES,
    FACTSHEET_RATIO,
)
from planet_weight.visuals import art_html, hero_html, results_grid_html

# ---------------------------------------------------------------------------
# Page setup
# ---------------------------------------------------------------------------
st.set_page_config(
    page_title="How Much Would You Weigh on Other Planets?",
    page_icon="\U0001FA90",
    layout="wide",
    initial_sidebar_state="collapsed",
)

CSS_PATH = Path(__file__).parent / "assets" / "style.css"
st.markdown(f"<style>{CSS_PATH.read_text()}</style>", unsafe_allow_html=True)

UNIT_LABELS = {"lb": "Pounds (lb)", "kg": "Kilograms (kg)"}

# Session state holds the user's input so every tab can see it.
st.session_state.setdefault("weight", 150.0)
st.session_state.setdefault("unit", "lb")
st.session_state.setdefault("prev_unit", "lb")


def convert_on_unit_change() -> None:
    """When the user flips lb <-> kg, convert the number they already typed."""
    old, new = st.session_state.prev_unit, st.session_state.unit
    if old != new and st.session_state.weight is not None:
        w = st.session_state.weight
        w = w * LB_TO_KG if (old, new) == ("lb", "kg") else w / LB_TO_KG
        st.session_state.weight = round2(w)
    st.session_state.prev_unit = new


# ---------------------------------------------------------------------------
# Hero banner
# ---------------------------------------------------------------------------
st.html(hero_html())

tabs = st.tabs([
    "\U0001F3E0 Home",
    "\U0001F9EE Calculator",
    "\U0001F4CA Comparison Chart",
    "\U0001FA90 Planet Facts",
    "\U0001F52C Science & Math",
    "\U0001F469\u200D\U0001F4BB About",
    "\U0001F4DA References",
])

# ---------------------------------------------------------------------------
# 1. Home
# ---------------------------------------------------------------------------
with tabs[0]:
    left, right = st.columns([1.4, 1], gap="large")
    with left:
        st.subheader("Project introduction")
        st.markdown(content.HOME_INTRO)
        st.subheader("How to use it")
        st.markdown(content.HOME_HOW_TO)
    with right:
        with st.container(border=True):
            st.markdown("#### The one equation behind it all")
            st.latex(r"W_{\text{planet}} = W_{\text{Earth}} \times \frac{g_{\text{planet}}}{g_{\text{Earth}}}")
            st.markdown(
                "**Example:** a person who weighs **180 lb** on Earth would weigh about "
                f"**{round2(180 * BODY_BY_KEY['mars'].gravity / EARTH_GRAVITY):.2f} lb** on Mars:"
            )
            st.latex(r"180 \times \frac{3.7}{9.8} = 67.96\ \text{lb} \approx 68\ \text{lb}")
        jup, plu = BODY_BY_KEY["jupiter"], BODY_BY_KEY["pluto"]
        st.html(
            '<div class="fact-stats">'
            f'<div><span>Worlds</span><b>{len(BODIES)}</b><em>8 planets + Moon + Pluto</em></div>'
            f'<div><span>Strongest</span><b>Jupiter</b><em>{jup.gravity:.1f} m/s²</em></div>'
            f'<div><span>Weakest</span><b>Pluto</b><em>{plu.gravity:.1f} m/s²</em></div>'
            '</div>'
        )

# ---------------------------------------------------------------------------
# 2. Calculator
# ---------------------------------------------------------------------------
results = None
with tabs[1]:
    st.subheader("Interactive planetary weight calculator")
    with st.container(border=True):
        col_in, col_unit, col_tip = st.columns([1.2, 1, 1.6], gap="large")
        with col_unit:
            st.radio(
                "Unit",
                options=list(UNIT_LABELS),
                format_func=UNIT_LABELS.get,
                key="unit",
                horizontal=True,
                on_change=convert_on_unit_change,
            )
        unit = st.session_state.unit
        with col_in:
            st.number_input(
                f"Your weight on Earth ({unit})",
                min_value=0.0,          # the widget itself blocks negative numbers
                step=1.0,
                format="%.2f",
                key="weight",
                help="Enter the number your bathroom scale shows on Earth.",
            )
        with col_tip:
            st.caption(
                "Switching units converts your number automatically "
                "(1 lb = 0.45359237 kg exactly). Results are rounded to two decimal places."
            )

    # Validate before calculating anything.
    try:
        earth_weight = validate_weight(st.session_state.weight, unit)
    except WeightInputError as err:
        st.error(f"⚠️ {err}")
    else:
        results = calculate_all(earth_weight, unit)
        heaviest = max(results, key=lambda r: r.weight)
        lightest = min(results, key=lambda r: r.weight)
        mass_kg = earth_weight * LB_TO_KG if unit == "lb" else earth_weight

        m1, m2, m3 = st.columns(3)
        m1.metric("Your mass (same everywhere)", f"{mass_kg:,.2f} kg")
        m2.metric(f"Heaviest: {heaviest.body.name}", f"{heaviest.weight:,.2f} {unit}")
        m3.metric(f"Lightest: {lightest.body.name}", f"{lightest.weight:,.2f} {unit}")

        st.html(results_grid_html(results, unit))

        # Show the full calculation for any world the user picks.
        with st.expander("\U0001F9EE Show me the math for one world", expanded=False):
            pick = st.selectbox(
                "World",
                options=[r.body.key for r in results],
                format_func=lambda k: BODY_BY_KEY[k].name,
                index=4,  # Mars
            )
            r = next(x for x in results if x.body.key == pick)
            g = r.body.gravity
            st.latex(
                rf"W_{{\text{{{r.body.name}}}}} = {earth_weight:g} \times "
                rf"\frac{{{g:g}\ \text{{m/s}}^2}}{{{EARTH_GRAVITY:g}\ \text{{m/s}}^2}}"
                rf" = {earth_weight:g} \times {r.multiplier:.4f} = {r.weight:,.2f}\ \text{{{unit}}}"
            )
            st.latex(
                rf"F = m g = {mass_kg:.2f}\ \text{{kg}} \times {g:g}\ \text{{m/s}}^2 = {r.newtons:,.2f}\ \text{{N}}"
            )
            if not r.body.solid_surface:
                st.info(
                    f"{r.body.name} has no solid surface. This value uses NASA's gravity "
                    "at the 1-bar pressure level in its atmosphere."
                )

        st.caption(
            "ℹ️ Jupiter, Saturn, Uranus and Neptune have no solid surface: their values "
            "use gravity at the 1-bar atmospheric pressure level, as reported by NASA."
        )

# ---------------------------------------------------------------------------
# 3. Comparison chart
# ---------------------------------------------------------------------------
with tabs[2]:
    st.subheader("Planetary weight comparison")
    if results is None:
        st.warning("Enter a valid weight in the Calculator tab to see the chart.")
    else:
        order = st.radio(
            "Order bars by", ["Distance from the Sun", "Weight (heaviest first)"],
            horizontal=True, key="chart_order",
        )
        df = pd.DataFrame({
            "World": [r.body.name for r in results],
            "Weight": [r.weight for r in results],
            "Gravity (m/s²)": [r.body.gravity for r in results],
            "× Earth": [round(r.multiplier, 3) for r in results],
            "Force (N)": [r.newtons for r in results],
            "Type": [r.body.kind for r in results],
            "color": [r.body.color for r in results],
        })
        sort = list(df["World"]) if order.startswith("Distance") else "-x"

        base = alt.Chart(df).encode(
            y=alt.Y("World:N", sort=sort, title=None,
                    axis=alt.Axis(labelFontSize=13, labelColor="#e8ecff")),
            x=alt.X("Weight:Q", title=f"Weight ({unit})",
                    axis=alt.Axis(labelColor="#9aa3c7", titleColor="#9aa3c7", gridColor="#ffffff14")),
        )
        bars = base.mark_bar(cornerRadiusEnd=6, height=22).encode(
            color=alt.Color("color:N", scale=None, legend=None),
            tooltip=["World", alt.Tooltip("Weight:Q", format=",.2f", title=f"Weight ({unit})"),
                     "Gravity (m/s²)", "× Earth", alt.Tooltip("Force (N):Q", format=",.2f"), "Type"],
        )
        labels = base.mark_text(align="left", dx=6, color="#e8ecff", fontSize=12).encode(
            text=alt.Text("Weight:Q", format=",.2f")
        )
        earth_rule = alt.Chart(pd.DataFrame({"x": [earth_weight]})).mark_rule(
            color="#4FA3E0", strokeDash=[5, 4], strokeWidth=1.5
        ).encode(x="x:Q")
        chart = (
            (bars + labels + earth_rule)
            .properties(height=440)
            .configure_view(strokeWidth=0)
            .configure(background="transparent")
        )
        st.altair_chart(chart, use_container_width=True)
        st.caption("Dashed blue line = your Earth weight. Hover over a bar for details.")

        with st.expander("View the data table"):
            st.dataframe(df.drop(columns="color"), hide_index=True, use_container_width=True)
            st.download_button(
                "Download results (CSV)",
                df.drop(columns="color").to_csv(index=False).encode(),
                file_name="planetary_weights.csv",
                mime="text/csv",
            )

# ---------------------------------------------------------------------------
# 4. Planet facts
# ---------------------------------------------------------------------------
with tabs[3]:
    st.subheader("Planetary facts and information")
    st.caption("Data: NASA NSSDCA Planetary Fact Sheet. Illustrations are original artwork, "
               "and each NASA link leads to real spacecraft imagery.")
    for i in range(0, len(BODIES), 2):
        cols = st.columns(2, gap="medium")
        for col, b in zip(cols, BODIES[i:i + 2]):
            with col, st.container(border=True):
                art_col, text_col = st.columns([1, 2.4])
                with art_col:
                    st.html(art_html(b.key, "-fact", 110))
                with text_col:
                    st.markdown(f"### {b.name}")
                    st.caption(b.kind)
                    st.markdown(b.summary)
                st.html(
                    '<div class="fact-stats">'
                    f'<div><span>Gravity</span><b>{b.gravity:.1f} m/s²</b><em>{b.gravity_ratio:g} × Earth</em></div>'
                    f'<div><span>Mass</span><b>{b.mass_ratio:g}</b><em>× Earth</em></div>'
                    f'<div><span>Diameter</span><b>{b.diameter_ratio:g}</b><em>× Earth</em></div>'
                    '</div>'
                )
                st.markdown(f"**Why you'd weigh {'more' if b.gravity > EARTH_GRAVITY else 'less' if b.gravity < EARTH_GRAVITY else 'the same'}:** {b.why}")
                st.markdown(f"**\U0001F31F Did you know?** {b.fact} [source]({b.fact_source})")
                st.markdown(
                    f"<small>Diameter {b.diameter_km:,.0f} km · Density {b.density:,} kg/m³ · "
                    f"Day {b.day_hours:,.1f} h · Moons {b.moons} · Mean temp {b.mean_temp_c} °C<br>"
                    f"<a href='{b.nasa_page}' target='_blank'>NASA overview & images</a> · "
                    f"<a href='{b.factsheet}' target='_blank'>NASA fact sheet</a></small>",
                    unsafe_allow_html=True,
                )

# ---------------------------------------------------------------------------
# 5. Science & math
# ---------------------------------------------------------------------------
with tabs[4]:
    st.subheader("The science and mathematics")

    a, b_ = st.columns(2, gap="large")
    with a:
        st.markdown("#### 1. What is gravity?")
        st.markdown(content.GRAVITY)
        st.latex(r"F = \frac{G\,M\,m}{r^2}")
        st.caption("G = gravitational constant, M = planet mass, m = your mass, r = distance between centres.")
    with b_:
        st.markdown("#### 2. Gravitational acceleration")
        st.markdown(content.ACCELERATION)
        st.latex(r"g = \frac{F}{m} = \frac{G\,M}{R^2}")

    st.markdown("#### 3. Mass versus weight")
    st.markdown(content.MASS_VS_WEIGHT)

    st.markdown("#### 4. Deriving the calculator's formula")
    st.markdown("Your mass *m* is identical on every world, so write your weight on each one and divide:")
    st.latex(r"\frac{W_{\text{planet}}}{W_{\text{Earth}}} = \frac{m\,g_{\text{planet}}}{m\,g_{\text{Earth}}}"
             r" = \frac{g_{\text{planet}}}{g_{\text{Earth}}}"
             r"\quad\Longrightarrow\quad "
             r"W_{\text{planet}} = W_{\text{Earth}}\times\frac{g_{\text{planet}}}{g_{\text{Earth}}}")
    st.markdown(
        "Because *m* cancels, the formula works the same whether the input is in pounds or kilograms. "
        "**Worked example (Mars, 180 lb):**"
    )
    st.latex(r"180 \times \frac{3.7}{9.8} = 180 \times 0.37755\ldots = 67.959\ldots \;\to\; 67.96\ \text{lb}")

    st.markdown("#### 5. Why does each planet have the gravity it does?")
    st.markdown(
        "Dividing the planet's *g* by Earth's cancels *G*, so a planet's gravity relative to Earth "
        "can be predicted from just its **mass ratio** and **diameter ratio**:"
    )
    st.latex(r"\frac{g}{g_\oplus} = \frac{M/M_\oplus}{(D/D_\oplus)^2}")
    rows = []
    for body in BODIES:
        pred = predicted_gravity_ratio(body.mass_ratio, body.diameter_ratio)
        rows.append({
            "World": body.name,
            "Mass (× Earth)": body.mass_ratio,
            "Diameter (× Earth)": body.diameter_ratio,
            "Predicted g (× Earth)": round(pred, 3),
            "NASA measured g (× Earth)": body.gravity_ratio,
        })
    st.dataframe(pd.DataFrame(rows), hide_index=True, use_container_width=True)
    st.caption(
        "The prediction matches NASA's values closely for the rocky worlds. For the fast-spinning giants "
        "(especially Saturn) NASA's equatorial values are lower, because rotation flings you outward and "
        "flattens the planet. Mass and diameter ratios: NASA NSSDCA Earth-ratio table."
    )

    st.markdown("#### 6. What about planets with no surface?")
    st.markdown(content.GAS_GIANTS)

    st.markdown("#### 7. Connections to introductory astronomy")
    st.markdown(content.ASTRONOMY_CONNECTIONS)

    st.info(content.PRECISION_NOTE)

# ---------------------------------------------------------------------------
# 6. About the developer
# ---------------------------------------------------------------------------
with tabs[5]:
    st.subheader("About the developer")
    with st.container(border=True):
        c1, c2 = st.columns([1, 4])
        with c1:
            st.html(art_html("earth", "-about", 110))
        with c2:
            st.markdown(content.ABOUT_DEVELOPER)
            st.markdown("**Course:** ASTR 161 · **Major:** Computer Science · **Minor:** Mathematics")
    st.markdown(content.ABOUT_PROJECT)

# ---------------------------------------------------------------------------
# 7. References
# ---------------------------------------------------------------------------
with tabs[6]:
    st.subheader("References and scientific sources")
    st.markdown(f"""
**Planetary data (gravity, mass, diameter, density, day length, moons, temperature)**

1. Williams, D. R. *Planetary Fact Sheet: Metric.* NASA Goddard Space Flight Center, NSSDCA. [{FACTSHEET_METRIC}]({FACTSHEET_METRIC}). Source of every gravity value used in the calculator.
2. Williams, D. R. *Planetary Fact Sheet: Ratio to Earth Values.* NASA NSSDCA. [{FACTSHEET_RATIO}]({FACTSHEET_RATIO}). Mass, diameter, and gravity ratios.
3. Williams, D. R. *Planetary Fact Sheet Notes.* NASA NSSDCA. [{FACTSHEET_NOTES}]({FACTSHEET_NOTES}). Definition of gravity: equatorial, including rotation, and at the 1-bar level for gas giants.
4. Williams, D. R. *Earth Fact Sheet.* NASA NSSDCA. [https://nssdc.gsfc.nasa.gov/planetary/factsheet/earthfact.html](https://nssdc.gsfc.nasa.gov/planetary/factsheet/earthfact.html). Standard gravity of 9.80665 m/s² (CODATA 2018).
5. Individual NASA NSSDCA fact sheets for each world (linked on every panel in **Planet Facts**).

**Scientific explanations**

6. NASA Glenn Research Center. *Weight and Mass.* [https://www.grc.nasa.gov/WWW/K-12/Enginesim/weight_and_mass.htm](https://www.grc.nasa.gov/WWW/K-12/Enginesim/weight_and_mass.htm). W = m × g.
7. NASA. *Mass vs. Weight: Introduction* (educator guide). [https://www.nasa.gov/pdf/591747main_MVW_Intro.pdf](https://www.nasa.gov/pdf/591747main_MVW_Intro.pdf).
8. NASA Science. *Uranus Facts.* [https://science.nasa.gov/uranus/facts/](https://science.nasa.gov/uranus/facts/). Axial tilt of 97.77°.
9. NASA Science. *Neptune Facts.* [https://science.nasa.gov/neptune/facts/](https://science.nasa.gov/neptune/facts/). Wind speeds above 2,000 km/h.
10. NASA Science. *Pluto Facts.* [https://science.nasa.gov/dwarf-planets/pluto/facts/](https://science.nasa.gov/dwarf-planets/pluto/facts/). IAU reclassification in 2006 and the New Horizons flyby in 2015.

**Images**

11. All planet illustrations in this app are **original vector artwork drawn by the app's code**
    (`planet_weight/visuals.py`). They are stylised and are not photographs. For real spacecraft
    imagery, see each world's NASA Science page:
    {" · ".join(f"[{b.name}]({b.nasa_page})" for b in BODIES)}.

**Software**

12. Streamlit (web framework): [https://streamlit.io](https://streamlit.io) · Altair (charts): [https://altair-viz.github.io](https://altair-viz.github.io) · pandas: [https://pandas.pydata.org](https://pandas.pydata.org)

*Unit conversion: 1 lb = 0.45359237 kg exactly, by the 1959 international definition of the pound. Data retrieved December 2026.*
""")

st.html('<div class="footer">Made with Python & Streamlit · ASTR 161 · Towson University · Tali Simpkins</div>')
