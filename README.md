# Pipe pressure-drop and pump-sizing calculator

This Python tool takes the details of the fluid (density, viscosity), the pipe details (length, diameter, roughness) and the flow rate and works out pressure loss in a pipe system and the size of pump required.

I used FluidFlow during a summer project engineer placement at British Sugar to model system pressure losses to help identify potential process constraints. I have decided to build my own so I can fully understand the calculations behind FluidFlow's outputs and also to challenge my coding skills.

## Planned features
- Reynolds number and flow regime (laminar or turbulent) ✅
- Friction factor ✅
- Pressure drop (Darcy-Weisbach) ✅
- Pump head and power needed
- System curve vs pump curve

## To do
- Allow 0 for roughness (a perfectly smooth pipe has zero roughness); the input check currently rejects it

