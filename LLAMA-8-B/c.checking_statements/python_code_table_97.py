import pandas as pd

def print_result(statement_no: int, description: str, truth: bool, explanation: str):
    status = "TRUE" if truth else "FALSE"
    print(f"\nStatement {statement_no}: {status}")
    print(f"  - {description}")
    print(f"  - Explanation: {explanation}")

def stmt_1(df: pd.DataFrame):
    """1. All sensors in the table are located in either downtown, industrial, residential, or park zones."""
    needed = ["zone"]
    missing = set(needed) - set(df.columns)
    if missing:
        return False, f"Missing required columns: {missing}"

    local = df.copy()
    zones = local["zone"].unique()
    truth = bool(set(zones).issubset({"downtown", "industrial", "residential", "park"}))

    if truth:
        expl = f"All zones are valid: {zones}."
    else:
        expl = f"Invalid zones found: {zones}."

    return truth, expl

def stmt_2(df: pd.DataFrame):
    """2. There exists at least one sensor in the table that measures an average temperature of 28.0 degrees Celsius."""
    needed = ["avg_temp_c"]
    missing = set(needed) - set(df.columns)
    if missing:
        return False, f"Missing required columns: {missing}"

    local = df.copy()
    local["avg_temp_c"] = pd.to_numeric(local["avg_temp_c"], errors="coerce")
    local = local.dropna(subset=["avg_temp_c"])
    truth = bool(local["avg_temp_c"].eq(28.0).any())

    if truth:
        expl = f"Found a sensor with avg_temp_c = 28.0."
    else:
        expl = f"No sensor with avg_temp_c = 28.0 found."

    return truth, expl

def stmt_3(df: pd.DataFrame):
    """3. For all sensors in the downtown zone, the average humidity is greater than 62.0%."""
    needed = ["zone", "avg_humidity"]
    missing = set(needed) - set(df.columns)
    if missing:
        return False, f"Missing required columns: {missing}"

    local = df.copy()
    local["avg_humidity"] = pd.to_numeric(local["avg_humidity"], errors="coerce")
    local = local.dropna(subset=["avg_humidity"])
    downtown = local[local["zone"].eq("downtown")]
    truth = bool(downtown["avg_humidity"].gt(62.0).all())

    if truth:
        expl = f"All downtown sensors have avg_humidity > 62.0."
    else:
        expl = f"Downtown sensor with avg_humidity <= 62.0 found."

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
    truth = bool(local["foot_traffic"].gt(500).any())

    if truth:
        expl = f"Most sensors have foot_traffic > 500."
    else:
        expl = f"Most sensors have foot_traffic <= 500."

    return truth, expl

def stmt_5(df: pd.DataFrame):
    """5. No sensors in the table have a power use of less than 150 kWh."""
    needed = ["power_use_kwh"]
    missing = set(needed) - set(df.columns)
    if missing:
        return False, f"Missing required columns: {missing}"

    local = df.copy()
    local["power_use_kwh"] = pd.to_numeric(local["power_use_kwh"], errors="coerce")
    local = local.dropna(subset=["power_use_kwh"])
    truth = bool(local["power_use_kwh"].gt(150.0).all())

    if truth:
        expl = f"No sensor has power_use_kwh < 150.0."
    else:
        expl = f"Sensor with power_use_kwh < 150.0 found."

    return truth, expl

def stmt_6(df: pd.DataFrame):
    """6. If a sensor is located in the industrial zone, then its average temperature is less than 26.0 degrees Celsius."""
    needed = ["zone", "avg_temp_c"]
    missing = set(needed) - set(df.columns)
    if missing:
        return False, f"Missing required columns: {missing}"

    local = df.copy()
    local["avg_temp_c"] = pd.to_numeric(local["avg_temp_c"], errors="coerce")
    local = local.dropna(subset=["avg_temp_c"])
    antecedent = local["zone"].eq("industrial")
    consequent = local["avg_temp_c"].lt(26.0)
    viol = local[antecedent & ~(consequent)]
    truth = bool(viol.empty)

    if truth:
        expl = f"No violating rows found."
    else:
        preview = viol[["zone", "avg_temp_c"]].to_dict(orient="records")
        expl = f"Found {len(viol)} violating rows. Violating rows: {preview}."

    return truth, expl

def stmt_7(df: pd.DataFrame):
    """7. All sensors in the residential zone have an average humidity of less than 60.0%."""
    needed = ["zone", "avg_humidity"]
    missing = set(needed) - set(df.columns)
    if missing:
        return False, f"Missing required columns: {missing}"

    local = df.copy()
    local["avg_humidity"] = pd.to_numeric(local["avg_humidity"], errors="coerce")
    local = local.dropna(subset=["avg_humidity"])
    residential = local[local["zone"].eq("residential")]
    truth = bool(residential["avg_humidity"].lt(60.0).all())

    if truth:
        expl = f"All residential sensors have avg_humidity < 60.0."
    else:
        expl = f"Residential sensor with avg_humidity >= 60.0 found."

    return truth, expl

