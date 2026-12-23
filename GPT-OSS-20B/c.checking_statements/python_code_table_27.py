import pandas as pd

def print_result(statement_no: int, description: str, truth: bool, explanation: str):
    status = "TRUE" if truth else "FALSE"
    print(f"\nStatement {statement_no}: {status}")
    print(f"  - {description}")
    print(f"  - Explanation: {explanation}")

def stmt_1(df: pd.DataFrame):
    """1. All residential sensors have avg_temp_c between 23.8 and 28.2."""
    residential = df[df["zone"] == "residential"]
    condition = residential["avg_temp_c"].between(23.8, 28.2, inclusive="both")
    truth = condition.all()
    if truth:
        expl = f"All {len(residential)} residential sensors have avg_temp_c in the range 23.8–28.2."
    else:
        viol = residential[~condition]
        values = ", ".join(map(str, viol["avg_temp_c"].tolist()))
        expl = f"{len(viol)} residential sensors violate the rule (avg_temp_c: {values})."
    return truth, expl

def stmt_2(df: pd.DataFrame):
    """2. All park sensors have pm25 greater than 12.7."""
    park = df[df["zone"] == "park"]
    condition = park["pm25"] > 12.7
    truth = condition.all()
    if truth:
        expl = f"All {len(park)} park sensors have pm25 > 12.7."
    else:
        viol = park[~condition]
        values = ", ".join(map(str, viol["pm25"].tolist()))
        expl = f"{len(viol)} park sensors violate the rule (pm25: {values})."
    return truth, expl

def stmt_3(df: pd.DataFrame):
    """3. All industrial sensors have noise_db between 47.7 and 59.9."""
    industrial = df[df["zone"] == "industrial"]
    condition = industrial["noise_db"].between(47.7, 59.9, inclusive="both")
    truth = condition.all()
    if truth:
        expl = f"All {len(industrial)} industrial sensors have noise_db in the range 47.7–59.9."
    else:
        viol = industrial[~condition]
        values = ", ".join(map(str, viol["noise_db"].tolist()))
        expl = f"{len(viol)} industrial sensors violate the rule (noise_db: {values})."
    return truth, expl

def stmt_4(df: pd.DataFrame):
    """4. Most sensors have foot_traffic above 800."""
    proportion = (df["foot_traffic"] > 800).mean()
    truth = proportion > 0.5
    if truth:
        expl = f"{proportion*100:.1f}% of sensors have foot_traffic above 800."
    else:
        expl = f"Only {proportion*100:.1f}% of sensors have foot_traffic above 800."
    return truth, expl

def stmt_5(df: pd.DataFrame):
    """5. No sensor has avg_temp_c below 22.4."""
    condition = df["avg_temp_c"] >= 22.4
    truth = condition.all()
    if truth:
        expl = "No sensor has avg_temp_c below 22.4."
    else:
        viol = df[~condition]
        values = ", ".join(map(str, viol["avg_temp_c"].tolist()))
        expl = f"{len(viol)} sensors violate the rule (avg_temp_c: {values})."
    return truth, expl

def stmt_6(df: pd.DataFrame):
    """6. If a sensor is residential, then its avg_humidity is between 52.9 and 67.3."""
    residential = df[df["zone"] == "residential"]
    condition = residential["avg_humidity"].between(52.9, 67.3, inclusive="both")
    truth = condition.all()
    if truth:
        expl = f"All {len(residential)} residential sensors have avg_humidity in the range 52.9–67.3."
    else:
        viol = residential[~condition]
        values = ", ".join(map(str, viol["avg_humidity"].tolist()))
        expl = f"{len(viol)} residential sensors violate the rule (avg_humidity: {values})."
    return truth, expl

def stmt_7(df: pd.DataFrame):
    """7. If a sensor is park, then its noise_db is between 44.1 and 63.1."""
    park = df[df["zone"] == "park"]
    condition = park["noise_db"].between(44.1, 63.1, inclusive="both")
    truth = condition.all()
    if truth:
        expl = f"All {len(park)} park sensors have noise_db in the range 44.1–63.1."
    else:
        viol = park[~condition]
        values = ", ".join(map(str, viol["noise_db"].tolist()))
        expl = f"{len(viol)} park sensors violate the rule (noise_db: {values})."
    return truth, expl

