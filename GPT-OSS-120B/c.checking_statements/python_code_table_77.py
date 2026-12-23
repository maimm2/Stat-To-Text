import pandas as pd

def print_result(statement_no: int, description: str, truth: bool, explanation: str):
    status = "TRUE" if truth else "FALSE"
    print(f"\nStatement {statement_no}: {status}")
    print(f"  - {description}")
    print(f"  - Explanation: {explanation}")

def stmt_1(df: pd.DataFrame):
    """1. For all sensors in the park zone, avg_temp_c is between 20.7°C and 27.5°C."""
    park = df[df["zone"] == "park"]
    condition = park["avg_temp_c"].between(20.7, 27.5, inclusive="both")
    truth = condition.all()
    if truth:
        expl = f"All {len(park)} park sensors have avg_temp_c within 20.7‑27.5°C."
    else:
        viol = park[~condition]
        expl = f"{len(viol)} park sensors violate the range (values: {', '.join(map(str, viol['avg_temp_c'].tolist()))})."
    return truth, expl

def stmt_2(df: pd.DataFrame):
    """2. No industrial sensor has foot_traffic above 1000."""
    ind = df[df["zone"] == "industrial"]
    condition = ind["foot_traffic"] > 1000
    truth = not condition.any()
    if truth:
        expl = "No industrial sensor exceeds foot_traffic of 1000."
    else:
        viol = ind[condition]
        expl = f"{len(viol)} industrial sensors exceed 1000 (values: {', '.join(map(str, viol['foot_traffic'].tolist()))})."
    return truth, expl

def stmt_3(df: pd.DataFrame):
    """3. Most sensors record avg_humidity greater than 55%."""
    total = len(df)
    count = (df["avg_humidity"] > 55).sum()
    truth = count > total / 2
    expl = f"{count} of {total} sensors ({count/total:.1%}) have avg_humidity >55%."
    return truth, expl

def stmt_4(df: pd.DataFrame):
    """4. There exists at least one residential sensor with power_use_kwh exceeding 300."""
    residential = df[df["zone"] == "residential"]
    condition = residential["power_use_kwh"] > 300
    truth = condition.any()
    if truth:
        viol = residential[condition].iloc[0]
        expl = f"Sensor {viol['sensor_id']} (residential) has power_use_kwh = {viol['power_use_kwh']}."
    else:
        expl = "No residential sensor exceeds 300 kWh."
    return truth, expl

def stmt_5(df: pd.DataFrame):
    """5. If a sensor is in the downtown zone, its foot_traffic is at least 474."""
    downtown = df[df["zone"] == "downtown"]
    condition = downtown["foot_traffic"] >= 474
    truth = condition.all()
    if truth:
        expl = f"All {len(downtown)} downtown sensors have foot_traffic ≥474."
    else:
        viol = downtown[~condition]
        expl = f"{len(viol)} downtown sensors violate (values: {', '.join(map(str, viol['foot_traffic'].tolist()))})."
    return truth, expl

def stmt_6(df: pd.DataFrame):
    """6. No park sensor has power_use_kwh less than 120."""
    park = df[df["zone"] == "park"]
    condition = park["power_use_kwh"] < 120
    truth = not condition.any()
    if truth:
        expl = "All park sensors have power_use_kwh ≥120."
    else:
        viol = park[condition]
        expl = f"{len(viol)} park sensors have power_use_kwh <120 (values: {', '.join(map(str, viol['power_use_kwh'].tolist()))})."
    return truth, expl

def stmt_7(df: pd.DataFrame):
    """7. The maximum foot_traffic value of 1435 occurs in both park and downtown zones."""
    max_val = df["foot_traffic"].max()
    truth = max_val == 1435
    if not truth:
        expl = f"The maximum foot_traffic is {max_val}, not 1435."
        return False, expl
    zones = set(df.loc[df["foot_traffic"] == 1435, "zone"])
    needed = {"park", "downtown"}
    truth = needed.issubset(zones)
    if truth:
        expl = f"Foot_traffic 1435 appears in zones: {', '.join(zones)}."
    else:
        missing = needed - zones
        expl = f"Foot_traffic 1435 missing in zones: {', '.join(missing)}."
    return truth, expl

