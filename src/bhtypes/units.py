"""US customary (inch-pound) units: convert to SI on the way in, and back for display.

The types store SI only, so whatever reads them never has to check a unit.  These functions
convert at the edge::

    from bhtypes.units import btu_per_ft3_f, btu_per_h_ft_f, feet, inches

    Borehole(length_m=feet(500), diameter_m=inches(6))
    Grout(btu_per_h_ft_f(1.0), btu_per_ft3_f(50.0))

``feet(x)`` reads "x feet, in SI"; ``to_feet(x_m)`` goes back.  The factors follow from exact
definitions: 1 ft = 0.3048 m, 1 in = 0.0254 m, 1 Btu (International Table) = 1055.05585262 J,
and a temperature difference of 1 degF = 5/9 K.
"""

from __future__ import annotations

_M_PER_FT = 0.3048
_M_PER_IN = 0.0254
_J_PER_K_PER_BTU_PER_F = 1055.05585262 * 1.8
_W_PER_M_K = _J_PER_K_PER_BTU_PER_F / 3600.0 / _M_PER_FT  # of 1 Btu/(h ft degF)
_J_PER_M3_K = _J_PER_K_PER_BTU_PER_F / _M_PER_FT**3  # of 1 Btu/(ft3 degF)


def feet(value: float) -> float:
    """Feet to m."""
    return value * _M_PER_FT


def inches(value: float) -> float:
    """Inches to m."""
    return value * _M_PER_IN


def btu_per_h_ft_f(value: float) -> float:
    """Thermal conductivity, Btu/(h ft degF) to W/(m K)."""
    return value * _W_PER_M_K


def btu_per_ft3_f(value: float) -> float:
    """Volumetric heat capacity, Btu/(ft3 degF) to J/(m3 K)."""
    return value * _J_PER_M3_K


def to_feet(value_m: float) -> float:
    """m to feet."""
    return value_m / _M_PER_FT


def to_inches(value_m: float) -> float:
    """m to inches."""
    return value_m / _M_PER_IN


def to_btu_per_h_ft_f(value_w_per_m_k: float) -> float:
    """Thermal conductivity, W/(m K) to Btu/(h ft degF)."""
    return value_w_per_m_k / _W_PER_M_K


def to_btu_per_ft3_f(value_j_per_m3_k: float) -> float:
    """Volumetric heat capacity, J/(m3 K) to Btu/(ft3 degF)."""
    return value_j_per_m3_k / _J_PER_M3_K
