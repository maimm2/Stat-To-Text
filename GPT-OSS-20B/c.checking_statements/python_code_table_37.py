import pandas as pd

def print_result(statement_no: int, description: str, truth: bool, explanation: str):
    status = "TRUE" if truth else "FALSE"
    print(f"\nStatement {statement_no}: {status}")
    print(f"  - {description}")
    print(f"  - Explanation: {explanation}")

def stmt_1(df: pd.DataFrame):
    """1. All industrial sensors record PM2.5 greater than 15 µg/m³."""
    industrial = df[df["zone"] == "industrial"]
    if industrial.empty:
        return True, "No industrial sensors to evaluate."
    condition = industrial["pm25"] > 15
    truth = condition.all()
    if truth:
        expl = f"All {len(industrial)} industrial sensors have PM2.5 > 15."
    else:
        viol = industrial[~condition]
        values = viol["pm25"].tolist()
        expl = f"{len(viol)} industrial sensors violate the rule (PM2.5: {', '.join(map(str, values))})."
    return truth, expl

def stmt_2(df: pd.DataFrame):
    """2. All park sensors record an average temperature above 21°C."""
    park = df[df["zone"] == "park"]
    if park.empty:
        return True, "No park sensors to evaluate."
    condition = park["avg_temp_c"] > 21
    truth = condition.all()
    if truth:
        expl = f"All {len(park)} park sensors have avg_temp_c > 21°C."
    else:
        viol = park[~condition]
        temps = viol["avg_temp_c"].tolist()
        expl = f"{len(viol)} park sensors violate the rule (avg_temp_c: {', '.join(map(str, temps))})."
    return truth, expl

def stmt_3(df: pd.DataFrame):
    """3. There exists at least one residential sensor with noise levels exceeding 70 dB."""
    residential = df[df["zone"] == "residential"]
    condition = residential["noise_db"] > 70
    truth = condition.any()
    if truth:
        count = condition.sum()
        expl = f"Found {count} residential sensor(s) with noise_db > 70 dB."
    else:
        expl = "No residential sensor has noise_db > 70 dB."
    return truth, expl

def stmt_4(df: pd.DataFrame):
    """4. There exists at least one downtown sensor with foot traffic exceeding 1,000 people."""
    downtown = df[df["zone"] == "downtown"]
    condition = downtown["foot_traffic"] > 1000
    truth = condition.any()
    if truth:
        count = condition.sum()
        expl = f"Found {count} downtown sensor(s) with foot_traffic > 1000."
    else:
        expl = "No downtown sensor has foot_traffic > 1000."
    return truth, expl

def stmt_5(df: pd.DataFrame):
    """5. Most sensors have average humidity above 55%."""
    total = len(df)
    if total == 0:
        return True, "No sensors to evaluate."
    condition = df["avg_humidity"] > 55
    count = condition.sum()
    truth = count > total / 2
    if truth:
        perc = round(100 * count / total, 1)
        expl = f"{perc}% of sensors have avg_humidity > 55%."
    else:
        perc = round(100 * count / total, 1)
        expl = f"Only {perc}% of sensors have avg_humidity > 55%."
    return truth, expl

def stmt_6(df: pd.DataFrame):
    """6. No sensor records PM2.5 greater than 40 µg/m³."""
    condition = df["pm25"] <= 40
    truth = condition.all()
    if truth:
        expl = "All sensors have PM2.5 <= 40 µg/m³."
    else:
        viol = df[~condition]
        values = viol["pm25"].tolist()
        expl = f"{len(viol)} sensor(s) violate the rule (PM2.5: {', '.join(map(str, values))})."
    return truth, expl

def stmt_7(df: pd.DataFrame):
    """7. If a sensor is in the industrial zone, then its foot traffic is greater than 500."""
    industrial = df[df["zone"] == "industrial"]
    if industrial.empty:
        return True, "No industrial sensors to evaluate."
    condition = industrial["foot_traffic"] > 500
    truth = condition.all()
    if truth:
        expl = f"All {len(industrial)} industrial sensors have foot_traffic > 500."
    else:
        viol = industrial[~condition]
        ft = viol["foot_traffic"].tolist()
        expl = f"{len(viol)} industrial sensor(s) violate the rule (foot_traffic: {', '.join(map(str, ft))})."
    return truth, expl

