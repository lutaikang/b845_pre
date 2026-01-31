import math
from dataclasses import dataclass
from typing import List, Tuple

EPSILON_0 = 8.8541878128e-12
K_E = 1 / (4 * math.pi * EPSILON_0)

@dataclass
class PointCharge:
    q: float
    x: float
    y: float
    z: float

def electric_flux(q):
    """Legacy function for single point charge flux."""
    flux = q / EPSILON_0  #point charge total flux
    print(f"Electric flux: {flux:.3e} N·m²/C")
    return flux

def electric_field(q, r='r'):
    """Legacy function for single point charge field magnitude."""
    if isinstance(r, str) and r == 'r':
        const = q / (4 * math.pi * EPSILON_0)
        print(f"Electric field: {const:.3e}/(r**2) N/C")
        return const
    else:
        E = q / (4 * math.pi * EPSILON_0 * r * r)  #find electric field at r
        print(f"Electric field at r={r} m: {E:.3e} N/C")
        return E

def calculate_field_at_point(charges: List[PointCharge], x: float, y: float, z: float) -> Tuple[Tuple[float, float, float], float]:
    """
    Calculate the electric field vector and magnitude at a point (x, y, z)
    due to a collection of point charges.
    Returns ((Ex, Ey, Ez), |E|)
    """
    Ex, Ey, Ez = 0.0, 0.0, 0.0
    for charge in charges:
        dx = x - charge.x
        dy = y - charge.y
        dz = z - charge.z
        dist_sq = dx*dx + dy*dy + dz*dz
        dist = math.sqrt(dist_sq)
        
        if dist == 0:
            # Field is undefined at the location of a point charge
            # We'll skip it or could raise an error. Skipping avoids NaN but might be physically misleading.
            # For this tool, we'll assume the test point is not exactly on a charge.
            continue
            
        E_mag = K_E * charge.q / dist_sq
        Ex += E_mag * (dx / dist)
        Ey += E_mag * (dy / dist)
        Ez += E_mag * (dz / dist)
        
    E_total_mag = math.sqrt(Ex*Ex + Ey*Ey + Ez*Ez)
    return (Ex, Ey, Ez), E_total_mag

def calculate_potential_at_point(charges: List[PointCharge], x: float, y: float, z: float) -> float:
    """
    Calculate the electric potential V at a point (x, y, z).
    Returns V (scalar).
    """
    V_total = 0.0
    for charge in charges:
        dx = x - charge.x
        dy = y - charge.y
        dz = z - charge.z
        dist = math.sqrt(dx*dx + dy*dy + dz*dz)
        
        if dist == 0:
            continue
            
        V_total += K_E * charge.q / dist

    return V_total
