import pandas as pd

def print_result(statement_no: int, description: str, truth: bool, explanation: str):
    status = "TRUE" if truth else "FALSE"
    print(f"\nStatement {statement_no}: {status}")
    print(f"  - {description}")
    print(f"  - Explanation: {explanation}")

def stmt_1(df: pd.DataFrame):
    """1. All sensors in the industrial zone have an average temperature between 21.6 and 26.7 degrees Celsius."""
    needed = ["zone", "avg_temp_c"]
    missing = set(needed) - set(df.columns)
    if missing:
        return False, f"Missing required columns: {missing}"

    local = df.dropna(subset=needed).copy()
    local["avg_temp_c"] = pd.to_numeric(local["avg_temp_c"], errors="coerce")
    local = local.dropna(subset=["avg_temp_c"])

    mask = local["zone"].astype(str).str.strip().eq("industrial")
    local = local[mask]
    truth = bool((local["avg_temp_c"].between(21.6, 26.7, inclusive="both")).all())

    if truth:
        expl = f"No violations found. Checked {len(local)} applicable rows."
    else:
        preview = local[needed].to_dict(orient="records")
        expl = f"Found {len(local)} violating rows. Violating rows: {preview}."

    return truth, expl

def stmt_2(df: pd.DataFrame):
    """2. There exists at least one sensor in the park zone with an average humidity of 57.7%."""
    needed = ["zone", "avg_humidity"]
    missing = set(needed) - set(df.columns)
    if missing:
        return False, f"Missing required columns: {missing}"

    local = df.dropna(subset=needed).copy()
    local["avg_humidity"] = pd.to_numeric(local["avg_humidity"], errors="coerce")
    local = local.dropna(subset=["avg_humidity"])

    mask = local["zone"].astype(str).str.strip().eq("park")
    local = local[mask]
    truth = bool((local["avg_humidity"] == 57.7).any())

    if truth:
        expl = f"Found at least one applicable row."
    else:
        expl = f"No applicable rows found. Checked {len(local)} rows."

    return truth, expl

def stmt_3(df: pd.DataFrame):
    """3. Most sensors in the downtown zone have a PM2.5 level greater than 10."""
    needed = ["zone", "pm25"]
    missing = set(needed) - set(df.columns)
    if missing:
        return False, f"Missing required columns: {missing}"

    local = df.dropna(subset=needed).copy()
    local["pm25"] = pd.to_numeric(local["pm25"], errors="coerce")
    local = local.dropna(subset=["pm25"])

    mask = local["zone"].astype(str).str.strip().eq("downtown")
    local = local[mask]
    truth = bool((local["pm25"] > 10).mean() > 0.5)

    if truth:
        expl = f"No violations found. Checked {len(local)} applicable rows."
    else:
        preview = local[needed].to_dict(orient="records")
        expl = f"Found {len(local)} violating rows. Violating rows: {preview}."

    return truth, expl

def stmt_4(df: pd.DataFrame):
    """4. If a sensor is in the residential zone, then its average noise level is less than 72 dB."""
    needed = ["zone", "noise_db"]
    missing = set(needed) - set(df.columns)
    if missing:
        return False, f"Missing required columns: {missing}"

    local = df.dropna(subset=needed).copy()
    local["noise_db"] = pd.to_numeric(local["noise_db"], errors="coerce")
    local = local.dropna(subset=["noise_db"])

    antecedent = local["zone"].astype(str).str.strip().eq("residential")
    consequent = local["noise_db"] < 72

    applicable = local[antecedent]
    viol = local[antecedent & ~(consequent)]

    truth = bool(viol.empty)

    if truth:
        expl = f"No violations found. Checked {len(applicable)} applicable rows."
    else:
        preview = viol[needed].to_dict(orient="records")
        expl = f"Found {len(viol)} violating rows. Violating rows: {preview}."

    return truth, expl

