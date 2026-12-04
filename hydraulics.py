import math

def reynolds(density, velocity, diameter, viscosity):
    re = (density * velocity * diameter) / viscosity
    return re


def flow_regime(re):
    if re < 2300:
        return "laminar"
    elif re <= 4000:
        return "transitional"
    else:
        return "turbulent"


def friction_factor(re, roughness, diameter):
    if flow_regime(re) == "laminar":
        f = 64/re
    else:
        relative_roughness = roughness / diameter
        roughness_term = relative_roughness / 3.7
        reynolds_term = 5.74 / re**0.9
        log_term = math.log10(roughness_term + reynolds_term)
        f = 0.25 / log_term**2
    return f   


def pressure_drop(length, diameter, f, velocity, density):
    length_diameter_ratio = length / diameter
    dynamic_pressure = density * velocity**2 / 2
    delta_p = f * length_diameter_ratio * dynamic_pressure
    return delta_p
