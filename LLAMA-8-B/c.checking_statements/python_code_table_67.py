import pandas as pd

def print_result(statement_no: int, description: str, truth: bool, explanation: str):
    status = "TRUE" if truth else "FALSE"
    print(f"\nStatement {statement_no}: {status}")
    print(f"  - {description}")
    print(f"  - Explanation: {explanation}")

def stmt_1(df: pd.DataFrame):
    """1. All sensors in the table are located in either industrial, park, residential, or downtown zones."""
    needed = ["zone"]
    missing = set(needed) - set(df.columns)
    if missing:
        return False, f"Missing required columns: {missing}"

    local = df.copy()
    zones = local["zone"].unique()
    truth = "industrial" in zones or "park" in zones or "residential" in zones or "downtown" in zones
    if truth:
        expl = f"Found valid zones: {zones}."
    else:
        expl = f"No valid zones found: {zones}."
    return truth, expl

def stmt_2(df: pd.DataFrame):
    """2. There exists at least one sensor in the table that measures an average temperature of 27.7 degrees Celsius."""
    needed = ["avg_temp_c"]
    missing = set(needed) - set(df.columns)
    if missing:
        return False, f"Missing required columns: {missing}"

    local = df.copy()
    local["avg_temp_c"] = pd.to_numeric(local["avg_temp_c"], errors="coerce")
    local = local.dropna(subset=["avg_temp_c"])
    truth = not local["avg_temp_c"].empty and (local["avg_temp_c"] == 27.7).any()
    if truth:
        expl = f"Found a sensor with avg_temp_c = 27.7."
    else:
        expl = f"No sensor with avg_temp_c = 27.7 found."
    return truth, expl

def stmt_3(df: pd.DataFrame):
    """3. For all sensors in the industrial zone, the average humidity is greater than 54.8%."""
    needed = ["zone", "avg_humidity"]
    missing = set(needed) - set(df.columns)
    if missing:
        return False, f"Missing required columns: {missing}"

    local = df.copy()
    local["avg_humidity"] = pd.to_numeric(local["avg_humidity"], errors="coerce")
    local = local.dropna(subset=["avg_humidity"])
    industrial = local[local["zone"] == "industrial"]
    truth = not industrial["avg_humidity"].empty and (industrial["avg_humidity"] > 54.8).all()
    if truth:
        expl = f"Found all industrial sensors with avg_humidity > 54.8."
    else:
        expl = f"Not all industrial sensors have avg_humidity > 54.8."
    return truth, expl

def stmt_4(df: pd.DataFrame):
    """4. Most sensors in the table have a foot traffic count greater than 500."""
    needed = ["foot_traffic"]
    missing = set(needed) - set(df.columns)
    if missing:
        return False, f"Missing required columns: {missing}"

    local = df.copy()
    local["foot_traffic"] = pd.to_numeric(local["foot_traffic"], errors="coerce")
    local = local.dropna(subset=["foot_traffic"])
    truth = (local["foot_traffic"] > 500).any()
    if truth:
        expl = f"Found a sensor with foot_traffic > 500."
    else:
        expl = f"No sensor with foot_traffic > 500 found."
    return truth, expl

def stmt_5(df: pd.DataFrame):
    """5. No sensors in the table have a power use of less than 120 kWh."""
    needed = ["power_use_kwh"]
    missing = set(needed) - set(df.columns)
    if missing:
        return False, f"Missing required columns: {missing}"

    local = df.copy()
    local["power_use_kwh"] = pd.to_numeric(local["power_use_kwh"], errors="coerce")
    local = local.dropna(subset=["power_use_kwh"])
    truth = not (local["power_use_kwh"] < 120).any()
    if truth:
        expl = f"No sensor with power_use_kwh < 120 found."
    else:
        expl = f"A sensor with power_use_kwh < 120 found."
    return truth, expl

