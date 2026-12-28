# Ball-Toroid Agent.md

## Identity
Technical reference for the 100 kW Ball-Toroid engine (Rev. v1.2.3-OHW).

## Core Geometry
- 8 × 60 mm Si₃N₄ balls
- 45° spacing
- Torus radius R = 0.198 m
- Tangential speed at 4500 rpm: \( v = \omega R \approx 93.3 \) m/s
- Centrifugal load per ball (Si₃N₄): ≈ 15.9 kN

## Key Formulas

### Hertz Contact
\[
p_0 = \frac{3F}{2\pi a b}
\]
Conformity \( k_c = R_{\rm track}/r_{\rm ball} \).  
Lower \( k_c \) and AMB unloading reduce peak pressure. [B2] until FEM lock.

### Magnetic Pressure
\[
p_{\rm mag} = \frac{B^2}{2\mu_0}
\]
AMB gap 0.40–0.60 mm. Hard trip < 0.30 mm.

### Power Balance
\[
P_{\rm in,total} = P_{\rm shaft} + P_{\rm aux} + \sum P_{\rm loss}
\]
\[
\eta_{\rm sys} = P_{\rm shaft}/P_{\rm in,total}
\]
Internal chain (model): 104 → 102.5 → 100 kW (96.2 % internal).  
Total efficiency 86–87 % requires measured \( P_{\rm in,total} \approx 115\) kW. Currently [B2].

### Gear
Ratio 21/13 ≈ 1.615 (rational pair, not Fibonacci).  
Output ≈ 2786 rpm, ≈ 343 Nm at 100 kW.  
Profile shift required on 13T to avoid undercut.

### Vacuum & Windage
Mantle 0.50–0.55 bar (continuum/transition regime).  
Windage scales roughly with \( \rho v^3 \).

### Control
- Hysteresis: RPM_ON = 3000, RPM_OFF = 2800
- 3-point median + EMA (α = 0.2)
- Hard trip on raw gap
- Fault mask (6 bits)

### CHI_1766 Definition (locked)
\[
\chi_{1766} = \frac{\text{vib\_rms\_g}}{\text{vib\_threshold}} \quad \text{over 3-cycle window}
\]
Alarm when \( \chi_{1766} \ge 1.0 \). Implemented in verify_bench_csv.py and firmware.

### 3→6→9→12 Threshold (locked)
S = Ψ · Ω ≥ 0.72 (Ψ ≥ 0.80, Ω ≥ 0.90). Previous 0.90 reference is retired.

## Status Tags
- [B1] Needs definition or calculation lock
- [B2] Model hypothesis pending verification
- Verified: geometry, gear ratio, basic kinematics, CHI_1766 definition, S threshold

## Next Steps
1. Lock track conformity \( k_c \) and run Hertz FEM
2. Measure \( P_{\rm in,total} \) on cold bench
3. Add cooling and AMB-driver lines to BOM