def stmt_8(df: pd.DataFrame):
    """8. If a sensor is downtown, then its avg_temp_c is between 23.3 and 25.9."""
    downtown = df[df["zone"] == "downtown"]
    condition = downtown["avg_temp_c"].between(23.3, 25.9, inclusive="both")
    truth = condition.all()
    if truth:
        expl = f"All {len(downtown)} downtown sensors have avg_temp_c in the range 23.3–25.9."
    else:
        viol = downtown[~condition]
        values = ", ".join(map(str, viol["avg_temp_c"].tolist()))
        expl = f"{len(viol)} downtown sensors violate the rule (avg_temp_c: {values})."
    return truth, expl

def stmt_9(df: pd.DataFrame):
    """9. If a sensor has avg_temp_c greater than 26, then its foot_traffic is above 800."""
    high_temp = df[df["avg_temp_c"] > 26]
    condition = high_temp["foot_traffic"] > 800
    truth = condition.all()
    if truth:
        expl = f"All {len(high_temp)} sensors with avg_temp_c > 26 have foot_traffic > 800."
    else:
        viol = high_temp[~condition]
        values = ", ".join(map(str, viol["foot_traffic"].tolist()))
        expl = f"{len(viol)} sensors with avg_temp_c > 26 violate the rule (foot_traffic: {values})."
    return truth, expl

def stmt_10(df: pd.DataFrame):
    """10. If a sensor has avg_temp_c greater than 26, then its noise_db is below 60."""
    high_temp = df[df["avg_temp_c"] > 26]
    condition = high_temp["noise_db"] < 60
    truth = condition.all()
    if truth:
        expl = f"All {len(high_temp)} sensors with avg_temp_c > 26 have noise_db < 60."
    else:
        viol = high_temp[~condition]
        values = ", ".join(map(str, viol["noise_db"].tolist()))
        expl = f"{len(viol)} sensors with avg_temp_c > 26 violate the rule (noise_db: {values})."
    return truth, expl

def stmt_11(df: pd.DataFrame):
    """11. If a sensor has pm25 less than 10, then its avg_humidity is above 55."""
    low_pm = df[df["pm25"] < 10]
    condition = low_pm["avg_humidity"] > 55
    truth = condition.all()
    if truth:
        expl = f"All {len(low_pm)} sensors with pm25 < 10 have avg_humidity > 55."
    else:
        viol = low_pm[~condition]
        values = ", ".join(map(str, viol["avg_humidity"].tolist()))
        expl = f"{len(viol)} sensors with pm25 < 10 violate the rule (avg_humidity: {values})."
    return truth, expl

def stmt_12(df: pd.DataFrame):
    """12. If a sensor has pm25 less than 10, then its noise_db is below 60."""
    low_pm = df[df["pm25"] < 10]
    condition = low_pm["noise_db"] < 60
    truth = condition.all()
    if truth:
        expl = f"All {len(low_pm)} sensors with pm25 < 10 have noise_db < 60."
    else:
        viol = low_pm[~condition]
        values = ", ".join(map(str, viol["noise_db"].tolist()))
        expl = f"{len(viol)} sensors with pm25 < 10 violate the rule (noise_db: {values})."
    return truth, expl

def stmt_13(df: pd.DataFrame):
    """13. If a sensor has pm25 less than 10, then its power_use_kwh is below 300."""
    low_pm = df[df["pm25"] < 10]
    condition = low_pm["power_use_kwh"] < 300
    truth = condition.all()
    if truth:
        expl = f"All {len(low_pm)} sensors with pm25 < 10 have power_use_kwh < 300."
    else:
        viol = low_pm[~condition]
        values = ", ".join(map(str, viol["power_use_kwh"].tolist()))
        expl = f"{len(viol)} sensors with pm25 < 10 violate the rule (power_use_kwh: {values})."
    return truth, expl

def stmt_14(df: pd.DataFrame):
    """14. If a sensor has noise_db greater than 70, then its foot_traffic is above 700."""
    high_noise = df[df["noise_db"] > 70]
    condition = high_noise["foot_traffic"] > 700
    truth = condition.all()
    if truth:
        expl = f"All {len(high_noise)} sensors with noise_db > 70 have foot_traffic > 700."
    else:
        viol = high_noise[~condition]
        values = ", ".join(map(str, viol["foot_traffic"].tolist()))
        expl = f"{len(viol)} sensors with noise_db > 70 violate the rule (foot_traffic: {values})."
    return truth, expl

