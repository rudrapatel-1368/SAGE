# SAGE

I'm trying to weigh the black hole at the centre of the Milky Way, using one star.

The star is called S2. It goes around Sagittarius A* about once every 16 years. The size of its orbit and the time it takes give away the mass of whatever it's circling. I'm building this to learn orbital mechanics, one small script at a time.

![S2's orbit around Sgr A*, drawn by s2_orbit.py](s2_orbit.png)

*The simulated orbit, seen face-on. The black dot is the black hole. Distances are in AU, where 1 AU is the distance from Earth to the Sun.*

## What works so far

| Script | What it does | Result |
|---|---|---|
| `kepler_mass.py` | Gets the black hole's mass from the published size of the orbit and a 16-year period | 4.18 million Suns |
| `orbit.py` | Steps Earth around the Sun for 10 years, to test the method on an orbit I already know | Still 1 AU from the Sun at the end |
| `s2_orbit.py` | Steps S2 around the black hole for one full orbit and plots it | Closest approach of 118 AU, the same as the formula gives |

The published mass is 4.154 ± 0.014 million Suns. My answer is a bit high because I rounded the period to 16 years. With 16.05 years it comes out at about 4.16 million.

## How it works

**The mass** comes from Kepler's third law. In AU, years and solar masses, it is just

$$M = \frac{a^3}{T^2}$$

where $a$ is half the long axis of the orbit and $T$ is the time for one lap.

**The orbit** is simulated in small time steps. At each step I work out the pull of gravity, update the velocity, then use the new velocity to update the position. Updating in that order (semi-implicit Euler) keeps the orbit from slowly spiralling outwards.

## What it doesn't do yet

This isn't my own measurement of the mass. `kepler_mass.py` starts from an orbit that astronomers already worked out, and `s2_orbit.py` uses their mass as an input. So far I've only checked that my maths and my simulator are right.

**Next:** fit an orbit to the real observed positions of S2 and get the mass from that.

## Run it

You need Python 3. Only `s2_orbit.py` needs an extra library.

```
pip install matplotlib
python kepler_mass.py
python orbit.py
python s2_orbit.py
```

## Source

The orbit size, eccentricity, distance and mass are from the GRAVITY Collaboration (2019), [A geometric distance measurement to the Galactic center black hole with 0.3% uncertainty](https://arxiv.org/abs/1904.05721).
