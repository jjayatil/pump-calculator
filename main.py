from hydraulics import reynolds
from hydraulics import flow_regime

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

reynolds_number = reynolds(density, velocity, diameter, viscosity)
flow_state = flow_regime(reynolds_number)


print(reynolds_number)
print(flow_state)