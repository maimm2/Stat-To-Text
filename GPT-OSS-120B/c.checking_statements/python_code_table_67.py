import pandas as pd

def print_result(statement_no: int, description: str, truth: bool, explanation: str):
    status = "TRUE" if truth else "FALSE"
    print(f"\nStatement {statement_no}: {status}")
    print(f"  - {description}")
    print(f"  - Explanation: {explanation}")

def stmt_1(df: pd.DataFrame):
    """1. All industrial zone sensors have an average temperature of at least 20.5 °C."""
    industrial = df[df["zone"] == "industrial"]
    condition = industrial["avg_temp_c"] >= 20.5
    truth = condition.all()
    if truth:
        expl = f"All {len(industrial)} industrial sensors meet the temperature threshold."
    else:
        viol = industrial[~condition]
        expl = f"{len(viol)} industrial sensors violate (ids: {', '.join(viol['sensor_id'].astype(str))})."
    return truth, expl

def stmt_2(df: pd.DataFrame):
    """2. There exists at least one downtown sensor with foot traffic exceeding 1,300 persons."""
    downtown = df[df["zone"] == "downtown"]
    condition = downtown["foot_traffic"] > 1300
    truth = condition.any()
    if truth:
        viol = downtown[condition]
        expl = f"Sensor(s) {', '.join(viol['sensor_id'].astype(str))} exceed 1300 foot traffic."
    else:
        expl = "No downtown sensor exceeds 1300 foot traffic."
    return truth, expl

def stmt_3(df: pd.DataFrame):
    """3. Most sensors (11 out of 15) record noise levels above 50 dB."""
    count_above = (df["noise_db"] > 50).sum()
    total = len(df)
    truth = count_above >= 11
    expl = f"{count_above} of {total} sensors have noise > 50 dB."
    return truth, expl

def stmt_4(df: pd.DataFrame):
    """4. No park zone sensor has average humidity below 55 %."""
    park = df[df["zone"] == "park"]
    condition = park["avg_humidity"] >= 55
    truth = condition.all()
    if truth:
        expl = "All park sensors have humidity >= 55 %."
    else:
        viol = park[~condition]
        expl = f"{len(viol)} park sensors violate (ids: {', '.join(viol['sensor_id'].astype(str))})."
    return truth, expl

def stmt_5(df: pd.DataFrame):
    """5. If a sensor is located in the downtown zone, then its PM2.5 concentration is less than 35 µg/m³."""
    downtown = df[df["zone"] == "downtown"]
    condition = downtown["pm25"] < 35
    truth = condition.all()
    if truth:
        expl = "All downtown sensors have PM2.5 < 35 µg/m³."
    else:
        viol = downtown[~condition]
        expl = f"{len(viol)} downtown sensors violate (ids: {', '.join(viol['sensor_id'].astype(str))})."
    return truth, expl

def stmt_6(df: pd.DataFrame):
    """6. The residential sensor with the highest power usage is SN067014, consuming 443.8 kWh."""
    residential = df[df["zone"] == "residential"]
    max_row = residential.loc[residential["power_use_kwh"].idxmax()]
    truth = (max_row["sensor_id"] == "SN067014") and abs(max_row["power_use_kwh"] - 443.8) < 0.01
    if truth:
        expl = "SN067014 is the residential sensor with the highest power usage (443.8 kWh)."
    else:
        expl = f"Highest residential power usage is sensor {max_row['sensor_id']} with {max_row['power_use_kwh']} kWh."
    return truth, expl

def stmt_7(df: pd.DataFrame):
    """7. The industrial sensor with the lowest noise level is SN067004, measuring 48.2 dB."""
    industrial = df[df["zone"] == "industrial"]
    min_row = industrial.loc[industrial["noise_db"].idxmin()]
    truth = (min_row["sensor_id"] == "SN067004") and abs(min_row["noise_db"] - 48.2) < 0.01
    if truth:
        expl = "SN067004 is the industrial sensor with the lowest noise (48.2 dB)."
    else:
        expl = f"Lowest industrial noise is sensor {min_row['sensor_id']} with {min_row['noise_db']} dB."
    return truth, expl

