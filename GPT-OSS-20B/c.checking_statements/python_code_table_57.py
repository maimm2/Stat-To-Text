import pandas as pd

def print_result(statement_no: int, description: str, truth: bool, explanation: str):
    status = "TRUE" if truth else "FALSE"
    print(f"\nStatement {statement_no}: {status}")
    print(f"  - {description}")
    print(f"  - Explanation: {explanation}")

def stmt_1(df: pd.DataFrame):
    """1. All downtown sensors have an average temperature between 20.9°C and 25.5°C."""
    downtown = df[df["zone"] == "downtown"]
    condition = downtown["avg_temp_c"].between(20.9, 25.5, inclusive="both")
    truth = condition.all()
    if truth:
        expl = f"All {len(downtown)} downtown sensors have avg temp between 20.9 and 25.5."
    else:
        viol = downtown[~condition]
        expl = f"{len(viol)} downtown sensors violate the rule (temps: {', '.join(map(str, viol['avg_temp_c'].tolist()))})."
    return truth, expl

def stmt_2(df: pd.DataFrame):
    """2. All industrial sensors have an average humidity below 56%."""
    industrial = df[df["zone"] == "industrial"]
    condition = industrial["avg_humidity"] < 56
    truth = condition.all()
    if truth:
        expl = f"All {len(industrial)} industrial sensors have avg humidity below 56%."
    else:
        viol = industrial[~condition]
        expl = f"{len(viol)} industrial sensors violate the rule (humidity: {', '.join(map(str, viol['avg_humidity'].tolist()))})."
    return truth, expl

def stmt_3(df: pd.DataFrame):
    """3. All park sensors have a PM2.5 concentration between 20.9 µg/m³ and 24.9 µg/m³."""
    park = df[df["zone"] == "park"]
    condition = park["pm25"].between(20.9, 24.9, inclusive="both")
    truth = condition.all()
    if truth:
        expl = f"All {len(park)} park sensors have PM2.5 between 20.9 and 24.9."
    else:
        viol = park[~condition]
        expl = f"{len(viol)} park sensors violate the rule (PM2.5: {', '.join(map(str, viol['pm25'].tolist()))})."
    return truth, expl

def stmt_4(df: pd.DataFrame):
    """4. All residential sensors have a noise level between 41.0 dB and 60.7 dB."""
    residential = df[df["zone"] == "residential"]
    condition = residential["noise_db"].between(41.0, 60.7, inclusive="both")
    truth = condition.all()
    if truth:
        expl = f"All {len(residential)} residential sensors have noise between 41.0 and 60.7 dB."
    else:
        viol = residential[~condition]
        expl = f"{len(viol)} residential sensors violate the rule (noise: {', '.join(map(str, viol['noise_db'].tolist()))})."
    return truth, expl

def stmt_5(df: pd.DataFrame):
    """5. All industrial sensors record foot traffic above 800 people."""
    industrial = df[df["zone"] == "industrial"]
    condition = industrial["foot_traffic"] > 800
    truth = condition.all()
    if truth:
        expl = f"All {len(industrial)} industrial sensors have foot traffic > 800."
    else:
        viol = industrial[~condition]
        expl = f"{len(viol)} industrial sensors violate the rule (foot traffic: {', '.join(map(str, viol['foot_traffic'].tolist()))})."
    return truth, expl

def stmt_6(df: pd.DataFrame):
    """6. Most sensors have an average temperature below 26°C."""
    condition = df["avg_temp_c"] < 26
    proportion = condition.mean()
    truth = proportion > 0.5
    if truth:
        expl = f"{int(proportion*100)}% of sensors have avg temp below 26°C."
    else:
        expl = f"Only {int(proportion*100)}% of sensors have avg temp below 26°C."
    return truth, expl

