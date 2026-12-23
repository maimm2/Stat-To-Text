import pandas as pd

def print_result(statement_no: int, description: str, truth: bool, explanation: str):
    status = "TRUE" if truth else "FALSE"
    print(f"\nStatement {statement_no}: {status}")
    print(f"  - {description}")
    print(f"  - Explanation: {explanation}")

def stmt_1(df: pd.DataFrame):
    """1. All residential sensors have an average temperature below 26 °C."""
    residential = df[df["zone"] == "residential"]
    condition = residential["avg_temp_c"] < 26
    truth = condition.all()
    if truth:
        expl = f"All {len(residential)} residential sensors have avg_temp_c < 26°C."
    else:
        viol = residential[~condition]
        temps = ", ".join(map(str, viol["avg_temp_c"].tolist()))
        expl = f"{len(viol)} residential sensors violate the rule (temps: {temps})."
    return truth, expl

def stmt_2(df: pd.DataFrame):
    """2. All downtown sensors have average temperatures between 21.9 °C and 25.0 °C."""
    downtown = df[df["zone"] == "downtown"]
    condition = downtown["avg_temp_c"].between(21.9, 25.0, inclusive="both")
    truth = condition.all()
    if truth:
        expl = f"All {len(downtown)} downtown sensors are within 21.9‑25.0°C."
    else:
        viol = downtown[~condition]
        temps = ", ".join(map(str, viol["avg_temp_c"].tolist()))
        expl = f"{len(viol)} downtown sensors violate the range (temps: {temps})."
    return truth, expl

def stmt_3(df: pd.DataFrame):
    """3. All industrial sensors have average temperatures of 24.3 °C or lower."""
    industrial = df[df["zone"] == "industrial"]
    condition = industrial["avg_temp_c"] <= 24.3
    truth = condition.all()
    if truth:
        expl = f"All {len(industrial)} industrial sensors have avg_temp_c ≤ 24.3°C."
    else:
        viol = industrial[~condition]
        temps = ", ".join(map(str, viol["avg_temp_c"].tolist()))
        expl = f"{len(viol)} industrial sensors exceed 24.3°C (temps: {temps})."
    return truth, expl

def stmt_4(df: pd.DataFrame):
    """4. The park sensor with the highest average temperature records 28.3 °C."""
    park = df[df["zone"] == "park"]
    if park.empty:
        return False, "No park sensors found."
    max_temp = park["avg_temp_c"].max()
    truth = abs(max_temp - 28.3) < 1e-6
    if truth:
        expl = f"The highest park temperature is exactly 28.3°C."
    else:
        expl = f"The highest park temperature is {max_temp}°C, not 28.3°C."
    return truth, expl

def stmt_5(df: pd.DataFrame):
    """5. The highest PM2.5 reading in the table is 34.7 µg/m³ at a park sensor."""
    max_pm = df["pm25"].max()
    rows = df[df["pm25"] == max_pm]
    truth = (abs(max_pm - 34.7) < 1e-6) and all(rows["zone"] == "park")
    if truth:
        expl = f"Maximum PM2.5 is 34.7 µg/m³ and occurs at park sensor(s)."
    else:
        zones = ", ".join(rows["zone"].unique())
        expl = f"Maximum PM2.5 is {max_pm} µg/m³ in zone(s): {zones}, not 34.7 µg/m³ at a park."
    return truth, expl

def stmt_6(df: pd.DataFrame):
    """6. The lowest PM2.5 reading is 11.2 µg/m³ at a downtown sensor."""
    min_pm = df["pm25"].min()
    rows = df[df["pm25"] == min_pm]
    truth = (abs(min_pm - 11.2) < 1e-6) and all(rows["zone"] == "downtown")
    if truth:
        expl = f"Minimum PM2.5 is 11.2 µg/m³ and occurs at downtown sensor(s)."
    else:
        zones = ", ".join(rows["zone"].unique())
        expl = f"Minimum PM2.5 is {min_pm} µg/m³ in zone(s): {zones}, not 11.2 µg/m³ at downtown."
    return truth, expl

