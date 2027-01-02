"""bhtypes: plain data types for borehole heat exchangers.

``Soil``, ``Grout``, a pipe (``Tube``) and its arrangements ``SingleUTube``, ``DoubleUTube`` and
``Coaxial``, the ``Borehole`` (length and diameter), and the ``BoreholeHeatExchanger`` that combines them, as frozen dataclasses with units in their field names.
No dependencies.  Values are in SI; :mod:`bhtypes.units` converts from and to US customary units.

Converting to a computational package's conventions (pygfunction, bhresist, ...) belongs to
the package or application that calls it, not here.

Deliberately out of scope: fluids -- use SecondaryCoolantProps (``scp``), which
pygfunction and bhresist already share -- and bore fields (positions, buried
depths, tilts, orientations).
"""

from bhtypes.borehole import Borehole, BoreholeHeatExchanger
from bhtypes.materials import Grout, Soil
from bhtypes.pipes import (
    COAXIAL_INLETS,
    DEFAULT_ROUGHNESS_M,
    DOUBLE_U_FLOWS,
    DOUBLE_U_INLETS,
    Coaxial,
    DoubleUTube,
    Pipe,
    SingleUTube,
    Tube,
)

__all__ = [
    "COAXIAL_INLETS",
    "DEFAULT_ROUGHNESS_M",
    "DOUBLE_U_FLOWS",
    "DOUBLE_U_INLETS",
    "Borehole",
    "BoreholeHeatExchanger",
    "Coaxial",
    "DoubleUTube",
    "Grout",
    "Pipe",
    "SingleUTube",
    "Soil",
    "Tube",
]
