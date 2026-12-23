import pandas as pd

def print_result(statement_no: int, description: str, truth: bool, explanation: str):
    status = "TRUE" if truth else "FALSE"
    print(f"\nStatement {statement_no}: {status}")
    print(f"  - {description}")
    print(f"  - Explanation: {explanation}")

def stmt_1(df: pd.DataFrame):
    """1. All sensors in the downtown zone have an average temperature above 21°C."""
    needed = ["zone", "avg_temp_c"]
    missing = set(needed) - set(df.columns)
    if missing:
        return False, f"Missing required columns: {missing}"

    local = df.dropna(subset=needed).copy()
    local["avg_temp_c"] = pd.to_numeric(local["avg_temp_c"], errors="coerce")
    local = local.dropna(subset=["avg_temp_c"])

    mask = (local["zone"] == "downtown") & (local["avg_temp_c"] <= 21)
    truth = bool(local[mask].empty)

    if truth:
        expl = f"No violations found. Checked {len(local[local['zone'] == 'downtown'])} applicable rows."
    else:
        preview = local[mask][needed].to_dict(orient="records")
        expl = f"Found {len(local[mask])} violating rows. Violating rows: {preview}."

    return truth, expl

def stmt_2(df: pd.DataFrame):
    """2. There exists at least one sensor in the industrial zone with an average humidity above 65%."""
    needed = ["zone", "avg_humidity"]
    missing = set(needed) - set(df.columns)
    if missing:
        return False, f"Missing required columns: {missing}"

    local = df.dropna(subset=needed).copy()
    local["avg_humidity"] = pd.to_numeric(local["avg_humidity"], errors="coerce")
    local = local.dropna(subset=["avg_humidity"])

    mask = (local["zone"] == "industrial") & (local["avg_humidity"] > 65)
    truth = bool(not local[mask].empty)

    if truth:
        expl = f"Found at least one applicable row."
    else:
        expl = f"No applicable rows found. Checked {len(local[local['zone'] == 'industrial'])} rows."

    return truth, expl

def stmt_3(df: pd.DataFrame):
    """3. Most sensors in the park zone have a noise level above 55 dB."""
    needed = ["zone", "noise_db"]
    missing = set(needed) - set(df.columns)
    if missing:
        return False, f"Missing required columns: {missing}"

    local = df.dropna(subset=needed).copy()
    local["noise_db"] = pd.to_numeric(local["noise_db"], errors="coerce")
    local = local.dropna(subset=["noise_db"])

    mask = local["zone"] == "park"
    applicable = local[mask]
    truth = bool(len(applicable[applicable["noise_db"] > 55]) > len(applicable[applicable["noise_db"] <= 55]))

    if truth:
        expl = f"Most applicable rows have a noise level above 55 dB. Checked {len(applicable)} applicable rows."
    else:
        preview = applicable.to_dict(orient="records")
        expl = f"Most applicable rows do not have a noise level above 55 dB. Applicable rows: {preview}."

    return truth, expl

def stmt_4(df: pd.DataFrame):
    """4. If a sensor is in the residential zone, then its foot traffic is less than 1300."""
    needed = ["zone", "foot_traffic"]
    missing = set(needed) - set(df.columns)
    if missing:
        return False, f"Missing required columns: {missing}"

    local = df.dropna(subset=needed).copy()
    local["foot_traffic"] = pd.to_numeric(local["foot_traffic"], errors="coerce")
    local = local.dropna(subset=["foot_traffic"])

    antecedent = local["zone"] == "residential"
    consequent = local["foot_traffic"] < 1300

    viol = local[antecedent & ~(consequent)]

    truth = bool(viol.empty)

    if truth:
        expl = f"No violations found. Checked {len(local[antecedent])} applicable rows."
    else:
        preview = viol[needed].to_dict(orient="records")
        expl = f"Found {len(viol)} violating rows. Violating rows: {preview}."

    return truth, expl

def stmt_5(df: pd.DataFrame):
    """5. No sensor in the downtown zone has a power use above 350 kWh."""
    needed = ["zone", "power_use_kwh"]
    missing = set(needed) - set(df.columns)
    if missing:
        return False, f"Missing required columns: {missing}"

    local = df.dropna(subset=needed).copy()
    local["power_use_kwh"] = pd.to_numeric(local["power_use_kwh"], errors="coerce")
    local = local.dropna(subset=["power_use_kwh"])

    mask = (local["zone"] == "downtown") & (local["power_use_kwh"] > 350)
    truth = bool(local[mask].empty)

    if truth:
        expl = f"No violations found. Checked {len(local[local['zone'] == 'downtown'])} applicable rows."
    else:
        preview = local[mask][needed].to_dict(orient="records")
        expl = f"Found {len(local[mask])} violating rows. Violating rows: {preview}."

    return truth, expl

