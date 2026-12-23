import pandas as pd

def print_result(statement_no: int, description: str, truth: bool, explanation: str):
    status = "TRUE" if truth else "FALSE"
    print(f"\nStatement {statement_no}: {status}")
    print(f"  - {description}")
    print(f"  - Explanation: {explanation}")

def stmt_1(df: pd.DataFrame):
    """1. All sensors in the downtown zone have an average temperature between 21.9 and 25.0 degrees Celsius."""
    needed = ["zone", "avg_temp_c"]
    missing = set(needed) - set(df.columns)
    if missing:
        return False, f"Missing required columns: {missing}"

    local = df.dropna(subset=needed).copy()
    local["avg_temp_c"] = pd.to_numeric(local["avg_temp_c"], errors="coerce")
    local = local.dropna(subset=["avg_temp_c"])

    mask = local["zone"].astype(str).str.strip().eq("downtown")
    local = local[mask]
    truth = bool(local["avg_temp_c"].between(21.9, 25.0, inclusive="both").all())

    if truth:
        expl = f"No violations found. Checked {len(local)} applicable rows."
    else:
        preview = local[needed].to_dict(orient="records")
        expl = f"Found {len(local)} violating rows. Violating rows: {preview}."

    return truth, expl

def stmt_2(df: pd.DataFrame):
    """2. There exists at least one sensor in the residential zone with an average humidity greater than 60%."""
    needed = ["zone", "avg_humidity"]
    missing = set(needed) - set(df.columns)
    if missing:
        return False, f"Missing required columns: {missing}"

    local = df.dropna(subset=needed).copy()
    local["avg_humidity"] = pd.to_numeric(local["avg_humidity"], errors="coerce")
    local = local.dropna(subset=["avg_humidity"])

    mask = local["zone"].astype(str).str.strip().eq("residential")
    local = local[mask]
    truth = bool(local["avg_humidity"].gt(60).any())

    if truth:
        expl = f"Found at least one applicable row."
    else:
        expl = f"No applicable rows found. Checked {len(local)} rows."

    return truth, expl

def stmt_3(df: pd.DataFrame):
    """3. Most sensors in the industrial zone have a power use greater than 200 kwh."""
    needed = ["zone", "power_use_kwh"]
    missing = set(needed) - set(df.columns)
    if missing:
        return False, f"Missing required columns: {missing}"

    local = df.dropna(subset=needed).copy()
    local["power_use_kwh"] = pd.to_numeric(local["power_use_kwh"], errors="coerce")
    local = local.dropna(subset=["power_use_kwh"])

    mask = local["zone"].astype(str).str.strip().eq("industrial")
    local = local[mask]
    truth = bool(local["power_use_kwh"].gt(200).mean() > 0.5)

    if truth:
        expl = f"Most applicable rows have power use greater than 200 kwh."
    else:
        expl = f"Most applicable rows do not have power use greater than 200 kwh."

    return truth, expl

def stmt_4(df: pd.DataFrame):
    """4. If a sensor is in the park zone, then its average noise level is less than 60 decibels."""
    needed = ["zone", "noise_db"]
    missing = set(needed) - set(df.columns)
    if missing:
        return False, f"Missing required columns: {missing}"

    local = df.dropna(subset=needed).copy()
    local["noise_db"] = pd.to_numeric(local["noise_db"], errors="coerce")
    local = local.dropna(subset=["noise_db"])

    antecedent = local["zone"].astype(str).str.strip().eq("park")
    consequent = local["noise_db"].lt(60)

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
    """5. All sensors with an average temperature greater than 24 degrees Celsius have a foot traffic greater than 1000."""
    needed = ["avg_temp_c", "foot_traffic"]
    missing = set(needed) - set(df.columns)
    if missing:
        return False, f"Missing required columns: {missing}"

    local = df.dropna(subset=needed).copy()
    local["avg_temp_c"] = pd.to_numeric(local["avg_temp_c"], errors="coerce")
    local["foot_traffic"] = pd.to_numeric(local["foot_traffic"], errors="coerce")
    local = local.dropna(subset=["avg_temp_c", "foot_traffic"])

    antecedent = local["avg_temp_c"].gt(24)
    consequent = local["foot_traffic"].gt(1000)

    applicable = local[antecedent]
    viol = local[antecedent & ~(consequent)]

    truth = bool(viol.empty)

    if truth:
        expl = f"No violations found. Checked {len(applicable)} applicable rows."
    else:
        preview = viol[needed].to_dict(orient="records")
        expl = f"Found {len(viol)} violating rows. Violating rows: {preview}."

    return truth, expl

