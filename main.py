from hydraulics import reynolds
from hydraulics import flow_regime
from hydraulics import friction_factor
from hydraulics import pressure_drop

def get_number(question):
    while True:
        try:
            number = float(input(question))
            if number <= 0:
                print("Input must be greater than 0")
            else:
                return number
        except ValueError:
            print("Please enter a valid number")
        
density = get_number("Density (kg/m3): ")
velocity = get_number("Velocity (m/s): ")
diameter = get_number("Diameter (m): ")
viscosity = get_number("Viscosity (Pa s): ")
roughness = get_number("Roughness (mm): ") / 1000
length = get_number("Length (m): ")


reynolds_number = reynolds(density, velocity, diameter, viscosity)
flow_state = flow_regime(reynolds_number)
friction = friction_factor(reynolds_number, roughness, diameter)
pressure = pressure_drop(length, diameter, friction, velocity, density) / 1000



print("Reynolds number is ", round(reynolds_number, 0))
print("The flow state is ", flow_state)
print("The friction factor is ", round(friction, 4))
print("The pressure drop is ", round(pressure, 2), "kPa")