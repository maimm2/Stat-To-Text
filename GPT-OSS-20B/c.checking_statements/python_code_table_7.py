import pandas as pd

def print_result(statement_no: int, description: str, truth: bool, explanation: str):
    status = "TRUE" if truth else "FALSE"
    print(f"\nStatement {statement_no}: {status}")
    print(f"  - {description}")
    print(f"  - Explanation: {explanation}")

def stmt_1(df: pd.DataFrame):
    """1. All industrial sensors have noise_db greater than 60 dB."""
    industrial = df[df["zone"].str.lower() == "industrial"]
    condition = industrial["noise_db"] > 60
    truth = condition.all()
    if truth:
        expl = f"All {len(industrial)} industrial sensors have noise_db > 60 dB."
    else:
        viol = industrial[~condition]
        expl = f"{len(viol)} industrial sensors violate the rule (noise_db: {', '.join(map(str, viol['noise_db'].tolist()))})."
    return truth, expl

def stmt_2(df: pd.DataFrame):
    """2. All downtown sensors have avg_humidity at least 52.3%."""
    downtown = df[df["zone"].str.lower() == "downtown"]
    condition = downtown["avg_humidity"] >= 52.3
    truth = condition.all()
    if truth:
        expl = f"All {len(downtown)} downtown sensors have avg_humidity >= 52.3%."
    else:
        viol = downtown[~condition]
        expl = f"{len(viol)} downtown sensors violate the rule (avg_humidity: {', '.join(map(str, viol['avg_humidity'].tolist()))})."
    return truth, expl

def stmt_3(df: pd.DataFrame):
    """3. All park sensors have avg_temp_c at most 26°C."""
    park = df[df["zone"].str.lower() == "park"]
    condition = park["avg_temp_c"] <= 26
    truth = condition.all()
    if truth:
        expl = f"All {len(park)} park sensors have avg_temp_c <= 26°C."
    else:
        viol = park[~condition]
        expl = f"{len(viol)} park sensors violate the rule (avg_temp_c: {', '.join(map(str, viol['avg_temp_c'].tolist()))})."
    return truth, expl

def stmt_4(df: pd.DataFrame):
    """4. All residential sensors have foot_traffic between 814 and 1252."""
    residential = df[df["zone"].str.lower() == "residential"]
    condition = residential["foot_traffic"].between(814, 1252, inclusive="both")
    truth = condition.all()
    if truth:
        expl = f"All {len(residential)} residential sensors have foot_traffic between 814 and 1252."
    else:
        viol = residential[~condition]
        expl = f"{len(viol)} residential sensors violate the rule (foot_traffic: {', '.join(map(str, viol['foot_traffic'].tolist()))})."
    return truth, expl

def stmt_5(df: pd.DataFrame):
    """5. All industrial sensors have pm25 below 22 µg/m³."""
    industrial = df[df["zone"].str.lower() == "industrial"]
    condition = industrial["pm25"] < 22
    truth = condition.all()
    if truth:
        expl = f"All {len(industrial)} industrial sensors have pm25 < 22 µg/m³."
    else:
        viol = industrial[~condition]
        expl = f"{len(viol)} industrial sensors violate the rule (pm25: {', '.join(map(str, viol['pm25'].tolist()))})."
    return truth, expl

def stmt_6(df: pd.DataFrame):
    """6. All residential sensors record avg_temp_c below 25°C."""
    residential = df[df["zone"].str.lower() == "residential"]
    condition = residential["avg_temp_c"] < 25
    truth = condition.all()
    if truth:
        expl = f"All {len(residential)} residential sensors have avg_temp_c < 25°C."
    else:
        viol = residential[~condition]
        expl = f"{len(viol)} residential sensors violate the rule (avg_temp_c: {', '.join(map(str, viol['avg_temp_c'].tolist()))})."
    return truth, expl

def stmt_7(df: pd.DataFrame):
    """7. The sensor with the highest noise_db is SN007008, recording 71.3 dB."""
    max_row = df.loc[df["noise_db"].idxmax()]
    truth = (max_row["sensor_id"] == "SN007008") and abs(max_row["noise_db"] - 71.3) < 0.1
    if truth:
        expl = f"Sensor {max_row['sensor_id']} has the highest noise_db of {max_row['noise_db']} dB."
    else:
        expl = f"Highest noise_db is {max_row['noise_db']} dB at sensor {max_row['sensor_id']}, not SN007008 with 71.3 dB."
    return truth, expl

