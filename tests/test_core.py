import math
from field_calc.core import PointCharge, calculate_field_at_point, calculate_potential_at_point, K_E

def test_single_charge_field():
    q = 1e-9
    c = PointCharge(q, 0, 0, 0)
    # Field at x=1, y=0, z=0
    # E = k * q / r^2 = k * q
    expected_E = K_E * q
    (Ex, Ey, Ez), E_mag = calculate_field_at_point([c], 1, 0, 0)
    
    assert math.isclose(E_mag, expected_E, rel_tol=1e-5)
    assert math.isclose(Ex, expected_E, rel_tol=1e-5)
    assert math.isclose(Ey, 0, abs_tol=1e-9)
    assert math.isclose(Ez, 0, abs_tol=1e-9)

def test_dipole_field_at_center():
    # Two positive charges at x=-1 and x=1. Field at 0 should be 0.
    c1 = PointCharge(1e-9, -1, 0, 0)
    c2 = PointCharge(1e-9, 1, 0, 0)
    
    (Ex, Ey, Ez), E_mag = calculate_field_at_point([c1, c2], 0, 0, 0)
    assert math.isclose(E_mag, 0, abs_tol=1e-9)
    assert math.isclose(Ex, 0, abs_tol=1e-9)

def test_dipole_potential_at_center():
    # Two positive charges. Potential should be 2 * k * q / r
    q = 1e-9
    c1 = PointCharge(q, -1, 0, 0)
    c2 = PointCharge(q, 1, 0, 0)
    
    V = calculate_potential_at_point([c1, c2], 0, 0, 0)
    expected_V = 2 * K_E * q / 1.0
    assert math.isclose(V, expected_V, rel_tol=1e-5)