def stmt_8(df: pd.DataFrame):
    """8. If a sensor has noise levels above 70 dB, then its zone is either park or residential."""
    high_noise = df[df["noise_db"] > 70]
    if high_noise.empty:
        return True, "No sensors with noise_db > 70 dB to evaluate."
    condition = high_noise["zone"].isin(["park", "residential"])
    truth = condition.all()
    if truth:
        expl = f"All {len(high_noise)} sensors with noise_db > 70 dB are in park or residential zones."
    else:
        viol = high_noise[~condition]
        zones = viol["zone"].tolist()
        expl = f"{len(viol)} sensor(s) with noise_db > 70 dB are in zones: {', '.join(zones)}."
    return truth, expl

def stmt_9(df: pd.DataFrame):
    """9. Most sensors have power usage below 350 kWh."""
    total = len(df)
    if total == 0:
        return True, "No sensors to evaluate."
    condition = df["power_use_kwh"] < 350
    count = condition.sum()
    truth = count > total / 2
    if truth:
        perc = round(100 * count / total, 1)
        expl = f"{perc}% of sensors have power_use_kwh < 350 kWh."
    else:
        perc = round(100 * count / total, 1)
        expl = f"Only {perc}% of sensors have power_use_kwh < 350 kWh."
    return truth, expl

def stmt_10(df: pd.DataFrame):
    """10. There exists at least one sensor with an average temperature above 27°C."""
    condition = df["avg_temp_c"] > 27
    truth = condition.any()
    if truth:
        count = condition.sum()
        expl = f"Found {count} sensor(s) with avg_temp_c > 27°C."
    else:
        expl = "No sensor has avg_temp_c > 27°C."
    return truth, expl

def stmt_11(df: pd.DataFrame):
    """11. There exists at least one sensor with PM2.5 below 12 µg/m³."""
    condition = df["pm25"] < 12
    truth = condition.any()
    if truth:
        count = condition.sum()
        expl = f"Found {count} sensor(s) with PM2.5 < 12 µg/m³."
    else:
        expl = "No sensor has PM2.5 < 12 µg/m³."
    return truth, expl

def stmt_12(df: pd.DataFrame):
    """12. All residential sensors have average temperatures between 22°C and 26°C."""
    residential = df[df["zone"] == "residential"]
    if residential.empty:
        return True, "No residential sensors to evaluate."
    condition = residential["avg_temp_c"].between(22, 26, inclusive="both")
    truth = condition.all()
    if truth:
        expl = f"All {len(residential)} residential sensors have avg_temp_c between 22°C and 26°C."
    else:
        viol = residential[~condition]
        temps = viol["avg_temp_c"].tolist()
        expl = f"{len(viol)} residential sensor(s) violate the rule (avg_temp_c: {', '.join(map(str, temps))})."
    return truth, expl

def stmt_13(df: pd.DataFrame):
    """13. All downtown sensors have noise levels between 51 dB and 65 dB."""
    downtown = df[df["zone"] == "downtown"]
    if downtown.empty:
        return True, "No downtown sensors to evaluate."
    condition = downtown["noise_db"].between(51, 65, inclusive="both")
    truth = condition.all()
    if truth:
        expl = f"All {len(downtown)} downtown sensors have noise_db between 51 dB and 65 dB."
    else:
        viol = downtown[~condition]
        noises = viol["noise_db"].tolist()
        expl = f"{len(viol)} downtown sensor(s) violate the rule (noise_db: {', '.join(map(str, noises))})."
    return truth, expl

def stmt_14(df: pd.DataFrame):
    """14. Most sensors have PM2.5 values at or below 30 µg/m³."""
    total = len(df)
    if total == 0:
        return True, "No sensors to evaluate."
    condition = df["pm25"] <= 30
    count = condition.sum()
    truth = count > total / 2
    if truth:
        perc = round(100 * count / total, 1)
        expl = f"{perc}% of sensors have PM2.5 <= 30 µg/m³."
    else:
        perc = round(100 * count / total, 1)
        expl = f"Only {perc}% of sensors have PM2.5 <= 30 µg/m³."
    return truth, expl

