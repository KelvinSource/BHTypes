# BHTypes

Plain data types for what is inside a borehole heat exchanger -- `Soil`, `Grout`, a pipe
(`Tube`), its arrangements `SingleUTube`, `DoubleUTube` and `Coaxial`, the `Borehole`, and the
`BoreholeHeatExchanger` that combines them. No dependencies; SI units throughout, with
conversions from US customary units.

```bash
pip install bhtypes   # Python 3.11 or newer
```

Each package describes the same pipe differently (radii or diameters, a dimension ratio,
shank spacing wall to wall or from the axis, leg order). `bhtypes` stores each dimension once,
under a name that says what it is and in what unit, and derives the rest:

```python
from bhtypes import Borehole, BoreholeHeatExchanger, DoubleUTube, Grout, Soil, Tube

tube = Tube(
    inner_diameter_m=0.03398,
    outer_diameter_m=0.04216,
    thermal_conductivity_w_per_m_k=0.4,
    volumetric_heat_capacity_j_per_m3_k=2.07e6,
)
pipe = DoubleUTube(tube, shank_spacing_m=0.03404, inlets="adjacent", flow="parallel")
borehole = Borehole(length_m=200.0, diameter_m=0.1524)
grout = Grout(thermal_conductivity_w_per_m_k=2.4, volumetric_heat_capacity_j_per_m3_k=3.4e6)
soil = Soil(thermal_conductivity_w_per_m_k=3.0, volumetric_heat_capacity_j_per_m3_k=2.6e6)
bhe = BoreholeHeatExchanger(borehole, pipe, grout, soil)  # checks that the pipe fits in the borehole

tube.dimension_ratio  # outer diameter / wall thickness
pipe.leg_offset_m  # borehole axis to each leg's center
pipe.leg_positions()  # leg centers, inlets first
```

A coaxial exchanger is two tubes: `Coaxial(center=Tube(...), outer=Tube(...), inlet="center")`.

## US customary units

The types store SI only. `bhtypes.units` converts values on the way in, and back for display:

```python
from bhtypes import Borehole, Grout
from bhtypes.units import btu_per_ft3_f, btu_per_h_ft_f, feet, inches, to_feet

borehole = Borehole(length_m=feet(500), diameter_m=inches(6))
grout = Grout(
    thermal_conductivity_w_per_m_k=btu_per_h_ft_f(1.0),
    volumetric_heat_capacity_j_per_m3_k=btu_per_ft3_f(50.0),
)
to_feet(borehole.length_m)  # 500 ft, within floating-point rounding
```

## Conventions

| Field or property | Meaning |
|---|---|
| `Tube.dimension_ratio` | outer diameter / wall thickness (DR, SDR) |
| `shank_spacing_m` | gap between the outer walls of two opposite legs, across the borehole axis |
| `leg_offset_m` | borehole axis to each leg's center (bhresist's `shank_space`) |
| `leg_positions()` | leg centers, inlets first (pygfunction's `pos`); legs 0 and 2 are one U-tube, 1 and 3 the other; GHEDesigner's arithmetic, bit for bit |
| `DoubleUTube.inlets`, `.flow` | `"adjacent"` / `"diagonal"`; `"parallel"` / `"series"` |
| `Coaxial.inlet` | `"center"` or `"annulus"`: which channel the fluid goes down |

### Leg spacing in other packages

The same spacing goes by several definitions. To get `shank_spacing_m` from another package's value:

| Package | Its spacing | Measured | `shank_spacing_m` |
|---|---|---|---|
| GHEDesigner | `shank_spacing` | wall to wall | the same value |
| BHResist | `shank_space` | borehole axis to leg center | 2 x value - tube outer diameter |
| GHEtool | `D_s` | borehole axis to leg center | 2 x value - tube outer diameter |
| IBPSA Modelica library | `xC` | borehole axis to leg center | 2 x value - tube outer diameter |
| EnergyPlus | U-Tube Distance | center to center | value - tube outer diameter |

### Double U-tubes

`shank_spacing_m` is always the gap between *opposite* legs. `inlets` says where the two inlet
legs sit, which also decides which legs each U-tube joins:

| `inlets` | The two inlet legs | The two legs of one U-tube |
|---|---|---|
| `"adjacent"` | neighbours, 90 degrees apart | opposite, `shank_spacing_m` apart |
| `"diagonal"` | opposite | neighbours, closer than `shank_spacing_m` |

BHResist and GHEtool use the two names the same way. Some tools name the layout after the legs
of a U-tube instead, which swaps them.

## Converting to other packages

bhtypes stores the geometry and derives what other packages ask for; turning that into a
package's own arguments is left to the code that calls the package. Up to 0.4,
`bhtypes.convert` did this for pygfunction and bhresist; it was removed in 0.5.0.

## Scope

Out of scope: fluids (use [SecondaryCoolantProps](https://pypi.org/project/SecondaryCoolantProps/),
which pygfunction and bhresist already take), the undisturbed ground temperature and bore fields
(positions, buried depths, tilts) -- conditions of a site, not of a borehole -- conversions to
other packages' arguments, and applications' input files.

## Status

Pre-1.0: minor versions may change the API.

## License

MIT
