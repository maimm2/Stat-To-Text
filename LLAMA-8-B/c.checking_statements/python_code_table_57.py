import pandas as pd

def print_result(statement_no: int, description: str, truth: bool, explanation: str):
    status = "TRUE" if truth else "FALSE"
    print(f"\nStatement {statement_no}: {status}")
    print(f"  - {description}")
    print(f"  - Explanation: {explanation}")

def stmt_1(df: pd.DataFrame):
    """1. All sensors in the downtown zone have an average temperature between 22.5 and 25.5 degrees Celsius."""

    needed = ["zone", "avg_temp_c"]
    missing = set(needed) - set(df.columns)
    if missing:
        return False, f"Missing required columns: {missing}"

    local = df.dropna(subset=needed).copy()
    local["avg_temp_c"] = pd.to_numeric(local["avg_temp_c"], errors="coerce")
    local = local.dropna(subset=["avg_temp_c"])

    viol = local[(local["zone"] == "downtown") & ~(local["avg_temp_c"].between(22.5, 25.5, inclusive="both"))]

    truth = bool(viol.empty)

    if truth:
        expl = f"No violations found. Checked {len(local)} rows."
    else:
        preview = viol[["zone", "avg_temp_c"]].to_dict(orient="records")
        expl = f"Found {len(viol)} violating rows. Violating rows: {preview}."

    return truth, expl

def stmt_2(df: pd.DataFrame):
    """2. There exists at least one sensor in the park zone with an average humidity above 60%."""

    needed = ["zone", "avg_humidity"]
    missing = set(needed) - set(df.columns)
    if missing:
        return False, f"Missing required columns: {missing}"

    local = df.dropna(subset=needed).copy()
    local["avg_humidity"] = pd.to_numeric(local["avg_humidity"], errors="coerce")
    local = local.dropna(subset=["avg_humidity"])

    viol = local[local["zone"] == "park" & local["avg_humidity"] > 60]

    truth = bool(viol.empty)

    if truth:
        expl = f"No violations found. Checked {len(local)} rows."
    else:
        preview = viol[["zone", "avg_humidity"]].to_dict(orient="records")
        expl = f"Found {len(viol)} violating rows. Violating rows: {preview}."

    return truth, expl

def stmt_3(df: pd.DataFrame):
    """3. For all sensors with an average power use above 300 kWh, the zone is either downtown or park."""

    needed = ["zone", "power_use_kwh"]
    missing = set(needed) - set(df.columns)
    if missing:
        return False, f"Missing required columns: {missing}"

    local = df.dropna(subset=needed).copy()
    local["power_use_kwh"] = pd.to_numeric(local["power_use_kwh"], errors="coerce")
    local = local.dropna(subset=["power_use_kwh"])

    antecedent = local["power_use_kwh"] > 300
    consequent = local["zone"].isin(["downtown", "park"])

    viol = local[antecedent & ~(consequent)]

    truth = bool(viol.empty)

    if truth:
        expl = f"No violations found. Checked {len(local)} rows."
    else:
        preview = viol[["zone", "power_use_kwh"]].to_dict(orient="records")
        expl = f"Found {len(viol)} violating rows. Violating rows: {preview}."

    return truth, expl

def stmt_4(df: pd.DataFrame):
    """4. If a sensor is in the industrial zone, then its average humidity is below 56%."""

    needed = ["zone", "avg_humidity"]
    missing = set(needed) - set(df.columns)
    if missing:
        return False, f"Missing required columns: {missing}"

    local = df.dropna(subset=needed).copy()
    local["avg_humidity"] = pd.to_numeric(local["avg_humidity"], errors="coerce")
    local = local.dropna(subset=["avg_humidity"])

    antecedent = local["zone"] == "industrial"
    consequent = local["avg_humidity"] < 56

    viol = local[antecedent & ~(consequent)]

    truth = bool(viol.empty)

    if truth:
        expl = f"No violations found. Checked {len(local)} rows."
    else:
        preview = viol[["zone", "avg_humidity"]].to_dict(orient="records")
        expl = f"Found {len(viol)} violating rows. Violating rows: {preview}."

    return truth, expl

def stmt_5(df: pd.DataFrame):
    """5. Most sensors in the table have a foot traffic count above 400."""

    needed = ["foot_traffic"]
    missing = set(needed) - set(df.columns)
    if missing:
        return False, f"Missing required columns: {missing}"

    local = df.dropna(subset=needed).copy()
    local["foot_traffic"] = pd.to_numeric(local["foot_traffic"], errors="coerce")
    local = local.dropna(subset=["foot_traffic"])

    truth = local["foot_traffic"].gt(400).mean() > 0.5

    if truth:
        expl = f"Most sensors have a foot traffic count above 400."
    else:
        expl = f"Most sensors do not have a foot traffic count above 400."

    return truth, expl

