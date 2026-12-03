"""
NASA planetary data used by the app.

Every number in this file is copied from NASA's NSSDCA (National Space Science
Data Coordinated Archive) Planetary Fact Sheets, curated by Dr. David R. Williams
at NASA Goddard Space Flight Center:

  * Metric table ......... https://nssdc.gsfc.nasa.gov/planetary/factsheet/
  * Ratio-to-Earth table . https://nssdc.gsfc.nasa.gov/planetary/factsheet/planet_table_ratio.html
  * Notes on the table ... https://nssdc.gsfc.nasa.gov/planetary/factsheet/planetfact_notes.html

What "gravity" means in that table (from NASA's notes): the gravitational
acceleration at the surface at the equator, INCLUDING the effects of rotation.
For the gas and ice giants (Jupiter, Saturn, Uranus, Neptune) it is measured
at the 1-bar pressure level in the atmosphere, because those planets have no
solid surface to stand on.

Values were retrieved in December 2026. If NASA revises the table, update the
numbers here and every part of the app updates automatically.
"""

from dataclasses import dataclass

# Earth's surface gravity from the same NASA table (m/s^2).
# Using the value from the SAME table keeps every ratio internally consistent.
EARTH_GRAVITY = 9.8

# For reference only: the internationally defined "standard gravity"
# (CODATA 2018, quoted on NASA's Earth Fact Sheet). Not used in the formula.
STANDARD_GRAVITY = 9.80665

# NSSDCA links
FACTSHEET_METRIC = "https://nssdc.gsfc.nasa.gov/planetary/factsheet/"
FACTSHEET_RATIO = "https://nssdc.gsfc.nasa.gov/planetary/factsheet/planet_table_ratio.html"
FACTSHEET_NOTES = "https://nssdc.gsfc.nasa.gov/planetary/factsheet/planetfact_notes.html"


@dataclass(frozen=True)
class Body:
    """One world in the calculator (a planet, the Moon, or Pluto)."""

    key: str                 # short id, used for SVG ids and session keys
    name: str
    kind: str                # e.g. "Terrestrial planet", "Gas giant"
    gravity: float           # surface (or 1-bar) gravity, m/s^2  (NASA metric table)
    gravity_ratio: float     # gravity relative to Earth          (NASA ratio table)
    mass_1e24kg: float       # mass in 10^24 kg                   (NASA metric table)
    mass_ratio: float        # mass relative to Earth             (NASA ratio table)
    diameter_km: float       # diameter in km                     (NASA metric table)
    diameter_ratio: float    # diameter relative to Earth         (NASA ratio table)
    density: int             # kg/m^3                             (NASA metric table)
    day_hours: float         # length of a solar day, hours       (NASA metric table)
    moons: int               # number of known moons              (NASA metric table)
    mean_temp_c: int         # mean temperature, deg C            (NASA metric table)
    solid_surface: bool      # False for the giant planets
    color: str               # accent colour for the UI and chart
    summary: str             # one-line description
    why: str                 # why you weigh more / less there
    fact: str                # an interesting astronomical fact
    fact_source: str         # URL backing the fact
    nasa_page: str           # NASA overview page (real photos live here)
    factsheet: str           # NASA NSSDCA fact sheet for this body


