# 100 kW Ball-Toroid Engine

Open-hardware toroidal engine with spherical pistons, magnetic bridge, Fibonacci planetary gear, and vacuum mantle.  
**Rev. v1.2.3-OHW** | CERN-OHL-S v2 / MIT / CC-BY-SA 4.0

**Status:** Concept + cold-rig control. No load-tested hardware yet.

```
        8 x O60 mm Si3N4
       +--------------------+
       |   o o o o o o o o   |   Torus track  R = 0.198 m
       |      +------+     |
       |      | 21/13|     |   Fibonacci planetary
       |      +------+     |
       |   AMB  0.40-0.60 mm   |
       +--------------------+
          Vacuum 0.50-0.55 bar
```

## Status

| Layer | State | Notes |
|-------|-------|-------|
| Geometry & kinematics | Verified | 8 x 45 deg, 21/13, 2786 rpm |
| Control logic | Implemented | v1.2.3 hysteresis + hard trip |
| Hertz contact | [B2] | Needs FEM lock of k_c |
| Total efficiency | [B2] | Requires measured P_in,total |
| AMB dynamics | [B2] | Linear model pending validation |

## Key Specifications

- 8 x 60 mm Si3N4 spherical pistons, 45 deg spacing
- Torus radius R = 0.198 m
- Ball speed 4500 rpm -> v ~ 93.3 m/s
- Gear 21/13 ~ 1.615 -> output ~ 2786 rpm, ~ 343 Nm @ 100 kW
- Vacuum mantle 0.50-0.55 bar
- AMB air gap 0.40-0.60 mm (hard trip < 0.30 mm)

## Visual Reference

![Magnetic field and contact zones](docs/media/cutaway-field.jpg)
![Vacuum and AMB zones](docs/media/cutaway-zones.jpg)
![Hertzian contact](docs/media/hertz-contact.jpg)
![Vacuum mantle + AMB](docs/media/vacuum-amb.jpg)
![Fibonacci planetary gear](docs/media/fibonacci-gear.jpg)

## Functional Zones

**Torus** — Closed track. Expansion drives eight balanced balls. Perfect static balance at equal mass and 45 deg phasing.

**AMB Bridge** — Non-contact power transfer. Linear model F = k_x x + k_i i. Cold zone separated from hot torus.

**Vacuum Mantle** — 0.50-0.55 bar absolute. Continuum/transition regime (not high vacuum). Demand-controlled pump with 200 rpm hysteresis.

**Fibonacci Gear** — 21/13 ratio. Profile shift required on 13T to avoid undercut. Approximates golden-ratio load share.

## Control (v1.2.3)

```
RPM_ON  = 3000
RPM_OFF = 2800
```

- 3-point median + EMA (alpha = 0.2)
- Hard trip on raw gap_raw_mm < 0.30 mm
- Fault mask (6 bits): GAP_LOW, I_PEAK_HIGH, T_COIL_HIGH, P_MANTEL_HI, VIB_HIGH, CHI_1766
- CSV logging every cycle

## Verification

```bash
python tools/verify_bench_csv.py sim_log_v123.csv
python tools/verify_bench_csv.py bank_run_01.csv > report.txt
```

Checks hysteresis, hard-trip on raw gap, fault bitmask, and trapezoidal energy integration. Requires `gap_raw_mm` and `P_in_total_kW` for full checks.

## Bill of Materials (prototype, indicative)

| Item | Qty | Notes |
|------|-----|-------|
| Si3N4 ball O60 mm | 8 | Grade 5 or better |
| Toroidal track segments | 1 set | Conformity k_c to be locked |
| Planetary gear set 21/13 | 1 | Profile shift on 13T |
| AMB coil set | 1 | 0.40-0.60 mm gap |
| Vacuum pump | 1 | 0.25-0.45 kW, demand-controlled |
| Pressure transducer | 2 | Mantle + relief |
| Cold-rig controller | 1 | ESP32 / Arduino compatible |
| Touchdown bearings | 2 | 0.25 mm clearance |

## 3 -> 6 -> 9 -> 12 Evaluation

| Stage | Action | Criterion |
|-------|--------|-----------|
| 3 Observe | Raw CSV + telemetry | Data quality >= 95 % |
| 6 Measure | Psi, Omega, S = Psi * Omega | S >= 0.90 |
| 9 Test | H0 vs H1 vs baseline | p < 0.05, CI_low > 0.50 |
| 12 Feedback | Update limits or park in B_n | No silent deletion |

## Power Chain (model)

| Stage | Power | Status |
|-------|-------|--------|
| Torus | 104.0 kW | Model |
| AMB Bridge | 102.5 kW | Model |
| Output Shaft | 100.0 kW | Target |
| Auxiliaries | 2-3 kW | Estimate |

Total system efficiency target 86-87 % requires documented P_in,total. Currently [B2].

## Files

- `docs/agent.md` — Formulas and quick reference
- `docs/Ball_Toroid_Full_Physics_Spec_v1.2.3-OHW.md` — Full physics specification
- `docs/Ball_Toroid_Physics_Summary.md` — Summary
- `tools/verify_bench_csv.py` — Bench log verification
- `firmware/` — Cold-rig control
- `skills/mechanical-ideas/` — Concept capture

## Next Gate

1. Lock track conformity k_c and run Hertz FEM
2. Define chi_1766 mathematically in code
3. Measure P_in,total on cold bench
4. Update B_n log

---

Visualizations are generative concept aids. They do not replace CAD, FEM, or bench measurement.
