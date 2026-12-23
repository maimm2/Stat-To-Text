import pandas as pd

def print_result(statement_no: int, description: str, truth: bool, explanation: str):
    status = "TRUE" if truth else "FALSE"
    print(f"\nStatement {statement_no}: {status}")
    print(f"  - {description}")
    print(f"  - Explanation: {explanation}")

def stmt_1(df):
    """1. All downtown sensors have average temperature between 21.8°C and 25.4°C."""
    downtown = df[df["zone_lc"] == "downtown"]
    condition = downtown["avg_temp_c"].between(21.8, 25.4, inclusive="both")
    truth = condition.all()
    if truth:
        expl = f"All {len(downtown)} downtown sensors satisfy the temperature range."
    else:
        viol = downtown[~condition]
        expl = f"{len(viol)} downtown sensors violate the range (temps: {', '.join(map(str, viol['avg_temp_c'].tolist()))})."
    return truth, expl

def stmt_2(df):
    """2. There exists at least one park sensor with PM2.5 above 30 µg/m³."""
    park = df[df["zone_lc"] == "park"]
    condition = (park["pm25"] > 30).any()
    truth = condition
    if truth:
        expl = "At least one park sensor has PM2.5 > 30."
    else:
        expl = "No park sensor exceeds PM2.5 of 30."
    return truth, expl

def stmt_3(df):
    """3. Most sensors have foot traffic greater than 800."""
    total = len(df)
    count = (df["foot_traffic"] > 800).sum()
    truth = count > total / 2
    expl = f"{count}/{total} sensors ({count/total:.1%}) have foot traffic > 800."
    return truth, expl

def stmt_4(df):
    """4. No industrial sensor has noise level below 60 dB."""
    industrial = df[df["zone_lc"] == "industrial"]
    condition = (industrial["noise_db"] < 60).any()
    truth = not condition
    if truth:
        expl = "All industrial sensors have noise >= 60 dB."
    else:
        viol = industrial[industrial["noise_db"] < 60]
        expl = f"{len(viol)} industrial sensors violate (noise levels: {', '.join(map(str, viol['noise_db'].tolist()))})."
    return truth, expl

def stmt_5(df):
    """5. If a sensor is in the residential zone, its average humidity is at least 53.7%."""
    residential = df[df["zone_lc"] == "residential"]
    condition = residential["avg_humidity"] >= 53.7
    truth = condition.all()
    if truth:
        expl = f"All {len(residential)} residential sensors have humidity >= 53.7%."
    else:
        viol = residential[~condition]
        expl = f"{len(viol)} residential sensors violate (humidity: {', '.join(map(str, viol['avg_humidity'].tolist()))})."
    return truth, expl

def stmt_6(df):
    """6. All park sensors have average temperature of at least 21.4°C."""
    park = df[df["zone_lc"] == "park"]
    condition = park["avg_temp_c"] >= 21.4
    truth = condition.all()
    if truth:
        expl = f"All {len(park)} park sensors meet the temperature minimum."
    else:
        viol = park[~condition]
        expl = f"{len(viol)} park sensors violate (temps: {', '.join(map(str, viol['avg_temp_c'].tolist()))})."
    return truth, expl

def stmt_7(df):
    """7. The sensor with the highest foot traffic is located in the downtown zone."""
    max_ft = df["foot_traffic"].max()
    top = df[df["foot_traffic"] == max_ft]
    truth = (top["zone_lc"] == "downtown").all()
    if truth:
        expl = f"The highest foot traffic ({max_ft}) belongs to downtown sensor(s)."
    else:
        zones = ', '.join(top["zone_lc"].unique())
        expl = f"The highest foot traffic ({max_ft}) is in zone(s): {zones}."
    return truth, expl

def stmt_8(df):
    """8. There exists at least one downtown sensor with power use below 150 kWh."""
    downtown = df[df["zone_lc"] == "downtown"]
    truth = (downtown["power_use_kwh"] < 150).any()
    expl = "Found at least one downtown sensor with power < 150 kWh." if truth else "No downtown sensor uses < 150 kWh."
    return truth, expl

def stmt_9(df):
    """9. All sensors have average humidity between 50% and 64%."""
    condition = df["avg_humidity"].between(50, 64, inclusive="both")
    truth = condition.all()
    if truth:
        expl = "Every sensor's humidity lies within 50-64%."
    else:
        viol = df[~condition]
        expl = f"{len(viol)} sensors violate (humidity: {', '.join(map(str, viol['avg_humidity'].tolist()))})."
    return truth, expl

def stmt_10(df):
    """10. No sensor records a PM2.5 value below 9.6 µg/m³."""
    truth = not (df["pm25"] < 9.6).any()
    expl = "All sensors have PM2.5 >= 9.6." if truth else "Some sensors have PM2.5 < 9.6."
    return truth, expl

