import pandas as pd

def print_result(statement_no: int, description: str, truth: bool, explanation: str):
    status = "TRUE" if truth else "FALSE"
    print(f"\nStatement {statement_no}: {status}")
    print(f"  - {description}")
    print(f"  - Explanation: {explanation}")

def stmt_1(df: pd.DataFrame):
    """1. All industrial sensors have an average temperature of 23 °C or lower."""
    industrial = df[df["zone"].str.lower() == "industrial"]
    condition = industrial["avg_temp_c"] <= 23
    truth = condition.all()
    if truth:
        expl = f"All {len(industrial)} industrial sensors satisfy avg_temp_c ≤ 23."
    else:
        viol = industrial[~condition]
        temps = ", ".join(map(str, viol["avg_temp_c"].tolist()))
        expl = f"{len(viol)} industrial sensors violate the rule (avg_temp_c: {temps})."
    return truth, expl

def stmt_2(df: pd.DataFrame):
    """2. All residential sensors have an average temperature of at least 23 °C."""
    residential = df[df["zone"].str.lower() == "residential"]
    condition = residential["avg_temp_c"] >= 23
    truth = condition.all()
    if truth:
        expl = f"All {len(residential)} residential sensors satisfy avg_temp_c ≥ 23."
    else:
        viol = residential[~condition]
        temps = ", ".join(map(str, viol["avg_temp_c"].tolist()))
        expl = f"{len(viol)} residential sensors violate the rule (avg_temp_c: {temps})."
    return truth, expl

def stmt_3(df: pd.DataFrame):
    """3. All downtown sensors have an average temperature greater than 23 °C."""
    downtown = df[df["zone"].str.lower() == "downtown"]
    condition = downtown["avg_temp_c"] > 23
    truth = condition.all()
    if truth:
        expl = f"All {len(downtown)} downtown sensors satisfy avg_temp_c > 23."
    else:
        viol = downtown[~condition]
        temps = ", ".join(map(str, viol["avg_temp_c"].tolist()))
        expl = f"{len(viol)} downtown sensors violate the rule (avg_temp_c: {temps})."
    return truth, expl

def stmt_4(df: pd.DataFrame):
    """4. The highest average humidity recorded is 68.0 % at a residential sensor (SN017012)."""
    max_humidity = df["avg_humidity"].max()
    target_row = df[df["sensor_id"] == "SN017012"]
    if target_row.empty:
        truth = False
        expl = "Sensor SN017012 not found."
    else:
        is_residential = target_row.iloc[0]["zone"].lower() == "residential"
        humidity_match = target_row.iloc[0]["avg_humidity"] == 68.0
        truth = (max_humidity == 68.0) and is_residential and humidity_match
        if truth:
            expl = "Maximum humidity is 68.0% and occurs at residential sensor SN017012."
        else:
            reasons = []
            if max_humidity != 68.0:
                reasons.append(f"max humidity is {max_humidity}% (not 68.0%).")
            if not is_residential:
                reasons.append("SN017012 is not residential.")
            if not humidity_match:
                reasons.append(f"SN017012 humidity is {target_row.iloc[0]['avg_humidity']}% (not 68.0%).")
            expl = " ".join(reasons)
    return truth, expl

def stmt_5(df: pd.DataFrame):
    """5. There exists at least one park sensor with noise level above 70 dB."""
    park_noise = df[(df["zone"].str.lower() == "park") & (df["noise_db"] > 70)]
    truth = not park_noise.empty
    if truth:
        expl = f"{len(park_noise)} park sensor(s) have noise > 70 dB."
    else:
        expl = "No park sensor exceeds 70 dB noise."
    return truth, expl

def stmt_6(df: pd.DataFrame):
    """6. If a sensor is in the industrial zone, then its PM2.5 concentration is below 12 µg/m³."""
    industrial = df[df["zone"].str.lower() == "industrial"]
    condition = industrial["pm25"] < 12
    truth = condition.all()
    if truth:
        expl = f"All {len(industrial)} industrial sensors have pm25 < 12."
    else:
        viol = industrial[~condition]
        vals = ", ".join(map(str, viol["pm25"].tolist()))
        expl = f"{len(viol)} industrial sensors violate the rule (pm25: {vals})."
    return truth, expl