def stmt_6(df: pd.DataFrame):
    """6. All sensors with an average temperature above 27°C are in the downtown or residential zones."""
    needed = ["zone", "avg_temp_c"]
    missing = set(needed) - set(df.columns)
    if missing:
        return False, f"Missing required columns: {missing}"

    local = df.dropna(subset=needed).copy()
    local["avg_temp_c"] = pd.to_numeric(local["avg_temp_c"], errors="coerce")
    local = local.dropna(subset=["avg_temp_c"])

    mask = (local["avg_temp_c"] > 27) & ~(local["zone"].isin(["downtown", "residential"]))
    truth = bool(local[mask].empty)

    if truth:
        expl = f"No violations found. Checked {len(local[local['avg_temp_c'] > 27])} applicable rows."
    else:
        preview = local[mask][needed].to_dict(orient="records")
        expl = f"Found {len(local[mask])} violating rows. Violating rows: {preview}."

    return truth, expl

def stmt_7(df: pd.DataFrame):
    """7. There exists at least one sensor in the industrial zone with a PM2.5 level below 20."""
    needed = ["zone", "pm25"]
    missing = set(needed) - set(df.columns)
    if missing:
        return False, f"Missing required columns: {missing}"

    local = df.dropna(subset=needed).copy()
    local["pm25"] = pd.to_numeric(local["pm25"], errors="coerce")
    local = local.dropna(subset=["pm25"])

    mask = (local["zone"] == "industrial") & (local["pm25"] < 20)
    truth = bool(not local[mask].empty)

    if truth:
        expl = f"Found at least one applicable row."
    else:
        expl = f"No applicable rows found. Checked {len(local[local['zone'] == 'industrial'])} rows."

    return truth, expl

def stmt_8(df: pd.DataFrame):
    """8. Most sensors in the downtown zone have a foot traffic below 600."""
    needed = ["zone", "foot_traffic"]
    missing = set(needed) - set(df.columns)
    if missing:
        return False, f"Missing required columns: {missing}"

    local = df.dropna(subset=needed).copy()
    local["foot_traffic"] = pd.to_numeric(local["foot_traffic"], errors="coerce")
    local = local.dropna(subset=["foot_traffic"])

    mask = local["zone"] == "downtown"
    applicable = local[mask]
    truth = bool(len(applicable[applicable["foot_traffic"] < 600]) > len(applicable[applicable["foot_traffic"] >= 600]))

    if truth:
        expl = f"Most applicable rows have a foot traffic below 600. Checked {len(applicable)} applicable rows."
    else:
        preview = applicable.to_dict(orient="records")
        expl = f"Most applicable rows do not have a foot traffic below 600. Applicable rows: {preview}."

    return truth, expl

def stmt_9(df: pd.DataFrame):
    """9. If a sensor is in the park zone, then its average humidity is above 53%."""
    needed = ["zone", "avg_humidity"]
    missing = set(needed) - set(df.columns)
    if missing:
        return False, f"Missing required columns: {missing}"

    local = df.dropna(subset=needed).copy()
    local["avg_humidity"] = pd.to_numeric(local["avg_humidity"], errors="coerce")
    local = local.dropna(subset=["avg_humidity"])

    antecedent = local["zone"] == "park"
    consequent = local["avg_humidity"] > 53

    viol = local[antecedent & ~(consequent)]

    truth = bool(viol.empty)

    if truth:
        expl = f"No violations found. Checked {len(local[antecedent])} applicable rows."
    else:
        preview = viol[needed].to_dict(orient="records")
        expl = f"Found {len(viol)} violating rows. Violating rows: {preview}."

    return truth, expl

def stmt_10(df: pd.DataFrame):
    """10. All sensors with a noise level above 70 dB are in the residential or park zones."""
    needed = ["zone", "noise_db"]
    missing = set(needed) - set(df.columns)
    if missing:
        return False, f"Missing required columns: {missing}"

    local = df.dropna(subset=needed).copy()
    local["noise_db"] = pd.to_numeric(local["noise_db"], errors="coerce")
    local = local.dropna(subset=["noise_db"])

    mask = (local["noise_db"] > 70) & ~(local["zone"].isin(["residential", "park"]))
    truth = bool(local[mask].empty)

    if truth:
        expl = f"No violations found. Checked {len(local[local['noise_db'] > 70])} applicable rows."
    else:
        preview = local[mask][needed].to_dict(orient="records")
        expl = f"Found {len(local[mask])} violating rows. Violating rows: {preview}."

    return truth, expl