def stmt_6(df: pd.DataFrame):
    """6. There exists at least one sensor in the downtown zone with a pm25 level less than 20."""
    needed = ["zone", "pm25"]
    missing = set(needed) - set(df.columns)
    if missing:
        return False, f"Missing required columns: {missing}"

    local = df.dropna(subset=needed).copy()
    local["pm25"] = pd.to_numeric(local["pm25"], errors="coerce")
    local = local.dropna(subset=["pm25"])

    mask = local["zone"].astype(str).str.strip().eq("downtown")
    local = local[mask]
    truth = bool(local["pm25"].lt(20).any())

    if truth:
        expl = f"Found at least one applicable row."
    else:
        expl = f"No applicable rows found. Checked {len(local)} rows."

    return truth, expl

def stmt_7(df: pd.DataFrame):
    """7. No sensor in the residential zone has an average humidity less than 50%."""
    needed = ["zone", "avg_humidity"]
    missing = set(needed) - set(df.columns)
    if missing:
        return False, f"Missing required columns: {missing}"

    local = df.dropna(subset=needed).copy()
    local["avg_humidity"] = pd.to_numeric(local["avg_humidity"], errors="coerce")
    local = local.dropna(subset=["avg_humidity"])

    mask = local["zone"].astype(str).str.strip().eq("residential")
    local = local[mask]
    truth = bool(local["avg_humidity"].lt(50).empty)

    if truth:
        expl = f"No violations found. Checked {len(local)} applicable rows."
    else:
        preview = local[needed].to_dict(orient="records")
        expl = f"Found {len(local[local['avg_humidity'] < 50])} violating rows. Violating rows: {preview}."

    return truth, expl

def stmt_8(df: pd.DataFrame):
    """8. Most sensors in the downtown zone have a power use less than 300 kwh."""
    needed = ["zone", "power_use_kwh"]
    missing = set(needed) - set(df.columns)
    if missing:
        return False, f"Missing required columns: {missing}"

    local = df.dropna(subset=needed).copy()
    local["power_use_kwh"] = pd.to_numeric(local["power_use_kwh"], errors="coerce")
    local = local.dropna(subset=["power_use_kwh"])

    mask = local["zone"].astype(str).str.strip().eq("downtown")
    local = local[mask]
    truth = bool(local["power_use_kwh"].lt(300).mean() > 0.5)

    if truth:
        expl = f"Most applicable rows have power use less than 300 kwh."
    else:
        expl = f"Most applicable rows do not have power use less than 300 kwh."

    return truth, expl