def stmt_7(df: pd.DataFrame):
    """7. If the average temperature exceeds 27 °C, then the sensor is located in either the residential or park zone."""
    hot = df[df["avg_temp_c"] > 27]
    condition = hot["zone"].str.lower().isin(["residential", "park"])
    truth = condition.all()
    if truth:
        expl = f"All {len(hot)} sensors with avg_temp_c > 27 are in residential or park zones."
    else:
        viol = hot[~condition]
        ids = ", ".join(viol["sensor_id"].tolist())
        expl = f"{len(viol)} sensor(s) violate the rule (ids: {ids})."
    return truth, expl

def stmt_8(df: pd.DataFrame):
    """8. No downtown sensor records a noise level below 50 dB."""
    downtown = df[df["zone"].str.lower() == "downtown"]
    condition = downtown["noise_db"] >= 50
    truth = condition.all()
    if truth:
        expl = f"All {len(downtown)} downtown sensors have noise ≥ 50 dB."
    else:
        viol = downtown[~condition]
        ids = ", ".join(viol["sensor_id"].tolist())
        expl = f"{len(viol)} downtown sensor(s) have noise < 50 dB (ids: {ids})."
    return truth, expl

def stmt_9(df: pd.DataFrame):
    """9. Most sensors (more than half) have foot traffic above 600."""
    total = len(df)
    above = df["foot_traffic"] > 600
    count = above.sum()
    truth = count > total / 2
    expl = f"{count} out of {total} sensors have foot_traffic > 600."
    return truth, expl

def stmt_10(df: pd.DataFrame):
    """10. If foot traffic exceeds 1100, then the zone is residential or park."""
    high_ft = df[df["foot_traffic"] > 1100]
    condition = high_ft["zone"].str.lower().isin(["residential", "park"])
    truth = condition.all()
    if truth:
        expl = f"All {len(high_ft)} sensors with foot_traffic > 1100 are residential or park."
    else:
        viol = high_ft[~condition]
        ids = ", ".join(viol["sensor_id"].tolist())
        expl = f"{len(viol)} sensor(s) violate the rule (ids: {ids})."
    return truth, expl

def stmt_11(df: pd.DataFrame):
    """11. If PM2.5 is above 30 µg/m³, then the noise level is at least 49.6 dB."""
    high_pm = df[df["pm25"] > 30]
    condition = high_pm["noise_db"] >= 49.6
    truth = condition.all()
    if truth:
        expl = f"All {len(high_pm)} sensors with pm25 > 30 have noise ≥ 49.6 dB."
    else:
        viol = high_pm[~condition]
        ids = ", ".join(viol["sensor_id"].tolist())
        expl = f"{len(viol)} sensor(s) violate the rule (ids: {ids})."
    return truth, expl

def stmt_12(df: pd.DataFrame):
    """12. There exists a residential sensor with power use below 150 kWh."""
    residential_low_power = df[(df["zone"].str.lower() == "residential") & (df["power_use_kwh"] < 150)]
    truth = not residential_low_power.empty
    if truth:
        expl = f"{len(residential_low_power)} residential sensor(s) have power_use_kwh < 150."
    else:
        expl = "No residential sensor has power_use_kwh < 150."
    return truth, expl

def stmt_13(df: pd.DataFrame):
    """13. All park sensors have average humidity below 65 %."""
    park = df[df["zone"].str.lower() == "park"]
    condition = park["avg_humidity"] < 65
    truth = condition.all()
    if truth:
        expl = f"All {len(park)} park sensors have avg_humidity < 65%."
    else:
        viol = park[~condition]
        ids = ", ".join(viol["sensor_id"].tolist())
        expl = f"{len(viol)} park sensor(s) violate the rule (ids: {ids})."
    return truth, expl

