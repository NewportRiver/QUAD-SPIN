# SPDX-License-Identifier: GPL-3.0-or-later
from math import hypot
def envelope(center=125, radius=89):
    return hypot(center,center)+radius
def coupled_delta(master, selected, carrier_locked=True, motors_enabled=False):
    if len(selected)!=4:
        raise ValueError("four clutch states required")
    if any(selected) and (not carrier_locked or motors_enabled):
        raise ValueError("unsafe coupling")
    return tuple(master if s else 0 for s in selected)
def ideal_torque(mass=.25,radius=.089,alpha=20):
    return 4*.5*mass*radius**2*alpha