def stmt_8(df: pd.DataFrame):
    """8. The average foot traffic across all sensors is approximately 968 persons."""
    mean_ft = df["foot_traffic"].mean()
    truth = abs(mean_ft - 968) <= 5  # tolerance of ±5
    expl = f"Mean foot traffic = {mean_ft:.2f} (target ≈968)."
    return truth, expl

def stmt_9(df: pd.DataFrame):
    """9. Downtown zone sensors have the lowest average noise level (about 54.6 dB) among all zones."""
    zone_means = df.groupby("zone")["noise_db"].mean()
    lowest_zone = zone_means.idxmin()
    lowest_value = zone_means.min()
    truth = (lowest_zone == "downtown") and abs(lowest_value - 54.6) <= 0.5
    expl = f"Zone averages: {', '.join([f'{z}:{v:.2f}' for z,v in zone_means.items()])}. Lowest = {lowest_zone} ({lowest_value:.2f} dB)."
    return truth, expl

def stmt_10(df: pd.DataFrame):
    """10. The downtown sensor with the highest average temperature is SN067009 at 27.9 °C."""
    downtown = df[df["zone"] == "downtown"]
    max_row = downtown.loc[downtown["avg_temp_c"].idxmax()]
    truth = (max_row["sensor_id"] == "SN067009") and abs(max_row["avg_temp_c"] - 27.9) < 0.01
    if truth:
        expl = "SN067009 has the highest downtown temperature (27.9 °C)."
    else:
        expl = f"Highest downtown temperature is sensor {max_row['sensor_id']} with {max_row['avg_temp_c']} °C."
    return truth, expl

def stmt_11(df: pd.DataFrame):
    """11. All residential sensors have an average temperature of at least 22 °C."""
    residential = df[df["zone"] == "residential"]
    condition = residential["avg_temp_c"] >= 22
    truth = condition.all()
    if truth:
        expl = f"All {len(residential)} residential sensors meet the temperature threshold."
    else:
        viol = residential[~condition]
        expl = f"{len(viol)} residential sensors violate (ids: {', '.join(viol['sensor_id'].astype(str))})."
    return truth, expl

def stmt_12(df: pd.DataFrame):
    """12. The sensor with the highest foot traffic overall is SN067009 with 1,358 counts."""
    max_row = df.loc[df["foot_traffic"].idxmax()]
    truth = (max_row["sensor_id"] == "SN067009") and max_row["foot_traffic"] == 1358
    if truth:
        expl = "SN067009 indeed has the highest foot traffic (1,358)."
    else:
        expl = f"Highest foot traffic is sensor {max_row['sensor_id']} with {max_row['foot_traffic']}."
    return truth, expl

def stmt_13(df: pd.DataFrame):
    """13. No industrial sensor has average humidity above 65 %."""
    industrial = df[df["zone"] == "industrial"]
    condition = industrial["avg_humidity"] <= 65
    truth = condition.all()
    if truth:
        expl = "All industrial sensors have humidity ≤ 65 %."
    else:
        viol = industrial[~condition]
        expl = f"{len(viol)} industrial sensors violate (ids: {', '.join(viol['sensor_id'].astype(str))})."
    return truth, expl

def stmt_14(df: pd.DataFrame):
    """14. Most sensors (13 out of 15) record foot traffic exceeding 700 persons."""
    count_above = (df["foot_traffic"] > 700).sum()
    total = len(df)
    truth = count_above >= 13
    expl = f"{count_above} of {total} sensors have foot traffic > 700."
    return truth, expl

