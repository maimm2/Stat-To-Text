import pandas as pd

def print_result(statement_no: int, description: str, truth: bool, explanation: str):
    status = "TRUE" if truth else "FALSE"
    print(f"\nStatement {statement_no}: {status}")
    print(f"  - {description}")
    print(f"  - Explanation: {explanation}")

def stmt_1(df: pd.DataFrame):
    """1. All industrial sensors have avg_temp_c above 20."""
    industrial = df[df["zone"] == "industrial"]
    condition = industrial["avg_temp_c"] > 20
    truth = condition.all()
    if truth:
        expl = f"All {len(industrial)} industrial sensors have avg_temp_c > 20."
    else:
        viol = industrial[~condition]
        vals = ", ".join(map(str, viol["avg_temp_c"].tolist()))
        expl = f"{len(viol)} industrial sensors violate the rule (avg_temp_c: {vals})."
    return truth, expl

def stmt_2(df: pd.DataFrame):
    """2. All industrial sensors have noise_db above 48."""
    industrial = df[df["zone"] == "industrial"]
    condition = industrial["noise_db"] > 48
    truth = condition.all()
    if truth:
        expl = f"All {len(industrial)} industrial sensors have noise_db > 48."
    else:
        viol = industrial[~condition]
        vals = ", ".join(map(str, viol["noise_db"].tolist()))
        expl = f"{len(viol)} industrial sensors violate the rule (noise_db: {vals})."
    return truth, expl

def stmt_3(df: pd.DataFrame):
    """3. All residential sensors have pm25 above 25."""
    residential = df[df["zone"] == "residential"]
    condition = residential["pm25"] > 25
    truth = condition.all()
    if truth:
        expl = f"All {len(residential)} residential sensors have pm25 > 25."
    else:
        viol = residential[~condition]
        vals = ", ".join(map(str, viol["pm25"].tolist()))
        expl = f"{len(viol)} residential sensors violate the rule (pm25: {vals})."
    return truth, expl

def stmt_4(df: pd.DataFrame):
    """4. All park sensors have avg_temp_c below 25."""
    park = df[df["zone"] == "park"]
    condition = park["avg_temp_c"] < 25
    truth = condition.all()
    if truth:
        expl = f"All {len(park)} park sensors have avg_temp_c < 25."
    else:
        viol = park[~condition]
        vals = ", ".join(map(str, viol["avg_temp_c"].tolist()))
        expl = f"{len(viol)} park sensors violate the rule (avg_temp_c: {vals})."
    return truth, expl

def stmt_5(df: pd.DataFrame):
    """5. All sensors with avg_temp_c above 27 have foot_traffic above 1000."""
    cond = df["avg_temp_c"] > 27
    subset = df[cond]
    condition = subset["foot_traffic"] > 1000
    truth = condition.all()
    if truth:
        expl = f"All {len(subset)} sensors with avg_temp_c > 27 have foot_traffic > 1000."
    else:
        viol = subset[~condition]
        vals = ", ".join(map(str, viol["foot_traffic"].tolist()))
        expl = f"{len(viol)} sensors with avg_temp_c > 27 violate the rule (foot_traffic: {vals})."
    return truth, expl

def stmt_6(df: pd.DataFrame):
    """6. All sensors with pm25 below 12 have noise_db below 60."""
    cond = df["pm25"] < 12
    subset = df[cond]
    condition = subset["noise_db"] < 60
    truth = condition.all()
    if truth:
        expl = f"All {len(subset)} sensors with pm25 < 12 have noise_db < 60."
    else:
        viol = subset[~condition]
        vals = ", ".join(map(str, viol["noise_db"].tolist()))
        expl = f"{len(viol)} sensors with pm25 < 12 violate the rule (noise_db: {vals})."
    return truth, expl

