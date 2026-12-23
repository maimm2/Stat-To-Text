import pandas as pd

def print_result(statement_no: int, description: str, truth: bool, explanation: str):
    status = "TRUE" if truth else "FALSE"
    print(f"\nStatement {statement_no}: {status}")
    print(f"  - {description}")
    print(f"  - Explanation: {explanation}")

def stmt_1(df: pd.DataFrame):
    """1. All park sensors have an average temperature above 20 degrees Celsius."""
    park = df[df["zone"] == "park"]
    condition = park["avg_temp_c"] > 20
    truth = condition.all()
    if truth:
        expl = f"All {len(park)} park sensors have avg_temp_c > 20."
    else:
        viol = park[~condition]
        expl = f"{len(viol)} park sensors violate the rule (avg_temp_c: {', '.join(map(str, viol['avg_temp_c'].tolist()))})."
    return truth, expl

def stmt_2(df: pd.DataFrame):
    """2. All downtown sensors have a PM2.5 concentration below 30 micrograms per cubic meter."""
    downtown = df[df["zone"] == "downtown"]
    condition = downtown["pm25"] < 30
    truth = condition.all()
    if truth:
        expl = f"All {len(downtown)} downtown sensors have pm25 < 30."
    else:
        viol = downtown[~condition]
        expl = f"{len(viol)} downtown sensors violate the rule (pm25: {', '.join(map(str, viol['pm25'].tolist()))})."
    return truth, expl

def stmt_3(df: pd.DataFrame):
    """3. All residential sensors have a noise level below 70 decibels."""
    residential = df[df["zone"] == "residential"]
    condition = residential["noise_db"] < 70
    truth = condition.all()
    if truth:
        expl = f"All {len(residential)} residential sensors have noise_db < 70."
    else:
        viol = residential[~condition]
        expl = f"{len(viol)} residential sensors violate the rule (noise_db: {', '.join(map(str, viol['noise_db'].tolist()))})."
    return truth, expl

def stmt_4(df: pd.DataFrame):
    """4. All industrial sensors have foot traffic below 1,000 people."""
    industrial = df[df["zone"] == "industrial"]
    condition = industrial["foot_traffic"] < 1000
    truth = condition.all()
    if truth:
        expl = f"All {len(industrial)} industrial sensors have foot_traffic < 1000."
    else:
        viol = industrial[~condition]
        expl = f"{len(viol)} industrial sensors violate the rule (foot_traffic: {', '.join(map(str, viol['foot_traffic'].tolist()))})."
    return truth, expl

def stmt_5(df: pd.DataFrame):
    """5. All sensors with an average humidity above 60 percent have a noise level above 45 decibels."""
    subset = df[df["avg_humidity"] > 60]
    condition = subset["noise_db"] > 45
    truth = condition.all()
    if truth:
        expl = f"All {len(subset)} sensors with avg_humidity > 60 have noise_db > 45."
    else:
        viol = subset[~condition]
        expl = f"{len(viol)} sensors violate the rule (noise_db: {', '.join(map(str, viol['noise_db'].tolist()))})."
    return truth, expl

def stmt_6(df: pd.DataFrame):
    """6. There exists a park sensor with foot traffic greater than 1,400 people."""
    subset = df[(df["zone"] == "park") & (df["foot_traffic"] > 1400)]
    truth = not subset.empty
    if truth:
        expl = f"Found {len(subset)} park sensor(s) with foot_traffic > 1400."
    else:
        expl = "No park sensor has foot_traffic > 1400."
    return truth, expl

def stmt_7(df: pd.DataFrame):
    """7. There exists a residential sensor with power usage less than 200 kilowatt-hours."""
    subset = df[(df["zone"] == "residential") & (df["power_use_kwh"] < 200)]
    truth = not subset.empty
    if truth:
        expl = f"Found {len(subset)} residential sensor(s) with power_use_kwh < 200."
    else:
        expl = "No residential sensor has power_use_kwh < 200."
    return truth, expl

def stmt_8(df: pd.DataFrame):
    """8. There exists an industrial sensor with an average temperature above 25 degrees Celsius."""
    subset = df[(df["zone"] == "industrial") & (df["avg_temp_c"] > 25)]
    truth = not subset.empty
    if truth:
        expl = f"Found {len(subset)} industrial sensor(s) with avg_temp_c > 25."
    else:
        expl = "No industrial sensor has avg_temp_c > 25."
    return truth, expl

def stmt_9(df: pd.DataFrame):
    """9. There exists a downtown sensor with a noise level equal to 55 decibels."""
    subset = df[(df["zone"] == "downtown") & (df["noise_db"] == 55)]
    truth = not subset.empty
    if truth:
        expl = f"Found {len(subset)} downtown sensor(s) with noise_db == 55."
    else:
        expl = "No downtown sensor has noise_db == 55."
    return truth, expl

def stmt_10(df: pd.DataFrame):
    """10. There exists a park sensor with a PM2.5 concentration below 10 micrograms per cubic meter."""
    subset = df[(df["zone"] == "park") & (df["pm25"] < 10)]
    truth = not subset.empty
    if truth:
        expl = f"Found {len(subset)} park sensor(s) with pm25 < 10."
    else:
        expl = "No park sensor has pm25 < 10."
    return truth, expl

