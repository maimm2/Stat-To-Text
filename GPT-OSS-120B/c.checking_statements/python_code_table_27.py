import pandas as pd

def print_result(statement_no: int, description: str, truth: bool, explanation: str):
    status = "TRUE" if truth else "FALSE"
    print(f"\nStatement {statement_no}: {status}")
    print(f"  - {description}")
    print(f"  - Explanation: {explanation}")

def stmt_1(df: pd.DataFrame):
    """All residential sensors have an average temperature above 23.5 °C."""
    residential = df[df["zone"] == "residential"]
    condition = residential["avg_temp_c"] > 23.5
    truth = condition.all()
    if truth:
        expl = f"All {len(residential)} residential sensors satisfy avg_temp_c > 23.5."
    else:
        viol = residential[~condition]
        expl = f"{len(viol)} residential sensors violate (avg_temp_c values: {viol['avg_temp_c'].tolist()})."
    return truth, expl

def stmt_2(df: pd.DataFrame):
    """All park sensors have an average temperature below 25 °C."""
    park = df[df["zone"] == "park"]
    condition = park["avg_temp_c"] < 25
    truth = condition.all()
    if truth:
        expl = f"All {len(park)} park sensors satisfy avg_temp_c < 25."
    else:
        viol = park[~condition]
        expl = f"{len(viol)} park sensors violate (avg_temp_c values: {viol['avg_temp_c'].tolist()})."
    return truth, expl

def stmt_3(df: pd.DataFrame):
    """All industrial sensors have an average temperature above 24 °C."""
    industrial = df[df["zone"] == "industrial"]
    condition = industrial["avg_temp_c"] > 24
    truth = condition.all()
    if truth:
        expl = f"All {len(industrial)} industrial sensors satisfy avg_temp_c > 24."
    else:
        viol = industrial[~condition]
        expl = f"{len(viol)} industrial sensors violate (avg_temp_c values: {viol['avg_temp_c'].tolist()})."
    return truth, expl

def stmt_4(df: pd.DataFrame):
    """All sensors with foot traffic exceeding 1300 are located in either the residential or park zones."""
    high_ft = df[df["foot_traffic"] > 1300]
    condition = high_ft["zone"].isin(["residential", "park"])
    truth = condition.all()
    if truth:
        expl = f"All {len(high_ft)} sensors with foot_traffic > 1300 are in residential or park."
    else:
        viol = high_ft[~condition]
        expl = f"{len(viol)} sensors violate (zones: {viol['zone'].tolist()})."
    return truth, expl

def stmt_5(df: pd.DataFrame):
    """There exists at least one park sensor with a PM2.5 concentration of 35.0 µg/m³."""
    exist = ((df["zone"] == "park") & (df["pm25"] == 35.0)).any()
    if exist:
        expl = "At least one park sensor with pm25 == 35.0 exists."
    else:
        expl = "No park sensor with pm25 == 35.0 found."
    return exist, expl

def stmt_6(df: pd.DataFrame):
    """There exists at least one residential sensor whose power consumption exceeds 350 kWh."""
    exist = ((df["zone"] == "residential") & (df["power_use_kwh"] > 350)).any()
    if exist:
        expl = "At least one residential sensor has power_use_kwh > 350."
    else:
        expl = "No residential sensor exceeds 350 kWh power consumption."
    return exist, expl

def stmt_7(df: pd.DataFrame):
    """There exists at least one industrial sensor with a noise level below 50 dB."""
    exist = ((df["zone"] == "industrial") & (df["noise_db"] < 50)).any()
    if exist:
        expl = "At least one industrial sensor has noise_db < 50."
    else:
        expl = "No industrial sensor has noise_db below 50 dB."
    return exist, expl

def stmt_8(df: pd.DataFrame):
    """There exists at least one downtown sensor with foot traffic below 900."""
    exist = ((df["zone"] == "downtown") & (df["foot_traffic"] < 900)).any()
    if exist:
        expl = "At least one downtown sensor has foot_traffic < 900."
    else:
        expl = "No downtown sensor has foot_traffic below 900."
    return exist, expl

def stmt_9(df: pd.DataFrame):
    """Most sensors (more than half) have an average humidity greater than 55 %."""
    condition = df["avg_humidity"] > 55
    count = condition.sum()
    truth = count > len(df) / 2
    expl = f"{count} out of {len(df)} sensors have avg_humidity > 55."
    return truth, expl

def stmt_10(df: pd.DataFrame):
    """Most sensors have foot traffic above 800."""
    condition = df["foot_traffic"] > 800
    count = condition.sum()
    truth = count > len(df) / 2
    expl = f"{count} out of {len(df)} sensors have foot_traffic > 800."
    return truth, expl

