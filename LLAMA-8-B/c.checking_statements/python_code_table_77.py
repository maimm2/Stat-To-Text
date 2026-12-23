import pandas as pd

def print_result(statement_no: int, description: str, truth: bool, explanation: str):
    status = "TRUE" if truth else "FALSE"
    print(f"\nStatement {statement_no}: {status}")
    print(f"  - {description}")
    print(f"  - Explanation: {explanation}")

def stmt_1(df: pd.DataFrame):
    """1. All sensors in the park zone have an average temperature between 21.1 and 27.5 degrees Celsius."""

    needed = ["zone", "avg_temp_c"]
    missing = set(needed) - set(df.columns)
    if missing:
        return False, f"Missing required columns: {missing}"

    local = df.dropna(subset=needed).copy()
    local["avg_temp_c"] = pd.to_numeric(local["avg_temp_c"], errors="coerce")
    local = local.dropna(subset=["avg_temp_c"])

    viol = local[(local["zone"] == "park") & ~(local["avg_temp_c"].between(21.1, 27.5, inclusive="both"))]

    truth = bool(viol.empty)

    if truth:
        expl = f"No violations found. Checked {len(local[local['zone'] == 'park'])} park zone rows."
    else:
        preview = viol[["zone", "avg_temp_c"]].to_dict(orient="records")
        expl = f"Found {len(viol)} violating rows. Violating rows: {preview}."

    return truth, expl

def stmt_2(df: pd.DataFrame):
    """2. There exists at least one sensor in the residential zone with a power usage of over 366 kilowatt-hours."""

    needed = ["zone", "power_use_kwh"]
    missing = set(needed) - set(df.columns)
    if missing:
        return False, f"Missing required columns: {missing}"

    local = df.dropna(subset=needed).copy()
    local["power_use_kwh"] = pd.to_numeric(local["power_use_kwh"], errors="coerce")
    local = local.dropna(subset=["power_use_kwh"])

    viol = local[(local["zone"] == "residential") & (local["power_use_kwh"] > 366)]

    truth = bool(viol.empty)

    if truth:
        expl = f"No violations found. Checked {len(local[local['zone'] == 'residential'])} residential zone rows."
    else:
        preview = viol[["zone", "power_use_kwh"]].to_dict(orient="records")
        expl = f"Found {len(viol)} violating rows. Violating rows: {preview}."

    return truth, expl

def stmt_3(df: pd.DataFrame):
    """3. Most sensors in the table have a foot traffic count of over 500 individuals."""

    needed = ["foot_traffic"]
    missing = set(needed) - set(df.columns)
    if missing:
        return False, f"Missing required columns: {missing}"

    local = df.dropna(subset=needed).copy()
    local["foot_traffic"] = pd.to_numeric(local["foot_traffic"], errors="coerce")
    local = local.dropna(subset=["foot_traffic"])

    viol = local[~(local["foot_traffic"] > 500)]

    truth = bool(viol.empty)

    if truth:
        expl = f"No violations found. Checked {len(local)} rows."
    else:
        preview = viol[["foot_traffic"]].to_dict(orient="records")
        expl = f"Found {len(viol)} violating rows. Violating rows: {preview}."

    return truth, expl

def stmt_4(df: pd.DataFrame):
    """4. No sensors in the industrial zone have a noise level below 40 decibels."""

    needed = ["zone", "noise_db"]
    missing = set(needed) - set(df.columns)
    if missing:
        return False, f"Missing required columns: {missing}"

    local = df.dropna(subset=needed).copy()
    local["noise_db"] = pd.to_numeric(local["noise_db"], errors="coerce")
    local = local.dropna(subset=["noise_db"])

    viol = local[(local["zone"] == "industrial") & (local["noise_db"] < 40)]

    truth = bool(viol.empty)

    if truth:
        expl = f"No violations found. Checked {len(local[local['zone'] == 'industrial'])} industrial zone rows."
    else:
        preview = viol[["zone", "noise_db"]].to_dict(orient="records")
        expl = f"Found {len(viol)} violating rows. Violating rows: {preview}."

    return truth, expl