def stmt_6(df: pd.DataFrame):
    """6. No sensors in the residential zone have a pm25 level above 20.9."""

    needed = ["zone", "pm25"]
    missing = set(needed) - set(df.columns)
    if missing:
        return False, f"Missing required columns: {missing}"

    local = df.dropna(subset=needed).copy()
    local["pm25"] = pd.to_numeric(local["pm25"], errors="coerce")
    local = local.dropna(subset=["pm25"])

    viol = local[(local["zone"] == "residential") & (local["pm25"] > 20.9)]

    truth = bool(viol.empty)

    if truth:
        expl = f"No violations found. Checked {len(local)} rows."
    else:
        preview = viol[["zone", "pm25"]].to_dict(orient="records")
        expl = f"Found {len(viol)} violating rows. Violating rows: {preview}."

    return truth, expl

def stmt_7(df: pd.DataFrame):
    """7. If a sensor is in the downtown zone, then its average noise level is above 55 dB."""

    needed = ["zone", "noise_db"]
    missing = set(needed) - set(df.columns)
    if missing:
        return False, f"Missing required columns: {missing}"

    local = df.dropna(subset=needed).copy()
    local["noise_db"] = pd.to_numeric(local["noise_db"], errors="coerce")
    local = local.dropna(subset=["noise_db"])

    antecedent = local["zone"] == "downtown"
    consequent = local["noise_db"] > 55

    viol = local[antecedent & ~(consequent)]

    truth = bool(viol.empty)

    if truth:
        expl = f"No violations found. Checked {len(local)} rows."
    else:
        preview = viol[["zone", "noise_db"]].to_dict(orient="records")
        expl = f"Found {len(viol)} violating rows. Violating rows: {preview}."

    return truth, expl

def stmt_8(df: pd.DataFrame):
    """8. All sensors with a pm25 level above 20 have a foot traffic count above 400."""

    needed = ["pm25", "foot_traffic"]
    missing = set(needed) - set(df.columns)
    if missing:
        return False, f"Missing required columns: {missing}"

    local = df.dropna(subset=needed).copy()
    local["pm25"] = pd.to_numeric(local["pm25"], errors="coerce")
    local["foot_traffic"] = pd.to_numeric(local["foot_traffic"], errors="coerce")
    local = local.dropna(subset=["pm25", "foot_traffic"])

    viol = local[(local["pm25"] > 20) & (local["foot_traffic"] <= 400)]

    truth = bool(viol.empty)

    if truth:
        expl = f"No violations found. Checked {len(local)} rows."
    else:
        preview = viol[["pm25", "foot_traffic"]].to_dict(orient="records")
        expl = f"Found {len(viol)} violating rows. Violating rows: {preview}."

    return truth, expl

def stmt_9(df: pd.DataFrame):
    """9. There exists at least one sensor in the park zone with a power use above 300 kWh."""

    needed = ["zone", "power_use_kwh"]
    missing = set(needed) - set(df.columns)
    if missing:
        return False, f"Missing required columns: {missing}"

    local = df.dropna(subset=needed).copy()
    local["power_use_kwh"] = pd.to_numeric(local["power_use_kwh"], errors="coerce")
    local = local.dropna(subset=["power_use_kwh"])

    viol = local[(local["zone"] == "park") & (local["power_use_kwh"] > 300)]

    truth = bool(viol.empty)

    if truth:
        expl = f"No violations found. Checked {len(local)} rows."
    else:
        preview = viol[["zone", "power_use_kwh"]].to_dict(orient="records")
        expl = f"Found {len(viol)} violating rows. Violating rows: {preview}."

    return truth, expl

def stmt_10(df: pd.DataFrame):
    """10. For all sensors with a power use above 300 kWh, the zone is either downtown or park."""

    needed = ["zone", "power_use_kwh"]
    missing = set(needed) - set(df.columns)
    if missing:
        return False, f"Missing required columns: {missing}"

    local = df.dropna(subset=needed).copy()
    local["power_use_kwh"] = pd.to_numeric(local["power_use_kwh"], errors="coerce")
    local = local.dropna(subset=["power_use_kwh"])

    antecedent = local["power_use_kwh"] > 300
    consequent = local["zone"].isin(["downtown", "park"])

    viol = local[antecedent & ~(consequent)]

    truth = bool(viol.empty)

    if truth:
        expl = f"No violations found. Checked {len(local)} rows."
    else:
        preview = viol[["zone", "power_use_kwh"]].to_dict(orient="records")
        expl = f"Found {len(viol)} violating rows. Violating rows: {preview}."

    return truth, expl