def stmt_15(df: pd.DataFrame):
    """15. If a sensor is in the park zone, then its average humidity is below 62%."""
    park = df[df["zone"] == "park"]
    if park.empty:
        return True, "No park sensors to evaluate."
    condition = park["avg_humidity"] < 62
    truth = condition.all()
    if truth:
        expl = f"All {len(park)} park sensors have avg_humidity < 62%."
    else:
        viol = park[~condition]
        hums = viol["avg_humidity"].tolist()
        expl = f"{len(viol)} park sensor(s) violate the rule (avg_humidity: {', '.join(map(str, hums))})."
    return truth, expl

def stmt_16(df: pd.DataFrame):
    """16. There exists at least one sensor with noise levels below 45 dB."""
    condition = df["noise_db"] < 45
    truth = condition.any()
    if truth:
        count = condition.sum()
        expl = f"Found {count} sensor(s) with noise_db < 45 dB."
    else:
        expl = "No sensor has noise_db < 45 dB."
    return truth, expl

def stmt_17(df: pd.DataFrame):
    """17. There exists at least one sensor with average temperature below 23°C."""
    condition = df["avg_temp_c"] < 23
    truth = condition.any()
    if truth:
        count = condition.sum()
        expl = f"Found {count} sensor(s) with avg_temp_c < 23°C."
    else:
        expl = "No sensor has avg_temp_c < 23°C."
    return truth, expl

def stmt_18(df: pd.DataFrame):
    """18. All industrial sensors have average temperatures between 21°C and 27°C."""
    industrial = df[df["zone"] == "industrial"]
    if industrial.empty:
        return True, "No industrial sensors to evaluate."
    condition = industrial["avg_temp_c"].between(21, 27, inclusive="both")
    truth = condition.all()
    if truth:
        expl = f"All {len(industrial)} industrial sensors have avg_temp_c between 21°C and 27°C."
    else:
        viol = industrial[~condition]
        temps = viol["avg_temp_c"].tolist()
        expl = f"{len(viol)} industrial sensor(s) violate the rule (avg_temp_c: {', '.join(map(str, temps))})."
    return truth, expl

def stmt_19(df: pd.DataFrame):
    """19. All sensors with foot traffic greater than 1,200 are located in the park, industrial, or residential zones."""
    high_ft = df[df["foot_traffic"] > 1200]
    if high_ft.empty:
        return True, "No sensors with foot_traffic > 1200 to evaluate."
    condition = high_ft["zone"].isin(["park", "industrial", "residential"])
    truth = condition.all()
    if truth:
        expl = f"All {len(high_ft)} sensors with foot_traffic > 1200 are in allowed zones."
    else:
        viol = high_ft[~condition]
        zones = viol["zone"].tolist()
        expl = f"{len(viol)} sensor(s) with foot_traffic > 1200 are in zones: {', '.join(zones)}."
    return truth, expl

def stmt_20(df: pd.DataFrame):
    """20. If a sensor has noise greater than 70 dB, then its average temperature is above 25°C."""
    high_noise = df[df["noise_db"] > 70]
    if high_noise.empty:
        return True, "No sensors with noise_db > 70 dB to evaluate."
    condition = high_noise["avg_temp_c"] > 25
    truth = condition.all()
    if truth:
        expl = f"All {len(high_noise)} sensors with noise_db > 70 dB have avg_temp_c > 25°C."
    else:
        viol = high_noise[~condition]
        temps = viol["avg_temp_c"].tolist()
        expl = f"{len(viol)} sensor(s) with noise_db > 70 dB have avg_temp_c <= 25°C (values: {', '.join(map(str, temps))})."
    return truth, expl

def main():
    df = pd.read_csv("/content/drive/MyDrive/PhD2020/Year6/Spring2026/RA2026/July_Final_Setup_Results/GPT-3-Tables/table_37.csv")

    # Convert numeric columns safely
    numeric_cols = ["avg_temp_c", "avg_humidity", "pm25", "noise_db", "foot_traffic", "power_use_kwh"]
    for col in numeric_cols:
        if col in df.columns:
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