def stmt_7(df: pd.DataFrame):
    """7. All sensors with avg_humidity above 60 have noise_db below 70."""
    cond = df["avg_humidity"] > 60
    subset = df[cond]
    condition = subset["noise_db"] < 70
    truth = condition.all()
    if truth:
        expl = f"All {len(subset)} sensors with avg_humidity > 60 have noise_db < 70."
    else:
        viol = subset[~condition]
        vals = ", ".join(map(str, viol["noise_db"].tolist()))
        expl = f"{len(viol)} sensors with avg_humidity > 60 violate the rule (noise_db: {vals})."
    return truth, expl

def stmt_8(df: pd.DataFrame):
    """8. All sensors with noise_db below 60 have avg_humidity above 50."""
    cond = df["noise_db"] < 60
    subset = df[cond]
    condition = subset["avg_humidity"] > 50
    truth = condition.all()
    if truth:
        expl = f"All {len(subset)} sensors with noise_db < 60 have avg_humidity > 50."
    else:
        viol = subset[~condition]
        vals = ", ".join(map(str, viol["avg_humidity"].tolist()))
        expl = f"{len(viol)} sensors with noise_db < 60 violate the rule (avg_humidity: {vals})."
    return truth, expl

def stmt_9(df: pd.DataFrame):
    """9. All sensors with pm25 above 30 have avg_humidity above 50."""
    cond = df["pm25"] > 30
    subset = df[cond]
    condition = subset["avg_humidity"] > 50
    truth = condition.all()
    if truth:
        expl = f"All {len(subset)} sensors with pm25 > 30 have avg_humidity > 50."
    else:
        viol = subset[~condition]
        vals = ", ".join(map(str, viol["avg_humidity"].tolist()))
        expl = f"{len(viol)} sensors with pm25 > 30 violate the rule (avg_humidity: {vals})."
    return truth, expl

def stmt_10(df: pd.DataFrame):
    """10. All sensors with pm25 above 30 have noise_db below 70."""
    cond = df["pm25"] > 30
    subset = df[cond]
    condition = subset["noise_db"] < 70
    truth = condition.all()
    if truth:
        expl = f"All {len(subset)} sensors with pm25 > 30 have noise_db < 70."
    else:
        viol = subset[~condition]
        vals = ", ".join(map(str, viol["noise_db"].tolist()))
        expl = f"{len(viol)} sensors with pm25 > 30 violate the rule (noise_db: {vals})."
    return truth, expl

def stmt_11(df: pd.DataFrame):
    """11. All sensors with avg_temp above 27 have noise_db below 70."""
    cond = df["avg_temp_c"] > 27
    subset = df[cond]
    condition = subset["noise_db"] < 70
    truth = condition.all()
    if truth:
        expl = f"All {len(subset)} sensors with avg_temp_c > 27 have noise_db < 70."
    else:
        viol = subset[~condition]
        vals = ", ".join(map(str, viol["noise_db"].tolist()))
        expl = f"{len(viol)} sensors with avg_temp_c > 27 violate the rule (noise_db: {vals})."
    return truth, expl

def stmt_12(df: pd.DataFrame):
    """12. All sensors with avg_temp above 27 have power_use_kwh above 200."""
    cond = df["avg_temp_c"] > 27
    subset = df[cond]
    condition = subset["power_use_kwh"] > 200
    truth = condition.all()
    if truth:
        expl = f"All {len(subset)} sensors with avg_temp_c > 27 have power_use_kwh > 200."
    else:
        viol = subset[~condition]
        vals = ", ".join(map(str, viol["power_use_kwh"].tolist()))
        expl = f"{len(viol)} sensors with avg_temp_c > 27 violate the rule (power_use_kwh: {vals})."
    return truth, expl

def stmt_13(df: pd.DataFrame):
    """13. All sensors with pm25 above 30 have avg_temp above 20."""
    cond = df["pm25"] > 30
    subset = df[cond]
    condition = subset["avg_temp_c"] > 20
    truth = condition.all()
    if truth:
        expl = f"All {len(subset)} sensors with pm25 > 30 have avg_temp_c > 20."
    else:
        viol = subset[~condition]
        vals = ", ".join(map(str, viol["avg_temp_c"].tolist()))
        expl = f"{len(viol)} sensors with pm25 > 30 violate the rule (avg_temp_c: {vals})."
    return truth, expl

