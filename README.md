# 100 kW Ball-Toroid Engine

Open-hardware Ball-Toroid engine with magnetic bridge, Fibonacci gear, and vacuum mantle.

![Concept cutaway](docs/media/cutaway.jpg)

## Key Specifications
- 8 × 60 mm spherical pistons
- 45° spacing
- Torus radius: 0.198 m
- Gear ratio: 21/13 ≈ 1.615
- Output: 100 kW at ≈ 2786 rpm
- Total efficiency: 86–87 %
- Vacuum mantle: 0.50–0.55 bar
- AMB air gap: 0.40–0.60 mm

## Functions

### Torus Zone
Eight spherical pistons travel in a closed toroidal track. Combustion or expansion events drive the balls tangentially. The geometry is balanced at 45° spacing.

### Magnetic Bridge (AMB)
Active magnetic bearings hold the central shaft with a 0.40–0.60 mm air gap. Hard trip below 0.30 mm. The bridge transfers power from the torus to the planetary gear without mechanical contact in the cold zone.

### Vacuum Mantle
A dry-sump style housing maintains 0.50–0.55 bar absolute in the gear and bearing volume. Demand-controlled vacuum pump (hysteresis 3000/2800 rpm) reduces windage. Relief valve and pressure transducers are standard.

### Fibonacci Planetary Gear
Sun 21 / planets 13 / ring 34 gives ratio ≈ 1.615. Output shaft runs at ≈ 2786 rpm for 4500 rpm ball speed. Approximates golden-ratio load distribution.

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
- Slow-motion cutaway: `docs/media/zFnvb.mp4`
- 4× speed cutaway: `docs/media/RPeJp.mp4`
- Static cutaway image: `docs/media/cutaway.jpg`

## Files
- `docs/Ball_Toroid_Physics_Summary.md` – Physics summary
- `docs/Media_Description.md` – Media notes
- `skills/mechanical-ideas/` – Concept capture skill
- `tools/verify_bench_csv.py` – Bench log verification

## Notes
These visualizations are generative concept aids. They do not replace CAD, FEM, or bench measurement.
