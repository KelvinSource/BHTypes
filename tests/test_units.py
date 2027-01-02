"""US customary units: factors against published values, and back."""

import pytest

from bhtypes import Borehole, Grout, units


@pytest.mark.parametrize(
    ("convert", "si", "rel"),
    [
        (units.feet, 0.3048, 1e-15),
        (units.inches, 0.0254, 1e-15),
        # NIST SP 811 (2008), Appendix B: Btu (International Table), 7 significant digits
        (units.btu_per_h_ft_f, 1.730735, 5e-7),
        (units.btu_per_ft3_f, 6.706611e4, 5e-7),
    ],
)
def test_factors(convert, si, rel):
    assert convert(1.0) == pytest.approx(si, rel=rel)


@pytest.mark.parametrize("name", ["feet", "inches", "btu_per_h_ft_f", "btu_per_ft3_f"])
def test_round_trip(name):
    there, back = getattr(units, name), getattr(units, f"to_{name}")
    assert back(there(123.4)) == pytest.approx(123.4, rel=1e-15)


def test_types_store_si():
    borehole = Borehole(length_m=units.feet(500), diameter_m=units.inches(6))
    assert borehole.length_m == pytest.approx(152.4)
    assert borehole.diameter_m == pytest.approx(0.1524)
    with pytest.raises(ValueError, match="finite positive"):
        Grout(units.btu_per_h_ft_f(-1.0), units.btu_per_ft3_f(50.0))