def stmt_9(df: pd.DataFrame):
    """9. If a sensor is in the industrial zone, then its average temperature is greater than 20 degrees Celsius."""
    needed = ["zone", "avg_temp_c"]
    missing = set(needed) - set(df.columns)
    if missing:
        return False, f"Missing required columns: {missing}"

    local = df.dropna(subset=needed).copy()
    local["avg_temp_c"] = pd.to_numeric(local["avg_temp_c"], errors="coerce")
    local = local.dropna(subset=["avg_temp_c"])

    antecedent = local["zone"].astype(str).str.strip().eq("industrial")
    consequent = local["avg_temp_c"].gt(20)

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
    """10. All sensors with a foot traffic greater than 1200 have an average temperature greater than 22 degrees Celsius."""
    needed = ["avg_temp_c", "foot_traffic"]
    missing = set(needed) - set(df.columns)
    if missing:
        return False, f"Missing required columns: {missing}"

    local = df.dropna(subset=needed).copy()
    local["avg_temp_c"] = pd.to_numeric(local["avg_temp_c"], errors="coerce")
    local["foot_traffic"] = pd.to_numeric(local["foot_traffic"], errors="coerce")
    local = local.dropna(subset=["avg_temp_c", "foot_traffic"])

    antecedent = local["foot_traffic"].gt(1200)
    consequent = local["avg_temp_c"].gt(22)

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
    """11. There exists at least one sensor in the park zone with an average humidity less than 50%."""
    needed = ["zone", "avg_humidity"]
    missing = set(needed) - set(df.columns)
    if missing:
        return False, f"Missing required columns: {missing}"

    local = df.dropna(subset=needed).copy()
    local["avg_humidity"] = pd.to_numeric(local["avg_humidity"], errors="coerce")
    local = local.dropna(subset=["avg_humidity"])

    mask = local["zone"].astype(str).str.strip().eq("park")
    local = local[mask]
    truth = bool(local["avg_humidity"].lt(50).any())

    if truth:
        expl = f"Found at least one applicable row."
    else:
        expl = f"No applicable rows found. Checked {len(local)} rows."

    return truth, expl

def stmt_12(df: pd.DataFrame):
    """12. No sensor in the downtown zone has an average noise level greater than 75 decibels."""
    needed = ["zone", "noise_db"]
    missing = set(needed) - set(df.columns)
    if missing:
        return False, f"Missing required columns: {missing}"

    local = df.dropna(subset=needed).copy()
    local["noise_db"] = pd.to_numeric(local["noise_db"], errors="coerce")
    local = local.dropna(subset=["noise_db"])

    mask = local["zone"].astype(str).str.strip().eq("downtown")
    local = local[mask]
    truth = bool(local["noise_db"].gt(75).empty)

    if truth:
        expl = f"No violations found. Checked {len(local)} applicable rows."
    else:
        preview = local[needed].to_dict(orient="records")
        expl = f"Found {len(local[local['noise_db'] > 75])} violating rows. Violating rows: {preview}."

    return truth, expl

def stmt_13(df: pd.DataFrame):
    """13. Most sensors in the residential zone have a pm25 level greater than 25."""
    needed = ["zone", "pm25"]
    missing = set(needed) - set(df.columns)
    if missing:
        return False, f"Missing required columns: {missing}"

    local = df.dropna(subset=needed).copy()
    local["pm25"] = pd.to_numeric(local["pm25"], errors="coerce")
    local = local.dropna(subset=["pm25"])

    mask = local["zone"].astype(str).str.strip().eq("residential")
    local = local[mask]
    truth = bool(local["pm25"].gt(25).mean() > 0.5)

    if truth:
        expl = f"Most applicable rows have pm25 level greater than 25."
    else:
        expl = f"Most applicable rows do not have pm25 level greater than 25."

    return truth, expl

def stmt_14(df: pd.DataFrame):
    """14. If a sensor is in the park zone, then its power use is greater than 200 kwh."""
    needed = ["zone", "power_use_kwh"]
    missing = set(needed) - set(df.columns)
    if missing:
        return False, f"Missing required columns: {missing}"

    local = df.dropna(subset=needed).copy()
    local["power_use_kwh"] = pd.to_numeric(local["power_use_kwh"], errors="coerce")
    local = local.dropna(subset=["power_use_kwh"])

    antecedent = local["zone"].astype(str).str.strip().eq("park")
    consequent = local["power_use_kwh"].gt(200)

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
    """15. All sensors with an average humidity greater than 60% have a foot traffic greater than 500."""
    needed = ["avg_humidity", "foot_traffic"]
    missing = set(needed) - set(df.columns)
    if missing:
        return False, f"Missing required columns: {missing}"

    local = df.dropna(subset=needed).copy()
    local["avg_humidity"] = pd.to_numeric(local["avg_humidity"], errors="coerce")
    local["foot_traffic"] = pd.to_numeric(local["foot_traffic"], errors="coerce")
    local = local.dropna(subset=["avg_humidity", "foot_traffic"])

    antecedent = local["avg_humidity"].gt(60)
    consequent = local["foot_traffic"].gt(500)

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
    """16. There exists at least one sensor in the industrial zone with an average temperature greater than 24 degrees Celsius."""
    needed = ["zone", "avg_temp_c"]
    missing = set(needed) - set(df.columns)
    if missing:
        return False, f"Missing required columns: {missing}"

    local = df.dropna(subset=needed).copy()
    local["avg_temp_c"] = pd.to_numeric(local["avg_temp_c"], errors="coerce")
    local = local.dropna(subset=["avg_temp_c"])

    mask = local["zone"].astype(str).str.strip().eq("industrial")
    local = local[mask]
    truth = bool(local["avg_temp_c"].gt(24).any())

    if truth:
        expl = f"Found at least one applicable row."
    else:
        expl = f"No applicable rows found. Checked {len(local)} rows."

    return truth, expl