def stmt_5(df: pd.DataFrame):
    """5. No sensor in the industrial zone has a foot traffic of less than 538."""
    needed = ["zone", "foot_traffic"]
    missing = set(needed) - set(df.columns)
    if missing:
        return False, f"Missing required columns: {missing}"

    local = df.dropna(subset=needed).copy()
    local["foot_traffic"] = pd.to_numeric(local["foot_traffic"], errors="coerce")
    local = local.dropna(subset=["foot_traffic"])

    mask = local["zone"].astype(str).str.strip().eq("industrial")
    local = local[mask]
    truth = bool((local["foot_traffic"] >= 538).all())

    if truth:
        expl = f"No violations found. Checked {len(local)} applicable rows."
    else:
        preview = local[needed].to_dict(orient="records")
        expl = f"Found {len(local)} violating rows. Violating rows: {preview}."

    return truth, expl

def stmt_6(df: pd.DataFrame):
    """6. All sensors with an average temperature above 25 degrees Celsius have a power use of more than 200 kWh."""
    needed = ["avg_temp_c", "power_use_kwh"]
    missing = set(needed) - set(df.columns)
    if missing:
        return False, f"Missing required columns: {missing}"

    local = df.dropna(subset=needed).copy()
    local["avg_temp_c"] = pd.to_numeric(local["avg_temp_c"], errors="coerce")
    local["power_use_kwh"] = pd.to_numeric(local["power_use_kwh"], errors="coerce")
    local = local.dropna(subset=["avg_temp_c", "power_use_kwh"])

    antecedent = local["avg_temp_c"] > 25
    consequent = local["power_use_kwh"] > 200

    applicable = local[antecedent]
    viol = local[antecedent & ~(consequent)]

    truth = bool(viol.empty)

    if truth:
        expl = f"No violations found. Checked {len(applicable)} applicable rows."
    else:
        preview = viol[needed].to_dict(orient="records")
        expl = f"Found {len(viol)} violating rows. Violating rows: {preview}."

    return truth, expl

def stmt_7(df: pd.DataFrame):
    """7. There exists at least one sensor in the park zone with an average temperature of 27.8 degrees Celsius."""
    needed = ["zone", "avg_temp_c"]
    missing = set(needed) - set(df.columns)
    if missing:
        return False, f"Missing required columns: {missing}"

    local = df.dropna(subset=needed).copy()
    local["avg_temp_c"] = pd.to_numeric(local["avg_temp_c"], errors="coerce")
    local = local.dropna(subset=["avg_temp_c"])

    mask = local["zone"].astype(str).str.strip().eq("park")
    local = local[mask]
    truth = bool((local["avg_temp_c"] == 27.8).any())

    if truth:
        expl = f"Found at least one applicable row."
    else:
        expl = f"No applicable rows found. Checked {len(local)} rows."

    return truth, expl

def stmt_8(df: pd.DataFrame):
    """8. Most sensors in the residential zone have a foot traffic of more than 1000."""
    needed = ["zone", "foot_traffic"]
    missing = set(needed) - set(df.columns)
    if missing:
        return False, f"Missing required columns: {missing}"

    local = df.dropna(subset=needed).copy()
    local["foot_traffic"] = pd.to_numeric(local["foot_traffic"], errors="coerce")
    local = local.dropna(subset=["foot_traffic"])

    mask = local["zone"].astype(str).str.strip().eq("residential")
    local = local[mask]
    truth = bool((local["foot_traffic"] > 1000).mean() > 0.5)

    if truth:
        expl = f"No violations found. Checked {len(local)} applicable rows."
    else:
        preview = local[needed].to_dict(orient="records")
        expl = f"Found {len(local)} violating rows. Violating rows: {preview}."

    return truth, expl