def stmt_5(df: pd.DataFrame):
    """5. If a sensor is located in the downtown zone, then its average humidity is between 61.6 and 64.5 percent."""

    needed = ["zone", "avg_humidity"]
    missing = set(needed) - set(df.columns)
    if missing:
        return False, f"Missing required columns: {missing}"

    local = df.dropna(subset=needed).copy()
    local["avg_humidity"] = pd.to_numeric(local["avg_humidity"], errors="coerce")
    local = local.dropna(subset=["avg_humidity"])

    antecedent = local["zone"].astype(str).str.strip().eq("downtown")
    consequent = local["avg_humidity"].between(61.6, 64.5, inclusive="both")

    viol = local[antecedent & ~(consequent)]

    truth = bool(viol.empty)

    if truth:
        expl = f"No violations found. Checked {len(local[local['zone'] == 'downtown'])} downtown zone rows."
    else:
        preview = viol[["zone", "avg_humidity"]].to_dict(orient="records")
        expl = f"Found {len(viol)} violating rows. Violating rows: {preview}."

    return truth, expl

def stmt_6(df: pd.DataFrame):
    """6. All sensors with a PM2.5 reading of over 25 have a noise level of over 46.6 decibels."""

    needed = ["pm25", "noise_db"]
    missing = set(needed) - set(df.columns)
    if missing:
        return False, f"Missing required columns: {missing}"

    local = df.dropna(subset=needed).copy()
    local["pm25"] = pd.to_numeric(local["pm25"], errors="coerce")
    local["noise_db"] = pd.to_numeric(local["noise_db"], errors="coerce")
    local = local.dropna(subset=["pm25", "noise_db"])

    viol = local[(local["pm25"] > 25) & ~(local["noise_db"] > 46.6)]

    truth = bool(viol.empty)

    if truth:
        expl = f"No violations found. Checked {len(local[local['pm25'] > 25])} rows with PM2.5 > 25."
    else:
        preview = viol[["pm25", "noise_db"]].to_dict(orient="records")
        expl = f"Found {len(viol)} violating rows. Violating rows: {preview}."

    return truth, expl

def stmt_7(df: pd.DataFrame):
    """7. There exists at least one sensor in the park zone with a power usage of over 215 kilowatt-hours."""

    needed = ["zone", "power_use_kwh"]
    missing = set(needed) - set(df.columns)
    if missing:
        return False, f"Missing required columns: {missing}"

    local = df.dropna(subset=needed).copy()
    local["power_use_kwh"] = pd.to_numeric(local["power_use_kwh"], errors="coerce")
    local = local.dropna(subset=["power_use_kwh"])

    viol = local[(local["zone"] == "park") & (local["power_use_kwh"] > 215)]

    truth = bool(viol.empty)

    if truth:
        expl = f"No violations found. Checked {len(local[local['zone'] == 'park'])} park zone rows."
    else:
        preview = viol[["zone", "power_use_kwh"]].to_dict(orient="records")
        expl = f"Found {len(viol)} violating rows. Violating rows: {preview}."

    return truth, expl

def stmt_8(df: pd.DataFrame):
    """8. For all sensors with a foot traffic count of over 1000 individuals, their average temperature is between 22.9 and 27.5 degrees Celsius."""

    needed = ["foot_traffic", "avg_temp_c"]
    missing = set(needed) - set(df.columns)
    if missing:
        return False, f"Missing required columns: {missing}"

    local = df.dropna(subset=needed).copy()
    local["foot_traffic"] = pd.to_numeric(local["foot_traffic"], errors="coerce")
    local["avg_temp_c"] = pd.to_numeric(local["avg_temp_c"], errors="coerce")
    local = local.dropna(subset=["foot_traffic", "avg_temp_c"])

    viol = local[(local["foot_traffic"] > 1000) & ~(local["avg_temp_c"].between(22.9, 27.5, inclusive="both"))]

    truth = bool(viol.empty)

    if truth:
        expl = f"No violations found. Checked {len(local[local['foot_traffic'] > 1000])} rows with foot traffic > 1000."
    else:
        preview = viol[["foot_traffic", "avg_temp_c"]].to_dict(orient="records")
        expl = f"Found {len(viol)} violating rows. Violating rows: {preview}."

    return truth, expl