def stmt_8(df: pd.DataFrame):
    """8. The sensor with the lowest power_use_kwh is SN007015, at 136.2 kWh."""
    min_row = df.loc[df["power_use_kwh"].idxmin()]
    truth = (min_row["sensor_id"] == "SN007015") and abs(min_row["power_use_kwh"] - 136.2) < 0.1
    if truth:
        expl = f"Sensor {min_row['sensor_id']} has the lowest power_use_kwh of {min_row['power_use_kwh']} kWh."
    else:
        expl = f"Lowest power_use_kwh is {min_row['power_use_kwh']} kWh at sensor {min_row['sensor_id']}, not SN007015 with 136.2 kWh."
    return truth, expl

def stmt_9(df: pd.DataFrame):
    """9. The sensor with the highest foot_traffic is SN007008, with 1425 people."""
    max_row = df.loc[df["foot_traffic"].idxmax()]
    truth = (max_row["sensor_id"] == "SN007008") and abs(max_row["foot_traffic"] - 1425) < 1
    if truth:
        expl = f"Sensor {max_row['sensor_id']} has the highest foot_traffic of {max_row['foot_traffic']} people."
    else:
        expl = f"Highest foot_traffic is {max_row['foot_traffic']} people at sensor {max_row['sensor_id']}, not SN007008 with 1425."
    return truth, expl

def stmt_10(df: pd.DataFrame):
    """10. The sensor with the lowest foot_traffic is SN007009, with 525 people."""
    min_row = df.loc[df["foot_traffic"].idxmin()]
    truth = (min_row["sensor_id"] == "SN007009") and abs(min_row["foot_traffic"] - 525) < 1
    if truth:
        expl = f"Sensor {min_row['sensor_id']} has the lowest foot_traffic of {min_row['foot_traffic']} people."
    else:
        expl = f"Lowest foot_traffic is {min_row['foot_traffic']} people at sensor {min_row['sensor_id']}, not SN007009 with 525."
    return truth, expl

def stmt_11(df: pd.DataFrame):
    """11. The sensor with the highest pm25 is SN007013, measuring 34.5 µg/m³."""
    max_row = df.loc[df["pm25"].idxmax()]
    truth = (max_row["sensor_id"] == "SN007013") and abs(max_row["pm25"] - 34.5) < 0.1
    if truth:
        expl = f"Sensor {max_row['sensor_id']} has the highest pm25 of {max_row['pm25']} µg/m³."
    else:
        expl = f"Highest pm25 is {max_row['pm25']} µg/m³ at sensor {max_row['sensor_id']}, not SN007013 with 34.5."
    return truth, expl

def stmt_12(df: pd.DataFrame):
    """12. The sensor with the lowest pm25 is SN007014, at 9.6 µg/m³."""
    min_row = df.loc[df["pm25"].idxmin()]
    truth = (min_row["sensor_id"] == "SN007014") and abs(min_row["pm25"] - 9.6) < 0.1
    if truth:
        expl = f"Sensor {min_row['sensor_id']} has the lowest pm25 of {min_row['pm25']} µg/m³."
    else:
        expl = f"Lowest pm25 is {min_row['pm25']} µg/m³ at sensor {min_row['sensor_id']}, not SN007014 with 9.6."
    return truth, expl

def stmt_13(df: pd.DataFrame):
    """13. The sensor with the highest avg_humidity is SN007013, at 63.1%."""
    max_row = df.loc[df["avg_humidity"].idxmax()]
    truth = (max_row["sensor_id"] == "SN007013") and abs(max_row["avg_humidity"] - 63.1) < 0.1
    if truth:
        expl = f"Sensor {max_row['sensor_id']} has the highest avg_humidity of {max_row['avg_humidity']}%."
    else:
        expl = f"Highest avg_humidity is {max_row['avg_humidity']}% at sensor {max_row['sensor_id']}, not SN007013 with 63.1%."
    return truth, expl

