import pandas as pd

def print_result(statement_no: int, description: str, truth: bool, explanation: str):
    status = "TRUE" if truth else "FALSE"
    print(f"\nStatement {statement_no}: {status}")
    print(f"  - {description}")
    print(f"  - Explanation: {explanation}")

def stmt_1(df: pd.DataFrame):
    """1. All downtown sensors have average temperature between 21.5 °C and 28.0 °C."""
    downtown = df[df["zone"] == "downtown"]
    condition = downtown["avg_temp_c"].between(21.5, 28.0, inclusive="both")
    truth = condition.all()
    if truth:
        expl = f"All {len(downtown)} downtown sensors satisfy the temperature range."
    else:
        viol = downtown[~condition]
        expl = f"{len(viol)} downtown sensors violate the range (ids: {', '.join(viol['sensor_id']))})."
    return truth, expl

def stmt_2(df: pd.DataFrame):
    """2. All industrial sensors have PM2.5 concentrations below 23 µg/m³."""
    industrial = df[df["zone"] == "industrial"]
    condition = industrial["pm25"] < 23
    truth = condition.all()
    if truth:
        expl = f"All {len(industrial)} industrial sensors have PM2.5 < 23."
    else:
        viol = industrial[~condition]
        expl = f"{len(viol)} industrial sensors exceed the limit (ids: {', '.join(viol['sensor_id']))})."
    return truth, expl

def stmt_3(df: pd.DataFrame):
    """3. The highest average humidity (67.1 %) is recorded by an industrial sensor (SN097003)."""
    max_humidity = df["avg_humidity"].max()
    rows = df[df["avg_humidity"] == max_humidity]
    truth = (max_humidity == 67.1) and any((rows["sensor_id"] == "SN097003") & (rows["zone"] == "industrial"))
    if truth:
        expl = f"Maximum humidity is 67.1% recorded by SN097003 (industrial)."
    else:
        expl = f"Maximum humidity is {max_humidity}%, not 67.1% or not recorded by SN097003."
    return truth, expl

def stmt_4(df: pd.DataFrame):
    """4. The lowest PM2.5 value (7.9 µg/m³) occurs at a downtown sensor (SN097015)."""
    min_pm25 = df["pm25"].min()
    rows = df[df["pm25"] == min_pm25]
    truth = (min_pm25 == 7.9) and any((rows["sensor_id"] == "SN097015") & (rows["zone"] == "downtown"))
    if truth:
        expl = f"Minimum PM2.5 is 7.9 recorded by SN097015 (downtown)."
    else:
        expl = f"Minimum PM2.5 is {min_pm25}, not 7.9 or not recorded by SN097015."
    return truth, expl

def stmt_5(df: pd.DataFrame):
    """5. The greatest foot traffic (1,319) is observed at a park sensor (SN097010)."""
    max_traffic = df["foot_traffic"].max()
    rows = df[df["foot_traffic"] == max_traffic]
    truth = (max_traffic == 1319) and any((rows["sensor_id"] == "SN097010") & (rows["zone"] == "park"))
    if truth:
        expl = f"Maximum foot traffic is 1319 recorded by SN097010 (park)."
    else:
        expl = f"Maximum foot traffic is {max_traffic}, not 1319 or not recorded by SN097010."
    return truth, expl

def stmt_6(df: pd.DataFrame):
    """6. The greatest power consumption (441.7 kWh) is recorded by an industrial sensor (SN097003)."""
    max_power = df["power_use_kwh"].max()
    rows = df[df["power_use_kwh"] == max_power]
    truth = (max_power == 441.7) and any((rows["sensor_id"] == "SN097003") & (rows["zone"] == "industrial"))
    if truth:
        expl = f"Maximum power use is 441.7 kWh recorded by SN097003 (industrial)."
    else:
        expl = f"Maximum power use is {max_power}, not 441.7 or not recorded by SN097003."
    return truth, expl

