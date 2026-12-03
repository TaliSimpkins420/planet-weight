"""
Educational text shown in the app, kept separate from the layout code so it is
easy to proofread and edit. Markdown is used for formatting; LaTeX equations
are rendered separately in app.py with st.latex.
"""

HOME_INTRO = """
Weight is something we feel every day, but it is not a fixed property of your body.
It depends on **where you are standing**. This project turns that idea from introductory
astronomy into an interactive tool that brings together three subjects:

- **Astronomy:** real gravity measurements for ten worlds from NASA's planetary fact sheets.
- **Mathematics:** a ratio formula, unit conversion, Newton's law of gravitation, and careful rounding.
- **Computer science:** a tested Python package, input validation, and a responsive web interface built with Streamlit.
"""

HOME_HOW_TO = """
1. Open the **Calculator** tab and enter your weight in pounds or kilograms.
2. Each card shows what a scale would read on that world, plus the true force in newtons.
3. Open **Comparison Chart** to see every result side by side.
4. Browse **Planet Facts** to see *why* each world pulls harder or softer.
5. **Science & Math** walks through the physics and the equations step by step.
"""

GRAVITY = """
**Gravity** is the attractive force between any two objects that have mass. Isaac Newton
showed that the force grows with the masses involved and weakens with the **square of the
distance** between their centres. When you stand on a planet, the "distance" is the
planet's radius, because you are that far from its centre.

So a planet's surface gravity depends on two things:

- **Mass:** more mass means a stronger pull.
- **Radius:** a bigger radius puts you farther from the centre, which means a weaker pull.
  Because the radius is *squared*, size matters a lot.
"""

MASS_VS_WEIGHT = """
| | **Mass** | **Weight** |
|---|---|---|
| What it is | The amount of matter in you (your inertia) | The gravitational *force* acting on your mass |
| SI unit | kilogram (kg) | newton (N) |
| Changes between planets? | **No.** It is the same everywhere | **Yes.** It depends on local gravity |
| Measured with | A balance, or an inertial mass device in orbit | A spring or bathroom scale |

The two are linked by **W = m × g**, where *g* is the local gravitational acceleration
([NASA Glenn Research Center](https://www.grc.nasa.gov/WWW/K-12/Enginesim/weight_and_mass.htm)).

**About kilograms on a bathroom scale:** a scale actually measures force, then divides by
Earth's gravity to *display* kilograms. When this app shows a result in "kg", it means
*what an Earth-calibrated scale would display* on that world. Your true mass in kilograms
never changes. That is why every card also shows the real weight force in **newtons**.
"""

ACCELERATION = """
**Gravitational acceleration (g)** is how quickly a falling object speeds up when gravity is the
only force acting on it. On Earth, NASA's table lists **9.8 m/s²**: a dropped object gains
about 9.8 m/s of speed every second (ignoring air resistance). On the Moon, *g* is only
1.6 m/s², so objects fall much more slowly. That is why Apollo astronauts could bound
across the lunar surface.

Because weight = mass × *g*, **weight is directly proportional to g**. If *g* doubles, your
weight doubles. If *g* drops to one-sixth, so does your weight.
"""

GAS_GIANTS = """
Jupiter, Saturn, Uranus, and Neptune are **gas and ice giants with no solid surface**. You
could not stand on them. Their atmospheres get denser and hotter with depth until the gas
gradually becomes liquid.

So what does "your weight on Jupiter" mean? NASA reports giant-planet gravity at the
**1-bar pressure level**, the altitude where atmospheric pressure equals Earth's sea-level
pressure ([NASA fact sheet notes](https://nssdc.gsfc.nasa.gov/planetary/factsheet/planetfact_notes.html)).
That gives a standard reference level for comparison. The results for these four planets
are what a scale *would* read if you could hover at that level. They are not what you
would feel standing on solid ground.
"""

ASTRONOMY_CONNECTIONS = """
- **Newton's law of universal gravitation** (F = GMm/r²): the same law that keeps planets
  in orbit sets your weight on their surfaces. The table above shows it predicting each world's gravity.
- **Terrestrial vs. Jovian planets:** the small, rocky inner planets have high densities;
  the giants have low densities but huge masses. Saturn is less dense than water.
- **Density and composition:** Mars has twice Mercury's mass but the *same* gravity, because
  Mercury's iron-rich interior packs more mass close to the surface.
- **Rotation and shape:** fast-spinning giants bulge at the equator, and their spin flings you
  outward slightly. NASA's equatorial values include this rotation effect.
- **Dwarf planets:** Pluto's tiny gravity is part of why it cannot clear its orbit of other
  objects, one of the IAU's criteria for a full planet.
- **Human spaceflight:** low gravity (Moon 0.17 g, Mars 0.38 g) shapes how astronauts move,
  how spacesuits are designed, and how bodies adapt on long missions.
"""

PRECISION_NOTE = """
**About precision:** NASA's metric table gives gravity to one decimal place (two to three significant
figures). This app rounds results to **two decimal places** as the assignment requires, but the
underlying data limits real accuracy to about two to three significant figures. NASA's Earth-ratio table rounds
slightly differently (for example, it lists Pluto at 0.071 g versus 0.6 ÷ 9.8 ≈ 0.061 g),
which is a reminder that every measured value has uncertainty. Gravity also varies a little
with latitude and altitude on every world. The values here are equatorial.
"""

ABOUT_DEVELOPER = """
**Tali Simpkins** is a Computer Science major and Mathematics minor at Towson University.
This project was developed for **ASTR 161** to demonstrate how programming and mathematics
can transform astronomical concepts into interactive educational experiences.
"""

ABOUT_PROJECT = """
**How the code is organised**

| File | Role |
|---|---|
| `app.py` | The Streamlit page: layout, tabs, widgets, chart |
| `planet_weight/data.py` | NASA data for all 10 worlds, with source links (single source of truth) |
| `planet_weight/calculations.py` | Validation, unit conversion, the weight formula, rounding |
| `planet_weight/visuals.py` | Original SVG planet drawings and the HTML result cards |
| `planet_weight/content.py` | The educational text you are reading |
| `assets/style.css` | Space theme, animations, and responsive layout |
| `tests/` | Automated tests for the math and the full app |

**Skills demonstrated:** Python data modelling with dataclasses, defensive input validation,
exact decimal rounding, unit conversion, data visualisation with Altair, responsive CSS,
procedural SVG graphics, automated testing with pytest and Streamlit's AppTest, and
cloud deployment with GitHub and Streamlit Community Cloud.
"""