def stmt_7(df: pd.DataFrame):
    """7. If a sensor is located in a park, then its average humidity is above 50%."""
    park = df[df["zone"] == "park"]
    condition = park["avg_humidity"] > 50
    truth = condition.all()
    if truth:
        expl = f"All {len(park)} park sensors have avg humidity > 50%."
    else:
        viol = park[~condition]
        expl = f"{len(viol)} park sensors violate the rule (humidity: {', '.join(map(str, viol['avg_humidity'].tolist()))})."
    return truth, expl

def stmt_8(df: pd.DataFrame):
    """8. If a sensor is located in a residential zone, then its foot traffic exceeds 400 people."""
    residential = df[df["zone"] == "residential"]
    condition = residential["foot_traffic"] > 400
    truth = condition.all()
    if truth:
        expl = f"All {len(residential)} residential sensors have foot traffic > 400."
    else:
        viol = residential[~condition]
        expl = f"{len(viol)} residential sensors violate the rule (foot traffic: {', '.join(map(str, viol['foot_traffic'].tolist()))})."
    return truth, expl

def stmt_9(df: pd.DataFrame):
    """9. If a sensor is located in an industrial zone, then its PM2.5 concentration is at least 11.6 µg/m³."""
    industrial = df[df["zone"] == "industrial"]
    condition = industrial["pm25"] >= 11.6
    truth = condition.all()
    if truth:
        expl = f"All {len(industrial)} industrial sensors have PM2.5 ≥ 11.6."
    else:
        viol = industrial[~condition]
        expl = f"{len(viol)} industrial sensors violate the rule (PM2.5: {', '.join(map(str, viol['pm25'].tolist()))})."
    return truth, expl

def stmt_10(df: pd.DataFrame):
    """10. If a sensor is located in downtown, then its noise level is above 60 dB."""
    downtown = df[df["zone"] == "downtown"]
    condition = downtown["noise_db"] > 60
    truth = condition.all()
    if truth:
        expl = f"All {len(downtown)} downtown sensors have noise > 60 dB."
    else:
        viol = downtown[~condition]
        expl = f"{len(viol)} downtown sensors violate the rule (noise: {', '.join(map(str, viol['noise_db'].tolist()))})."
    return truth, expl

def stmt_11(df: pd.DataFrame):
    """11. If a sensor is located in downtown, then its power usage is either below 200 kWh or above 300 kWh."""
    downtown = df[df["zone"] == "downtown"]
    condition = (downtown["power_use_kwh"] < 200) | (downtown["power_use_kwh"] > 300)
    truth = condition.all()
    if truth:
        expl = f"All {len(downtown)} downtown sensors have power usage < 200 or > 300 kWh."
    else:
        viol = downtown[~condition]
        expl = f"{len(viol)} downtown sensors violate the rule (power: {', '.join(map(str, viol['power_use_kwh'].tolist()))})."
    return truth, expl

def stmt_12(df: pd.DataFrame):
    """12. If a sensor is located in a park, then its noise level is below 65 dB."""
    park = df[df["zone"] == "park"]
    condition = park["noise_db"] < 65
    truth = condition.all()
    if truth:
        expl = f"All {len(park)} park sensors have noise < 65 dB."
    else:
        viol = park[~condition]
        expl = f"{len(viol)} park sensors violate the rule (noise: {', '.join(map(str, viol['noise_db'].tolist()))})."
    return truth, expl

def stmt_13(df: pd.DataFrame):
    """13. If a sensor is located in an industrial zone, then its average temperature is below 21.5°C."""
    industrial = df[df["zone"] == "industrial"]
    condition = industrial["avg_temp_c"] < 21.5
    truth = condition.all()
    if truth:
        expl = f"All {len(industrial)} industrial sensors have avg temp < 21.5°C."
    else:
        viol = industrial[~condition]
        expl = f"{len(viol)} industrial sensors violate the rule (temp: {', '.join(map(str, viol['avg_temp_c'].tolist()))})."
    return truth, expl

