from hydraulics import reynolds
from hydraulics import flow_regime
from hydraulics import friction_factor

def get_number(question):
    while True:
        try:
            number = float(input(question))
            return number
        except ValueError:
            print("Please enter a valid number")
        
density = get_number("Density (kg/m3): ")
velocity = get_number("Velocity (m/s): ")
diameter = get_number("Diameter (m): ")
viscosity = get_number("Viscosity (Pa s): ")
roughness = get_number("Roughness (mm): ") / 1000


reynolds_number = reynolds(density, velocity, diameter, viscosity)
flow_state = flow_regime(reynolds_number)
friction = friction_factor(reynolds_number, roughness, diameter) 



print("Reynolds number is ", reynolds_number)
print("The flow state is ", flow_state)
print("The friction factor is ", friction)