def stmt_9(df: pd.DataFrame):
    """9. If a sensor is located in the residential zone, then its average humidity is between 51 and 67.3 percent."""

    needed = ["zone", "avg_humidity"]
    missing = set(needed) - set(df.columns)
    if missing:
        return False, f"Missing required columns: {missing}"

    local = df.dropna(subset=needed).copy()
    local["avg_humidity"] = pd.to_numeric(local["avg_humidity"], errors="coerce")
    local = local.dropna(subset=["avg_humidity"])

    antecedent = local["zone"].astype(str).str.strip().eq("residential")
    consequent = local["avg_humidity"].between(51, 67.3, inclusive="both")

    viol = local[antecedent & ~(consequent)]

    truth = bool(viol.empty)

    if truth:
        expl = f"No violations found. Checked {len(local[local['zone'] == 'residential'])} residential zone rows."
    else:
        preview = viol[["zone", "avg_humidity"]].to_dict(orient="records")
        expl = f"Found {len(viol)} violating rows. Violating rows: {preview}."

    return truth, expl

def stmt_10(df: pd.DataFrame):
    """10. Most sensors in the table have a PM2.5 reading of over 12.6 micrograms per cubic meter."""

    needed = ["pm25"]
    missing = set(needed) - set(df.columns)
    if missing:
        return False, f"Missing required columns: {missing}"

    local = df.dropna(subset=needed).copy()
    local["pm25"] = pd.to_numeric(local["pm25"], errors="coerce")
    local = local.dropna(subset=["pm25"])

    viol = local[~(local["pm25"] > 12.6)]

    truth = bool(viol.empty)

    if truth:
        expl = f"No violations found. Checked {len(local)} rows."
    else:
        preview = viol[["pm25"]].to_dict(orient="records")
        expl = f"Found {len(viol)} violating rows. Violating rows: {preview}."

    return truth, expl

def stmt_11(df: pd.DataFrame):
    """11. No sensors in the downtown zone have a power usage of over 398.1 kilowatt-hours."""

    needed = ["zone", "power_use_kwh"]
    missing = set(needed) - set(df.columns)
    if missing:
        return False, f"Missing required columns: {missing}"

    local = df.dropna(subset=needed).copy()
    local["power_use_kwh"] = pd.to_numeric(local["power_use_kwh"], errors="coerce")
    local = local.dropna(subset=["power_use_kwh"])

    viol = local[(local["zone"] == "downtown") & (local["power_use_kwh"] > 398.1)]

    truth = bool(viol.empty)

    if truth:
        expl = f"No violations found. Checked {len(local[local['zone'] == 'downtown'])} downtown zone rows."
    else:
        preview = viol[["zone", "power_use_kwh"]].to_dict(orient="records")
        expl = f"Found {len(viol)} violating rows. Violating rows: {preview}."

    return truth, expl

def stmt_12(df: pd.DataFrame):
    """12. There exists at least one sensor in the park zone with a noise level of over 66.8 decibels."""

    needed = ["zone", "noise_db"]
    missing = set(needed) - set(df.columns)
    if missing:
        return False, f"Missing required columns: {missing}"

    local = df.dropna(subset=needed).copy()
    local["noise_db"] = pd.to_numeric(local["noise_db"], errors="coerce")
    local = local.dropna(subset=["noise_db"])

    viol = local[(local["zone"] == "park") & (local["noise_db"] > 66.8)]

    truth = bool(viol.empty)

    if truth:
        expl = f"No violations found. Checked {len(local[local['zone'] == 'park'])} park zone rows."
    else:
        preview = viol[["zone", "noise_db"]].to_dict(orient="records")
        expl = f"Found {len(viol)} violating rows. Violating rows: {preview}."

    return truth, expl