def stmt_7(df: pd.DataFrame):
    """7. The maximum noise level recorded is 75.2 dB at a downtown sensor."""
    max_noise = df["noise_db"].max()
    rows = df[df["noise_db"] == max_noise]
    truth = (abs(max_noise - 75.2) < 1e-6) and all(rows["zone"] == "downtown")
    if truth:
        expl = f"Maximum noise is 75.2 dB and occurs at downtown sensor(s)."
    else:
        zones = ", ".join(rows["zone"].unique())
        expl = f"Maximum noise is {max_noise} dB in zone(s): {zones}, not 75.2 dB at downtown."
    return truth, expl

def stmt_8(df: pd.DataFrame):
    """8. The minimum noise level recorded is 42.3 dB at a park sensor."""
    min_noise = df["noise_db"].min()
    rows = df[df["noise_db"] == min_noise]
    truth = (abs(min_noise - 42.3) < 1e-6) and all(rows["zone"] == "park")
    if truth:
        expl = f"Minimum noise is 42.3 dB and occurs at park sensor(s)."
    else:
        zones = ", ".join(rows["zone"].unique())
        expl = f"Minimum noise is {min_noise} dB in zone(s): {zones}, not 42.3 dB at park."
    return truth, expl

def stmt_9(df: pd.DataFrame):
    """9. The industrial sensor records the highest foot traffic of 1,364 visitors."""
    max_foot = df["foot_traffic"].max()
    rows = df[df["foot_traffic"] == max_foot]
    truth = (max_foot == 1364) and all(rows["zone"] == "industrial")
    if truth:
        expl = f"Highest foot traffic is 1,364 and belongs to industrial sensor(s)."
    else:
        zones = ", ".join(rows["zone"].unique())
        expl = f"Highest foot traffic is {max_foot} in zone(s): {zones}, not 1,364 in industrial."
    return truth, expl

def stmt_10(df: pd.DataFrame):
    """10. The downtown sensor with the lowest foot traffic records 439 visitors."""
    downtown = df[df["zone"] == "downtown"]
    if downtown.empty:
        return False, "No downtown sensors found."
    min_foot = downtown["foot_traffic"].min()
    truth = min_foot == 439
    if truth:
        expl = f"Lowest downtown foot traffic is exactly 439 visitors."
    else:
        expl = f"Lowest downtown foot traffic is {min_foot}, not 439."
    return truth, expl

def stmt_11(df: pd.DataFrame):
    """11. The residential sensor SN087001 has the highest power consumption of 433.6 kWh."""
    target = df[df["sensor_id"] == "SN087001"]
    if target.empty:
        return False, "Sensor SN087001 not found."
    max_power = df["power_use_kwh"].max()
    truth = (abs(target["power_use_kwh"].iloc[0] - 433.6) < 1e-6) and (abs(max_power - 433.6) < 1e-6)
    if truth:
        expl = f"SN087001 has power_use_kwh 433.6 kWh and is the maximum."
    else:
        expl = f"SN087001 power_use_kwh = {target['power_use_kwh'].iloc[0]}, max in table = {max_power}."
    return truth, expl

def stmt_12(df: pd.DataFrame):
    """12. The downtown sensor SN087012 has the lowest power consumption of 155.9 kWh."""
    target = df[df["sensor_id"] == "SN087012"]
    if target.empty:
        return False, "Sensor SN087012 not found."
    min_power = df["power_use_kwh"].min()
    truth = (abs(target["power_use_kwh"].iloc[0] - 155.9) < 1e-6) and (abs(min_power - 155.9) < 1e-6)
    if truth:
        expl = f"SN087012 has power_use_kwh 155.9 kWh and is the minimum."
    else:
        expl = f"SN087012 power_use_kwh = {target['power_use_kwh'].iloc[0]}, min in table = {min_power}."
    return truth, expl

def stmt_13(df: pd.DataFrame):
    """13. All sensors with average temperature of at least 28 °C are located in parks."""
    high_temp = df[df["avg_temp_c"] >= 28]
    if high_temp.empty:
        return True, "No sensors have avg_temp_c >= 28°C."
    truth = (high_temp["zone"] == "park").all()
    if truth:
        expl = f"All {len(high_temp)} sensors with >=28°C are in parks."
    else:
        viol = high_temp[high_temp["zone"] != "park"]
        ids = ", ".join(viol["sensor_id"].tolist())
        expl = f"Sensors {ids} have >=28°C but are not in parks."
    return truth, expl

