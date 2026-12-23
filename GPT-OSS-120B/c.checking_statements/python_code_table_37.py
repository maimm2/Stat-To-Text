import pandas as pd

def print_result(statement_no: int, description: str, truth: bool, explanation: str):
    status = "TRUE" if truth else "FALSE"
    print(f"\nStatement {statement_no}: {status}")
    print(f"  - {description}")
    print(f"  - Explanation: {explanation}")

def stmt_1(df: pd.DataFrame):
    """1. All downtown sensors have average temperature between 24.3°C and 25.2°C."""
    downtown = df[df["zone"].str.lower() == "downtown"]
    condition = downtown["avg_temp_c"].between(24.3, 25.2, inclusive="both")
    truth = condition.all()
    if truth:
        expl = f"All {len(downtown)} downtown sensors satisfy the temperature range."
    else:
        viol = downtown[~condition]
        expl = f"{len(viol)} downtown sensors violate the range (temps: {', '.join(map(str, viol['avg_temp_c'].tolist()))})."
    return truth, expl

def stmt_2(df: pd.DataFrame):
    """2. All industrial sensors have power use less than 260 kWh."""
    industrial = df[df["zone"].str.lower() == "industrial"]
    condition = industrial["power_use_kwh"] < 260
    truth = condition.all()
    if truth:
        expl = f"All {len(industrial)} industrial sensors use <260 kWh."
    else:
        viol = industrial[~condition]
        expl = f"{len(viol)} industrial sensors exceed the limit (power_use: {', '.join(map(str, viol['power_use_kwh'].tolist()))})."
    return truth, expl

def stmt_3(df: pd.DataFrame):
    """3. There exists at least one park sensor with noise above 65 dB."""
    park = df[df["zone"].str.lower() == "park"]
    condition = park["noise_db"] > 65
    truth = condition.any()
    if truth:
        expl = f"Found {condition.sum()} park sensor(s) with noise >65 dB."
    else:
        expl = "No park sensor has noise >65 dB."
    return truth, expl

def stmt_4(df: pd.DataFrame):
    """4. Most sensors have average humidity above 55%."""
    total = len(df)
    above = (df["avg_humidity"] > 55).sum()
    truth = above > total / 2
    expl = f"{above} out of {total} sensors ({above/total:.1%}) have humidity >55%."
    return truth, expl

def stmt_5(df: pd.DataFrame):
    """5. No industrial sensor has noise below 45 dB."""
    industrial = df[df["zone"].str.lower() == "industrial"]
    condition = industrial["noise_db"] < 45
    truth = not condition.any()
    if truth:
        expl = "No industrial sensor has noise <45 dB."
    else:
        viol = industrial[condition]
        expl = f"{len(viol)} industrial sensor(s) have noise <45 dB (values: {', '.join(map(str, viol['noise_db'].tolist()))})."
    return truth, expl

def stmt_6(df: pd.DataFrame):
    """6. If a sensor is in a park, then its average temperature is at least 21.5°C."""
    park = df[df["zone"].str.lower() == "park"]
    condition = park["avg_temp_c"] >= 21.5
    truth = condition.all()
    if truth:
        expl = f"All {len(park)} park sensors have temperature ≥21.5 °C."
    else:
        viol = park[~condition]
        expl = f"{len(viol)} park sensor(s) violate the rule (temps: {', '.join(map(str, viol['avg_temp_c'].tolist()))})."
    return truth, expl

def stmt_7(df: pd.DataFrame):
    """7. If average temperature exceeds 26°C, then the zone is either industrial or park."""
    high_temp = df[df["avg_temp_c"] > 26]
    condition = high_temp["zone"].str.lower().isin(["industrial", "park"])
    truth = condition.all()
    if truth:
        expl = f"All {len(high_temp)} sensors with temp >26 °C are in industrial or park zones."
    else:
        viol = high_temp[~condition]
        expl = f"{len(viol)} sensor(s) with temp >26 °C are in other zones (zones: {', '.join(viol['zone'].tolist())})."
    return truth, expl

def stmt_8(df: pd.DataFrame):
    """8. If foot traffic exceeds 1300, then the zone is industrial."""
    high_traffic = df[df["foot_traffic"] > 1300]
    condition = high_traffic["zone"].str.lower() == "industrial"
    truth = condition.all()
    if truth:
        expl = f"All {len(high_traffic)} sensors with foot traffic >1300 are industrial."
    else:
        viol = high_traffic[~condition]
        expl = f"{len(viol)} sensor(s) with high foot traffic are not industrial (zones: {', '.join(viol['zone'].tolist())})."
    return truth, expl

def stmt_9(df: pd.DataFrame):
    """9. If power use is below 120 kWh, then the zone is industrial."""
    low_power = df[df["power_use_kwh"] < 120]
    condition = low_power["zone"].str.lower() == "industrial"
    truth = condition.all()
    if truth:
        expl = f"All {len(low_power)} sensors with power use <120 kWh are industrial."
    else:
        viol = low_power[~condition]
        expl = f"{len(viol)} sensor(s) with low power use are not industrial (zones: {', '.join(viol['zone'].tolist())})."
    return truth, expl

