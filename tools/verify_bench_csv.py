import csv
import sys
from pathlib import Path

# --- Thresholds (v1.2.3) ---
RPM_ON = 3000.0
RPM_OFF = 2800.0
P_TARGET_MIN, P_TARGET_MAX, P_ALARM = 0.50, 0.55, 0.65
GAP_MIN_ALARM = 0.30
GAP_OK_MIN, GAP_OK_MAX = 0.40, 0.60
CHI_1766_ALARM = 1.0
TARGET_EFF_MIN, TARGET_EFF_MAX = 0.80, 0.92

FAULT_BITS = {
    1 << 0: "GAP_LOW",
    1 << 1: "I_PEAK_HIGH",
    1 << 2: "T_COIL_HIGH",
    1 << 3: "P_MANTEL_HI",
    1 << 4: "VIB_HIGH",
    1 << 5: "CHI_1766",
}

def pick_float(row: dict, keys: list[str], default: float = 0.0) -> float:
    for k in keys:
        if k in row and row[k] not in (None, ""):
            try:
                return float(row[k])
            except ValueError:
                continue
    return default

def verify_csv(path: str) -> None:
    samples = []
    with open(path, newline="", encoding="utf-8") as f:
        reader = csv.DictReader(f)
        for line_no, r in enumerate(reader, start=2):
            pump_raw = (r.get("pump_state") or r.get("pump") or "").strip().upper()
            gap_ema = pick_float(r, ["gap_ema_mm", "gap_mm"], 0.50)
            samples.append({
                "line": line_no,
                "t": pick_float(r, ["timestamp_s", "t_s"]),
                "rpm": pick_float(r, ["rpm"]),
                "pump_on": pump_raw in ("ON", "1", "TRUE"),
                "p_mantel": pick_float(r, ["P_mantel_bar"]),
                "gap_ema": gap_ema,
                "gap_raw": pick_float(r, ["gap_raw_mm"], gap_ema),
                "chi_1766": pick_float(r, ["chi_1766", "chi1766"], -1.0),
                "mask": int(pick_float(r, ["fault_mask", "fault_code"])),
                "p_drive": pick_float(r, ["P_drive_kW", "P_drivmotor_kW"]),
                "p_pump": pick_float(r, ["P_pump_kW"]),
                "p_in_total": pick_float(r, ["P_in_total_kW"], 0.0),
            })

    if not samples:
        print("Empty CSV file.")
        return

    hyst_violations = []
    hard_gap_misses = []
    chi_misses = []
    fault_counts = {bit: 0 for bit in FAULT_BITS}
    unknown_mask_rows = []
    pressure_out_of_band = 0
    gap_out_of_band = 0
    n_active = 0

    e_drive_kj = 0.0
    e_pump_kj = 0.0
    e_in_total_kj = 0.0
    dt_used = 0.0

    known_bits = sum(FAULT_BITS.keys())

    for i, s in enumerate(samples):
        if i > 0:
            prev = samples[i - 1]
            dt = max(0.0, s["t"] - prev["t"])
            dt_used += dt
            e_drive_kj += 0.5 * (prev["p_drive"] + s["p_drive"]) * dt
            e_pump_kj += 0.5 * (prev["p_pump"] + s["p_pump"]) * dt
            if prev["p_in_total"] > 0.0 and s["p_in_total"] > 0.0:
                e_in_total_kj += 0.5 * (prev["p_in_total"] + s["p_in_total"]) * dt

            if not prev["pump_on"] and s["pump_on"] and s["rpm"] < RPM_ON:
                hyst_violations.append((s["line"], s["t"], f"Pump ON at {s['rpm']:.0f} rpm"))
            if prev["pump_on"] and not s["pump_on"] and s["rpm"] >= RPM_OFF:
                hyst_violations.append((s["line"], s["t"], f"Pump OFF at {s['rpm']:.0f} rpm"))

        if s["gap_raw"] < GAP_MIN_ALARM and (s["mask"] & (1 << 0)) == 0:
            hard_gap_misses.append((s["line"], s["t"], s["gap_raw"], s["mask"]))

        if s["chi_1766"] >= CHI_1766_ALARM and (s["mask"] & (1 << 5)) == 0:
            chi_misses.append((s["line"], s["t"], s["chi_1766"], s["mask"]))

        if s["mask"] & ~known_bits:
            unknown_mask_rows.append((s["line"], s["mask"]))
        for bit in FAULT_BITS:
            if s["mask"] & bit:
                fault_counts[bit] += 1

        if s["pump_on"]:
            n_active += 1
            if not (P_TARGET_MIN <= s["p_mantel"] <= P_TARGET_MAX):
                pressure_out_of_band += 1
            if not (GAP_OK_MIN <= s["gap_ema"] <= GAP_OK_MAX):
                gap_out_of_band += 1

    print(f"File: {path} ({len(samples)} rows, time window {dt_used:.2f} s)")
    print(f"Hysteresis violations: {len(hyst_violations)}")
    for v in hyst_violations[:10]:
        print("  -", v)

    print(f"Hard-trip misses on raw gap (< {GAP_MIN_ALARM:.2f} mm): {len(hard_gap_misses)}")
    for m in hard_gap_misses[:10]:
        print("  -", m)

    print(f"CHI_1766 misses (>= {CHI_1766_ALARM:.1f} without bit 32): {len(chi_misses)}")
    for c in chi_misses[:10]:
        print("  -", c)

    print("Bitmask hits:")
    for bit, name in FAULT_BITS.items():
        print(f"  {name:12s} (bit {bit:2d}): {fault_counts[bit]}")
    if unknown_mask_rows:
        print(f"  Unknown bits in {len(unknown_mask_rows)} rows:", unknown_mask_rows[:5])

    if n_active > 0:
        print(
            f"Active pump rows: {n_active} | "
            f"Pressure outside 0.50–0.55 bar: {pressure_out_of_band} | "
            f"Gap outside 0.40–0.60 mm: {gap_out_of_band}"
        )

    print(f"Energy (trapezoid): E_drive={e_drive_kj:.2f} kJ, E_pump={e_pump_kj:.2f} kJ")
    if e_in_total_kj > 0.0:
        eff_total = e_drive_kj / e_in_total_kj
        in_target = TARGET_EFF_MIN <= eff_total <= TARGET_EFF_MAX
        print(
            f"E_in_total={e_in_total_kj:.2f} kJ | "
            f"Est. efficiency={eff_total*100:.1f}% "
            f"(target {TARGET_EFF_MIN*100:.0f}–{TARGET_EFF_MAX*100:.0f}%: {in_target})"
        )

if __name__ == "__main__":
    if len(sys.argv) < 2:
        print("Usage: python verify_bench_csv.py <log.csv>")
        sys.exit(1)
    verify_csv(str(Path(sys.argv[1])))
