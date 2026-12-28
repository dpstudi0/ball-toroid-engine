# 100 kW Ball-Toroid Engine – Technical Blueprint

## 1. Geometry & Kinematics
- 8 × 60 mm spherical pistons
- 45° spacing
- Torus radius: 0.198 m
- Tangential speed at 4500 rpm: 93.3 m/s
- Gear ratio: 21/13 ≈ 1.615
- Output shaft speed: ≈ 2786 rpm
- Output torque: ≈ 343 Nm

## 2. Power & Loss Budget
| Stage | Power |
|-------|-------|
| Torus | 104.0 kW |
| AMB Bridge | 102.5 kW |
| Output Shaft | 100.0 kW |
| Auxiliaries (vacuum + cooling) | 2–3 kW |
| Total Efficiency | 86–87 % |

## 3. Vacuum & AMB
- Mantle pressure: 0.50–0.55 bar
- AMB air gap: 0.40–0.60 mm
- Hard trip: < 0.30 mm

## 4. Control Logic (v1.2.3)
- RPM_ON = 3000 rpm
- RPM_OFF = 2800 rpm
- Hysteresis: 200 rpm
- Fault mask with 6 bits
- 3→6→9→12 evaluation cycle

## 5. Resonance
- Target: 4096 Hz
- Phase: 45° (8-ball)
