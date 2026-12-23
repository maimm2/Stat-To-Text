import pandas as pd

def print_result(statement_no: int, description: str, truth: bool, explanation: str):
    status = "TRUE" if truth else "FALSE"
    print(f"\nStatement {statement_no}: {status}")
    print(f"  - {description}")
    print(f"  - Explanation: {explanation}")

def stmt_1(df: pd.DataFrame):
    """1. All sensors in the industrial zone have average temperatures at or below 20.9°C."""
    industrial = df[df["zone"] == "industrial"]
    condition = industrial["avg_temp_c"] <= 20.9
    truth = condition.all()
    if truth:
        expl = f"All {len(industrial)} industrial sensors satisfy the temperature limit."
    else:
        viol = industrial[~condition]
        expl = f"{len(viol)} industrial sensors exceed 20.9°C (max: {viol['avg_temp_c'].max()})."
    return truth, expl

def stmt_2(df: pd.DataFrame):
    """2. The downtown zone contains the sensor with the highest recorded noise level of 70.8 dB."""
    max_noise = df["noise_db"].max()
    sensors_max = df[df["noise_db"] == max_noise]
    truth = (max_noise == 70.8) and any(sensors_max["zone"] == "downtown")
    if truth:
        expl = f"The highest noise is 70.8 dB and at least one such sensor is in downtown."
    else:
        if max_noise != 70.8:
            expl = f"The highest noise is {max_noise} dB, not 70.8 dB."
        else:
            expl = "No sensor with 70.8 dB is located in downtown."
    return truth, expl

def stmt_3(df: pd.DataFrame):
    """3. All park sensors have average humidity of at least 50.2%."""
    park = df[df["zone"] == "park"]
    condition = park["avg_humidity"] >= 50.2
    truth = condition.all()
    if truth:
        expl = f"All {len(park)} park sensors meet the humidity threshold."
    else:
        viol = park[~condition]
        expl = f"{len(viol)} park sensors fall below 50.2% (min: {viol['avg_humidity'].min()})."
    return truth, expl

def stmt_4(df: pd.DataFrame):
    """4. There exists at least one residential sensor with foot traffic exceeding 1100."""
    condition = (df["zone"] == "residential") & (df["foot_traffic"] > 1100)
    truth = condition.any()
    if truth:
        count = condition.sum()
        expl = f"{count} residential sensor(s) have foot traffic > 1100."
    else:
        expl = "No residential sensor exceeds 1100 foot traffic."
    return truth, expl

def stmt_5(df: pd.DataFrame):
    """5. Most sensors have average humidity above 50%."""
    condition = df["avg_humidity"] > 50
    count_true = condition.sum()
    total = len(df)
    truth = count_true > total / 2
    expl = f"{count_true}/{total} sensors ({count_true/total:.1%}) have humidity > 50%."
    return truth, expl

def stmt_6(df: pd.DataFrame):
    """6. If a sensor records foot traffic above 1100, its zone is residential."""
    subset = df[df["foot_traffic"] > 1100]
    condition = subset["zone"] == "residential"
    truth = condition.all()
    if truth:
        expl = f"All {len(subset)} sensors with foot traffic > 1100 are residential."
    else:
        viol = subset[~condition]
        expl = f"{len(viol)} sensor(s) with foot traffic > 1100 are not residential (zones: {', '.join(viol['zone'].unique())})."
    return truth, expl

def stmt_7(df: pd.DataFrame):
    """7. All sensors with an average temperature of 28.0°C are located in the residential zone."""
    subset = df[df["avg_temp_c"] == 28.0]
    condition = subset["zone"] == "residential"
    truth = condition.all()
    if truth:
        expl = f"All {len(subset)} sensors at 28.0°C are residential."
    else:
        viol = subset[~condition]
        expl = f"{len(viol)} sensor(s) at 28.0°C are not residential (zones: {', '.join(viol['zone'].unique())})."
    return truth, expl

def stmt_8(df: pd.DataFrame):
    """8. The sensor with the lowest power use (128.6 kWh) is located in the downtown zone."""
    min_power = df["power_use_kwh"].min()
    sensors_min = df[df["power_use_kwh"] == min_power]
    truth = (min_power == 128.6) and any(sensors_min["zone"] == "downtown")
    if truth:
        expl = f"The lowest power use is 128.6 kWh and at least one such sensor is downtown."
    else:
        if min_power != 128.6:
            expl = f"The lowest power use is {min_power} kWh, not 128.6 kWh."
        else:
            expl = "No sensor with 128.6 kWh is located in downtown."
    return truth, expl

def stmt_9(df: pd.DataFrame):
    """9. No industrial sensor has foot traffic below 800."""
    industrial = df[df["zone"] == "industrial"]
    condition = industrial["foot_traffic"] >= 800
    truth = condition.all()
    if truth:
        expl = f"All {len(industrial)} industrial sensors have foot traffic >= 800."
    else:
        viol = industrial[~condition]
        expl = f"{len(viol)} industrial sensor(s) have foot traffic below 800 (min: {viol['foot_traffic'].min()})."
    return truth, expl

def stmt_10(df: pd.DataFrame):
    """10. Most residential sensors have average noise levels below 60 dB."""
    residential = df[df["zone"] == "residential"]
    condition = residential["noise_db"] < 60
    count_true = condition.sum()
    total = len(residential)
    truth = count_true > total / 2
    expl = f"{count_true}/{total} residential sensors ({count_true/total:.1%}) have noise < 60 dB."
    return truth, expl