def stmt_15(df: pd.DataFrame):
    """15. The industrial sensor with the highest PM2.5 reading is SN067010, measuring 35.3 µg/m³."""
    industrial = df[df["zone"] == "industrial"]
    max_row = industrial.loc[industrial["pm25"].idxmax()]
    truth = (max_row["sensor_id"] == "SN067010") and abs(max_row["pm25"] - 35.3) < 0.01
    if truth:
        expl = "SN067010 has the highest industrial PM2.5 (35.3 µg/m³)."
    else:
        expl = f"Highest industrial PM2.5 is sensor {max_row['sensor_id']} with {max_row['pm25']} µg/m³."
    return truth, expl

def stmt_16(df: pd.DataFrame):
    """16. Park sensors have the highest average foot traffic among zones (≈1,027 persons)."""
    zone_means = df.groupby("zone")["foot_traffic"].mean()
    highest_zone = zone_means.idxmax()
    highest_value = zone_means.max()
    truth = (highest_zone == "park") and abs(highest_value - 1027) <= 20
    expl = f"Zone foot traffic averages: {', '.join([f'{z}:{v:.2f}' for z,v in zone_means.items()])}. Highest = {highest_zone} ({highest_value:.2f})."
    return truth, expl

def stmt_17(df: pd.DataFrame):
    """17. All sensors with average humidity above 66 % are located in the downtown zone."""
    high_hum = df[df["avg_humidity"] > 66]
    condition = high_hum["zone"] == "downtown"
    truth = condition.all()
    if truth:
        expl = f"All {len(high_hum)} sensors with humidity > 66 % are downtown."
    else:
        viol = high_hum[~condition]
        expl = f"{len(viol)} sensors violate (ids: {', '.join(viol['sensor_id'].astype(str))})."
    return truth, expl

def stmt_18(df: pd.DataFrame):
    """18. The sensor with the lowest power consumption is SN067012, using 120.4 kWh."""
    min_row = df.loc[df["power_use_kwh"].idxmin()]
    truth = (min_row["sensor_id"] == "SN067012") and abs(min_row["power_use_kwh"] - 120.4) < 0.01
    if truth:
        expl = "SN067012 indeed has the lowest power consumption (120.4 kWh)."
    else:
        expl = f"Lowest power consumption is sensor {min_row['sensor_id']} with {min_row['power_use_kwh']} kWh."
    return truth, expl

def stmt_19(df: pd.DataFrame):
    """19. The residential sensor with the lowest foot traffic is SN067014 with 598 persons."""
    residential = df[df["zone"] == "residential"]
    min_row = residential.loc[residential["foot_traffic"].idxmin()]
    truth = (min_row["sensor_id"] == "SN067014") and min_row["foot_traffic"] == 598
    if truth:
        expl = "SN067014 is the residential sensor with the lowest foot traffic (598)."
    else:
        expl = f"Lowest residential foot traffic is sensor {min_row['sensor_id']} with {min_row['foot_traffic']}."
    return truth, expl

def stmt_20(df: pd.DataFrame):
    """20. All downtown sensors have power usage below 450 kWh."""
    downtown = df[df["zone"] == "downtown"]
    condition = downtown["power_use_kwh"] < 450
    truth = condition.all()
    if truth:
        expl = f"All {len(downtown)} downtown sensors have power usage < 450 kWh."
    else:
        viol = downtown[~condition]
        expl = f"{len(viol)} downtown sensors violate (ids: {', '.join(viol['sensor_id'].astype(str))})."
    return truth, expl

def main():
    df = pd.read_csv("./GPT-3-Tables/table_67.csv")
    # Convert numeric columns
    numeric_cols = ["avg_temp_c", "avg_humidity", "pm25", "noise_db", "foot_traffic", "power_use_kwh"]
    for col in numeric_cols:
        df[col] = pd.to_numeric(df[col], errors="coerce")
    # Ensure sensor_id is string
    df["sensor_id"] = df["sensor_id"].astype(str)
    # Normalize zone strings
    df["zone"] = df["zone"].astype(str).str.lower()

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