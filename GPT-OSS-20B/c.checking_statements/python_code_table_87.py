import pandas as pd

def print_result(statement_no: int, description: str, truth: bool, explanation: str):
    status = "TRUE" if truth else "FALSE"
    print(f"\nStatement {statement_no}: {status}")
    print(f"  - {description}")
    print(f"  - Explanation: {explanation}")

def stmt_1(df: pd.DataFrame):
    """1. All residential sensors have avg_temp_c below 26°C."""
    res = df[df["zone"] == "residential"]
    condition = res["avg_temp_c"] < 26
    truth = condition.all()
    if truth:
        expl = f"All {len(res)} residential sensors have avg_temp_c below 26°C."
    else:
        viol = res[~condition]
        expl = f"{len(viol)} residential sensors violate the rule."
    return truth, expl

def stmt_2(df: pd.DataFrame):
    """2. All downtown sensors have noise_db above 45 dB."""
    dt = df[df["zone"] == "downtown"]
    condition = dt["noise_db"] > 45
    truth = condition.all()
    if truth:
        expl = f"All {len(dt)} downtown sensors have noise_db above 45 dB."
    else:
        viol = dt[~condition]
        expl = f"{len(viol)} downtown sensors violate the rule."
    return truth, expl

def stmt_3(df: pd.DataFrame):
    """3. All industrial sensors have pm25 below 30 µg/m3."""
    ind = df[df["zone"] == "industrial"]
    condition = ind["pm25"] < 30
    truth = condition.all()
    if truth:
        expl = f"All {len(ind)} industrial sensors have pm25 below 30 µg/m3."
    else:
        viol = ind[~condition]
        expl = f"{len(viol)} industrial sensors violate the rule."
    return truth, expl

def stmt_4(df: pd.DataFrame):
    """4. All park sensors have avg_humidity below 54%."""
    park = df[df["zone"] == "park"]
    condition = park["avg_humidity"] < 54
    truth = condition.all()
    if truth:
        expl = f"All {len(park)} park sensors have avg_humidity below 54%."
    else:
        viol = park[~condition]
        expl = f"{len(viol)} park sensors violate the rule."
    return truth, expl

def stmt_5(df: pd.DataFrame):
    """5. The sensor with the highest foot_traffic is SN087003 in the industrial zone."""
    idx = df["foot_traffic"].idxmax()
    sensor = df.loc[idx, "sensor_id"]
    zone = df.loc[idx, "zone"]
    truth = (sensor == "SN087003") and (zone == "industrial")
    if truth:
        expl = f"Sensor {sensor} in {zone} zone has the highest foot_traffic."
    else:
        expl = f"Sensor {sensor} in {zone} zone has the highest foot_traffic, not SN087003 in industrial zone."
    return truth, expl

def stmt_6(df: pd.DataFrame):
    """6. The sensor with the lowest power_use_kwh is SN087012 in the downtown zone."""
    idx = df["power_use_kwh"].idxmin()
    sensor = df.loc[idx, "sensor_id"]
    zone = df.loc[idx, "zone"]
    truth = (sensor == "SN087012") and (zone == "downtown")
    if truth:
        expl = f"Sensor {sensor} in {zone} zone has the lowest power_use_kwh."
    else:
        expl = f"Sensor {sensor} in {zone} zone has the lowest power_use_kwh, not SN087012 in downtown zone."
    return truth, expl

def stmt_7(df: pd.DataFrame):
    """7. All sensors in the park zone have noise_db less than 76 dB."""
    park = df[df["zone"] == "park"]
    condition = park["noise_db"] < 76
    truth = condition.all()
    if truth:
        expl = f"All {len(park)} park sensors have noise_db less than 76 dB."
    else:
        viol = park[~condition]
        expl = f"{len(viol)} park sensors violate the rule."
    return truth, expl

def stmt_8(df: pd.DataFrame):
    """8. The average pm25 across all sensors is less than 30 µg/m3."""
    mean_pm25 = df["pm25"].mean()
    truth = mean_pm25 < 30
    if truth:
        expl = f"Average pm25 is {mean_pm25:.2f} µg/m3, which is less than 30 µg/m3."
    else:
        expl = f"Average pm25 is {mean_pm25:.2f} µg/m3, which is not less than 30 µg/m3."
    return truth, expl

def stmt_9(df: pd.DataFrame):
    """9. The sensor with the highest avg_temp_c is SN087008 in the park zone."""
    idx = df["avg_temp_c"].idxmax()
    sensor = df.loc[idx, "sensor_id"]
    zone = df.loc[idx, "zone"]
    truth = (sensor == "SN087008") and (zone == "park")
    if truth:
        expl = f"Sensor {sensor} in {zone} zone has the highest avg_temp_c."
    else:
        expl = f"Sensor {sensor} in {zone} zone has the highest avg_temp_c, not SN087008 in park zone."
    return truth, expl

def stmt_10(df: pd.DataFrame):
    """10. The sensor with the lowest avg_temp_c is SN087010 in the industrial zone."""
    idx = df["avg_temp_c"].idxmin()
    sensor = df.loc[idx, "sensor_id"]
    zone = df.loc[idx, "zone"]
    truth = (sensor == "SN087010") and (zone == "industrial")
    if truth:
        expl = f"Sensor {sensor} in {zone} zone has the lowest avg_temp_c."
    else:
        expl = f"Sensor {sensor} in {zone} zone has the lowest avg_temp_c, not SN087010 in industrial zone."
    return truth, expl