def stmt_14(df: pd.DataFrame):
    """14. If a sensor is located in a residential zone, then its average temperature exceeds 22°C."""
    residential = df[df["zone"] == "residential"]
    condition = residential["avg_temp_c"] > 22
    truth = condition.all()
    if truth:
        expl = f"All {len(residential)} residential sensors have avg temp > 22°C."
    else:
        viol = residential[~condition]
        expl = f"{len(viol)} residential sensors violate the rule (temp: {', '.join(map(str, viol['avg_temp_c'].tolist()))})."
    return truth, expl

def stmt_15(df: pd.DataFrame):
    """15. If a sensor is located in a residential zone, then its average humidity exceeds 50%."""
    residential = df[df["zone"] == "residential"]
    condition = residential["avg_humidity"] > 50
    truth = condition.all()
    if truth:
        expl = f"All {len(residential)} residential sensors have avg humidity > 50%."
    else:
        viol = residential[~condition]
        expl = f"{len(viol)} residential sensors violate the rule (humidity: {', '.join(map(str, viol['avg_humidity'].tolist()))})."
    return truth, expl

def stmt_16(df: pd.DataFrame):
    """16. If a sensor is located in a residential zone, then its power usage is below 440 kWh."""
    residential = df[df["zone"] == "residential"]
    condition = residential["power_use_kwh"] < 440
    truth = condition.all()
    if truth:
        expl = f"All {len(residential)} residential sensors have power usage < 440 kWh."
    else:
        viol = residential[~condition]
        expl = f"{len(viol)} residential sensors violate the rule (power: {', '.join(map(str, viol['power_use_kwh'].tolist()))})."
    return truth, expl

def stmt_17(df: pd.DataFrame):
    """17. There exists at least one industrial sensor with a PM2.5 concentration above 25 µg/m³."""
    industrial = df[df["zone"] == "industrial"]
    condition = industrial["pm25"] > 25
    truth = condition.any()
    if truth:
        count = industrial[condition].shape[0]
        expl = f"Found {count} industrial sensor(s) with PM2.5 > 25 µg/m³."
    else:
        expl = "No industrial sensor has PM2.5 > 25 µg/m³."
    return truth, expl

def stmt_18(df: pd.DataFrame):
    """18. There exists at least one residential sensor with power usage above 400 kWh."""
    residential = df[df["zone"] == "residential"]
    condition = residential["power_use_kwh"] > 400
    truth = condition.any()
    if truth:
        count = residential[condition].shape[0]
        expl = f"Found {count} residential sensor(s) with power usage > 400 kWh."
    else:
        expl = "No residential sensor has power usage > 400 kWh."
    return truth, expl

def stmt_19(df: pd.DataFrame):
    """19. No industrial sensor has a noise level above 45 dB."""
    industrial = df[df["zone"] == "industrial"]
    condition = industrial["noise_db"] <= 45
    truth = condition.all()
    if truth:
        expl = f"All {len(industrial)} industrial sensors have noise ≤ 45 dB."
    else:
        viol = industrial[~condition]
        expl = f"{len(viol)} industrial sensors violate the rule (noise: {', '.join(map(str, viol['noise_db'].tolist()))})."
    return truth, expl

def stmt_20(df: pd.DataFrame):
    """20. No downtown sensor has a PM2.5 concentration above 25.3 µg/m³."""
    downtown = df[df["zone"] == "downtown"]
    condition = downtown["pm25"] <= 25.3
    truth = condition.all()
    if truth:
        expl = f"All {len(downtown)} downtown sensors have PM2.5 ≤ 25.3 µg/m³."
    else:
        viol = downtown[~condition]
        expl = f"{len(viol)} downtown sensors violate the rule (PM2.5: {', '.join(map(str, viol['pm25'].tolist()))})."
    return truth, expl

def main():
    df = pd.read_csv("/content/drive/MyDrive/PhD2020/Year6/Spring2026/RA2026/July_Final_Setup_Results/GPT-3-Tables/table_57.csv")
    # Normalize zone names
    df["zone"] = df["zone"].str.lower()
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