def stmt_8(df: pd.DataFrame):
    """8. The mean pm25 across all sensors is approximately 21.2 µg/m³."""
    mean_val = df["pm25"].mean()
    truth = abs(mean_val - 21.2) < 0.1
    expl = f"Mean pm25 = {mean_val:.3f}; difference from 21.2 is {abs(mean_val-21.2):.3f}."
    return truth, expl

def stmt_9(df: pd.DataFrame):
    """9. All residential sensors record avg_temp_c of 23.2°C or higher."""
    residential = df[df["zone"] == "residential"]
    condition = residential["avg_temp_c"] >= 23.2
    truth = condition.all()
    if truth:
        expl = f"All {len(residential)} residential sensors meet the threshold."
    else:
        viol = residential[~condition]
        expl = f"{len(viol)} residential sensors below 23.2°C (values: {', '.join(map(str, viol['avg_temp_c'].tolist()))})."
    return truth, expl

def stmt_10(df: pd.DataFrame):
    """10. No downtown sensor has noise_db above 60."""
    downtown = df[df["zone"] == "downtown"]
    condition = downtown["noise_db"] > 60
    truth = not condition.any()
    if truth:
        expl = "All downtown sensors have noise_db ≤60."
    else:
        viol = downtown[condition]
        expl = f"{len(viol)} downtown sensors exceed 60 dB (values: {', '.join(map(str, viol['noise_db'].tolist()))})."
    return truth, expl

def stmt_11(df: pd.DataFrame):
    """11. Most sensors have foot_traffic exceeding 500."""
    total = len(df)
    count = (df["foot_traffic"] > 500).sum()
    truth = count > total / 2
    expl = f"{count} of {total} sensors ({count/total:.1%}) have foot_traffic >500."
    return truth, expl

def stmt_12(df: pd.DataFrame):
    """12. If avg_temp_c is above 26°C, then the sensor’s zone is either park or residential."""
    subset = df[df["avg_temp_c"] > 26]
    condition = subset["zone"].isin(["park", "residential"])
    truth = condition.all()
    if truth:
        expl = f"All {len(subset)} sensors with avg_temp_c >26°C are in park or residential."
    else:
        viol = subset[~condition]
        expl = f"{len(viol)} sensors violate (zones: {', '.join(viol['zone'].unique())})."
    return truth, expl

def stmt_13(df: pd.DataFrame):
    """13. All sensors with power_use_kwh above 400 are located in the park zone."""
    high_power = df[df["power_use_kwh"] > 400]
    condition = high_power["zone"] == "park"
    truth = condition.all()
    if truth:
        expl = f"All {len(high_power)} high‑power sensors are in park."
    else:
        viol = high_power[~condition]
        expl = f"{len(viol)} sensors with >400 kWh are not in park (zones: {', '.join(viol['zone'].unique())})."
    return truth, expl

def stmt_14(df: pd.DataFrame):
    """14. There exists at least one sensor where avg_humidity is below 55%."""
    condition = df["avg_humidity"] < 55
    truth = condition.any()
    if truth:
        viol = df[condition].iloc[0]
        expl = f"Sensor {viol['sensor_id']} has avg_humidity = {viol['avg_humidity']}%."
    else:
        expl = "No sensor has avg_humidity below 55%."
    return truth, expl

def stmt_15(df: pd.DataFrame):
    """15. No sensor in the industrial zone has avg_temp_c below 25°C."""
    industrial = df[df["zone"] == "industrial"]
    condition = industrial["avg_temp_c"] < 25
    truth = not condition.any()
    if truth:
        expl = "All industrial sensors have avg_temp_c ≥25°C."
    else:
        viol = industrial[condition]
        expl = f"{len(viol)} industrial sensors below 25°C (values: {', '.join(map(str, viol['avg_temp_c'].tolist()))})."
    return truth, expl

