import pandas as pd

def print_result(statement_no: int, description: str, truth: bool, explanation: str):
    status = "TRUE" if truth else "FALSE"
    print(f"\nStatement {statement_no}: {status}")
    print(f"  - {description}")
    print(f"  - Explanation: {explanation}")

def stmt_1(df: pd.DataFrame):
    """1. All sensors in the industrial zone have an average humidity above 65%."""
    industrial = df[df["zone"].str.lower() == "industrial"]
    condition = industrial["avg_humidity"] > 65
    truth = condition.all()
    if truth:
        expl = f"All {len(industrial)} industrial sensors have avg_humidity > 65%."
    else:
        viol = industrial[~condition]
        expl = f"{len(viol)} industrial sensors violate the rule."
    return truth, expl

def stmt_2(df: pd.DataFrame):
    """2. All sensors in the residential zone have an average temperature above 21°C."""
    residential = df[df["zone"].str.lower() == "residential"]
    condition = residential["avg_temp_c"] > 21
    truth = condition.all()
    if truth:
        expl = f"All {len(residential)} residential sensors have avg_temp_c > 21°C."
    else:
        viol = residential[~condition]
        expl = f"{len(viol)} residential sensors violate the rule."
    return truth, expl

def stmt_3(df: pd.DataFrame):
    """3. All sensors in the park zone have a foot traffic above 600."""
    park = df[df["zone"].str.lower() == "park"]
    condition = park["foot_traffic"] > 600
    truth = condition.all()
    if truth:
        expl = f"All {len(park)} park sensors have foot_traffic > 600."
    else:
        viol = park[~condition]
        expl = f"{len(viol)} park sensors violate the rule."
    return truth, expl

def stmt_4(df: pd.DataFrame):
    """4. All sensors in the downtown zone have an average temperature below 29°C."""
    downtown = df[df["zone"].str.lower() == "downtown"]
    condition = downtown["avg_temp_c"] < 29
    truth = condition.all()
    if truth:
        expl = f"All {len(downtown)} downtown sensors have avg_temp_c < 29°C."
    else:
        viol = downtown[~condition]
        expl = f"{len(viol)} downtown sensors violate the rule."
    return truth, expl

def stmt_5(df: pd.DataFrame):
    """5. All sensors in the industrial zone have a PM2.5 below 23."""
    industrial = df[df["zone"].str.lower() == "industrial"]
    condition = industrial["pm25"] < 23
    truth = condition.all()
    if truth:
        expl = f"All {len(industrial)} industrial sensors have pm25 < 23."
    else:
        viol = industrial[~condition]
        expl = f"{len(viol)} industrial sensors violate the rule."
    return truth, expl

def stmt_6(df: pd.DataFrame):
    """6. All sensors in the residential zone have a noise level above 64 dB."""
    residential = df[df["zone"].str.lower() == "residential"]
    condition = residential["noise_db"] > 64
    truth = condition.all()
    if truth:
        expl = f"All {len(residential)} residential sensors have noise_db > 64 dB."
    else:
        viol = residential[~condition]
        expl = f"{len(viol)} residential sensors violate the rule."
    return truth, expl

def stmt_7(df: pd.DataFrame):
    """7. There exists at least one sensor in the industrial zone with a noise level below 50 dB."""
    industrial = df[df["zone"].str.lower() == "industrial"]
    truth = (industrial["noise_db"] < 50).any()
    if truth:
        count = industrial[industrial["noise_db"] < 50].shape[0]
        expl = f"{count} industrial sensor(s) have noise_db < 50 dB."
    else:
        expl = "No industrial sensor has noise_db < 50 dB."
    return truth, expl

def stmt_8(df: pd.DataFrame):
    """8. There exists at least one sensor in the residential zone with a foot traffic above 1200."""
    residential = df[df["zone"].str.lower() == "residential"]
    truth = (residential["foot_traffic"] > 1200).any()
    if truth:
        count = residential[residential["foot_traffic"] > 1200].shape[0]
        expl = f"{count} residential sensor(s) have foot_traffic > 1200."
    else:
        expl = "No residential sensor has foot_traffic > 1200."
    return truth, expl

def stmt_9(df: pd.DataFrame):
    """9. There exists at least one sensor in the park zone with a power use above 400 kWh."""
    park = df[df["zone"].str.lower() == "park"]
    truth = (park["power_use_kwh"] > 400).any()
    if truth:
        count = park[park["power_use_kwh"] > 400].shape[0]
        expl = f"{count} park sensor(s) have power_use_kwh > 400 kWh."
    else:
        expl = "No park sensor has power_use_kwh > 400 kWh."
    return truth, expl

def stmt_10(df: pd.DataFrame):
    """10. There exists at least one sensor in the downtown zone with a PM2.5 below 10."""
    downtown = df[df["zone"].str.lower() == "downtown"]
    truth = (downtown["pm25"] < 10).any()
    if truth:
        count = downtown[downtown["pm25"] < 10].shape[0]
        expl = f"{count} downtown sensor(s) have pm25 < 10."
    else:
        expl = "No downtown sensor has pm25 < 10."
    return truth, expl