def stmt_9(df: pd.DataFrame):
    """9. If a sensor is in the downtown zone, then its PM2.5 level is greater than 10."""
    needed = ["zone", "pm25"]
    missing = set(needed) - set(df.columns)
    if missing:
        return False, f"Missing required columns: {missing}"

    local = df.dropna(subset=needed).copy()
    local["pm25"] = pd.to_numeric(local["pm25"], errors="coerce")
    local = local.dropna(subset=["pm25"])

    antecedent = local["zone"].astype(str).str.strip().eq("downtown")
    consequent = local["pm25"] > 10

    applicable = local[antecedent]
    viol = local[antecedent & ~(consequent)]

    truth = bool(viol.empty)

    if truth:
        expl = f"No violations found. Checked {len(applicable)} applicable rows."
    else:
        preview = viol[needed].to_dict(orient="records")
        expl = f"Found {len(viol)} violating rows. Violating rows: {preview}."

    return truth, expl

def stmt_10(df: pd.DataFrame):
    """10. No sensor with an average humidity of more than 65% has a power use of less than 200 kWh."""
    needed = ["avg_humidity", "power_use_kwh"]
    missing = set(needed) - set(df.columns)
    if missing:
        return False, f"Missing required columns: {missing}"

    local = df.dropna(subset=needed).copy()
    local["avg_humidity"] = pd.to_numeric(local["avg_humidity"], errors="coerce")
    local["power_use_kwh"] = pd.to_numeric(local["power_use_kwh"], errors="coerce")
    local = local.dropna(subset=["avg_humidity", "power_use_kwh"])

    antecedent = local["avg_humidity"] > 65
    consequent = local["power_use_kwh"] >= 200

    applicable = local[antecedent]
    viol = local[antecedent & ~(consequent)]

    truth = bool(viol.empty)

    if truth:
        expl = f"No violations found. Checked {len(applicable)} applicable rows."
    else:
        preview = viol[needed].to_dict(orient="records")
        expl = f"Found {len(viol)} violating rows. Violating rows: {preview}."

    return truth, expl

def stmt_11(df: pd.DataFrame):
    """11. All sensors with a foot traffic of more than 1200 have an average temperature of less than 27 degrees Celsius."""
    needed = ["foot_traffic", "avg_temp_c"]
    missing = set(needed) - set(df.columns)
    if missing:
        return False, f"Missing required columns: {missing}"

    local = df.dropna(subset=needed).copy()
    local["foot_traffic"] = pd.to_numeric(local["foot_traffic"], errors="coerce")
    local["avg_temp_c"] = pd.to_numeric(local["avg_temp_c"], errors="coerce")
    local = local.dropna(subset=["foot_traffic", "avg_temp_c"])

    antecedent = local["foot_traffic"] > 1200
    consequent = local["avg_temp_c"] < 27

    applicable = local[antecedent]
    viol = local[antecedent & ~(consequent)]

    truth = bool(viol.empty)

    if truth:
        expl = f"No violations found. Checked {len(applicable)} applicable rows."
    else:
        preview = viol[needed].to_dict(orient="records")
        expl = f"Found {len(viol)} violating rows. Violating rows: {preview}."

    return truth, expl

def stmt_12(df: pd.DataFrame):
    """12. There exists at least one sensor in the industrial zone with a PM2.5 level of 35.9."""
    needed = ["zone", "pm25"]
    missing = set(needed) - set(df.columns)
    if missing:
        return False, f"Missing required columns: {missing}"

    local = df.dropna(subset=needed).copy()
    local["pm25"] = pd.to_numeric(local["pm25"], errors="coerce")
    local = local.dropna(subset=["pm25"])

    mask = local["zone"].astype(str).str.strip().eq("industrial")
    local = local[mask]
    truth = bool((local["pm25"] == 35.9).any())

    if truth:
        expl = f"Found at least one applicable row."
    else:
        expl = f"No applicable rows found. Checked {len(local)} rows."

    return truth, expl