def stmt_15(df: pd.DataFrame):
    """15. If a sensor has noise_db greater than 70, then its avg_temp_c is below 24."""
    high_noise = df[df["noise_db"] > 70]
    condition = high_noise["avg_temp_c"] < 24
    truth = condition.all()
    if truth:
        expl = f"All {len(high_noise)} sensors with noise_db > 70 have avg_temp_c < 24."
    else:
        viol = high_noise[~condition]
        values = ", ".join(map(str, viol["avg_temp_c"].tolist()))
        expl = f"{len(viol)} sensors with noise_db > 70 violate the rule (avg_temp_c: {values})."
    return truth, expl

def stmt_16(df: pd.DataFrame):
    """16. If a sensor has noise_db greater than 70, then its avg_humidity is above 55."""
    high_noise = df[df["noise_db"] > 70]
    condition = high_noise["avg_humidity"] > 55
    truth = condition.all()
    if truth:
        expl = f"All {len(high_noise)} sensors with noise_db > 70 have avg_humidity > 55."
    else:
        viol = high_noise[~condition]
        values = ", ".join(map(str, viol["avg_humidity"].tolist()))
        expl = f"{len(viol)} sensors with noise_db > 70 violate the rule (avg_humidity: {values})."
    return truth, expl

def stmt_17(df: pd.DataFrame):
    """17. If a sensor has noise_db greater than 70, then its power_use_kwh is below 300."""
    high_noise = df[df["noise_db"] > 70]
    condition = high_noise["power_use_kwh"] < 300
    truth = condition.all()
    if truth:
        expl = f"All {len(high_noise)} sensors with noise_db > 70 have power_use_kwh < 300."
    else:
        viol = high_noise[~condition]
        values = ", ".join(map(str, viol["power_use_kwh"].tolist()))
        expl = f"{len(viol)} sensors with noise_db > 70 violate the rule (power_use_kwh: {values})."
    return truth, expl

def stmt_18(df: pd.DataFrame):
    """18. If a sensor has pm25 greater than 30, then its noise_db is greater than 44."""
    high_pm = df[df["pm25"] > 30]
    condition = high_pm["noise_db"] > 44
    truth = condition.all()
    if truth:
        expl = f"All {len(high_pm)} sensors with pm25 > 30 have noise_db > 44."
    else:
        viol = high_pm[~condition]
        values = ", ".join(map(str, viol["noise_db"].tolist()))
        expl = f"{len(viol)} sensors with pm25 > 30 violate the rule (noise_db: {values})."
    return truth, expl

def stmt_19(df: pd.DataFrame):
    """19. If a sensor has pm25 greater than 30, then its power_use_kwh is between 251.1 and 435.6."""
    high_pm = df[df["pm25"] > 30]
    condition = high_pm["power_use_kwh"].between(251.1, 435.6, inclusive="both")
    truth = condition.all()
    if truth:
        expl = f"All {len(high_pm)} sensors with pm25 > 30 have power_use_kwh in the range 251.1–435.6."
    else:
        viol = high_pm[~condition]
        values = ", ".join(map(str, viol["power_use_kwh"].tolist()))
        expl = f"{len(viol)} sensors with pm25 > 30 violate the rule (power_use_kwh: {values})."
    return truth, expl

def stmt_20(df: pd.DataFrame):
    """20. If a sensor has pm25 greater than 30, then its foot_traffic is between 1122 and 1433."""
    high_pm = df[df["pm25"] > 30]
    condition = high_pm["foot_traffic"].between(1122, 1433, inclusive="both")
    truth = condition.all()
    if truth:
        expl = f"All {len(high_pm)} sensors with pm25 > 30 have foot_traffic in the range 1122–1433."
    else:
        viol = high_pm[~condition]
        values = ", ".join(map(str, viol["foot_traffic"].tolist()))
        expl = f"{len(viol)} sensors with pm25 > 30 violate the rule (foot_traffic: {values})."
    return truth, expl

def main():
    df = pd.read_csv("/content/drive/MyDrive/PhD2020/Year6/Spring2026/RA2026/July_Final_Setup_Results/GPT-3-Tables/table_27.csv")

    # Convert numeric columns that may be stored as strings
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