BODIES: list[Body] = [
    Body(
        key="mercury", name="Mercury", kind="Terrestrial planet",
        gravity=3.7, gravity_ratio=0.378,
        mass_1e24kg=0.330, mass_ratio=0.0553,
        diameter_km=4879, diameter_ratio=0.383,
        density=5429, day_hours=4222.6, moons=0, mean_temp_c=167,
        solid_surface=True, color="#B7B1A8",
        summary="The smallest planet and the closest to the Sun.",
        why=("Mercury has only about 5.5% of Earth's mass, but it is also small "
             "(38% of Earth's diameter), so you stand close to its centre. The "
             "two effects partly cancel, leaving gravity at about 38% of Earth's."),
        fact=("One solar day on Mercury (sunrise to sunrise) lasts about 4,223 "
              "hours, roughly 176 Earth days. That is longer than Mercury's "
              "88-day year."),
        fact_source=FACTSHEET_METRIC,
        nasa_page="https://science.nasa.gov/mercury/",
        factsheet="https://nssdc.gsfc.nasa.gov/planetary/factsheet/mercuryfact.html",
    ),
    Body(
        key="venus", name="Venus", kind="Terrestrial planet",
        gravity=8.9, gravity_ratio=0.907,
        mass_1e24kg=4.87, mass_ratio=0.815,
        diameter_km=12104, diameter_ratio=0.949,
        density=5243, day_hours=2802.0, moons=0, mean_temp_c=464,
        solid_surface=True, color="#E8C27A",
        summary="Earth's near-twin in size, wrapped in a crushing CO₂ atmosphere.",
        why=("Venus has about 82% of Earth's mass and 95% of its diameter. "
             "Because it is so similar to Earth, you would weigh only a little "
             "less there, about 91% of your Earth weight."),
        fact=("Venus is the hottest planet, with a mean temperature of 464 °C, "
              "hotter than Mercury even though it is farther from the Sun. It "
              "also spins backward (retrograde) compared with most planets."),
        fact_source=FACTSHEET_METRIC,
        nasa_page="https://science.nasa.gov/venus/",
        factsheet="https://nssdc.gsfc.nasa.gov/planetary/factsheet/venusfact.html",
    ),
    Body(
        key="earth", name="Earth", kind="Terrestrial planet",
        gravity=9.8, gravity_ratio=1.0,
        mass_1e24kg=5.97, mass_ratio=1.0,
        diameter_km=12756, diameter_ratio=1.0,
        density=5514, day_hours=24.0, moons=1, mean_temp_c=15,
        solid_surface=True, color="#4FA3E0",
        summary="Our home world and the reference point for every comparison.",
        why=("Earth is the baseline: every other result is your Earth weight "
             "multiplied by that world's gravity divided by Earth's (9.8 m/s²)."),
        fact=("Earth is the densest planet in the solar system, at 5,514 kg/m³. "
              "Scientists also define an exact 'standard gravity' of 9.80665 m/s² "
              "for use in measurements."),
        fact_source="https://nssdc.gsfc.nasa.gov/planetary/factsheet/earthfact.html",
        nasa_page="https://science.nasa.gov/earth/",
        factsheet="https://nssdc.gsfc.nasa.gov/planetary/factsheet/earthfact.html",
    ),
    Body(
        key="moon", name="Moon", kind="Earth's natural satellite",
        gravity=1.6, gravity_ratio=0.166,
        mass_1e24kg=0.073, mass_ratio=0.0123,
        diameter_km=3475, diameter_ratio=0.2724,
        density=3340, day_hours=708.7, moons=0, mean_temp_c=-20,
        solid_surface=True, color="#C9CED6",
        summary="Earth's only natural satellite, and the only other world humans have walked on.",
        why=("The Moon has just 1.2% of Earth's mass. Even though it is small "
             "(27% of Earth's diameter), there is too little mass to pull hard, "
             "so you would weigh about one-sixth of your Earth weight."),
        fact=("The Moon rotates once every 27.3 days, the same time it takes to "
              "orbit Earth. That is why we always see the same side of the Moon."),
        fact_source=FACTSHEET_METRIC,
        nasa_page="https://science.nasa.gov/moon/",
        factsheet="https://nssdc.gsfc.nasa.gov/planetary/factsheet/moonfact.html",
    ),
    Body(
        key="mars", name="Mars", kind="Terrestrial planet",
        gravity=3.7, gravity_ratio=0.377,
        mass_1e24kg=0.642, mass_ratio=0.107,
        diameter_km=6792, diameter_ratio=0.532,
        density=3934, day_hours=24.7, moons=2, mean_temp_c=-65,
        solid_surface=True, color="#D9623B",
        summary="The cold, dusty Red Planet, with a day only slightly longer than Earth's.",
        why=("Mars has about 11% of Earth's mass and 53% of its diameter. With so "
             "much less mass pulling on you, you would weigh about 38% of your "
             "Earth weight."),
        fact=("Mars has about twice Mercury's mass, yet the two planets have the "
              "same surface gravity (3.7 m/s²). Mercury is much denser (5,429 vs "
              "3,934 kg/m³), so more mass is packed close to its surface."),
        fact_source=FACTSHEET_METRIC,
        nasa_page="https://science.nasa.gov/mars/",
        factsheet="https://nssdc.gsfc.nasa.gov/planetary/factsheet/marsfact.html",
    ),
    Body(
        key="jupiter", name="Jupiter", kind="Gas giant",
        gravity=23.1, gravity_ratio=2.36,
        mass_1e24kg=1898, mass_ratio=317.8,
        diameter_km=142984, diameter_ratio=11.21,
        density=1326, day_hours=9.9, moons=95, mean_temp_c=-110,
        solid_surface=False, color="#D9A066",
        summary="The largest planet, a gas giant made mostly of hydrogen and helium.",
        why=("Jupiter has 318 times Earth's mass, but its cloud tops are 11 times "
             "farther from its centre. Gravity weakens with the square of distance, "
             "so the enormous mass wins only by a factor of about 2.4."),
        fact=("Jupiter has more than twice the mass of all the other planets "
              "combined (1,898 vs about 769 × 10²⁴ kg). It also spins the "
              "fastest: a day lasts only 9.9 hours."),
        fact_source=FACTSHEET_METRIC,
        nasa_page="https://science.nasa.gov/jupiter/",
        factsheet="https://nssdc.gsfc.nasa.gov/planetary/factsheet/jupiterfact.html",
    ),
    Body(
        key="saturn", name="Saturn", kind="Gas giant",
        gravity=9.0, gravity_ratio=0.916,
        mass_1e24kg=568, mass_ratio=95.2,
        diameter_km=120536, diameter_ratio=9.45,
        density=687, day_hours=10.7, moons=274, mean_temp_c=-140,
        solid_surface=False, color="#E6CF8B",
        summary="The ringed gas giant, second-largest planet in the solar system.",
        why=("Saturn has 95 times Earth's mass, but it is so large (9.45 times "
             "Earth's diameter) and spins so fast that gravity at its cloud tops is "
             "slightly LESS than on Earth, about 92%."),
        fact=("Saturn's average density is 687 kg/m³, less than water "
              "(1,000 kg/m³). It is the least dense planet, and NASA's table lists "
              "274 known moons."),
        fact_source=FACTSHEET_METRIC,
        nasa_page="https://science.nasa.gov/saturn/",
        factsheet="https://nssdc.gsfc.nasa.gov/planetary/factsheet/saturnfact.html",
    ),
    Body(
        key="uranus", name="Uranus", kind="Ice giant",
        gravity=8.7, gravity_ratio=0.889,
        mass_1e24kg=86.8, mass_ratio=14.5,
        diameter_km=51118, diameter_ratio=4.01,
        density=1270, day_hours=17.2, moons=28, mean_temp_c=-195,
        solid_surface=False, color="#8FD3DD",
        summary="A pale blue-green ice giant that rolls around the Sun on its side.",
        why=("Uranus has 14.5 times Earth's mass but 4 times Earth's diameter. "
             "Dividing by the radius squared (about 16) leaves gravity a little "
             "below Earth's, about 89%."),
        fact=("Uranus is tilted 97.77°, so its equator is nearly at a right angle "
              "to its orbit. It gets the most extreme seasons in the solar system."),
        fact_source="https://science.nasa.gov/uranus/facts/",
        nasa_page="https://science.nasa.gov/uranus/",
        factsheet="https://nssdc.gsfc.nasa.gov/planetary/factsheet/uranusfact.html",
    ),
    Body(
        key="neptune", name="Neptune", kind="Ice giant",
        gravity=11.0, gravity_ratio=1.12,
        mass_1e24kg=102, mass_ratio=17.1,
        diameter_km=49528, diameter_ratio=3.88,
        density=1638, day_hours=16.1, moons=16, mean_temp_c=-200,
        solid_surface=False, color="#4C6FE0",
        summary="The most distant planet, a deep-blue, windswept ice giant.",
        why=("Neptune is slightly smaller than Uranus but more massive (17.1 times "
             "Earth's mass). That extra mass in a smaller ball gives it about 12% "
             "more gravity than Earth."),
        fact=("Neptune's winds carry clouds of frozen methane at more than "
              "2,000 km/h (1,200 mph), the fastest winds measured on any planet."),
        fact_source="https://science.nasa.gov/neptune/facts/",
        nasa_page="https://science.nasa.gov/neptune/",
        factsheet="https://nssdc.gsfc.nasa.gov/planetary/factsheet/neptunefact.html",
    ),
    Body(
        key="pluto", name="Pluto", kind="Dwarf planet (bonus)",
        gravity=0.6, gravity_ratio=0.071,
        mass_1e24kg=0.0130, mass_ratio=0.0022,
        diameter_km=2376, diameter_ratio=0.187,
        density=1850, day_hours=153.3, moons=5, mean_temp_c=-225,
        solid_surface=True, color="#C9A68A",
        summary="An icy dwarf planet in the Kuiper Belt beyond Neptune.",
        why=("Pluto has only 0.2% of Earth's mass. Even though it is tiny (19% "
             "of Earth's diameter), its pull is very weak: you would weigh only "
             "about 6% of your Earth weight."),
        fact=("The International Astronomical Union reclassified Pluto as a dwarf "
              "planet in 2006. NASA's New Horizons became the first spacecraft to "
              "visit it, flying past on July 14, 2015."),
        fact_source="https://science.nasa.gov/dwarf-planets/pluto/facts/",
        nasa_page="https://science.nasa.gov/dwarf-planets/pluto/",
        factsheet="https://nssdc.gsfc.nasa.gov/planetary/factsheet/plutofact.html",
    ),
]

# Quick lookup by key, e.g. BODY_BY_KEY["mars"]
BODY_BY_KEY: dict[str, Body] = {b.key: b for b in BODIES}