def stmt_17(df: pd.DataFrame):
    """17. No sensor in the residential zone has a power use greater than 450 kwh."""
    needed = ["zone", "power_use_kwh"]
    missing = set(needed) - set(df.columns)
    if missing:
        return False, f"Missing required columns: {missing}"

    local = df.dropna(subset=needed).copy()
    local["power_use_kwh"] = pd.to_numeric(local["power_use_kwh"], errors="coerce")
    local = local.dropna(subset=["power_use_kwh"])

    mask = local["zone"].astype(str).str.strip().eq("residential")
    local = local[mask]
    truth = bool(local["power_use_kwh"].gt(450).empty)

    if truth:
        expl = f"No violations found. Checked {len(local)} applicable rows."
    else:
        preview = local[needed].to_dict(orient="records")
        expl = f"Found {len(local[local['power_use_kwh'] > 450])} violating rows. Violating rows: {preview}."

    return truth, expl

def stmt_18(df: pd.DataFrame):
    """18. Most sensors in the downtown zone have an average humidity greater than 50%."""
    needed = ["zone", "avg_humidity"]
    missing = set(needed) - set(df.columns)
    if missing:
        return False, f"Missing required columns: {missing}"

    local = df.dropna(subset=needed).copy()
    local["avg_humidity"] = pd.to_numeric(local["avg_humidity"], errors="coerce")
    local = local.dropna(subset=["avg_humidity"])

    mask = local["zone"].astype(str).str.strip().eq("downtown")
    local = local[mask]
    truth = bool(local["avg_humidity"].gt(50).mean() > 0.5)

    if truth:
        expl = f"Most applicable rows have average humidity greater than 50%."
    else:
        expl = f"Most applicable rows do not have average humidity greater than 50%."

    return truth, expl

def stmt_19(df: pd.DataFrame):
    """19. If a sensor is in the downtown zone, then its average noise level is greater than 40 decibels."""
    needed = ["zone", "noise_db"]
    missing = set(needed) - set(df.columns)
    if missing:
        return False, f"Missing required columns: {missing}"

    local = df.dropna(subset=needed).copy()
    local["noise_db"] = pd.to_numeric(local["noise_db"], errors="coerce")
    local = local.dropna(subset=["noise_db"])

    antecedent = local["zone"].astype(str).str.strip().eq("downtown")
    consequent = local["noise_db"].gt(40)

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
    """20. All sensors with a pm25 level less than 20 have an average temperature greater than 23 degrees Celsius."""
    needed = ["pm25", "avg_temp_c"]
    missing = set(needed) - set(df.columns)
    if missing:
        return False, f"Missing required columns: {missing}"

    local = df.dropna(subset=needed).copy()
    local["pm25"] = pd.to_numeric(local["pm25"], errors="coerce")
    local["avg_temp_c"] = pd.to_numeric(local["avg_temp_c"], errors="coerce")
    local = local.dropna(subset=["pm25", "avg_temp_c"])

    antecedent = local["pm25"].lt(20)
    consequent = local["avg_temp_c"].gt(23)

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
    main("./GPT-3-Tables/table_87.csv")