def stmt_11(df: pd.DataFrame):
    """11. There exists at least one sensor in the downtown zone with a power use below 200 kWh."""
    needed = ["zone", "power_use_kwh"]
    missing = set(needed) - set(df.columns)
    if missing:
        return False, f"Missing required columns: {missing}"

    local = df.dropna(subset=needed).copy()
    local["power_use_kwh"] = pd.to_numeric(local["power_use_kwh"], errors="coerce")
    local = local.dropna(subset=["power_use_kwh"])

    mask = (local["zone"] == "downtown") & (local["power_use_kwh"] < 200)
    truth = bool(not local[mask].empty)

    if truth:
        expl = f"Found at least one applicable row."
    else:
        expl = f"No applicable rows found. Checked {len(local[local['zone'] == 'downtown'])} rows."

    return truth, expl

def stmt_12(df: pd.DataFrame):
    """12. No sensor in the industrial zone has an average temperature above 26°C."""
    needed = ["zone", "avg_temp_c"]
    missing = set(needed) - set(df.columns)
    if missing:
        return False, f"Missing required columns: {missing}"

    local = df.dropna(subset=needed).copy()
    local["avg_temp_c"] = pd.to_numeric(local["avg_temp_c"], errors="coerce")
    local = local.dropna(subset=["avg_temp_c"])

    mask = (local["zone"] == "industrial") & (local["avg_temp_c"] > 26)
    truth = bool(local[mask].empty)

    if truth:
        expl = f"No violations found. Checked {len(local[local['zone'] == 'industrial'])} applicable rows."
    else:
        preview = local[mask][needed].to_dict(orient="records")
        expl = f"Found {len(local[mask])} violating rows. Violating rows: {preview}."

    return truth, expl

def stmt_13(df: pd.DataFrame):
    """13. All sensors with a PM2.5 level above 30 are in the downtown or park zones."""
    needed = ["zone", "pm25"]
    missing = set(needed) - set(df.columns)
    if missing:
        return False, f"Missing required columns: {missing}"

    local = df.dropna(subset=needed).copy()
    local["pm25"] = pd.to_numeric(local["pm25"], errors="coerce")
    local = local.dropna(subset=["pm25"])

    mask = (local["pm25"] > 30) & ~(local["zone"].isin(["downtown", "park"]))
    truth = bool(local[mask].empty)

    if truth:
        expl = f"No violations found. Checked {len(local[local['pm25'] > 30])} applicable rows."
    else:
        preview = local[mask][needed].to_dict(orient="records")
        expl = f"Found {len(local[mask])} violating rows. Violating rows: {preview}."

    return truth, expl

def stmt_14(df: pd.DataFrame):
    """14. Most sensors in the residential zone have an average humidity below 60%."""
    needed = ["zone", "avg_humidity"]
    missing = set(needed) - set(df.columns)
    if missing:
        return False, f"Missing required columns: {missing}"

    local = df.dropna(subset=needed).copy()
    local["avg_humidity"] = pd.to_numeric(local["avg_humidity"], errors="coerce")
    local = local.dropna(subset=["avg_humidity"])

    mask = local["zone"] == "residential"
    applicable = local[mask]
    truth = bool(len(applicable[applicable["avg_humidity"] < 60]) > len(applicable[applicable["avg_humidity"] >= 60]))

    if truth:
        expl = f"Most applicable rows have an average humidity below 60%. Checked {len(applicable)} applicable rows."
    else:
        preview = applicable.to_dict(orient="records")
        expl = f"Most applicable rows do not have an average humidity below 60%. Applicable rows: {preview}."

    return truth, expl

def stmt_15(df: pd.DataFrame):
    """15. If a sensor is in the industrial zone, then its foot traffic is above 500."""
    needed = ["zone", "foot_traffic"]
    missing = set(needed) - set(df.columns)
    if missing:
        return False, f"Missing required columns: {missing}"

    local = df.dropna(subset=needed).copy()
    local["foot_traffic"] = pd.to_numeric(local["foot_traffic"], errors="coerce")
    local = local.dropna(subset=["foot_traffic"])

    antecedent = local["zone"] == "industrial"
    consequent = local["foot_traffic"] > 500

    viol = local[antecedent & ~(consequent)]

    truth = bool(viol.empty)

    if truth:
        expl = f"No violations found. Checked {len(local[antecedent])} applicable rows."
    else:
        preview = viol[needed].to_dict(orient="records")
        expl = f"Found {len(viol)} violating rows. Violating rows: {preview}."

    return truth, expl