def stmt_7(df: pd.DataFrame):
    """7. The loudest noise level (75.6 dB) is measured at a park sensor (SN097010)."""
    max_noise = df["noise_db"].max()
    rows = df[df["noise_db"] == max_noise]
    truth = (max_noise == 75.6) and any((rows["sensor_id"] == "SN097010") & (rows["zone"] == "park"))
    if truth:
        expl = f"Loudest noise is 75.6 dB recorded by SN097010 (park)."
    else:
        expl = f"Loudest noise is {max_noise}, not 75.6 or not recorded by SN097010."
    return truth, expl

def stmt_8(df: pd.DataFrame):
    """8. The quietest noise level (41.1 dB) is measured at a downtown sensor (SN097012)."""
    min_noise = df["noise_db"].min()
    rows = df[df["noise_db"] == min_noise]
    truth = (min_noise == 41.1) and any((rows["sensor_id"] == "SN097012") & (rows["zone"] == "downtown"))
    if truth:
        expl = f"Quietest noise is 41.1 dB recorded by SN097012 (downtown)."
    else:
        expl = f"Quietest noise is {min_noise}, not 41.1 or not recorded by SN097012."
    return truth, expl

def stmt_9(df: pd.DataFrame):
    """9. Most sensors (10 of 15) have average humidity above 55 %."""
    total = len(df)
    count = (df["avg_humidity"] > 55).sum()
    truth = (total == 15) and (count == 10)
    if truth:
        expl = f"Exactly 10 of 15 sensors have humidity >55%."
    else:
        expl = f"{count} of {total} sensors have humidity >55% (expected 10 of 15)."
    return truth, expl

def stmt_10(df: pd.DataFrame):
    """10. Most sensors (11 of 15) have foot traffic exceeding 600."""
    total = len(df)
    count = (df["foot_traffic"] > 600).sum()
    truth = (total == 15) and (count == 11)
    if truth:
        expl = f"Exactly 11 of 15 sensors have foot traffic >600."
    else:
        expl = f"{count} of {total} sensors have foot traffic >600 (expected 11 of 15)."
    return truth, expl

def stmt_11(df: pd.DataFrame):
    """11. There exists at least one park sensor with noise above 70 dB (SN097010)."""
    park_noise = df[(df["zone"] == "park") & (df["noise_db"] > 70)]
    truth = not park_noise.empty and any(park_noise["sensor_id"] == "SN097010")
    if truth:
        expl = f"Park sensor SN097010 has noise {park_noise.loc[park_noise['sensor_id']=='SN097010', 'noise_db'].iloc[0]} dB >70."
    else:
        expl = f"No park sensor with noise >70 dB matching SN097010 found."
    return truth, expl

def stmt_12(df: pd.DataFrame):
    """12. No industrial sensor has foot traffic below 500."""
    industrial = df[df["zone"] == "industrial"]
    condition = industrial["foot_traffic"] >= 500
    truth = condition.all()
    if truth:
        expl = f"All {len(industrial)} industrial sensors have foot traffic ≥500."
    else:
        viol = industrial[~condition]
        expl = f"{len(viol)} industrial sensors have foot traffic <500 (ids: {', '.join(viol['sensor_id']))})."
    return truth, expl

def stmt_13(df: pd.DataFrame):
    """13. If a sensor is located in the park zone, then its average temperature is between 20.6 °C and 27.6 °C."""
    park = df[df["zone"] == "park"]
    condition = park["avg_temp_c"].between(20.6, 27.6, inclusive="both")
    truth = condition.all()
    if truth:
        expl = f"All {len(park)} park sensors satisfy the temperature range."
    else:
        viol = park[~condition]
        expl = f"{len(viol)} park sensors violate the range (ids: {', '.join(viol['sensor_id']))})."
    return truth, expl

def stmt_14(df: pd.DataFrame):
    """14. If average temperature is below 22 °C, then the sensor is in either the downtown or park zone."""
    low_temp = df[df["avg_temp_c"] < 22]
    condition = low_temp["zone"].isin(["downtown", "park"])
    truth = condition.all()
    if truth:
        expl = f"All {len(low_temp)} sensors with temp <22°C are in downtown or park."
    else:
        viol = low_temp[~condition]
        expl = f"{len(viol)} sensors with temp <22°C are in other zones (ids: {', '.join(viol['sensor_id']))})."
    return truth, expl