def stmt_11(df):
    """11. If a sensor is in the downtown zone, its average temperature is at least 21.8°C."""
    downtown = df[df["zone_lc"] == "downtown"]
    condition = downtown["avg_temp_c"] >= 21.8
    truth = condition.all()
    if truth:
        expl = f"All {len(downtown)} downtown sensors meet the temperature minimum."
    else:
        viol = downtown[~condition]
        expl = f"{len(viol)} downtown sensors violate (temps: {', '.join(map(str, viol['avg_temp_c'].tolist()))})."
    return truth, expl

def stmt_12(df):
    """12. The residential zone has the highest average power use among all zones."""
    means = df.groupby("zone_lc")["power_use_kwh"].mean()
    max_zone = means.idxmax()
    truth = max_zone == "residential"
    expl = f"Average power use per zone: {means.to_dict()}. Highest is {max_zone}."
    return truth, expl

def stmt_13(df):
    """13. Most sensors have noise levels between 45 dB and 70 dB."""
    condition = df["noise_db"].between(45, 70, inclusive="both")
    count = condition.sum()
    total = len(df)
    truth = count > total / 2
    expl = f"{count}/{total} sensors ({count/total:.1%}) have noise between 45-70 dB."
    return truth, expl

def stmt_14(df):
    """14. All sensors with foot traffic above 1300 have power use below 350 kWh."""
    subset = df[df["foot_traffic"] > 1300]
    condition = subset["power_use_kwh"] < 350
    truth = condition.all()
    if truth:
        expl = f"All {len(subset)} sensors with foot traffic >1300 meet power <350 kWh."
    else:
        viol = subset[~condition]
        expl = f"{len(viol)} sensors violate (power uses: {', '.join(map(str, viol['power_use_kwh'].tolist()))})."
    return truth, expl

def stmt_15(df):
    """15. There exists at least one sensor where PM2.5 exceeds 30 µg/m³ and noise is above 65 dB."""
    condition = ((df["pm25"] > 30) & (df["noise_db"] > 65)).any()
    truth = condition
    expl = "Found a sensor with PM2.5 > 30 and noise > 65 dB." if truth else "No sensor meets both criteria."
    return truth, expl

def stmt_16(df):
    """16. No park sensor has foot traffic below 500."""
    park = df[df["zone_lc"] == "park"]
    truth = not (park["foot_traffic"] < 500).any()
    expl = "All park sensors have foot traffic >= 500." if truth else "Some park sensors have foot traffic < 500."
    return truth, expl

def stmt_17(df):
    """17. The average humidity in industrial zones is higher than in downtown zones."""
    means = df.groupby("zone_lc")["avg_humidity"].mean()
    industrial = means.get("industrial", float('nan'))
    downtown = means.get("downtown", float('nan'))
    truth = industrial > downtown
    expl = f"Industrial avg humidity: {industrial:.2f}, Downtown avg humidity: {downtown:.2f}."
    return truth, expl

def stmt_18(df):
    """18. Most sensors have power use below 350 kWh."""
    condition = df["power_use_kwh"] < 350
    count = condition.sum()
    total = len(df)
    truth = count > total / 2
    expl = f"{count}/{total} sensors ({count/total:.1%}) have power use < 350 kWh."
    return truth, expl

def stmt_19(df):
    """19. If PM2.5 is above 30 µg/m³, the sensor is located in the downtown or park zone."""
    subset = df[df["pm25"] > 30]
    condition = subset["zone_lc"].isin(["downtown", "park"])
    truth = condition.all()
    if truth:
        expl = f"All {len(subset)} sensors with PM2.5 > 30 are in downtown or park."
    else:
        viol = subset[~condition]
        expl = f"{len(viol)} sensors violate (zones: {', '.join(viol['zone_lc'].unique())})."
    return truth, expl

def stmt_20(df):
    """20. The sensor with the highest noise level is located in the park zone."""
    max_noise = df["noise_db"].max()
    top = df[df["noise_db"] == max_noise]
    truth = (top["zone_lc"] == "park").all()
    if truth:
        expl = f"The highest noise ({max_noise}) belongs to park sensor(s)."
    else:
        zones = ', '.join(top["zone_lc"].unique())
        expl = f"The highest noise ({max_noise}) is in zone(s): {zones}."
    return truth, expl

def main():
    df = pd.read_csv("./GPT-3-Tables/table_7.csv")
    # Convert numeric columns safely
    for col in ["avg_temp_c", "avg_humidity", "pm25", "noise_db", "foot_traffic", "power_use_kwh"]:
        df[col] = pd.to_numeric(df[col], errors="coerce")
    # Normalise zone strings
    df["zone_lc"] = df["zone"].astype(str).str.strip().str.lower()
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