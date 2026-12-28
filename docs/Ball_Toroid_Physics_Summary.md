# Ball-Toroid Physics Summary (100 kW)

## Geometry & Kinematics
- 8 × 60 mm spherical pistons
- 45° spacing
- Torus radius R = 0.198 m
- Tangential speed at 4500 rpm: v ≈ 93.3 m/s
- Centrifugal acceleration ≈ 44 km/s²
- Gear ratio 21/13 ≈ 1.615
- Output shaft speed ≈ 2786 rpm
- Output torque ≈ 343 Nm

## Power & Loss Budget
| Stage | Power |
|-------|-------|
| Torus (internal) | 104.0 kW |
| AMB Bridge | 102.5 kW |
| Output Shaft | 100.0 kW |
| Auxiliaries (vacuum + cooling) | 2–3 kW |
| Total Efficiency | 86–87 % |

## Magnetic & Vacuum
- AMB air gap: 0.40–0.60 mm (hard trip < 0.30 mm)
- Mantle pressure: 0.50–0.55 bar
- Magnetic flux density (model): B ≈ 0.5 T
- Vortex force contribution (model): ≈ 48 N/ball

## Resonance & Control
- Target acoustic resonance: 4096 Hz
- Phase: 45° (8-ball)
- Vacuum hysteresis: RPM_ON = 3000, RPM_OFF = 2800
- Control: v1.2.3 with fault mask + 3→6→9→12 evaluation

## Notes
- Lorentz force applies to induced eddy currents in magnetic patterns on the balls, not to electrically neutral spheres.
- Power chain (104 → 102.5 → 100 kW) is internal; total system efficiency includes auxiliaries.