def stmt_13(df: pd.DataFrame):
    """13. Most sensors in the park zone have an average noise level of less than 70 dB."""
    needed = ["zone", "noise_db"]
    missing = set(needed) - set(df.columns)
    if missing:
        return False, f"Missing required columns: {missing}"

    local = df.dropna(subset=needed).copy()
    local["noise_db"] = pd.to_numeric(local["noise_db"], errors="coerce")
    local = local.dropna(subset=["noise_db"])

    mask = local["zone"].astype(str).str.strip().eq("park")
    local = local[mask]
    truth = bool((local["noise_db"] < 70).mean() > 0.5)

    if truth:
        expl = f"No violations found. Checked {len(local)} applicable rows."
    else:
        preview = local[needed].to_dict(orient="records")
        expl = f"Found {len(local)} violating rows. Violating rows: {preview}."

    return truth, expl

def stmt_14(df: pd.DataFrame):
    """14. If a sensor is in the residential zone, then its average humidity is less than 65%."""
    needed = ["zone", "avg_humidity"]
    missing = set(needed) - set(df.columns)
    if missing:
        return False, f"Missing required columns: {missing}"

    local = df.dropna(subset=needed).copy()
    local["avg_humidity"] = pd.to_numeric(local["avg_humidity"], errors="coerce")
    local = local.dropna(subset=["avg_humidity"])

    antecedent = local["zone"].astype(str).str.strip().eq("residential")
    consequent = local["avg_humidity"] < 65

    applicable = local[antecedent]
    viol = local[antecedent & ~(consequent)]

    truth = bool(viol.empty)

    if truth:
        expl = f"No violations found. Checked {len(applicable)} applicable rows."
    else:
        preview = viol[needed].to_dict(orient="records")
        expl = f"Found {len(viol)} violating rows. Violating rows: {preview}."

    return truth, expl

def stmt_15(df: pd.DataFrame):
    """15. No sensor with an average temperature of less than 22 degrees Celsius has a power use of more than 400 kWh."""
    needed = ["avg_temp_c", "power_use_kwh"]
    missing = set(needed) - set(df.columns)
    if missing:
        return False, f"Missing required columns: {missing}"

    local = df.dropna(subset=needed).copy()
    local["avg_temp_c"] = pd.to_numeric(local["avg_temp_c"], errors="coerce")
    local["power_use_kwh"] = pd.to_numeric(local["power_use_kwh"], errors="coerce")
    local = local.dropna(subset=["avg_temp_c", "power_use_kwh"])

    antecedent = local["avg_temp_c"] < 22
    consequent = local["power_use_kwh"] <= 400

    applicable = local[antecedent]
    viol = local[antecedent & ~(consequent)]

    truth = bool(viol.empty)

    if truth:
        expl = f"No violations found. Checked {len(applicable)} applicable rows."
    else:
        preview = viol[needed].to_dict(orient="records")
        expl = f"Found {len(viol)} violating rows. Violating rows: {preview}."

    return truth, expl

def stmt_16(df: pd.DataFrame):
    """16. All sensors with a PM2.5 level of more than 30 have an average temperature of more than 24 degrees Celsius."""
    needed = ["pm25", "avg_temp_c"]
    missing = set(needed) - set(df.columns)
    if missing:
        return False, f"Missing required columns: {missing}"

    local = df.dropna(subset=needed).copy()
    local["pm25"] = pd.to_numeric(local["pm25"], errors="coerce")
    local["avg_temp_c"] = pd.to_numeric(local["avg_temp_c"], errors="coerce")
    local = local.dropna(subset=["pm25", "avg_temp_c"])

    antecedent = local["pm25"] > 30
    consequent = local["avg_temp_c"] > 24

    applicable = local[antecedent]
    viol = local[antecedent & ~(consequent)]

    truth = bool(viol.empty)

    if truth:
        expl = f"No violations found. Checked {len(applicable)} applicable rows."
    else:
        preview = viol[needed].to_dict(orient="records")
        expl = f"Found {len(viol)} violating rows. Violating rows: {preview}."

    return truth, expl