def stmt_11(df: pd.DataFrame):
    """11. If a sensor is in the industrial zone, then its average temperature is below 21.5 degrees Celsius."""

    needed = ["zone", "avg_temp_c"]
    missing = set(needed) - set(df.columns)
    if missing:
        return False, f"Missing required columns: {missing}"

    local = df.dropna(subset=needed).copy()
    local["avg_temp_c"] = pd.to_numeric(local["avg_temp_c"], errors="coerce")
    local = local.dropna(subset=["avg_temp_c"])

    antecedent = local["zone"] == "industrial"
    consequent = local["avg_temp_c"] < 21.5

    viol = local[antecedent & ~(consequent)]

    truth = bool(viol.empty)

    if truth:
        expl = f"No violations found. Checked {len(local)} rows."
    else:
        preview = viol[["zone", "avg_temp_c"]].to_dict(orient="records")
        expl = f"Found {len(viol)} violating rows. Violating rows: {preview}."

    return truth, expl

def stmt_12(df: pd.DataFrame):
    """12. Most sensors in the table have an average temperature above 22.5 degrees Celsius."""

    needed = ["avg_temp_c"]
    missing = set(needed) - set(df.columns)
    if missing:
        return False, f"Missing required columns: {missing}"

    local = df.dropna(subset=needed).copy()
    local["avg_temp_c"] = pd.to_numeric(local["avg_temp_c"], errors="coerce")
    local = local.dropna(subset=["avg_temp_c"])

    truth = local["avg_temp_c"].gt(22.5).mean() > 0.5

    if truth:
        expl = f"Most sensors have an average temperature above 22.5 degrees Celsius."
    else:
        expl = f"Most sensors do not have an average temperature above 22.5 degrees Celsius."

    return truth, expl

def stmt_13(df: pd.DataFrame):
    """13. No sensors in the industrial zone have a noise level above 60 dB."""

    needed = ["zone", "noise_db"]
    missing = set(needed) - set(df.columns)
    if missing:
        return False, f"Missing required columns: {missing}"

    local = df.dropna(subset=needed).copy()
    local["noise_db"] = pd.to_numeric(local["noise_db"], errors="coerce")
    local = local.dropna(subset=["noise_db"])

    viol = local[(local["zone"] == "industrial") & (local["noise_db"] > 60)]

    truth = bool(viol.empty)

    if truth:
        expl = f"No violations found. Checked {len(local)} rows."
    else:
        preview = viol[["zone", "noise_db"]].to_dict(orient="records")
        expl = f"Found {len(viol)} violating rows. Violating rows: {preview}."

    return truth, expl

def stmt_14(df: pd.DataFrame):
    """14. If a sensor is in the residential zone, then its average humidity is above 50%."""

    needed = ["zone", "avg_humidity"]
    missing = set(needed) - set(df.columns)
    if missing:
        return False, f"Missing required columns: {missing}"

    local = df.dropna(subset=needed).copy()
    local["avg_humidity"] = pd.to_numeric(local["avg_humidity"], errors="coerce")
    local = local.dropna(subset=["avg_humidity"])

    antecedent = local["zone"] == "residential"
    consequent = local["avg_humidity"] > 50

    viol = local[antecedent & ~(consequent)]

    truth = bool(viol.empty)

    if truth:
        expl = f"No violations found. Checked {len(local)} rows."
    else:
        preview = viol[["zone", "avg_humidity"]].to_dict(orient="records")
        expl = f"Found {len(viol)} violating rows. Violating rows: {preview}."

    return truth, expl

def stmt_15(df: pd.DataFrame):
    """15. All sensors with a foot traffic count above 800 have a power use above 300 kWh."""

    needed = ["foot_traffic", "power_use_kwh"]
    missing = set(needed) - set(df.columns)
    if missing:
        return False, f"Missing required columns: {missing}"

    local = df.dropna(subset=needed).copy()
    local["foot_traffic"] = pd.to_numeric(local["foot_traffic"], errors="coerce")
    local["power_use_kwh"] = pd.to_numeric(local["power_use_kwh"], errors="coerce")
    local = local.dropna(subset=["foot_traffic", "power_use_kwh"])

    viol = local[(local["foot_traffic"] > 800) & (local["power_use_kwh"] <= 300)]

    truth = bool(viol.empty)

    if truth:
        expl = f"No violations found. Checked {len(local)} rows."
    else:
        preview = viol[["foot_traffic", "power_use_kwh"]].to_dict(orient="records")
        expl = f"Found {len(viol)} violating rows. Violating rows: {preview}."

    return truth, expl