def stmt_14(df: pd.DataFrame):
    """14. All sensors with PM2.5 greater than 30 µg/m³ are in residential or park zones."""
    high_pm = df[df["pm25"] > 30]
    if high_pm.empty:
        return True, "No sensors have PM2.5 > 30 µg/m³."
    allowed = {"residential", "park"}
    truth = high_pm["zone"].isin(allowed).all()
    if truth:
        expl = f"All {len(high_pm)} high PM2.5 sensors are in allowed zones."
    else:
        viol = high_pm[~high_pm["zone"].isin(allowed)]
        ids = ", ".join(viol["sensor_id"].tolist())
        expl = f"Sensors {ids} have PM2.5 >30 µg/m³ in disallowed zones."
    return truth, expl

def stmt_15(df: pd.DataFrame):
    """15. Most sensors (13 out of 15) have average humidity above 50 %."""
    total = len(df)
    count = (df["avg_humidity"] > 50).sum()
    truth = (total == 15) and (count == 13)
    if truth:
        expl = f"Exactly 13 of 15 sensors have humidity >50%."
    else:
        expl = f"{count} of {total} sensors have humidity >50% (expected 13 of 15)."
    return truth, expl

def stmt_16(df: pd.DataFrame):
    """16. Most sensors (12 out of 15) have noise levels below 70 dB."""
    total = len(df)
    count = (df["noise_db"] < 70).sum()
    truth = (total == 15) and (count == 12)
    if truth:
        expl = f"Exactly 12 of 15 sensors have noise <70 dB."
    else:
        expl = f"{count} of {total} sensors have noise <70 dB (expected 12 of 15)."
    return truth, expl

def stmt_17(df: pd.DataFrame):
    """17. There exists at least one industrial sensor with foot traffic exceeding 1,000."""
    industrial = df[df["zone"] == "industrial"]
    truth = (industrial["foot_traffic"] > 1000).any()
    if truth:
        expl = "At least one industrial sensor has foot_traffic >1000."
    else:
        expl = "No industrial sensor exceeds 1000 foot traffic."
    return truth, expl

def stmt_18(df: pd.DataFrame):
    """18. There exists at least one residential sensor with power consumption above 400 kWh."""
    residential = df[df["zone"] == "residential"]
    truth = (residential["power_use_kwh"] > 400).any()
    if truth:
        expl = "At least one residential sensor has power_use_kwh >400."
    else:
        expl = "No residential sensor exceeds 400 kWh power consumption."
    return truth, expl

def stmt_19(df: pd.DataFrame):
    """19. No downtown sensor has an average temperature below 21 °C."""
    downtown = df[df["zone"] == "downtown"]
    if downtown.empty:
        return True, "No downtown sensors to violate the rule."
    truth = (downtown["avg_temp_c"] >= 21).all()
    if truth:
        expl = "All downtown sensors have avg_temp_c >= 21°C."
    else:
        viol = downtown[downtown["avg_temp_c"] < 21]
        temps = ", ".join(map(str, viol["avg_temp_c"].tolist()))
        expl = f"Downtown sensors with temps below 21°C: {temps}."
    return truth, expl

def stmt_20(df: pd.DataFrame):
    """20. All sensors with noise levels of at least 75 dB are located in downtown."""
    high_noise = df[df["noise_db"] >= 75]
    if high_noise.empty:
        return True, "No sensors have noise >=75 dB."
    truth = (high_noise["zone"] == "downtown").all()
    if truth:
        expl = f"All {len(high_noise)} sensors with noise >=75 dB are downtown."
    else:
        viol = high_noise[high_noise["zone"] != "downtown"]
        ids = ", ".join(viol["sensor_id"].tolist())
        expl = f"Sensors {ids} have noise >=75 dB but are not downtown."
    return truth, expl

def main():
    df = pd.read_csv("./GPT-3-Tables/table_87.csv")
    # Convert columns to numeric where possible
    for col in ["avg_temp_c", "avg_humidity", "pm25", "noise_db", "foot_traffic", "power_use_kwh"]:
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