def stmt_15(df: pd.DataFrame):
    """15. If noise level exceeds 70 dB, then foot traffic is greater than 1,200."""
    high_noise = df[df["noise_db"] > 70]
    condition = high_noise["foot_traffic"] > 1200
    truth = condition.all()
    if truth:
        expl = f"All {len(high_noise)} sensors with noise >70 dB have foot traffic >1200."
    else:
        viol = high_noise[~condition]
        expl = f"{len(viol)} sensors violate the rule (ids: {', '.join(viol['sensor_id']))})."
    return truth, expl

def stmt_16(df: pd.DataFrame):
    """16. The downtown zone contains the sensor with the lowest recorded power use (154.1 kWh at SN097008)."""
    min_power = df["power_use_kwh"].min()
    rows = df[df["power_use_kwh"] == min_power]
    truth = (min_power == 154.1) and any((rows["sensor_id"] == "SN097008") & (rows["zone"] == "downtown"))
    if truth:
        expl = f"Minimum power use is 154.1 kWh recorded by SN097008 (downtown)."
    else:
        expl = f"Minimum power use is {min_power}, not 154.1 or not recorded by SN097008."
    return truth, expl

def stmt_17(df: pd.DataFrame):
    """17. All residential sensors have average humidity below 60 %."""
    residential = df[df["zone"] == "residential"]
    condition = residential["avg_humidity"] < 60
    truth = condition.all()
    if truth:
        expl = f"All {len(residential)} residential sensors have humidity <60%."
    else:
        viol = residential[~condition]
        expl = f"{len(viol)} residential sensors exceed 60% humidity (ids: {', '.join(viol['sensor_id']))})."
    return truth, expl

def stmt_18(df: pd.DataFrame):
    """18. The park zone has the widest range of average temperatures (20.6 °C to 27.6 °C)."""
    ranges = {}
    for zone, group in df.groupby("zone"):
        min_t = group["avg_temp_c"].min()
        max_t = group["avg_temp_c"].max()
        ranges[zone] = (max_t - min_t, min_t, max_t)
    widest_zone = max(ranges.items(), key=lambda x: x[1][0])[0]
    min_t, max_t = ranges[widest_zone][1], ranges[widest_zone][2]
    truth = (widest_zone == "park") and (abs(min_t - 20.6) < 1e-6) and (abs(max_t - 27.6) < 1e-6)
    if truth:
        expl = f"Park zone has the largest temperature range ({min_t}‑{max_t} °C)."
    else:
        expl = f"Widest range belongs to {widest_zone} ({min_t}‑{max_t} °C), not park with 20.6‑27.6 °C."
    return truth, expl

def stmt_19(df: pd.DataFrame):
    """19. Sensors with average temperature above 27 °C are found only in downtown, residential, and park zones (none in industrial)."""
    high_temp = df[df["avg_temp_c"] > 27]
    condition = ~high_temp["zone"].isin(["industrial"])
    truth = condition.all()
    if truth:
        expl = f"All {len(high_temp)} sensors with temp >27°C are outside industrial zone."
    else:
        viol = high_temp[high_temp["zone"] == "industrial"]
        expl = f"{len(viol)} sensors with temp >27°C are in industrial (ids: {', '.join(viol['sensor_id']))})."
    return truth, expl

def stmt_20(df: pd.DataFrame):
    """20. The industrial zone has the smallest number of sensors (2) among all zones."""
    counts = df["zone"].value_counts()
    industrial_count = counts.get("industrial", 0)
    min_count = counts.min()
    truth = (industrial_count == 2) and (industrial_count == min_count) and (list(counts).count(min_count) == 1)
    if truth:
        expl = f"Industrial zone has 2 sensors, the unique smallest count."
    else:
        expl = f"Industrial count = {industrial_count}; smallest count = {min_count} (counts: {counts.to_dict()})."
    return truth, expl

def main():
    df = pd.read_csv("./GPT-3-Tables/table_97.csv")
    # Convert columns to numeric where possible
    for col in ["avg_temp_c", "avg_humidity", "pm25", "noise_db", "foot_traffic", "power_use_kwh"]:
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