def stmt_13(df: pd.DataFrame):
    """13. For all sensors with a power usage of over 366 kilowatt-hours, their average temperature is between 23.2 and 27.5 degrees Celsius."""

    needed = ["power_use_kwh", "avg_temp_c"]
    missing = set(needed) - set(df.columns)
    if missing:
        return False, f"Missing required columns: {missing}"

    local = df.dropna(subset=needed).copy()
    local["power_use_kwh"] = pd.to_numeric(local["power_use_kwh"], errors="coerce")
    local["avg_temp_c"] = pd.to_numeric(local["avg_temp_c"], errors="coerce")
    local = local.dropna(subset=["power_use_kwh", "avg_temp_c"])

    viol = local[(local["power_use_kwh"] > 366) & ~(local["avg_temp_c"].between(23.2, 27.5, inclusive="both"))]

    truth = bool(viol.empty)

    if truth:
        expl = f"No violations found. Checked {len(local[local['power_use_kwh'] > 366])} rows with power usage > 366."
    else:
        preview = viol[["power_use_kwh", "avg_temp_c"]].to_dict(orient="records")
        expl = f"Found {len(viol)} violating rows. Violating rows: {preview}."

    return truth, expl

def stmt_14(df: pd.DataFrame):
    """14. If a sensor is located in the industrial zone, then its average temperature is between 25.7 and 27.5 degrees Celsius."""

    needed = ["zone", "avg_temp_c"]
    missing = set(needed) - set(df.columns)
    if missing:
        return False, f"Missing required columns: {missing}"

    local = df.dropna(subset=needed).copy()
    local["avg_temp_c"] = pd.to_numeric(local["avg_temp_c"], errors="coerce")
    local = local.dropna(subset=["avg_temp_c"])

    antecedent = local["zone"].astype(str).str.strip().eq("industrial")
    consequent = local["avg_temp_c"].between(25.7, 27.5, inclusive="both")

    viol = local[antecedent & ~(consequent)]

    truth = bool(viol.empty)

    if truth:
        expl = f"No violations found. Checked {len(local[local['zone'] == 'industrial'])} industrial zone rows."
    else:
        preview = viol[["zone", "avg_temp_c"]].to_dict(orient="records")
        expl = f"Found {len(viol)} violating rows. Violating rows: {preview}."

    return truth, expl

def stmt_15(df: pd.DataFrame):
    """15. All sensors with a foot traffic count of over 500 individuals have a PM2.5 reading of over 9.7 micrograms per cubic meter."""

    needed = ["foot_traffic", "pm25"]
    missing = set(needed) - set(df.columns)
    if missing:
        return False, f"Missing required columns: {missing}"

    local = df.dropna(subset=needed).copy()
    local["foot_traffic"] = pd.to_numeric(local["foot_traffic"], errors="coerce")
    local["pm25"] = pd.to_numeric(local["pm25"], errors="coerce")
    local = local.dropna(subset=["foot_traffic", "pm25"])

    viol = local[(local["foot_traffic"] > 500) & ~(local["pm25"] > 9.7)]

    truth = bool(viol.empty)

    if truth:
        expl = f"No violations found. Checked {len(local[local['foot_traffic'] > 500])} rows with foot traffic > 500."
    else:
        preview = viol[["foot_traffic", "pm25"]].to_dict(orient="records")
        expl = f"Found {len(viol)} violating rows. Violating rows: {preview}."

    return truth, expl

def stmt_16(df: pd.DataFrame):
    """16. There exists at least one sensor in the downtown zone with a power usage of over 127.4 kilowatt-hours."""

    needed = ["zone", "power_use_kwh"]
    missing = set(needed) - set(df.columns)
    if missing:
        return False, f"Missing required columns: {missing}"

    local = df.dropna(subset=needed).copy()
    local["power_use_kwh"] = pd.to_numeric(local["power_use_kwh"], errors="coerce")
    local = local.dropna(subset=["power_use_kwh"])

    viol = local[(local["zone"] == "downtown") & (local["power_use_kwh"] > 127.4)]

    truth = bool(viol.empty)

    if truth:
        expl = f"No violations found. Checked {len(local[local['zone'] == 'downtown'])} downtown zone rows."
    else:
        preview = viol[["zone", "power_use_kwh"]].to_dict(orient="records")
        expl = f"Found {len(viol)} violating rows. Violating rows: {preview}."

    return truth, expl