def stmt_16(df: pd.DataFrame):
    """16. There exists at least one sensor in the park zone with a noise level below 55 dB."""
    needed = ["zone", "noise_db"]
    missing = set(needed) - set(df.columns)
    if missing:
        return False, f"Missing required columns: {missing}"

    local = df.dropna(subset=needed).copy()
    local["noise_db"] = pd.to_numeric(local["noise_db"], errors="coerce")
    local = local.dropna(subset=["noise_db"])

    mask = (local["zone"] == "park") & (local["noise_db"] < 55)
    truth = bool(not local[mask].empty)

    if truth:
        expl = f"Found at least one applicable row."
    else:
        expl = f"No applicable rows found. Checked {len(local[local['zone'] == 'park'])} rows."

    return truth, expl

def stmt_17(df: pd.DataFrame):
    """17. All sensors with an average temperature below 23°C are in the park or industrial zones."""
    needed = ["zone", "avg_temp_c"]
    missing = set(needed) - set(df.columns)
    if missing:
        return False, f"Missing required columns: {missing}"

    local = df.dropna(subset=needed).copy()
    local["avg_temp_c"] = pd.to_numeric(local["avg_temp_c"], errors="coerce")
    local = local.dropna(subset=["avg_temp_c"])

    mask = (local["avg_temp_c"] < 23) & ~(local["zone"].isin(["park", "industrial"]))
    truth = bool(local[mask].empty)

    if truth:
        expl = f"No violations found. Checked {len(local[local['avg_temp_c'] < 23])} applicable rows."
    else:
        preview = local[mask][needed].to_dict(orient="records")
        expl = f"Found {len(local[mask])} violating rows. Violating rows: {preview}."

    return truth, expl

def stmt_18(df: pd.DataFrame):
    """18. No sensor in the downtown zone has a foot traffic above 1300."""
    needed = ["zone", "foot_traffic"]
    missing = set(needed) - set(df.columns)
    if missing:
        return False, f"Missing required columns: {missing}"

    local = df.dropna(subset=needed).copy()
    local["foot_traffic"] = pd.to_numeric(local["foot_traffic"], errors="coerce")
    local = local.dropna(subset=["foot_traffic"])

    mask = (local["zone"] == "downtown") & (local["foot_traffic"] > 1300)
    truth = bool(local[mask].empty)

    if truth:
        expl = f"No violations found. Checked {len(local[local['zone'] == 'downtown'])} applicable rows."
    else:
        preview = local[mask][needed].to_dict(orient="records")
        expl = f"Found {len(local[mask])} violating rows. Violating rows: {preview}."

    return truth, expl

def stmt_19(df: pd.DataFrame):
    """19. Most sensors in the park zone have a power use above 200 kWh."""
    needed = ["zone", "power_use_kwh"]
    missing = set(needed) - set(df.columns)
    if missing:
        return False, f"Missing required columns: {missing}"

    local = df.dropna(subset=needed).copy()
    local["power_use_kwh"] = pd.to_numeric(local["power_use_kwh"], errors="coerce")
    local = local.dropna(subset=["power_use_kwh"])

    mask = local["zone"] == "park"
    applicable = local[mask]
    truth = bool(len(applicable[applicable["power_use_kwh"] > 200]) > len(applicable[applicable["power_use_kwh"] <= 200]))

    if truth:
        expl = f"Most applicable rows have a power use above 200 kWh. Checked {len(applicable)} applicable rows."
    else:
        preview = applicable.to_dict(orient="records")
        expl = f"Most applicable rows do not have a power use above 200 kWh. Applicable rows: {preview}."

    return truth, expl

def stmt_20(df: pd.DataFrame):
    """20. If a sensor is in the residential zone, then its average temperature is above 22°C."""
    needed = ["zone", "avg_temp_c"]
    missing = set(needed) - set(df.columns)
    if missing:
        return False, f"Missing required columns: {missing}"

    local = df.dropna(subset=needed).copy()
    local["avg_temp_c"] = pd.to_numeric(local["avg_temp_c"], errors="coerce")
    local = local.dropna(subset=["avg_temp_c"])

    antecedent = local["zone"] == "residential"
    consequent = local["avg_temp_c"] > 22

    viol = local[antecedent & ~(consequent)]

    truth = bool(viol.empty)

    if truth:
        expl = f"No violations found. Checked {len(local[antecedent])} applicable rows."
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
    main("./GPT-3-Tables/table_97.csv")