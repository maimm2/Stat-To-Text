import pandas as pd

def print_result(statement_no: int, description: str, truth: bool, explanation: str):
    status = "TRUE" if truth else "FALSE"
    print(f"\nStatement {statement_no}: {status}")
    print(f"  - {description}")
    print(f"  - Explanation: {explanation}")

def stmt_1(df: pd.DataFrame):
    """1. For all sensors in the park zone, the average humidity is between 58.8% and 65.2%."""
    park = df[df["zone"] == "park"]
    condition = park["avg_humidity"].between(58.8, 65.2, inclusive="both")
    truth = condition.all()
    if truth:
        expl = f"All {len(park)} park sensors have humidity within 58.8‑65.2%."
    else:
        viol = park[~condition]
        expl = f"{len(viol)} park sensors violate the range (humidities: {', '.join(map(str, viol['avg_humidity'].tolist()))})."
    return truth, expl

def stmt_2(df: pd.DataFrame):
    """2. There exists at least one residential sensor with foot traffic exceeding 1400."""
    residential = df[df["zone"] == "residential"]
    condition = residential["foot_traffic"] > 1400
    truth = condition.any()
    if truth:
        expl = f"Found {condition.sum()} residential sensor(s) with foot traffic >1400."
    else:
        expl = "No residential sensor exceeds foot traffic of 1400."
    return truth, expl

def stmt_3(df: pd.DataFrame):
    """3. Most sensors record an average noise level above 60 dB."""
    condition = df["noise_db"] > 60
    proportion = condition.mean()
    truth = proportion > 0.5
    expl = f"{condition.sum()} out of {len(df)} sensors ({proportion:.1%}) have noise >60 dB."
    return truth, expl

def stmt_4(df: pd.DataFrame):
    """4. No industrial sensor has an average noise level below 48 dB."""
    industrial = df[df["zone"] == "industrial"]
    condition = industrial["noise_db"] >= 48
    truth = condition.all()
    if truth:
        expl = f"All {len(industrial)} industrial sensors have noise ≥48 dB."
    else:
        viol = industrial[~condition]
        expl = f"{len(viol)} industrial sensor(s) have noise <48 dB (values: {', '.join(map(str, viol['noise_db'].tolist()))})."
    return truth, expl

def stmt_5(df: pd.DataFrame):
    """5. If a sensor is located in the downtown zone, its average temperature is above 27 °C."""
    downtown = df[df["zone"] == "downtown"]
    condition = downtown["avg_temp_c"] > 27
    truth = condition.all()
    if truth:
        expl = f"All {len(downtown)} downtown sensors have temperature >27 °C."
    else:
        viol = downtown[~condition]
        expl = f"{len(viol)} downtown sensor(s) violate the rule (temps: {', '.join(map(str, viol['avg_temp_c'].tolist()))})."
    return truth, expl

def stmt_6(df: pd.DataFrame):
    """6. If the average PM2.5 is less than 10, the sensor is in the park zone."""
    low_pm = df[df["pm25"] < 10]
    condition = low_pm["zone"] == "park"
    truth = condition.all()
    if truth:
        expl = f"All {len(low_pm)} sensors with PM2.5 <10 are in the park zone."
    else:
        viol = low_pm[~condition]
        expl = f"{len(viol)} sensor(s) with PM2.5 <10 are not in park (zones: {', '.join(viol['zone'].unique())})."
    return truth, expl

def stmt_7(df: pd.DataFrame):
    """7. All residential sensors have an average humidity of at most 67.3%."""
    residential = df[df["zone"] == "residential"]
    condition = residential["avg_humidity"] <= 67.3
    truth = condition.all()
    if truth:
        expl = f"All {len(residential)} residential sensors have humidity ≤67.3%."
    else:
        viol = residential[~condition]
        expl = f"{len(viol)} residential sensor(s) exceed 67.3% (humidities: {', '.join(map(str, viol['avg_humidity'].tolist()))})."
    return truth, expl

def stmt_8(df: pd.DataFrame):
    """8. There exists at least one park sensor with power use exceeding 300 kWh."""
    park = df[df["zone"] == "park"]
    condition = park["power_use_kwh"] > 300
    truth = condition.any()
    if truth:
        expl = f"{condition.sum()} park sensor(s) exceed 300 kWh power use."
    else:
        expl = "No park sensor exceeds 300 kWh power use."
    return truth, expl

def stmt_9(df: pd.DataFrame):
    """9. Most sensors have foot traffic above 600."""
    condition = df["foot_traffic"] > 600
    proportion = condition.mean()
    truth = proportion > 0.5
    expl = f"{condition.sum()} out of {len(df)} sensors ({proportion:.1%}) have foot traffic >600."
    return truth, expl

def stmt_10(df: pd.DataFrame):
    """10. If the average temperature exceeds 27 °C, the sensor’s foot traffic is at least 809."""
    hot = df[df["avg_temp_c"] > 27]
    condition = hot["foot_traffic"] >= 809
    truth = condition.all()
    if truth:
        expl = f"All {len(hot)} sensors with temp >27 °C have foot traffic ≥809."
    else:
        viol = hot[~condition]
        expl = f"{len(viol)} sensor(s) with temp >27 °C have foot traffic <809 (values: {', '.join(map(str, viol['foot_traffic'].tolist()))})."
    return truth, expl

