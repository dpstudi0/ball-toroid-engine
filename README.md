# 100 kW Ball-Toroid Engine

Open-hardware Ball-Toroid engine with magnetic bridge, Fibonacci gear, and vacuum mantle.

![Concept cutaway – magnetic field and contact zones](docs/media/cutaway-field.jpg)
![Concept cutaway – vacuum and AMB zones](docs/media/cutaway-zones.jpg)
![Hertzian contact zones](docs/media/hertz-contact.jpg)
![Vacuum mantle and AMB](docs/media/vacuum-amb.jpg)
![Fibonacci planetary gear](docs/media/fibonacci-gear.jpg)

## Key Specifications
- 8 × 60 mm spherical pistons
- 45° spacing
- Torus radius: 0.198 m
- Gear ratio: 21/13 ≈ 1.615
- Output: 100 kW at ≈ 2786 rpm
- Total efficiency: 86–87 %
- Vacuum mantle: 0.50–0.55 bar
- AMB air gap: 0.40–0.60 mm

## Visual Blueprint

### Torus Zone
Eight spherical pistons travel in a closed toroidal track. Expansion events drive the balls tangentially. Geometry is balanced at 45° spacing. Tangential speed at 4500 rpm ≈ 93 m/s.

### Magnetic Bridge (AMB)
Active magnetic bearings hold the central shaft with a 0.40–0.60 mm air gap. Hard trip below 0.30 mm. Power transfers from the torus to the planetary gear without mechanical contact in the cold zone. Model flux density ≈ 0.5 T.

### Vacuum Mantle
Dry-sump style housing maintains 0.50–0.55 bar absolute in the gear and bearing volume. Demand-controlled vacuum pump (hysteresis 3000/2800 rpm) reduces windage. Relief valve and pressure transducers are standard.

### Fibonacci Planetary Gear
Sun 21 / planets 13 / ring 34 gives ratio ≈ 1.615. Output shaft runs at ≈ 2786 rpm for 4500 rpm ball speed. Approximates golden-ratio load distribution. Output torque ≈ 343 Nm.

### Hertz Contact
Rainbow pressure ellipses show peak contact stress between ball and track. Lower conformity and AMB unloading reduce peak pressure.

### Control & Evaluation
- Vacuum: RPM_ON = 3000, RPM_OFF = 2800
- Fault mask (6 bits): gap, current, temperature, pressure, vibration, χ₁₇₆₆
- 3→6→9→12 cycle for observation, measurement, test, and feedback

## Power Chain (internal)
| Stage | Power |
|-------|-------|
| Torus | 104.0 kW |
| AMB Bridge | 102.5 kW |
| Output Shaft | 100.0 kW |

Auxiliaries (vacuum + cooling) add 2–3 kW. Total system efficiency target 86–87 %.

## Media
- Field cutaway: `docs/media/cutaway-field.jpg`
- Zone cutaway: `docs/media/cutaway-zones.jpg`
- Hertz contact: `docs/media/hertz-contact.jpg`
- Vacuum + AMB: `docs/media/vacuum-amb.jpg`
- Fibonacci gear: `docs/media/fibonacci-gear.jpg`
- Slow-motion: `docs/media/zFnvb.mp4`
- 4× speed: `docs/media/RPeJp.mp4`

## Files
- `docs/agent.md` – Formulas and mechanics reference
- `docs/Ball_Toroid_Physics_Summary.md` – Physics summary
- `docs/Ball_Toroid_Full_Physics_Spec_v1.2.3-OHW.md` – Full specification
- `docs/Media_Description.md` – Media notes
- `skills/mechanical-ideas/` – Concept capture skill
- `tools/verify_bench_csv.py` – Bench log verification

## Notes
These visualizations are generative concept aids. They do not replace CAD, FEM, or bench measurement.