def stmt_17(df: pd.DataFrame):
    """17. There exists at least one sensor in the downtown zone with a foot traffic of less than 900."""
    needed = ["zone", "foot_traffic"]
    missing = set(needed) - set(df.columns)
    if missing:
        return False, f"Missing required columns: {missing}"

    local = df.dropna(subset=needed).copy()
    local["foot_traffic"] = pd.to_numeric(local["foot_traffic"], errors="coerce")
    local = local.dropna(subset=["foot_traffic"])

    mask = local["zone"].astype(str).str.strip().eq("downtown")
    local = local[mask]
    truth = bool((local["foot_traffic"] < 900).any())

    if truth:
        expl = f"Found at least one applicable row."
    else:
        expl = f"No applicable rows found. Checked {len(local)} rows."

    return truth, expl

def stmt_18(df: pd.DataFrame):
    """18. Most sensors in the industrial zone have a power use of less than 300 kWh."""
    needed = ["zone", "power_use_kwh"]
    missing = set(needed) - set(df.columns)
    if missing:
        return False, f"Missing required columns: {missing}"

    local = df.dropna(subset=needed).copy()
    local["power_use_kwh"] = pd.to_numeric(local["power_use_kwh"], errors="coerce")
    local = local.dropna(subset=["power_use_kwh"])

    mask = local["zone"].astype(str).str.strip().eq("industrial")
    local = local[mask]
    truth = bool((local["power_use_kwh"] < 300).mean() > 0.5)

    if truth:
        expl = f"No violations found. Checked {len(local)} applicable rows."
    else:
        preview = local[needed].to_dict(orient="records")
        expl = f"Found {len(local)} violating rows. Violating rows: {preview}."

    return truth, expl

def stmt_19(df: pd.DataFrame):
    """19. If a sensor is in the park zone, then its average humidity is less than 62%."""
    needed = ["zone", "avg_humidity"]
    missing = set(needed) - set(df.columns)
    if missing:
        return False, f"Missing required columns: {missing}"

    local = df.dropna(subset=needed).copy()
    local["avg_humidity"] = pd.to_numeric(local["avg_humidity"], errors="coerce")
    local = local.dropna(subset=["avg_humidity"])

    antecedent = local["zone"].astype(str).str.strip().eq("park")
    consequent = local["avg_humidity"] < 62

    applicable = local[antecedent]
    viol = local[antecedent & ~(consequent)]

    truth = bool(viol.empty)

    if truth:
        expl = f"No violations found. Checked {len(applicable)} applicable rows."
    else:
        preview = viol[needed].to_dict(orient="records")
        expl = f"Found {len(viol)} violating rows. Violating rows: {preview}."

    return truth, expl

def stmt_20(df: pd.DataFrame):
    """20. No sensor with an average noise level of more than 70 dB has a foot traffic of less than 700."""
    needed = ["noise_db", "foot_traffic"]
    missing = set(needed) - set(df.columns)
    if missing:
        return False, f"Missing required columns: {missing}"

    local = df.dropna(subset=needed).copy()
    local["noise_db"] = pd.to_numeric(local["noise_db"], errors="coerce")
    local["foot_traffic"] = pd.to_numeric(local["foot_traffic"], errors="coerce")
    local = local.dropna(subset=["noise_db", "foot_traffic"])

    antecedent = local["noise_db"] > 70
    consequent = local["foot_traffic"] >= 700

    applicable = local[antecedent]
    viol = local[antecedent & ~(consequent)]

    truth = bool(viol.empty)

    if truth:
        expl = f"No violations found. Checked {len(applicable)} applicable rows."
    else:
        preview = viol[needed].to_dict(orient="records")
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
    main("./GPT-3-Tables/table_37.csv")