def stmt_8(df: pd.DataFrame):
    """8. There exists at least one sensor in the table that measures a PM2.5 level of 31.7."""
    needed = ["pm25"]
    missing = set(needed) - set(df.columns)
    if missing:
        return False, f"Missing required columns: {missing}"

    local = df.copy()
    local["pm25"] = pd.to_numeric(local["pm25"], errors="coerce")
    local = local.dropna(subset=["pm25"])
    truth = bool(local["pm25"].eq(31.7).any())

    if truth:
        expl = f"Found a sensor with pm25 = 31.7."
    else:
        expl = f"No sensor with pm25 = 31.7 found."

    return truth, expl

def stmt_9(df: pd.DataFrame):
    """9. For all sensors with a foot traffic count greater than 1000, their power use is greater than 200 kWh."""
    needed = ["foot_traffic", "power_use_kwh"]
    missing = set(needed) - set(df.columns)
    if missing:
        return False, f"Missing required columns: {missing}"

    local = df.copy()
    local["foot_traffic"] = pd.to_numeric(local["foot_traffic"], errors="coerce")
    local["power_use_kwh"] = pd.to_numeric(local["power_use_kwh"], errors="coerce")
    local = local.dropna(subset=["foot_traffic", "power_use_kwh"])
    high_traffic = local[local["foot_traffic"].gt(1000)]
    truth = bool(high_traffic["power_use_kwh"].gt(200.0).all())

    if truth:
        expl = f"All high-traffic sensors have power_use_kwh > 200.0."
    else:
        expl = f"High-traffic sensor with power_use_kwh <= 200.0 found."

    return truth, expl

def stmt_10(df: pd.DataFrame):
    """10. Most sensors in the table have a noise level of less than 70 dB."""
    needed = ["noise_db"]
    missing = set(needed) - set(df.columns)
    if missing:
        return False, f"Missing required columns: {missing}"

    local = df.copy()
    local["noise_db"] = pd.to_numeric(local["noise_db"], errors="coerce")
    local = local.dropna(subset=["noise_db"])
    truth = bool(local["noise_db"].lt(70.0).any())

    if truth:
        expl = f"Most sensors have noise_db < 70.0."
    else:
        expl = f"Most sensors have noise_db >= 70.0."

    return truth, expl

def stmt_11(df: pd.DataFrame):
    """11. If a sensor is located in the park zone, then its average temperature is less than 25.0 degrees Celsius."""
    needed = ["zone", "avg_temp_c"]
    missing = set(needed) - set(df.columns)
    if missing:
        return False, f"Missing required columns: {missing}"

    local = df.copy()
    local["avg_temp_c"] = pd.to_numeric(local["avg_temp_c"], errors="coerce")
    local = local.dropna(subset=["avg_temp_c"])
    antecedent = local["zone"].eq("park")
    consequent = local["avg_temp_c"].lt(25.0)
    viol = local[antecedent & ~(consequent)]
    truth = bool(viol.empty)

    if truth:
        expl = f"No violating rows found."
    else:
        preview = viol[["zone", "avg_temp_c"]].to_dict(orient="records")
        expl = f"Found {len(viol)} violating rows. Violating rows: {preview}."

    return truth, expl

def stmt_12(df: pd.DataFrame):
    """12. Every sensor in the table has a PM2.5 level greater than 14.6."""
    needed = ["pm25"]
    missing = set(needed) - set(df.columns)
    if missing:
        return False, f"Missing required columns: {missing}"

    local = df.copy()
    local["pm25"] = pd.to_numeric(local["pm25"], errors="coerce")
    local = local.dropna(subset=["pm25"])
    truth = bool(local["pm25"].gt(14.6).all())

    if truth:
        expl = f"All sensors have pm25 > 14.6."
    else:
        expl = f"Sensor with pm25 <= 14.6 found."

    return truth, expl

def stmt_13(df: pd.DataFrame):
    """13. For all sensors in the downtown zone, their power use is greater than 300 kWh."""
    needed = ["zone", "power_use_kwh"]
    missing = set(needed) - set(df.columns)
    if missing:
        return False, f"Missing required columns: {missing}"

    local = df.copy()
    local["power_use_kwh"] = pd.to_numeric(local["power_use_kwh"], errors="coerce")
    local = local.dropna(subset=["power_use_kwh"])
    downtown = local[local["zone"].eq("downtown")]
    truth = bool(downtown["power_use_kwh"].gt(300.0).all())

    if truth:
        expl = f"All downtown sensors have power_use_kwh > 300.0."
    else:
        expl = f"Downtown sensor with power_use_kwh <= 300.0 found."

    return truth, expl

def stmt_14(df: pd.DataFrame):
    """14. There exists at least one sensor in the table that measures a foot traffic count of 1319."""
    needed = ["foot_traffic"]
    missing = set(needed) - set(df.columns)
    if missing:
        return False, f"Missing required columns: {missing}"

    local = df.copy()
    local["foot_traffic"] = pd.to_numeric(local["foot_traffic"], errors="coerce")
    local = local.dropna(subset=["foot_traffic"])
    truth = bool(local["foot_traffic"].eq(1319).any())

    if truth:
        expl = f"Found a sensor with foot_traffic = 1319."
    else:
        expl = f"No sensor with foot_traffic = 1319 found."

    return truth, expl