def stmt_14(df: pd.DataFrame):
    """14. If a sensor is in the downtown zone, then its average humidity is at least 61 %."""
    downtown = df[df["zone"].str.lower() == "downtown"]
    condition = downtown["avg_humidity"] >= 61
    truth = condition.all()
    if truth:
        expl = f"All {len(downtown)} downtown sensors have avg_humidity ≥ 61%."
    else:
        viol = downtown[~condition]
        ids = ", ".join(viol["sensor_id"].tolist())
        expl = f"{len(viol)} downtown sensor(s) violate the rule (ids: {ids})."
    return truth, expl

def stmt_15(df: pd.DataFrame):
    """15. There exists a sensor with noise exactly 44.1 dB."""
    exact = df[df["noise_db"] == 44.1]
    truth = not exact.empty
    if truth:
        expl = f"{len(exact)} sensor(s) have noise exactly 44.1 dB."
    else:
        expl = "No sensor has noise exactly 44.1 dB."
    return truth, expl

def stmt_16(df: pd.DataFrame):
    """16. All sensors with power use above 400 kWh have foot traffic above 800."""
    high_power = df[df["power_use_kwh"] > 400]
    condition = high_power["foot_traffic"] > 800
    truth = condition.all()
    if truth:
        expl = f"All {len(high_power)} sensors with power_use_kwh > 400 have foot_traffic > 800."
    else:
        viol = high_power[~condition]
        ids = ", ".join(viol["sensor_id"].tolist())
        expl = f"{len(viol)} sensor(s) violate the rule (ids: {ids})."
    return truth, expl

def stmt_17(df: pd.DataFrame):
    """17. There exists an industrial sensor with foot traffic below 500."""
    industrial_low_ft = df[(df["zone"].str.lower() == "industrial") & (df["foot_traffic"] < 500)]
    truth = not industrial_low_ft.empty
    if truth:
        expl = f"{len(industrial_low_ft)} industrial sensor(s) have foot_traffic < 500."
    else:
        expl = "No industrial sensor has foot_traffic < 500."
    return truth, expl

def stmt_18(df: pd.DataFrame):
    """18. All residential sensors have average humidity of at least 56 %."""
    residential = df[df["zone"].str.lower() == "residential"]
    condition = residential["avg_humidity"] >= 56
    truth = condition.all()
    if truth:
        expl = f"All {len(residential)} residential sensors have avg_humidity ≥ 56%."
    else:
        viol = residential[~condition]
        ids = ", ".join(viol["sensor_id"].tolist())
        expl = f"{len(viol)} residential sensor(s) violate the rule (ids: {ids})."
    return truth, expl

def stmt_19(df: pd.DataFrame):
    """19. If a sensor is in the park zone, then its foot traffic is at least 589."""
    park = df[df["zone"].str.lower() == "park"]
    condition = park["foot_traffic"] >= 589
    truth = condition.all()
    if truth:
        expl = f"All {len(park)} park sensors have foot_traffic ≥ 589."
    else:
        viol = park[~condition]
        ids = ", ".join(viol["sensor_id"].tolist())
        expl = f"{len(viol)} park sensor(s) violate the rule (ids: {ids})."
    return truth, expl

def stmt_20(df: pd.DataFrame):
    """20. All sensors with PM2.5 below 10 µg/m³ have power use below 200 kWh."""
    low_pm = df[df["pm25"] < 10]
    condition = low_pm["power_use_kwh"] < 200
    truth = condition.all()
    if truth:
        expl = f"All {len(low_pm)} sensors with pm25 < 10 have power_use_kwh < 200."
    else:
        viol = low_pm[~condition]
        ids = ", ".join(viol["sensor_id"].tolist())
        expl = f"{len(viol)} sensor(s) violate the rule (ids: {ids})."
    return truth, expl

def main():
    df = pd.read_csv("./GPT-3-Tables/table_17.csv")
    # Convert numeric columns safely
    for col in ["avg_temp_c", "avg_humidity", "pm25", "noise_db", "foot_traffic", "power_use_kwh"]:
        df[col] = pd.to_numeric(df[col], errors="coerce")
    # Ensure zone strings are stripped and lowercased for consistency
    df["zone"] = df["zone"].astype(str).str.strip()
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