def stmt_14(df: pd.DataFrame):
    """14. All sensors with noise_db above 70 have avg_temp below 25."""
    cond = df["noise_db"] > 70
    subset = df[cond]
    condition = subset["avg_temp_c"] < 25
    truth = condition.all()
    if truth:
        expl = f"All {len(subset)} sensors with noise_db > 70 have avg_temp_c < 25."
    else:
        viol = subset[~condition]
        vals = ", ".join(map(str, viol["avg_temp_c"].tolist()))
        expl = f"{len(viol)} sensors with noise_db > 70 violate the rule (avg_temp_c: {vals})."
    return truth, expl

def stmt_15(df: pd.DataFrame):
    """15. All sensors with foot_traffic above 1200 have power_use_kwh above 200."""
    cond = df["foot_traffic"] > 1200
    subset = df[cond]
    condition = subset["power_use_kwh"] > 200
    truth = condition.all()
    if truth:
        expl = f"All {len(subset)} sensors with foot_traffic > 1200 have power_use_kwh > 200."
    else:
        viol = subset[~condition]
        vals = ", ".join(map(str, viol["power_use_kwh"].tolist()))
        expl = f"{len(viol)} sensors with foot_traffic > 1200 violate the rule (power_use_kwh: {vals})."
    return truth, expl

def stmt_16(df: pd.DataFrame):
    """16. There exists at least one sensor in the industrial zone with noise_db above 70."""
    cond = (df["zone"] == "industrial") & (df["noise_db"] > 70)
    truth = cond.any()
    if truth:
        expl = "At least one industrial sensor has noise_db > 70."
    else:
        expl = "No industrial sensor has noise_db > 70."
    return truth, expl

def stmt_17(df: pd.DataFrame):
    """17. There exists at least one sensor in the residential zone with foot_traffic above 1300."""
    cond = (df["zone"] == "residential") & (df["foot_traffic"] > 1300)
    truth = cond.any()
    if truth:
        expl = "At least one residential sensor has foot_traffic > 1300."
    else:
        expl = "No residential sensor has foot_traffic > 1300."
    return truth, expl

def stmt_18(df: pd.DataFrame):
    """18. Most sensors have noise_db below 70."""
    proportion = (df["noise_db"] < 70).mean()
    truth = proportion > 0.5
    percent = proportion * 100
    if truth:
        expl = f"{percent:.1f}% of sensors have noise_db < 70."
    else:
        expl = f"{percent:.1f}% of sensors have noise_db < 70, which is not a majority."
    return truth, expl

def stmt_19(df: pd.DataFrame):
    """19. No residential sensor has avg_temp below 22."""
    cond = (df["zone"] == "residential") & (df["avg_temp_c"] < 22)
    truth = not cond.any()
    if truth:
        expl = "No residential sensor has avg_temp_c < 22."
    else:
        viol = df[cond]
        vals = ", ".join(map(str, viol["avg_temp_c"].tolist()))
        expl = f"{len(viol)} residential sensors have avg_temp_c < 22 (values: {vals})."
    return truth, expl

def stmt_20(df: pd.DataFrame):
    """20. If a sensor has noise_db above 70, then its avg_humidity is below 65."""
    cond = df["noise_db"] > 70
    subset = df[cond]
    condition = subset["avg_humidity"] < 65
    truth = condition.all()
    if truth:
        expl = "All sensors with noise_db > 70 have avg_humidity < 65."
    else:
        viol = subset[~condition]
        vals = ", ".join(map(str, viol["avg_humidity"].tolist()))
        expl = f"{len(viol)} sensors with noise_db > 70 violate the rule (avg_humidity: {vals})."
    return truth, expl

def main():
    df = pd.read_csv("/content/drive/MyDrive/PhD2020/Year6/Spring2026/RA2026/July_Final_Setup_Results/GPT-3-Tables/table_67.csv")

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