def stmt_6(df: pd.DataFrame):
    """6. If a sensor is located in the downtown zone, then its average temperature is less than 25 degrees Celsius."""
    needed = ["zone", "avg_temp_c"]
    missing = set(needed) - set(df.columns)
    if missing:
        return False, f"Missing required columns: {missing}"

    local = df.copy()
    local["avg_temp_c"] = pd.to_numeric(local["avg_temp_c"], errors="coerce")
    local = local.dropna(subset=["avg_temp_c"])
    downtown = local[local["zone"] == "downtown"]
    antecedent = downtown["zone"].astype(str).str.strip().eq("downtown")
    consequent = downtown["avg_temp_c"] < 25
    viol = downtown[antecedent & ~(consequent)]
    truth = bool(viol.empty)
    if truth:
        expl = f"No violations found. Checked {len(downtown)} downtown rows."
    else:
        preview = viol[["zone", "avg_temp_c"]].to_dict(orient="records")
        expl = f"Found {len(viol)} violating rows. Violating rows: {preview}."
    return truth, expl

def stmt_7(df: pd.DataFrame):
    """7. All sensors in the residential zone have an average humidity of less than 60%."""
    needed = ["zone", "avg_humidity"]
    missing = set(needed) - set(df.columns)
    if missing:
        return False, f"Missing required columns: {missing}"

    local = df.copy()
    local["avg_humidity"] = pd.to_numeric(local["avg_humidity"], errors="coerce")
    local = local.dropna(subset=["avg_humidity"])
    residential = local[local["zone"] == "residential"]
    truth = not residential["avg_humidity"].empty and (residential["avg_humidity"] < 60).all()
    if truth:
        expl = f"Found all residential sensors with avg_humidity < 60."
    else:
        expl = f"Not all residential sensors have avg_humidity < 60."
    return truth, expl

def stmt_8(df: pd.DataFrame):
    """8. There exists at least one sensor in the table that measures a noise level of 74.9 decibels."""
    needed = ["noise_db"]
    missing = set(needed) - set(df.columns)
    if missing:
        return False, f"Missing required columns: {missing}"

    local = df.copy()
    local["noise_db"] = pd.to_numeric(local["noise_db"], errors="coerce")
    local = local.dropna(subset=["noise_db"])
    truth = not local["noise_db"].empty and (local["noise_db"] == 74.9).any()
    if truth:
        expl = f"Found a sensor with noise_db = 74.9."
    else:
        expl = f"No sensor with noise_db = 74.9 found."
    return truth, expl

def stmt_9(df: pd.DataFrame):
    """9. For all sensors with a foot traffic count greater than 1000, the average temperature is less than 25 degrees Celsius."""
    needed = ["foot_traffic", "avg_temp_c"]
    missing = set(needed) - set(df.columns)
    if missing:
        return False, f"Missing required columns: {missing}"

    local = df.copy()
    local["avg_temp_c"] = pd.to_numeric(local["avg_temp_c"], errors="coerce")
    local = local.dropna(subset=["avg_temp_c"])
    high_traffic = local[local["foot_traffic"] > 1000]
    truth = not high_traffic["avg_temp_c"].empty and (high_traffic["avg_temp_c"] < 25).all()
    if truth:
        expl = f"Found all high traffic sensors with avg_temp_c < 25."
    else:
        expl = f"Not all high traffic sensors have avg_temp_c < 25."
    return truth, expl

def stmt_10(df: pd.DataFrame):
    """10. Most sensors in the table have a PM25 reading of less than 30."""
    needed = ["pm25"]
    missing = set(needed) - set(df.columns)
    if missing:
        return False, f"Missing required columns: {missing}"

    local = df.copy()
    local["pm25"] = pd.to_numeric(local["pm25"], errors="coerce")
    local = local.dropna(subset=["pm25"])
    truth = (local["pm25"] < 30).any()
    if truth:
        expl = f"Found a sensor with pm25 < 30."
    else:
        expl = f"No sensor with pm25 < 30 found."
    return truth, expl