def stmt_11(df: pd.DataFrame):
    """11. If a sensor's pm25 exceeds 25, it is not located in the park zone."""
    subset = df[df["pm25"] > 25]
    condition = subset["zone"] != "park"
    truth = condition.all()
    if truth:
        expl = f"All {len(subset)} sensors with pm25 > 25 are outside the park zone."
    else:
        viol = subset[~condition]
        expl = f"{len(viol)} sensor(s) with pm25 > 25 are in the park zone."
    return truth, expl

def stmt_12(df: pd.DataFrame):
    """12. All park sensors have foot traffic between 400 and 1000."""
    park = df[df["zone"] == "park"]
    condition = park["foot_traffic"].between(400, 1000, inclusive="both")
    truth = condition.all()
    if truth:
        expl = f"All {len(park)} park sensors have foot traffic within 400‑1000."
    else:
        viol = park[~condition]
        expl = f"{len(viol)} park sensor(s) fall outside the range (min: {viol['foot_traffic'].min()}, max: {viol['foot_traffic'].max()})."
    return truth, expl

def stmt_13(df: pd.DataFrame):
    """13. The total power use of downtown sensors exceeds 800 kWh."""
    downtown = df[df["zone"] == "downtown"]
    total_power = downtown["power_use_kwh"].sum()
    truth = total_power > 800
    expl = f"Downtown sensors consume {total_power:.2f} kWh in total."
    return truth, expl

def stmt_14(df: pd.DataFrame):
    """14. There exists at least one sensor in each zone whose foot traffic exceeds 800."""
    zones = df["zone"].unique()
    missing = []
    for z in zones:
        if not ((df["zone"] == z) & (df["foot_traffic"] > 800)).any():
            missing.append(z)
    truth = len(missing) == 0
    if truth:
        expl = f"Every zone ({', '.join(zones)}) has at least one sensor with foot traffic > 800."
    else:
        expl = f"The following zone(s) lack a sensor with foot traffic > 800: {', '.join(missing)}."
    return truth, expl

def stmt_15(df: pd.DataFrame):
    """15. All sensors with noise level below 45 dB are located in either industrial or residential zones."""
    subset = df[df["noise_db"] < 45]
    allowed = {"industrial", "residential"}
    condition = subset["zone"].isin(allowed)
    truth = condition.all()
    if truth:
        expl = f"All {len(subset)} low-noise sensors are in allowed zones."
    else:
        viol = subset[~condition]
        expl = f"{len(viol)} sensor(s) with noise < 45 dB are in disallowed zones ({', '.join(viol['zone'].unique())})."
    return truth, expl

def stmt_16(df: pd.DataFrame):
    """16. The sensor with the highest foot traffic (1196) also has the highest average temperature (28.0°C)."""
    max_foot = df["foot_traffic"].max()
    sensors_max_foot = df[df["foot_traffic"] == max_foot]
    max_temp = df["avg_temp_c"].max()
    condition = (max_foot == 1196) and (max_temp == 28.0) and all(sensors_max_foot["avg_temp_c"] == max_temp)
    if condition:
        expl = f"Highest foot traffic is 1196 and that sensor(s) have the max temperature 28.0°C."
    else:
        parts = []
        if max_foot != 1196:
            parts.append(f"max foot traffic is {max_foot}, not 1196")
        if max_temp != 28.0:
            parts.append(f"max temperature is {max_temp}°C, not 28.0°C")
        if not all(sensors_max_foot["avg_temp_c"] == max_temp):
            parts.append("sensor(s) with max foot traffic do not share the max temperature")
        expl = "; ".join(parts) + "."
    truth = condition
    return truth, expl

def stmt_17(df: pd.DataFrame):
    """17. No sensor records both pm25 below 12 and noise above 65 dB."""
    condition = ~((df["pm25"] < 12) & (df["noise_db"] > 65))
    truth = condition.all()
    if truth:
        expl = "No sensor violates the combined pm25/noise condition."
    else:
        viol = df[(df["pm25"] < 12) & (df["noise_db"] > 65)]
        expl = f"{len(viol)} sensor(s) have pm25 < 12 and noise > 65 dB."
    return truth, expl

def stmt_18(df: pd.DataFrame):
    """18. Most sensors have power use above 200 kWh."""
    condition = df["power_use_kwh"] > 200
    count_true = condition.sum()
    total = len(df)
    truth = count_true > total / 2
    expl = f"{count_true}/{total} sensors ({count_true/total:.1%}) have power use > 200 kWh."
    return truth, expl

def stmt_19(df: pd.DataFrame):
    """19. If a residential sensor has average humidity above 62%, its pm25 exceeds 25."""
    subset = df[(df["zone"] == "residential") & (df["avg_humidity"] > 62)]
    condition = subset["pm25"] > 25
    truth = condition.all()
    if truth:
        expl = f"All {len(subset)} qualifying residential sensors have pm25 > 25."
    else:
        viol = subset[~condition]
        expl = f"{len(viol)} residential sensor(s) with humidity > 62% have pm25 <= 25."
    return truth, expl

def stmt_20(df: pd.DataFrame):
    """20. All sensors with power use below 150 kWh are located in the downtown or residential zones."""
    subset = df[df["power_use_kwh"] < 150]
    allowed = {"downtown", "residential"}
    condition = subset["zone"].isin(allowed)
    truth = condition.all()
    if truth:
        expl = f"All {len(subset)} low-power sensors are in allowed zones."
    else:
        viol = subset[~condition]
        expl = f"{len(viol)} sensor(s) with power < 150 kWh are in disallowed zones ({', '.join(viol['zone'].unique())})."
    return truth, expl

def main():
    df = pd.read_csv("./GPT-3-Tables/table_57.csv")
    # Convert columns to numeric where possible
    for col in df.columns:
        try:
            df[col] = pd.to_numeric(df[col], errors="coerce")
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