def stmt_11(df: pd.DataFrame):
    """11. There exists at least one industrial sensor with power use above 390 kWh."""
    industrial = df[df["zone"] == "industrial"]
    condition = industrial["power_use_kwh"] > 390
    truth = condition.any()
    if truth:
        expl = f"{condition.sum()} industrial sensor(s) exceed 390 kWh power use."
    else:
        expl = "No industrial sensor exceeds 390 kWh power use."
    return truth, expl

def stmt_12(df: pd.DataFrame):
    """12. All sensors in the park zone have an average noise level below 74 dB."""
    park = df[df["zone"] == "park"]
    condition = park["noise_db"] < 74
    truth = condition.all()
    if truth:
        expl = f"All {len(park)} park sensors have noise <74 dB."
    else:
        viol = park[~condition]
        expl = f"{len(viol)} park sensor(s) have noise ≥74 dB (values: {', '.join(map(str, viol['noise_db'].tolist()))})."
    return truth, expl

def stmt_13(df: pd.DataFrame):
    """13. If the average humidity exceeds 66%, the sensor is either residential or industrial."""
    high_hum = df[df["avg_humidity"] > 66]
    condition = high_hum["zone"].isin(["residential", "industrial"])
    truth = condition.all()
    if truth:
        expl = f"All {len(high_hum)} sensors with humidity >66% are residential or industrial."
    else:
        viol = high_hum[~condition]
        expl = f"{len(viol)} sensor(s) with humidity >66% are in other zones (zones: {', '.join(viol['zone'].unique())})."
    return truth, expl

def stmt_14(df: pd.DataFrame):
    """14. No downtown sensor has foot traffic below 1000."""
    downtown = df[df["zone"] == "downtown"]
    condition = downtown["foot_traffic"] >= 1000
    truth = condition.all()
    if truth:
        expl = f"All {len(downtown)} downtown sensors have foot traffic ≥1000."
    else:
        viol = downtown[~condition]
        expl = f"{len(viol)} downtown sensor(s) have foot traffic <1000 (values: {', '.join(map(str, viol['foot_traffic'].tolist()))})."
    return truth, expl

def stmt_15(df: pd.DataFrame):
    """15. Most sensors have an average temperature between 20 °C and 28 °C."""
    condition = df["avg_temp_c"].between(20, 28, inclusive="both")
    proportion = condition.mean()
    truth = proportion > 0.5
    expl = f"{condition.sum()} out of {len(df)} sensors ({proportion:.1%}) have temperature in [20,28] °C."
    return truth, expl

def stmt_16(df: pd.DataFrame):
    """16. There exists at least one residential sensor with average PM2.5 above 35."""
    residential = df[df["zone"] == "residential"]
    condition = residential["pm25"] > 35
    truth = condition.any()
    if truth:
        expl = f"{condition.sum()} residential sensor(s) have PM2.5 >35."
    else:
        expl = "No residential sensor has PM2.5 >35."
    return truth, expl

def stmt_17(df: pd.DataFrame):
    """17. If foot traffic exceeds 1300, the sensor is in either the park or residential zone."""
    high_ft = df[df["foot_traffic"] > 1300]
    condition = high_ft["zone"].isin(["park", "residential"])
    truth = condition.all()
    if truth:
        expl = f"All {len(high_ft)} sensors with foot traffic >1300 are in park or residential zones."
    else:
        viol = high_ft[~condition]
        expl = f"{len(viol)} sensor(s) with foot traffic >1300 are in other zones (zones: {', '.join(viol['zone'].unique())})."
    return truth, expl

def stmt_18(df: pd.DataFrame):
    """18. All industrial sensors have an average temperature below 28 °C."""
    industrial = df[df["zone"] == "industrial"]
    condition = industrial["avg_temp_c"] < 28
    truth = condition.all()
    if truth:
        expl = f"All {len(industrial)} industrial sensors have temperature <28 °C."
    else:
        viol = industrial[~condition]
        expl = f"{len(viol)} industrial sensor(s) have temperature ≥28 °C (values: {', '.join(map(str, viol['avg_temp_c'].tolist()))})."
    return truth, expl

def stmt_19(df: pd.DataFrame):
    """19. There exists at least one park sensor with noise level above 70 dB."""
    park = df[df["zone"] == "park"]
    condition = park["noise_db"] > 70
    truth = condition.any()
    if truth:
        expl = f"{condition.sum()} park sensor(s) have noise >70 dB."
    else:
        expl = "No park sensor exceeds 70 dB noise."
    return truth, expl

def stmt_20(df: pd.DataFrame):
    """20. If average power use is below 130 kWh, the sensor is located in the park zone."""
    low_power = df[df["power_use_kwh"] < 130]
    condition = low_power["zone"] == "park"
    truth = condition.all()
    if truth:
        expl = f"All {len(low_power)} sensors with power use <130 kWh are in the park zone."
    else:
        viol = low_power[~condition]
        expl = f"{len(viol)} sensor(s) with power use <130 kWh are not in park (zones: {', '.join(viol['zone'].unique())})."
    return truth, expl

def main():
    df = pd.read_csv("./GPT-3-Tables/table_47.csv")

    # Convert columns that should be numeric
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