def stmt_11(df: pd.DataFrame):
    """11. Most sensors have foot traffic above 600 people."""
    condition = df["foot_traffic"] > 600
    proportion = condition.mean()
    truth = proportion > 0.5
    if truth:
        expl = f"{proportion*100:.1f}% of sensors ( {int(condition.sum())} out of {len(df)} ) have foot_traffic > 600."
    else:
        expl = f"{proportion*100:.1f}% of sensors ( {int(condition.sum())} out of {len(df)} ) have foot_traffic > 600."
    return truth, expl

def stmt_12(df: pd.DataFrame):
    """12. Most sensors have an average temperature below 28 degrees Celsius."""
    condition = df["avg_temp_c"] < 28
    proportion = condition.mean()
    truth = proportion > 0.5
    if truth:
        expl = f"{proportion*100:.1f}% of sensors ( {int(condition.sum())} out of {len(df)} ) have avg_temp_c < 28."
    else:
        expl = f"{proportion*100:.1f}% of sensors ( {int(condition.sum())} out of {len(df)} ) have avg_temp_c < 28."
    return truth, expl

def stmt_13(df: pd.DataFrame):
    """13. Most sensors have a noise level below 70 decibels."""
    condition = df["noise_db"] < 70
    proportion = condition.mean()
    truth = proportion > 0.5
    if truth:
        expl = f"{proportion*100:.1f}% of sensors ( {int(condition.sum())} out of {len(df)} ) have noise_db < 70."
    else:
        expl = f"{proportion*100:.1f}% of sensors ( {int(condition.sum())} out of {len(df)} ) have noise_db < 70."
    return truth, expl

def stmt_14(df: pd.DataFrame):
    """14. No sensor has a PM2.5 concentration greater than 35 micrograms per cubic meter."""
    condition = df["pm25"] <= 35
    truth = condition.all()
    if truth:
        expl = "All sensors have pm25 <= 35."
    else:
        viol = df[~condition]
        expl = f"{len(viol)} sensors violate the rule (pm25: {', '.join(map(str, viol['pm25'].tolist()))})."
    return truth, expl

def stmt_15(df: pd.DataFrame):
    """15. No sensor has a noise level less than 30 decibels."""
    condition = df["noise_db"] >= 30
    truth = condition.all()
    if truth:
        expl = "All sensors have noise_db >= 30."
    else:
        viol = df[~condition]
        expl = f"{len(viol)} sensors violate the rule (noise_db: {', '.join(map(str, viol['noise_db'].tolist()))})."
    return truth, expl

def stmt_16(df: pd.DataFrame):
    """16. No sensor has power usage less than 100 kilowatt-hours."""
    condition = df["power_use_kwh"] >= 100
    truth = condition.all()
    if truth:
        expl = "All sensors have power_use_kwh >= 100."
    else:
        viol = df[~condition]
        expl = f"{len(viol)} sensors violate the rule (power_use_kwh: {', '.join(map(str, viol['power_use_kwh'].tolist()))})."
    return truth, expl

def stmt_17(df: pd.DataFrame):
    """17. If a sensor is located in the park, then its average temperature is above 20 degrees Celsius."""
    subset = df[df["zone"] == "park"]
    condition = subset["avg_temp_c"] > 20
    truth = condition.all()
    if truth:
        expl = f"All {len(subset)} park sensors have avg_temp_c > 20."
    else:
        viol = subset[~condition]
        expl = f"{len(viol)} park sensors violate the rule (avg_temp_c: {', '.join(map(str, viol['avg_temp_c'].tolist()))})."
    return truth, expl

def stmt_18(df: pd.DataFrame):
    """18. If a sensor has a noise level above 70 decibels, then its average humidity is below 65 percent."""
    subset = df[df["noise_db"] > 70]
    condition = subset["avg_humidity"] < 65
    truth = subset.empty or condition.all()
    if truth:
        expl = f"All {len(subset)} sensors with noise_db > 70 have avg_humidity < 65."
    else:
        viol = subset[~condition]
        expl = f"{len(viol)} sensors violate the rule (avg_humidity: {', '.join(map(str, viol['avg_humidity'].tolist()))})."
    return truth, expl

def stmt_19(df: pd.DataFrame):
    """19. If a sensor has a PM2.5 concentration below 10 micrograms per cubic meter, then its noise level is below 45 decibels."""
    subset = df[df["pm25"] < 10]
    condition = subset["noise_db"] < 45
    truth = subset.empty or condition.all()
    if truth:
        expl = f"All {len(subset)} sensors with pm25 < 10 have noise_db < 45."
    else:
        viol = subset[~condition]
        expl = f"{len(viol)} sensors violate the rule (noise_db: {', '.join(map(str, viol['noise_db'].tolist()))})."
    return truth, expl

def stmt_20(df: pd.DataFrame):
    """20. If a sensor has foot traffic above 1,200 people, then its average temperature is below 28 degrees Celsius."""
    subset = df[df["foot_traffic"] > 1200]
    condition = subset["avg_temp_c"] < 28
    truth = subset.empty or condition.all()
    if truth:
        expl = f"All {len(subset)} sensors with foot_traffic > 1200 have avg_temp_c < 28."
    else:
        viol = subset[~condition]
        expl = f"{len(viol)} sensors violate the rule (avg_temp_c: {', '.join(map(str, viol['avg_temp_c'].tolist()))})."
    return truth, expl

def main():
    df = pd.read_csv("/content/drive/MyDrive/PhD2020/Year6/Spring2026/RA2026/July_Final_Setup_Results/GPT-3-Tables/table_77.csv")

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