def stmt_15(df: pd.DataFrame):
    """15. If a sensor is located in the residential zone, then its average humidity is less than 55.0%."""
    needed = ["zone", "avg_humidity"]
    missing = set(needed) - set(df.columns)
    if missing:
        return False, f"Missing required columns: {missing}"

    local = df.copy()
    local["avg_humidity"] = pd.to_numeric(local["avg_humidity"], errors="coerce")
    local = local.dropna(subset=["avg_humidity"])
    antecedent = local["zone"].eq("residential")
    consequent = local["avg_humidity"].lt(55.0)
    viol = local[antecedent & ~(consequent)]
    truth = bool(viol.empty)

    if truth:
        expl = f"No violating rows found."
    else:
        preview = viol[["zone", "avg_humidity"]].to_dict(orient="records")
        expl = f"Found {len(viol)} violating rows. Violating rows: {preview}."

    return truth, expl

def stmt_16(df: pd.DataFrame):
    """16. All sensors in the industrial zone have a power use greater than 200 kWh."""
    needed = ["zone", "power_use_kwh"]
    missing = set(needed) - set(df.columns)
    if missing:
        return False, f"Missing required columns: {missing}"

    local = df.copy()
    local["power_use_kwh"] = pd.to_numeric(local["power_use_kwh"], errors="coerce")
    local = local.dropna(subset=["power_use_kwh"])
    industrial = local[local["zone"].eq("industrial")]
    truth = bool(industrial["power_use_kwh"].gt(200.0).all())

    if truth:
        expl = f"All industrial sensors have power_use_kwh > 200.0."
    else:
        expl = f"Industrial sensor with power_use_kwh <= 200.0 found."

    return truth, expl

def stmt_17(df: pd.DataFrame):
    """17. There exists at least one sensor in the table that measures a noise level of 75.6 dB."""
    needed = ["noise_db"]
    missing = set(needed) - set(df.columns)
    if missing:
        return False, f"Missing required columns: {missing}"

    local = df.copy()
    local["noise_db"] = pd.to_numeric(local["noise_db"], errors="coerce")
    local = local.dropna(subset=["noise_db"])
    truth = bool(local["noise_db"].eq(75.6).any())

    if truth:
        expl = f"Found a sensor with noise_db = 75.6."
    else:
        expl = f"No sensor with noise_db = 75.6 found."

    return truth, expl

def stmt_18(df: pd.DataFrame):
    """18. For all sensors with a power use greater than 400 kWh, their foot traffic count is greater than 1000."""
    needed = ["power_use_kwh", "foot_traffic"]
    missing = set(needed) - set(df.columns)
    if missing:
        return False, f"Missing required columns: {missing}"

    local = df.copy()
    local["power_use_kwh"] = pd.to_numeric(local["power_use_kwh"], errors="coerce")
    local["foot_traffic"] = pd.to_numeric(local["foot_traffic"], errors="coerce")
    local = local.dropna(subset=["power_use_kwh", "foot_traffic"])
    high_power = local[local["power_use_kwh"].gt(400.0)]
    truth = bool(high_power["foot_traffic"].gt(1000.0).all())

    if truth:
        expl = f"All high-power sensors have foot_traffic > 1000.0."
    else:
        expl = f"High-power sensor with foot_traffic <= 1000.0 found."

    return truth, expl

def stmt_19(df: pd.DataFrame):
    """19. Most sensors in the table have an average temperature greater than 22.0 degrees Celsius."""
    needed = ["avg_temp_c"]
    missing = set(needed) - set(df.columns)
    if missing:
        return False, f"Missing required columns: {missing}"

    local = df.copy()
    local["avg_temp_c"] = pd.to_numeric(local["avg_temp_c"], errors="coerce")
    local = local.dropna(subset=["avg_temp_c"])
    truth = bool(local["avg_temp_c"].gt(22.0).any())

    if truth:
        expl = f"Most sensors have avg_temp_c > 22.0."
    else:
        expl = f"Most sensors have avg_temp_c <= 22.0."

    return truth, expl

def stmt_20(df: pd.DataFrame):
    """20. If a sensor is located in the downtown zone, then its average humidity is greater than 55.0%."""
    needed = ["zone", "avg_humidity"]
    missing = set(needed) - set(df.columns)
    if missing:
        return False, f"Missing required columns: {missing}"

    local = df.copy()
    local["avg_humidity"] = pd.to_numeric(local["avg_humidity"], errors="coerce")
    local = local.dropna(subset=["avg_humidity"])
    antecedent = local["zone"].eq("downtown")
    consequent = local["avg_humidity"].gt(55.0)
    viol = local[antecedent & ~(consequent)]
    truth = bool(viol.empty)

    if truth:
        expl = f"No violating rows found."
    else:
        preview = viol[["zone", "avg_humidity"]].to_dict(orient="records")
        expl = f"Found {len(viol)} violating rows. Violating rows: {preview}."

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
    main("/content/drive/MyDrive/RA2026/July_Final_Setup_Results/GPT-3-Tables/table_97.csv")