def stmt_17(df: pd.DataFrame):
    """17. For all sensors with a noise level of over 46.6 decibels, their average humidity is between 61.6 and 65.1 percent."""

    needed = ["noise_db", "avg_humidity"]
    missing = set(needed) - set(df.columns)
    if missing:
        return False, f"Missing required columns: {missing}"

    local = df.dropna(subset=needed).copy()
    local["noise_db"] = pd.to_numeric(local["noise_db"], errors="coerce")
    local["avg_humidity"] = pd.to_numeric(local["avg_humidity"], errors="coerce")
    local = local.dropna(subset=["noise_db", "avg_humidity"])

    viol = local[(local["noise_db"] > 46.6) & ~(local["avg_humidity"].between(61.6, 65.1, inclusive="both"))]

    truth = bool(viol.empty)

    if truth:
        expl = f"No violations found. Checked {len(local[local['noise_db'] > 46.6])} rows with noise level > 46.6."
    else:
        preview = viol[["noise_db", "avg_humidity"]].to_dict(orient="records")
        expl = f"Found {len(viol)} violating rows. Violating rows: {preview}."

    return truth, expl

def stmt_18(df: pd.DataFrame):
    """18. If a sensor is located in the park zone, then its average humidity is between 49.9 and 61.6 percent."""

    needed = ["zone", "avg_humidity"]
    missing = set(needed) - set(df.columns)
    if missing:
        return False, f"Missing required columns: {missing}"

    local = df.dropna(subset=needed).copy()
    local["avg_humidity"] = pd.to_numeric(local["avg_humidity"], errors="coerce")
    local = local.dropna(subset=["avg_humidity"])

    antecedent = local["zone"].astype(str).str.strip().eq("park")
    consequent = local["avg_humidity"].between(49.9, 61.6, inclusive="both")

    viol = local[antecedent & ~(consequent)]

    truth = bool(viol.empty)

    if truth:
        expl = f"No violations found. Checked {len(local[local['zone'] == 'park'])} park zone rows."
    else:
        preview = viol[["zone", "avg_humidity"]].to_dict(orient="records")
        expl = f"Found {len(viol)} violating rows. Violating rows: {preview}."

    return truth, expl

def stmt_19(df: pd.DataFrame):
    """19. Most sensors in the table have a foot traffic count of over 500 individuals."""

    needed = ["foot_traffic"]
    missing = set(needed) - set(df.columns)
    if missing:
        return False, f"Missing required columns: {missing}"

    local = df.dropna(subset=needed).copy()
    local["foot_traffic"] = pd.to_numeric(local["foot_traffic"], errors="coerce")
    local = local.dropna(subset=["foot_traffic"])

    viol = local[~(local["foot_traffic"] > 500)]

    truth = bool(viol.empty)

    if truth:
        expl = f"No violations found. Checked {len(local)} rows."
    else:
        preview = viol[["foot_traffic"]].to_dict(orient="records")
        expl = f"Found {len(viol)} violating rows. Violating rows: {preview}."

    return truth, expl

def stmt_20(df: pd.DataFrame):
    """20. No sensors in the residential zone have a PM2.5 reading of over 30.6 micrograms per cubic meter."""

    needed = ["zone", "pm25"]
    missing = set(needed) - set(df.columns)
    if missing:
        return False, f"Missing required columns: {missing}"

    local = df.dropna(subset=needed).copy()
    local["pm25"] = pd.to_numeric(local["pm25"], errors="coerce")
    local = local.dropna(subset=["pm25"])

    viol = local[(local["zone"] == "residential") & (local["pm25"] > 30.6)]

    truth = bool(viol.empty)

    if truth:
        expl = f"No violations found. Checked {len(local[local['zone'] == 'residential'])} residential zone rows."
    else:
        preview = viol[["zone", "pm25"]].to_dict(orient="records")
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
    main("/content/drive/MyDrive/RA2026/July_Final_Setup_Results/GPT-3-Tables/table_77.csv")