def stmt_16(df: pd.DataFrame):
    """16. There exists at least one sensor in the downtown zone with a pm25 level above 20."""

    needed = ["zone", "pm25"]
    missing = set(needed) - set(df.columns)
    if missing:
        return False, f"Missing required columns: {missing}"

    local = df.dropna(subset=needed).copy()
    local["pm25"] = pd.to_numeric(local["pm25"], errors="coerce")
    local = local.dropna(subset=["pm25"])

    viol = local[(local["zone"] == "downtown") & (local["pm25"] > 20)]

    truth = bool(viol.empty)

    if truth:
        expl = f"No violations found. Checked {len(local)} rows."
    else:
        preview = viol[["zone", "pm25"]].to_dict(orient="records")
        expl = f"Found {len(viol)} violating rows. Violating rows: {preview}."

    return truth, expl

def stmt_17(df: pd.DataFrame):
    """17. For all sensors with a pm25 level above 20, the zone is either downtown or park."""

    needed = ["zone", "pm25"]
    missing = set(needed) - set(df.columns)
    if missing:
        return False, f"Missing required columns: {missing}"

    local = df.dropna(subset=needed).copy()
    local["pm25"] = pd.to_numeric(local["pm25"], errors="coerce")
    local = local.dropna(subset=["pm25"])

    antecedent = local["pm25"] > 20
    consequent = local["zone"].isin(["downtown", "park"])

    viol = local[antecedent & ~(consequent)]

    truth = bool(viol.empty)

    if truth:
        expl = f"No violations found. Checked {len(local)} rows."
    else:
        preview = viol[["zone", "pm25"]].to_dict(orient="records")
        expl = f"Found {len(viol)} violating rows. Violating rows: {preview}."

    return truth, expl

def stmt_18(df: pd.DataFrame):
    """18. If a sensor is in the park zone, then its average temperature is above 22.4 degrees Celsius."""

    needed = ["zone", "avg_temp_c"]
    missing = set(needed) - set(df.columns)
    if missing:
        return False, f"Missing required columns: {missing}"

    local = df.dropna(subset=needed).copy()
    local["avg_temp_c"] = pd.to_numeric(local["avg_temp_c"], errors="coerce")
    local = local.dropna(subset=["avg_temp_c"])

    antecedent = local["zone"] == "park"
    consequent = local["avg_temp_c"] > 22.4

    viol = local[antecedent & ~(consequent)]

    truth = bool(viol.empty)

    if truth:
        expl = f"No violations found. Checked {len(local)} rows."
    else:
        preview = viol[["zone", "avg_temp_c"]].to_dict(orient="records")
        expl = f"Found {len(viol)} violating rows. Violating rows: {preview}."

    return truth, expl

def stmt_19(df: pd.DataFrame):
    """19. Most sensors in the table have a power use above 300 kWh."""

    needed = ["power_use_kwh"]
    missing = set(needed) - set(df.columns)
    if missing:
        return False, f"Missing required columns: {missing}"

    local = df.dropna(subset=needed).copy()
    local["power_use_kwh"] = pd.to_numeric(local["power_use_kwh"], errors="coerce")
    local = local.dropna(subset=["power_use_kwh"])

    truth = local["power_use_kwh"].gt(300).mean() > 0.5

    if truth:
        expl = f"Most sensors have a power use above 300 kWh."
    else:
        expl = f"Most sensors do not have a power use above 300 kWh."

    return truth, expl

def stmt_20(df: pd.DataFrame):
    """20. No sensors in the residential zone have a pm25 level above 25.1."""

    needed = ["zone", "pm25"]
    missing = set(needed) - set(df.columns)
    if missing:
        return False, f"Missing required columns: {missing}"

    local = df.dropna(subset=needed).copy()
    local["pm25"] = pd.to_numeric(local["pm25"], errors="coerce")
    local = local.dropna(subset=["pm25"])

    viol = local[(local["zone"] == "residential") & (local["pm25"] > 25.1)]

    truth = bool(viol.empty)

    if truth:
        expl = f"No violations found. Checked {len(local)} rows."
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
    main("/content/drive/MyDrive/RA2026/July_Final_Setup_Results/GPT-3-Tables/table_57.csv")