def stmt_11(df: pd.DataFrame):
    """No industrial sensor has a PM2.5 value above 30 µg/m³."""
    industrial = df[df["zone"] == "industrial"]
    viol = (industrial["pm25"] > 30).any()
    truth = not viol
    if truth:
        expl = "No industrial sensor exceeds pm25 > 30."
    else:
        bad = industrial[industrial["pm25"] > 30]
        expl = f"{len(bad)} industrial sensors violate (pm25 values: {bad['pm25'].tolist()})."
    return truth, expl

def stmt_12(df: pd.DataFrame):
    """If a sensor is in the park zone, then its average temperature is below 25 °C."""
    # Same as stmt_2 but phrased as implication
    return stmt_2(df)

def stmt_13(df: pd.DataFrame):
    """If a sensor’s noise level exceeds 70 dB, then the sensor is located in the residential zone."""
    high_noise = df[df["noise_db"] > 70]
    condition = high_noise["zone"] == "residential"
    truth = condition.all()
    if truth:
        expl = f"All {len(high_noise)} sensors with noise_db > 70 are residential."
    else:
        viol = high_noise[~condition]
        expl = f"{len(viol)} sensors violate (zones: {viol['zone'].tolist()})."
    return truth, expl

def stmt_14(df: pd.DataFrame):
    """If a sensor’s power use is above 430 kWh, then it is in the park zone."""
    high_power = df[df["power_use_kwh"] > 430]
    condition = high_power["zone"] == "park"
    truth = condition.all()
    if truth:
        expl = f"All {len(high_power)} sensors with power_use_kwh > 430 are in park."
    else:
        viol = high_power[~condition]
        expl = f"{len(viol)} sensors violate (zones: {viol['zone'].tolist()})."
    return truth, expl

def stmt_15(df: pd.DataFrame):
    """If a sensor’s PM2.5 equals 35.0 µg/m³, then its zone is either residential or park."""
    pm35 = df[df["pm25"] == 35.0]
    condition = pm35["zone"].isin(["residential", "park"])
    truth = condition.all()
    if truth:
        expl = f"All {len(pm35)} sensors with pm25 == 35.0 are in residential or park."
    else:
        viol = pm35[~condition]
        expl = f"{len(viol)} sensors violate (zones: {viol['zone'].tolist()})."
    return truth, expl

def stmt_16(df: pd.DataFrame):
    """The sensor with the highest noise level (73.9 dB) is located in the residential zone."""
    max_noise = df["noise_db"].max()
    sensors = df[df["noise_db"] == max_noise]
    truth = (max_noise == 73.9) and (sensors["zone"] == "residential").all()
    if truth:
        expl = f"Highest noise level is 73.9 dB and all such sensors are residential."
    else:
        expl = f"Highest noise level is {max_noise} dB; expected 73.9 dB and residential zone."
    return truth, expl

def stmt_17(df: pd.DataFrame):
    """The sensor with the highest foot traffic (1433) is located in the park zone."""
    max_ft = df["foot_traffic"].max()
    sensors = df[df["foot_traffic"] == max_ft]
    truth = (max_ft == 1433) and (sensors["zone"] == "park").all()
    if truth:
        expl = f"Highest foot traffic is 1433 and all such sensors are in park."
    else:
        expl = f"Highest foot traffic is {max_ft}; expected 1433 and park zone."
    return truth, expl

def stmt_18(df: pd.DataFrame):
    """The sensor with the highest power consumption (435.6 kWh) is located in the park zone."""
    max_power = df["power_use_kwh"].max()
    sensors = df[df["power_use_kwh"] == max_power]
    truth = (max_power == 435.6) and (sensors["zone"] == "park").all()
    if truth:
        expl = f"Highest power consumption is 435.6 kWh and all such sensors are in park."
    else:
        expl = f"Highest power consumption is {max_power}; expected 435.6 kWh and park zone."
    return truth, expl

def stmt_19(df: pd.DataFrame):
    """All downtown sensors have average humidity of at least 55 %."""
    downtown = df[df["zone"] == "downtown"]
    condition = downtown["avg_humidity"] >= 55
    truth = condition.all()
    if truth:
        expl = f"All {len(downtown)} downtown sensors have avg_humidity >= 55."
    else:
        viol = downtown[~condition]
        expl = f"{len(viol)} downtown sensors violate (avg_humidity values: {viol['avg_humidity'].tolist()})."
    return truth, expl

def stmt_20(df: pd.DataFrame):
    """All sensors with average temperature above 27 °C are in either residential or industrial zones."""
    high_temp = df[df["avg_temp_c"] > 27]
    condition = high_temp["zone"].isin(["residential", "industrial"])
    truth = condition.all()
    if truth:
        expl = f"All {len(high_temp)} sensors with avg_temp_c > 27 are in residential or industrial."
    else:
        viol = high_temp[~condition]
        expl = f"{len(viol)} sensors violate (zones: {viol['zone'].tolist()})."
    return truth, expl

def main():
    df = pd.read_csv("./GPT-3-Tables/table_27.csv")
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