def stmt_16(df: pd.DataFrame):
    """16. The sensor with the lowest pm25 (9.7) is in the park zone."""
    min_val = df["pm25"].min()
    truth = abs(min_val - 9.7) < 1e-6
    if not truth:
        expl = f"The lowest pm25 is {min_val}, not 9.7."
        return False, expl
    rows = df[df["pm25"] == min_val]
    zones = set(rows["zone"])
    truth = zones == {"park"}
    if truth:
        expl = f"The sensor(s) with pm25 9.7 are in park."
    else:
        expl = f"Sensor(s) with pm25 9.7 are in zones: {', '.join(zones)}."
    return truth, expl

def stmt_17(df: pd.DataFrame):
    """17. All downtown sensors have avg_humidity above 60%."""
    downtown = df[df["zone"] == "downtown"]
    condition = downtown["avg_humidity"] > 60
    truth = condition.all()
    if truth:
        expl = f"All {len(downtown)} downtown sensors have avg_humidity >60%."
    else:
        viol = downtown[~condition]
        expl = f"{len(viol)} downtown sensors violate (values: {', '.join(map(str, viol['avg_humidity'].tolist()))})."
    return truth, expl

def stmt_18(df: pd.DataFrame):
    """18. If noise_db is below 45 dB, then foot_traffic is below 700."""
    subset = df[df["noise_db"] < 45]
    condition = subset["foot_traffic"] < 700
    truth = condition.all()
    if truth:
        expl = f"All {len(subset)} sensors with noise_db <45 dB have foot_traffic <700."
    else:
        viol = subset[~condition]
        expl = f"{len(viol)} sensors violate (foot_traffic values: {', '.join(map(str, viol['foot_traffic'].tolist()))})."
    return truth, expl

def stmt_19(df: pd.DataFrame):
    """19. The highest avg_temp_c (27.5°C) is observed in both park and residential zones."""
    max_val = df["avg_temp_c"].max()
    truth = abs(max_val - 27.5) < 1e-6
    if not truth:
        expl = f"The highest avg_temp_c is {max_val}, not 27.5°C."
        return False, expl
    zones = set(df.loc[df["avg_temp_c"] == max_val, "zone"])
    needed = {"park", "residential"}
    truth = needed.issubset(zones)
    if truth:
        expl = f"Avg_temp_c 27.5°C appears in zones: {', '.join(zones)}."
    else:
        missing = needed - zones
        expl = f"Missing zones for 27.5°C: {', '.join(missing)}."
    return truth, expl

def stmt_20(df: pd.DataFrame):
    """20. Most sensors have noise_db between 40 dB and 75 dB."""
    total = len(df)
    condition = df["noise_db"].between(40, 75, inclusive="both")
    count = condition.sum()
    truth = count > total / 2
    expl = f"{count} of {total} sensors ({count/total:.1%}) have noise_db in [40,75]."
    return truth, expl

def main():
    df = pd.read_csv("./GPT-3-Tables/table_77.csv")
    # Standardize zone strings
    df["zone"] = df["zone"].astype(str).str.lower().str.strip()
    # Convert numeric columns
    numeric_cols = ["avg_temp_c", "avg_humidity", "pm25", "noise_db", "foot_traffic", "power_use_kwh"]
    for col in numeric_cols:
        df[col] = pd.to_numeric(df[col], errors="coerce")
    checks = [
        (1, stmt_1),
        (2, stmt_2),
        (3, stmt_3),
        (4, stmt_4),
        (5, stmt_5),
        (6, stmt_6),
        (7, stmt_7),
        (8, stmt_8),
        (9, stmt_9),
        (10, stmt_10),
        (11, stmt_11),
        (12, stmt_12),
        (13, stmt_13),
        (14, stmt_14),
        (15, stmt_15),
        (16, stmt_16),
        (17, stmt_17),
        (18, stmt_18),
        (19, stmt_19),
        (20, stmt_20),
    ]
    for num, func in checks:
        truth, explanation = func(df)
        print_result(num, func.__doc__.strip(), truth, explanation)

if __name__ == "__main__":
    main()