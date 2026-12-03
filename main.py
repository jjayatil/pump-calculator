from hydraulics import reynolds
from hydraulics import flow_regime

reynolds_number = reynolds(998, 1.5, 0.05, 0.001)
flow_state = flow_regime(reynolds_number)

print(reynolds_number)
print(flow_state)