def stmt_11(df: pd.DataFrame):
    """11. There exists at least one sensor in the industrial zone with a foot traffic above 1100."""
    industrial = df[df["zone"].str.lower() == "industrial"]
    truth = (industrial["foot_traffic"] > 1100).any()
    if truth:
        count = industrial[industrial["foot_traffic"] > 1100].shape[0]
        expl = f"{count} industrial sensor(s) have foot_traffic > 1100."
    else:
        expl = "No industrial sensor has foot_traffic > 1100."
    return truth, expl

def stmt_12(df: pd.DataFrame):
    """12. Most sensors in the industrial zone have a noise level below 55 dB."""
    industrial = df[df["zone"].str.lower() == "industrial"]
    condition = industrial["noise_db"] < 55
    truth = condition.mean() > 0.5
    if truth:
        expl = f"{condition.mean()*100:.1f}% of industrial sensors have noise_db < 55 dB."
    else:
        expl = f"Only {condition.mean()*100:.1f}% of industrial sensors have noise_db < 55 dB."
    return truth, expl

def stmt_13(df: pd.DataFrame):
    """13. Most sensors in the residential zone have a foot traffic above 600."""
    residential = df[df["zone"].str.lower() == "residential"]
    condition = residential["foot_traffic"] > 600
    truth = condition.mean() > 0.5
    if truth:
        expl = f"{condition.mean()*100:.1f}% of residential sensors have foot_traffic > 600."
    else:
        expl = f"Only {condition.mean()*100:.1f}% of residential sensors have foot_traffic > 600."
    return truth, expl

def stmt_14(df: pd.DataFrame):
    """14. Most sensors in the park zone have a power use above 200 kWh."""
    park = df[df["zone"].str.lower() == "park"]
    condition = park["power_use_kwh"] > 200
    truth = condition.mean() > 0.5
    if truth:
        expl = f"{condition.mean()*100:.1f}% of park sensors have power_use_kwh > 200 kWh."
    else:
        expl = f"Only {condition.mean()*100:.1f}% of park sensors have power_use_kwh > 200 kWh."
    return truth, expl

def stmt_15(df: pd.DataFrame):
    """15. Most sensors in the downtown zone have a PM2.5 below 30."""
    downtown = df[df["zone"].str.lower() == "downtown"]
    condition = downtown["pm25"] < 30
    truth = condition.mean() > 0.5
    if truth:
        expl = f"{condition.mean()*100:.1f}% of downtown sensors have pm25 < 30."
    else:
        expl = f"Only {condition.mean()*100:.1f}% of downtown sensors have pm25 < 30."
    return truth, expl

def stmt_16(df: pd.DataFrame):
    """16. No sensor in the residential zone has a noise level below 60 dB."""
    residential = df[df["zone"].str.lower() == "residential"]
    truth = (residential["noise_db"] < 60).sum() == 0
    if truth:
        expl = "No residential sensor has noise_db < 60 dB."
    else:
        count = residential[residential["noise_db"] < 60].shape[0]
        expl = f"{count} residential sensor(s) have noise_db < 60 dB."
    return truth, expl

def stmt_17(df: pd.DataFrame):
    """17. No sensor in the park zone has a PM2.5 above 35."""
    park = df[df["zone"].str.lower() == "park"]
    truth = (park["pm25"] > 35).sum() == 0
    if truth:
        expl = "No park sensor has pm25 > 35."
    else:
        count = park[park["pm25"] > 35].shape[0]
        expl = f"{count} park sensor(s) have pm25 > 35."
    return truth, expl

def stmt_18(df: pd.DataFrame):
    """18. No sensor in the downtown zone has a foot traffic below 400."""
    downtown = df[df["zone"].str.lower() == "downtown"]
    truth = (downtown["foot_traffic"] < 400).sum() == 0
    if truth:
        expl = "No downtown sensor has foot_traffic < 400."
    else:
        count = downtown[downtown["foot_traffic"] < 400].shape[0]
        expl = f"{count} downtown sensor(s) have foot_traffic < 400."
    return truth, expl

def stmt_19(df: pd.DataFrame):
    """19. If a sensor is in the industrial zone, then its average humidity is above 65%."""
    industrial = df[df["zone"].str.lower() == "industrial"]
    condition = industrial["avg_humidity"] > 65
    truth = condition.all()
    if truth:
        expl = f"All {len(industrial)} industrial sensors satisfy avg_humidity > 65%."
    else:
        viol = industrial[~condition]
        expl = f"{len(viol)} industrial sensors violate the rule."
    return truth, expl

def stmt_20(df: pd.DataFrame):
    """20. If a sensor is in the residential zone, then its power use is below 240 kWh."""
    residential = df[df["zone"].str.lower() == "residential"]
    condition = residential["power_use_kwh"] < 240
    truth = condition.all()
    if truth:
        expl = f"All {len(residential)} residential sensors have power_use_kwh < 240 kWh."
    else:
        viol = residential[~condition]
        expl = f"{len(viol)} residential sensors violate the rule."
    return truth, expl

def main():
    df = pd.read_csv("/content/drive/MyDrive/PhD2020/Year6/Spring2026/RA2026/July_Final_Setup_Results/GPT-3-Tables/table_97.csv")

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