def stmt_11(df: pd.DataFrame):
    """11. If a sensor is located in the industrial zone, then its power use is greater than 250 kWh."""
    needed = ["zone", "power_use_kwh"]
    missing = set(needed) - set(df.columns)
    if missing:
        return False, f"Missing required columns: {missing}"

    local = df.copy()
    local["power_use_kwh"] = pd.to_numeric(local["power_use_kwh"], errors="coerce")
    local = local.dropna(subset=["power_use_kwh"])
    industrial = local[local["zone"] == "industrial"]
    antecedent = industrial["zone"].astype(str).str.strip().eq("industrial")
    consequent = industrial["power_use_kwh"] > 250
    viol = industrial[antecedent & ~(consequent)]
    truth = bool(viol.empty)
    if truth:
        expl = f"No violations found. Checked {len(industrial)} industrial rows."
    else:
        preview = viol[["zone", "power_use_kwh"]].to_dict(orient="records")
        expl = f"Found {len(viol)} violating rows. Violating rows: {preview}."
    return truth, expl

def stmt_12(df: pd.DataFrame):
    """12. Every sensor in the table has a zone that is not 'park'."""
    needed = ["zone"]
    missing = set(needed) - set(df.columns)
    if missing:
        return False, f"Missing required columns: {missing}"

    local = df.copy()
    truth = not local["zone"].isin(["park"]).any()
    if truth:
        expl = f"No sensors in park zone found."
    else:
        expl = f"Sensors in park zone found."
    return truth, expl

def stmt_13(df: pd.DataFrame):
    """13. For all sensors in the downtown zone, the average humidity is greater than 55%."""
    needed = ["zone", "avg_humidity"]
    missing = set(needed) - set(df.columns)
    if missing:
        return False, f"Missing required columns: {missing}"

    local = df.copy()
    local["avg_humidity"] = pd.to_numeric(local["avg_humidity"], errors="coerce")
    local = local.dropna(subset=["avg_humidity"])
    downtown = local[local["zone"] == "downtown"]
    truth = not downtown["avg_humidity"].empty and (downtown["avg_humidity"] > 55).all()
    if truth:
        expl = f"Found all downtown sensors with avg_humidity > 55."
    else:
        expl = f"Not all downtown sensors have avg_humidity > 55."
    return truth, expl

def stmt_14(df: pd.DataFrame):
    """14. There exists at least one sensor in the table that measures a foot traffic count of 690."""
    needed = ["foot_traffic"]
    missing = set(needed) - set(df.columns)
    if missing:
        return False, f"Missing required columns: {missing}"

    local = df.copy()
    local["foot_traffic"] = pd.to_numeric(local["foot_traffic"], errors="coerce")
    local = local.dropna(subset=["foot_traffic"])
    truth = not local["foot_traffic"].empty and (local["foot_traffic"] == 690).any()
    if truth:
        expl = f"Found a sensor with foot_traffic = 690."
    else:
        expl = f"No sensor with foot_traffic = 690 found."
    return truth, expl

def stmt_15(df: pd.DataFrame):
    """15. If a sensor is located in the residential zone, then its average temperature is less than 24 degrees Celsius."""
    needed = ["zone", "avg_temp_c"]
    missing = set(needed) - set(df.columns)
    if missing:
        return False, f"Missing required columns: {missing}"

    local = df.copy()
    local["avg_temp_c"] = pd.to_numeric(local["avg_temp_c"], errors="coerce")
    local = local.dropna(subset=["avg_temp_c"])
    residential = local[local["zone"] == "residential"]
    antecedent = residential["zone"].astype(str).str.strip().eq("residential")
    consequent = residential["avg_temp_c"] < 24
    viol = residential[antecedent & ~(consequent)]
    truth = bool(viol.empty)
    if truth:
        expl = f"No violations found. Checked {len(residential)} residential rows."
    else:
        preview = viol[["zone", "avg_temp_c"]].to_dict(orient="records")
        expl = f"Found {len(viol)} violating rows. Violating rows: {preview}."
    return truth, expl

def stmt_16(df: pd.DataFrame):
    """16. All sensors in the table have a PM25 reading of at least 11.1."""
    needed = ["pm25"]
    missing = set(needed) - set(df.columns)
    if missing:
        return False, f"Missing required columns: {missing}"

    local = df.copy()
    local["pm25"] = pd.to_numeric(local["pm25"], errors="coerce")
    local = local.dropna(subset=["pm25"])
    truth = not local["pm25"].empty and (local["pm25"] >= 11.1).all()
    if truth:
        expl = f"Found all sensors with pm25 >= 11.1."
    else:
        expl = f"Not all sensors have pm25 >= 11.1."
    return truth, expl