def stmt_14(df: pd.DataFrame):
    """14. The sensor with the lowest avg_humidity is SN007010, at 50.2%."""
    min_row = df.loc[df["avg_humidity"].idxmin()]
    truth = (min_row["sensor_id"] == "SN007010") and abs(min_row["avg_humidity"] - 50.2) < 0.1
    if truth:
        expl = f"Sensor {min_row['sensor_id']} has the lowest avg_humidity of {min_row['avg_humidity']}%."
    else:
        expl = f"Lowest avg_humidity is {min_row['avg_humidity']}% at sensor {min_row['sensor_id']}, not SN007010 with 50.2%."
    return truth, expl

def stmt_15(df: pd.DataFrame):
    """15. All park sensors have noise_db between 57.0 and 75.6 dB."""
    park = df[df["zone"].str.lower() == "park"]
    condition = park["noise_db"].between(57.0, 75.6, inclusive="both")
    truth = condition.all()
    if truth:
        expl = f"All {len(park)} park sensors have noise_db between 57.0 and 75.6 dB."
    else:
        viol = park[~condition]
        expl = f"{len(viol)} park sensors violate the rule (noise_db: {', '.join(map(str, viol['noise_db'].tolist()))})."
    return truth, expl

def stmt_16(df: pd.DataFrame):
    """16. All industrial sensors have power_use_kwh between 205.3 and 445.4 kWh."""
    industrial = df[df["zone"].str.lower() == "industrial"]
    condition = industrial["power_use_kwh"].between(205.3, 445.4, inclusive="both")
    truth = condition.all()
    if truth:
        expl = f"All {len(industrial)} industrial sensors have power_use_kwh between 205.3 and 445.4 kWh."
    else:
        viol = industrial[~condition]
        expl = f"{len(viol)} industrial sensors violate the rule (power_use_kwh: {', '.join(map(str, viol['power_use_kwh'].tolist()))})."
    return truth, expl

def stmt_17(df: pd.DataFrame):
    """17. The average foot_traffic for downtown sensors is about 1019 people."""
    downtown = df[df["zone"].str.lower() == "downtown"]
    avg = downtown["foot_traffic"].mean()
    truth = abs(avg - 1019) <= 5
    if truth:
        expl = f"Average foot_traffic is {avg:.1f} people, within 5 of 1019."
    else:
        expl = f"Average foot_traffic is {avg:.1f} people, which is not within 5 of 1019."
    return truth, expl

def stmt_18(df: pd.DataFrame):
    """18. The average power_use_kwh for residential sensors is about 291 kWh."""
    residential = df[df["zone"].str.lower() == "residential"]
    avg = residential["power_use_kwh"].mean()
    truth = abs(avg - 291) <= 5
    if truth:
        expl = f"Average power_use_kwh is {avg:.1f} kWh, within 5 of 291."
    else:
        expl = f"Average power_use_kwh is {avg:.1f} kWh, which is not within 5 of 291."
    return truth, expl

def stmt_19(df: pd.DataFrame):
    """19. The highest avg_temp_c recorded is 26.0°C, observed by sensors SN007003 and SN007004."""
    max_val = df["avg_temp_c"].max()
    sensors = df[df["avg_temp_c"] == max_val]["sensor_id"].tolist()
    truth = abs(max_val - 26.0) < 0.1 and set(sensors) == {"SN007003", "SN007004"}
    if truth:
        expl = f"Highest avg_temp_c is {max_val}°C at sensors {', '.join(sensors)}."
    else:
        expl = f"Highest avg_temp_c is {max_val}°C at sensors {', '.join(sensors)}, not 26.0°C at SN007003 and SN007004."
    return truth, expl

def stmt_20(df: pd.DataFrame):
    """20. The lowest avg_temp_c recorded is 21.2°C, observed by sensor SN007010."""
    min_val = df["avg_temp_c"].min()
    sensors = df[df["avg_temp_c"] == min_val]["sensor_id"].tolist()
    truth = abs(min_val - 21.2) < 0.1 and sensors == ["SN007010"]
    if truth:
        expl = f"Lowest avg_temp_c is {min_val}°C at sensor {sensors[0]}."
    else:
        expl = f"Lowest avg_temp_c is {min_val}°C at sensor(s) {', '.join(sensors)}, not 21.2°C at SN007010."
    return truth, expl

def main():
    df = pd.read_csv("/content/drive/MyDrive/PhD2020/Year6/Spring2026/RA2026/July_Final_Setup_Results/GPT-3-Tables/table_7.csv")

    # Convert numeric columns safely
    for col in df.columns:
        if col not in ["sensor_id", "zone"]:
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