def stmt_11(df: pd.DataFrame):
    """11. All sensors with noise_db above 70 dB are in downtown or park zones."""
    high_noise = df[df["noise_db"] > 70]
    condition = high_noise["zone"].isin(["downtown", "park"])
    truth = condition.all()
    if truth:
        expl = f"All {len(high_noise)} sensors with noise_db > 70 dB are in downtown or park zones."
    else:
        viol = high_noise[~condition]
        expl = f"{len(viol)} sensors with noise_db > 70 dB are not in downtown or park zones."
    return truth, expl

def stmt_12(df: pd.DataFrame):
    """12. The average foot_traffic for residential sensors is less than 1100."""
    res = df[df["zone"] == "residential"]
    mean_ft = res["foot_traffic"].mean()
    truth = mean_ft < 1100
    if truth:
        expl = f"Average foot_traffic for residential sensors is {mean_ft:.2f}, which is less than 1100."
    else:
        expl = f"Average foot_traffic for residential sensors is {mean_ft:.2f}, which is not less than 1100."
    return truth, expl

def stmt_13(df: pd.DataFrame):
    """13. The average foot_traffic for downtown sensors is less than 1100."""
    dt = df[df["zone"] == "downtown"]
    mean_ft = dt["foot_traffic"].mean()
    truth = mean_ft < 1100
    if truth:
        expl = f"Average foot_traffic for downtown sensors is {mean_ft:.2f}, which is less than 1100."
    else:
        expl = f"Average foot_traffic for downtown sensors is {mean_ft:.2f}, which is not less than 1100."
    return truth, expl

def stmt_14(df: pd.DataFrame):
    """14. The average foot_traffic for industrial sensors is less than 1200."""
    ind = df[df["zone"] == "industrial"]
    mean_ft = ind["foot_traffic"].mean()
    truth = mean_ft < 1200
    if truth:
        expl = f"Average foot_traffic for industrial sensors is {mean_ft:.2f}, which is less than 1200."
    else:
        expl = f"Average foot_traffic for industrial sensors is {mean_ft:.2f}, which is not less than 1200."
    return truth, expl

def stmt_15(df: pd.DataFrame):
    """15. The average power_use_kwh for park sensors is greater than 250 kWh."""
    park = df[df["zone"] == "park"]
    mean_pw = park["power_use_kwh"].mean()
    truth = mean_pw > 250
    if truth:
        expl = f"Average power_use_kwh for park sensors is {mean_pw:.2f} kWh, which is greater than 250 kWh."
    else:
        expl = f"Average power_use_kwh for park sensors is {mean_pw:.2f} kWh, which is not greater than 250 kWh."
    return truth, expl

def stmt_16(df: pd.DataFrame):
    """16. The average power_use_kwh for residential sensors is less than 400 kWh."""
    res = df[df["zone"] == "residential"]
    mean_pw = res["power_use_kwh"].mean()
    truth = mean_pw < 400
    if truth:
        expl = f"Average power_use_kwh for residential sensors is {mean_pw:.2f} kWh, which is less than 400 kWh."
    else:
        expl = f"Average power_use_kwh for residential sensors is {mean_pw:.2f} kWh, which is not less than 400 kWh."
    return truth, expl

def stmt_17(df: pd.DataFrame):
    """17. The sensor with the highest noise_db is SN087007 in the downtown zone."""
    idx = df["noise_db"].idxmax()
    sensor = df.loc[idx, "sensor_id"]
    zone = df.loc[idx, "zone"]
    truth = (sensor == "SN087007") and (zone == "downtown")
    if truth:
        expl = f"Sensor {sensor} in {zone} zone has the highest noise_db."
    else:
        expl = f"Sensor {sensor} in {zone} zone has the highest noise_db, not SN087007 in downtown zone."
    return truth, expl

def stmt_18(df: pd.DataFrame):
    """18. The sensor with the lowest noise_db is SN087015 in the park zone."""
    idx = df["noise_db"].idxmin()
    sensor = df.loc[idx, "sensor_id"]
    zone = df.loc[idx, "zone"]
    truth = (sensor == "SN087015") and (zone == "park")
    if truth:
        expl = f"Sensor {sensor} in {zone} zone has the lowest noise_db."
    else:
        expl = f"Sensor {sensor} in {zone} zone has the lowest noise_db, not SN087015 in park zone."
    return truth, expl

def stmt_19(df: pd.DataFrame):
    """19. All sensors with pm25 above 30 µg/m3 are in residential or park zones."""
    high_pm = df[df["pm25"] > 30]
    condition = high_pm["zone"].isin(["residential", "park"])
    truth = condition.all()
    if truth:
        expl = f"All {len(high_pm)} sensors with pm25 > 30 µg/m3 are in residential or park zones."
    else:
        viol = high_pm[~condition]
        expl = f"{len(viol)} sensors with pm25 > 30 µg/m3 are not in residential or park zones."
    return truth, expl

def stmt_20(df: pd.DataFrame):
    """20. The sensor with the highest avg_humidity is SN087012 in the downtown zone."""
    idx = df["avg_humidity"].idxmax()
    sensor = df.loc[idx, "sensor_id"]
    zone = df.loc[idx, "zone"]
    truth = (sensor == "SN087012") and (zone == "downtown")
    if truth:
        expl = f"Sensor {sensor} in {zone} zone has the highest avg_humidity."
    else:
        expl = f"Sensor {sensor} in {zone} zone has the highest avg_humidity, not SN087012 in downtown zone."
    return truth, expl

def main():
    df = pd.read_csv("/content/drive/MyDrive/PhD2020/Year6/Spring2026/RA2026/July_Final_Setup_Results/GPT-3-Tables/table_87.csv")
    for col in df.columns:
        try:
            df[col] = pd.to_numeric(df[col], errors="ignore")
        except Exception:
            pass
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