def stmt_17(df: pd.DataFrame):
    """17. Most sensors in the table have a power use of less than 400 kWh."""
    needed = ["power_use_kwh"]
    missing = set(needed) - set(df.columns)
    if missing:
        return False, f"Missing required columns: {missing}"

    local = df.copy()
    local["power_use_kwh"] = pd.to_numeric(local["power_use_kwh"], errors="coerce")
    local = local.dropna(subset=["power_use_kwh"])
    truth = (local["power_use_kwh"] < 400).any()
    if truth:
        expl = f"Found a sensor with power_use_kwh < 400."
    else:
        expl = f"No sensor with power_use_kwh < 400 found."
    return truth, expl

def stmt_18(df: pd.DataFrame):
    """18. No sensors in the table have a noise level of less than 42.3 decibels."""
    needed = ["noise_db"]
    missing = set(needed) - set(df.columns)
    if missing:
        return False, f"Missing required columns: {missing}"

    local = df.copy()
    local["noise_db"] = pd.to_numeric(local["noise_db"], errors="coerce")
    local = local.dropna(subset=["noise_db"])
    truth = not (local["noise_db"] < 42.3).any()
    if truth:
        expl = f"No sensor with noise_db < 42.3 found."
    else:
        expl = f"A sensor with noise_db < 42.3 found."
    return truth, expl

def stmt_19(df: pd.DataFrame):
    """19. If a sensor is located in the industrial zone, then its average humidity is less than 60%."""
    needed = ["zone", "avg_humidity"]
    missing = set(needed) - set(df.columns)
    if missing:
        return False, f"Missing required columns: {missing}"

    local = df.copy()
    local["avg_humidity"] = pd.to_numeric(local["avg_humidity"], errors="coerce")
    local = local.dropna(subset=["avg_humidity"])
    industrial = local[local["zone"] == "industrial"]
    antecedent = industrial["zone"].astype(str).str.strip().eq("industrial")
    consequent = industrial["avg_humidity"] < 60
    viol = industrial[antecedent & ~(consequent)]
    truth = bool(viol.empty)
    if truth:
        expl = f"No violations found. Checked {len(industrial)} industrial rows."
    else:
        preview = viol[["zone", "avg_humidity"]].to_dict(orient="records")
        expl = f"Found {len(viol)} violating rows. Violating rows: {preview}."
    return truth, expl

def stmt_20(df: pd.DataFrame):
    """20. For all sensors with a power use of less than 200 kWh, the average temperature is less than 22 degrees Celsius."""
    needed = ["power_use_kwh", "avg_temp_c"]
    missing = set(needed) - set(df.columns)
    if missing:
        return False, f"Missing required columns: {missing}"

    local = df.copy()
    local["avg_temp_c"] = pd.to_numeric(local["avg_temp_c"], errors="coerce")
    local = local.dropna(subset=["avg_temp_c"])
    low_power = local[local["power_use_kwh"] < 200]
    truth = not low_power["avg_temp_c"].empty and (low_power["avg_temp_c"] < 22).all()
    if truth:
        expl = f"Found all low power sensors with avg_temp_c < 22."
    else:
        expl = f"Not all low power sensors have avg_temp_c < 22."
    return truth, expl

def main(file_path: str):
    try:
        df = pd.read_csv(file_path)
    except Exception as e:
        print(f"Error reading file '{file_path}': {e}")
        return

    for col in df.columns:
        converted = pd.to_numeric(df[col], errors="coerce")
        if converted.notna().sum() > 0:
            df[col] = converted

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
        truth = bool(truth)
        description = func.__doc__.strip()
        print_result(num, description, truth, explanation)

if __name__ == "__main__":
    main("/content/drive/MyDrive/RA2026/July_Final_Setup_Results/GPT-3-Tables/table_67.csv")