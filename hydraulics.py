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