def stmt_10(df: pd.DataFrame):
    """10. There exists at least one residential sensor with noise above 70 dB."""
    residential = df[df["zone"].str.lower() == "residential"]
    condition = residential["noise_db"] > 70
    truth = condition.any()
    if truth:
        expl = f"Found {condition.sum()} residential sensor(s) with noise >70 dB."
    else:
        expl = "No residential sensor has noise >70 dB."
    return truth, expl

def stmt_11(df: pd.DataFrame):
    """11. There exists at least one downtown sensor with PM2.5 below 12."""
    downtown = df[df["zone"].str.lower() == "downtown"]
    condition = downtown["pm25"] < 12
    truth = condition.any()
    if truth:
        expl = f"Found {condition.sum()} downtown sensor(s) with PM2.5 <12."
    else:
        expl = "No downtown sensor has PM2.5 <12."
    return truth, expl

def stmt_12(df: pd.DataFrame):
    """12. Most sensors have foot traffic between 500 and 1300."""
    total = len(df)
    condition = df["foot_traffic"].between(500, 1300, inclusive="both")
    count = condition.sum()
    truth = count > total / 2
    expl = f"{count} out of {total} sensors ({count/total:.1%}) have foot traffic in [500,1300]."
    return truth, expl

def stmt_13(df: pd.DataFrame):
    """13. No park sensor has power use below 200 kWh."""
    park = df[df["zone"].str.lower() == "park"]
    condition = park["power_use_kwh"] < 200
    truth = not condition.any()
    if truth:
        expl = "No park sensor uses <200 kWh."
    else:
        viol = park[condition]
        expl = f"{len(viol)} park sensor(s) use <200 kWh (values: {', '.join(map(str, viol['power_use_kwh'].tolist()))})."
    return truth, expl

def stmt_14(df: pd.DataFrame):
    """14. All residential sensors have average humidity between 53.2% and 63.7%."""
    residential = df[df["zone"].str.lower() == "residential"]
    condition = residential["avg_humidity"].between(53.2, 63.7, inclusive="both")
    truth = condition.all()
    if truth:
        expl = f"All {len(residential)} residential sensors satisfy the humidity range."
    else:
        viol = residential[~condition]
        expl = f"{len(viol)} residential sensor(s) violate the range (humidity: {', '.join(map(str, viol['avg_humidity'].tolist()))})."
    return truth, expl

def stmt_15(df: pd.DataFrame):
    """15. All downtown sensors have noise between 51.7 dB and 64.5 dB."""
    downtown = df[df["zone"].str.lower() == "downtown"]
    condition = downtown["noise_db"].between(51.7, 64.5, inclusive="both")
    truth = condition.all()
    if truth:
        expl = f"All {len(downtown)} downtown sensors satisfy the noise range."
    else:
        viol = downtown[~condition]
        expl = f"{len(viol)} downtown sensor(s) violate the range (noise: {', '.join(map(str, viol['noise_db'].tolist()))})."
    return truth, expl

def stmt_16(df: pd.DataFrame):
    """16. There exists at least one industrial sensor with foot traffic below 600."""
    industrial = df[df["zone"].str.lower() == "industrial"]
    condition = industrial["foot_traffic"] < 600
    truth = condition.any()
    if truth:
        expl = f"Found {condition.sum()} industrial sensor(s) with foot traffic <600."
    else:
        expl = "No industrial sensor has foot traffic <600."
    return truth, expl

def stmt_17(df: pd.DataFrame):
    """17. Most sensors have average temperature below 27°C."""
    total = len(df)
    count = (df["avg_temp_c"] < 27).sum()
    truth = count > total / 2
    expl = f"{count} out of {total} sensors ({count/total:.1%}) have temperature <27 °C."
    return truth, expl

def stmt_18(df: pd.DataFrame):
    """18. If PM2.5 exceeds 35, then the zone is industrial."""
    high_pm = df[df["pm25"] > 35]
    condition = high_pm["zone"].str.lower() == "industrial"
    truth = condition.all()
    if truth:
        expl = f"All {len(high_pm)} sensors with PM2.5 >35 are industrial."
    else:
        viol = high_pm[~condition]
        expl = f"{len(viol)} sensor(s) with high PM2.5 are not industrial (zones: {', '.join(viol['zone'].tolist())})."
    return truth, expl

def stmt_19(df: pd.DataFrame):
    """19. If noise is below 45 dB, then the zone is residential."""
    low_noise = df[df["noise_db"] < 45]
    condition = low_noise["zone"].str.lower() == "residential"
    truth = condition.all()
    if truth:
        expl = f"All {len(low_noise)} sensors with noise <45 dB are residential."
    else:
        viol = low_noise[~condition]
        expl = f"{len(viol)} sensor(s) with low noise are not residential (zones: {', '.join(viol['zone'].tolist())})."
    return truth, expl

def stmt_20(df: pd.DataFrame):
    """20. There exists at least one sensor with foot traffic above 1300 and power use below 200 kWh."""
    condition = (df["foot_traffic"] > 1300) & (df["power_use_kwh"] < 200)
    truth = condition.any()
    if truth:
        expl = f"Found {condition.sum()} sensor(s) meeting both criteria."
    else:
        expl = "No sensor satisfies both foot traffic >1300 and power use <200 kWh."
    return truth, expl

def main():
    df = pd.read_csv("./GPT-3-Tables/table_37.csv")
    # Convert numeric columns safely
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