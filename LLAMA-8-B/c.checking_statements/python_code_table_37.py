import pandas as pd

def print_result(statement_no: int, description: str, truth: bool, explanation: str):
    status = "TRUE" if truth else "FALSE"
    print(f"\nStatement {statement_no}: {status}")
    print(f"  - {description}")
    print(f"  - Explanation: {explanation}")

def stmt_1(df: pd.DataFrame):
    """1. All sensors in the table are located in one of the following zones: industrial, park, downtown, or residential."""
    needed = ["zone"]
    missing = set(needed) - set(df.columns)
    if missing:
        return False, f"Missing required columns: {missing}"

    local = df.dropna(subset=needed).copy()
    zones = local["zone"].astype(str).str.strip().unique()
    truth = bool(set(zones).issubset({"industrial", "park", "downtown", "residential"}))
    if truth:
        expl = f"Found valid zones: {zones}."
    else:
        expl = f"Found invalid zones: {zones}."
    return truth, expl

def stmt_2(df: pd.DataFrame):
    """2. There exists at least one sensor in the table that is located in the industrial zone."""
    needed = ["zone"]
    missing = set(needed) - set(df.columns)
    if missing:
        return False, f"Missing required columns: {missing}"

    local = df.dropna(subset=needed).copy()
    industrial = local["zone"].astype(str).str.strip().eq("industrial")
    truth = bool(industrial.any())
    if truth:
        expl = f"Found at least one industrial zone."
    else:
        expl = f"No industrial zones found."
    return truth, expl

def stmt_3(df: pd.DataFrame):
    """3. For all sensors in the table, if the zone is park, then the average temperature is greater than 25 degrees Celsius."""
    needed = ["zone", "avg_temp_c"]
    missing = set(needed) - set(df.columns)
    if missing:
        return False, f"Missing required columns: {missing}"

    local = df.dropna(subset=needed).copy()
    local["avg_temp_c"] = pd.to_numeric(local["avg_temp_c"], errors="coerce")
    local = local.dropna(subset=["avg_temp_c"])

    antecedent = local["zone"].astype(str).str.strip().eq("park")
    consequent = local["avg_temp_c"] > 25

    viol = local[antecedent & ~(consequent)]

    truth = bool(viol.empty)

    if truth:
        expl = f"No violations found. Checked {len(local[antecedent])} applicable rows."
    else:
        preview = viol[["zone", "avg_temp_c"]].to_dict(orient="records")
        expl = f"Found {len(viol)} violating rows. Violating rows: {preview}."

    return truth, expl

def stmt_4(df: pd.DataFrame):
    """4. Most sensors in the table have an average temperature between 22 and 27 degrees Celsius."""
    needed = ["avg_temp_c"]
    missing = set(needed) - set(df.columns)
    if missing:
        return False, f"Missing required columns: {missing}"

    local = df.dropna(subset=needed).copy()
    local["avg_temp_c"] = pd.to_numeric(local["avg_temp_c"], errors="coerce")
    local = local.dropna(subset=["avg_temp_c"])

    mask = (local["avg_temp_c"] >= 22) & (local["avg_temp_c"] <= 27)

    truth = bool(mask.any())

    if truth:
        expl = f"Found {mask.sum()} rows with average temperature between 22 and 27 degrees Celsius."
    else:
        expl = f"No rows with average temperature between 22 and 27 degrees Celsius found."
    return truth, expl

def stmt_5(df: pd.DataFrame):
    """5. No sensors in the table are located in the park zone and have an average temperature less than 25 degrees Celsius."""
    needed = ["zone", "avg_temp_c"]
    missing = set(needed) - set(df.columns)
    if missing:
        return False, f"Missing required columns: {missing}"

    local = df.dropna(subset=needed).copy()
    local["avg_temp_c"] = pd.to_numeric(local["avg_temp_c"], errors="coerce")
    local = local.dropna(subset=["avg_temp_c"])

    antecedent = local["zone"].astype(str).str.strip().eq("park")
    consequent = local["avg_temp_c"] >= 25

    viol = local[antecedent & ~(consequent)]

    truth = bool(viol.empty)

    if truth:
        expl = f"No violations found. Checked {len(local[antecedent])} applicable rows."
    else:
        preview = viol[["zone", "avg_temp_c"]].to_dict(orient="records")
        expl = f"Found {len(viol)} violating rows. Violating rows: {preview}."

    return truth, expl

def stmt_6(df: pd.DataFrame):
    """6. If a sensor is located in the downtown zone, then its average humidity is less than 65%."""
    needed = ["zone", "avg_humidity"]
    missing = set(needed) - set(df.columns)
    if missing:
        return False, f"Missing required columns: {missing}"

    local = df.dropna(subset=needed).copy()
    local["avg_humidity"] = pd.to_numeric(local["avg_humidity"], errors="coerce")
    local = local.dropna(subset=["avg_humidity"])

    antecedent = local["zone"].astype(str).str.strip().eq("downtown")
    consequent = local["avg_humidity"] < 65

    viol = local[antecedent & ~(consequent)]

    truth = bool(viol.empty)

    if truth:
        expl = f"No violations found. Checked {len(local[antecedent])} applicable rows."
    else:
        preview = viol[["zone", "avg_humidity"]].to_dict(orient="records")
        expl = f"Found {len(viol)} violating rows. Violating rows: {preview}."

    return truth, expl

def stmt_7(df: pd.DataFrame):
    """7. All sensors in the table have an average humidity between 53 and 67%."""
    needed = ["avg_humidity"]
    missing = set(needed) - set(df.columns)
    if missing:
        return False, f"Missing required columns: {missing}"

    local = df.dropna(subset=needed).copy()
    local["avg_humidity"] = pd.to_numeric(local["avg_humidity"], errors="coerce")
    local = local.dropna(subset=["avg_humidity"])

    mask = (local["avg_humidity"] >= 53) & (local["avg_humidity"] <= 67)

    truth = bool(mask.all())

    if truth:
        expl = f"All rows have average humidity between 53 and 67%."
    else:
        expl = f"Some rows have average humidity outside 53-67% range."
    return truth, expl

def stmt_8(df: pd.DataFrame):
    """8. There exists at least one sensor in the table that has an average humidity greater than 60%."""
    needed = ["avg_humidity"]
    missing = set(needed) - set(df.columns)
    if missing:
        return False, f"Missing required columns: {missing}"

    local = df.dropna(subset=needed).copy()
    local["avg_humidity"] = pd.to_numeric(local["avg_humidity"], errors="coerce")
    local = local.dropna(subset=["avg_humidity"])

    mask = local["avg_humidity"] > 60

    truth = bool(mask.any())

    if truth:
        expl = f"Found at least one row with average humidity greater than 60%."
    else:
        expl = f"No rows with average humidity greater than 60% found."
    return truth, expl

def stmt_9(df: pd.DataFrame):
    """9. For all sensors in the table, if the average humidity is greater than 60%, then the zone is either industrial or downtown."""
    needed = ["avg_humidity", "zone"]
    missing = set(needed) - set(df.columns)
    if missing:
        return False, f"Missing required columns: {missing}"

    local = df.dropna(subset=needed).copy()
    local["avg_humidity"] = pd.to_numeric(local["avg_humidity"], errors="coerce")
    local = local.dropna(subset=["avg_humidity"])

    antecedent = local["avg_humidity"] > 60
    consequent = local["zone"].astype(str).str.strip().isin(["industrial", "downtown"])

    viol = local[antecedent & ~(consequent)]

    truth = bool(viol.empty)

    if truth:
        expl = f"No violations found. Checked {len(local[antecedent])} applicable rows."
    else:
        preview = viol[["avg_humidity", "zone"]].to_dict(orient="records")
        expl = f"Found {len(viol)} violating rows. Violating rows: {preview}."

    return truth, expl

def stmt_10(df: pd.DataFrame):
    """10. Most sensors in the table have a PM2.5 reading between 13.7 and 35.9."""
    needed = ["pm25"]
    missing = set(needed) - set(df.columns)
    if missing:
        return False, f"Missing required columns: {missing}"

    local = df.dropna(subset=needed).copy()
    local["pm25"] = pd.to_numeric(local["pm25"], errors="coerce")
    local = local.dropna(subset=["pm25"])

    mask = (local["pm25"] >= 13.7) & (local["pm25"] <= 35.9)

    truth = bool(mask.any())

    if truth:
        expl = f"Found {mask.sum()} rows with PM2.5 reading between 13.7 and 35.9."
    else:
        expl = f"No rows with PM2.5 reading between 13.7 and 35.9 found."
    return truth, expl

def stmt_11(df: pd.DataFrame):
    """11. No sensors in the table are located in the residential zone and have a PM2.5 reading greater than 20."""
    needed = ["zone", "pm25"]
    missing = set(needed) - set(df.columns)
    if missing:
        return False, f"Missing required columns: {missing}"

    local = df.dropna(subset=needed).copy()
    local["pm25"] = pd.to_numeric(local["pm25"], errors="coerce")
    local = local.dropna(subset=["pm25"])

    antecedent = local["zone"].astype(str).str.strip().eq("residential")
    consequent = local["pm25"] <= 20

    viol = local[antecedent & ~(consequent)]

    truth = bool(viol.empty)

    if truth:
        expl = f"No violations found. Checked {len(local[antecedent])} applicable rows."
    else:
        preview = viol[["zone", "pm25"]].to_dict(orient="records")
        expl = f"Found {len(viol)} violating rows. Violating rows: {preview}."

    return truth, expl

def stmt_12(df: pd.DataFrame):
    """12. If a sensor is located in the industrial zone, then its PM2.5 reading is greater than 15."""
    needed = ["zone", "pm25"]
    missing = set(needed) - set(df.columns)
    if missing:
        return False, f"Missing required columns: {missing}"

    local = df.dropna(subset=needed).copy()
    local["pm25"] = pd.to_numeric(local["pm25"], errors="coerce")
    local = local.dropna(subset=["pm25"])

    antecedent = local["zone"].astype(str).str.strip().eq("industrial")
    consequent = local["pm25"] > 15

    viol = local[antecedent & ~(consequent)]

    truth = bool(viol.empty)

    if truth:
        expl = f"No violations found. Checked {len(local[antecedent])} applicable rows."
    else:
        preview = viol[["zone", "pm25"]].to_dict(orient="records")
        expl = f"Found {len(viol)} violating rows. Violating rows: {preview}."

    return truth, expl

def stmt_13(df: pd.DataFrame):
    """13. All sensors in the table have a noise level between 42 and 74.8 decibels."""
    needed = ["noise_db"]
    missing = set(needed) - set(df.columns)
    if missing:
        return False, f"Missing required columns: {missing}"

    local = df.dropna(subset=needed).copy()
    local["noise_db"] = pd.to_numeric(local["noise_db"], errors="coerce")
    local = local.dropna(subset=["noise_db"])

    mask = (local["noise_db"] >= 42) & (local["noise_db"] <= 74.8)

    truth = bool(mask.all())

    if truth:
        expl = f"All rows have noise level between 42 and 74.8 decibels."
    else:
        expl = f"Some rows have noise level outside 42-74.8 decibels range."
    return truth, expl

def stmt_14(df: pd.DataFrame):
    """14. There exists at least one sensor in the table that has a noise level greater than 50 decibels."""
    needed = ["noise_db"]
    missing = set(needed) - set(df.columns)
    if missing:
        return False, f"Missing required columns: {missing}"

    local = df.dropna(subset=needed).copy()
    local["noise_db"] = pd.to_numeric(local["noise_db"], errors="coerce")
    local = local.dropna(subset=["noise_db"])

    mask = local["noise_db"] > 50

    truth = bool(mask.any())

    if truth:
        expl = f"Found at least one row with noise level greater than 50 decibels."
    else:
        expl = f"No rows with noise level greater than 50 decibels found."
    return truth, expl

def stmt_15(df: pd.DataFrame):
    """15. For all sensors in the table, if the noise level is greater than 50 decibels, then the zone is either industrial or downtown."""
    needed = ["noise_db", "zone"]
    missing = set(needed) - set(df.columns)
    if missing:
        return False, f"Missing required columns: {missing}"

    local = df.dropna(subset=needed).copy()
    local["noise_db"] = pd.to_numeric(local["noise_db"], errors="coerce")
    local = local.dropna(subset=["noise_db"])

    antecedent = local["noise_db"] > 50
    consequent = local["zone"].astype(str).str.strip().isin(["industrial", "downtown"])

    viol = local[antecedent & ~(consequent)]

    truth = bool(viol.empty)

    if truth:
        expl = f"No violations found. Checked {len(local[antecedent])} applicable rows."
    else:
        preview = viol[["noise_db", "zone"]].to_dict(orient="records")
        expl = f"Found {len(viol)} violating rows. Violating rows: {preview}."

    return truth, expl

def stmt_16(df: pd.DataFrame):
    """16. Most sensors in the table have a foot traffic count between 529 and 1357."""
    needed = ["foot_traffic"]
    missing = set(needed) - set(df.columns)
    if missing:
        return False, f"Missing required columns: {missing}"

    local = df.dropna(subset=needed).copy()
    local["foot_traffic"] = pd.to_numeric(local["foot_traffic"], errors="coerce")
    local = local.dropna(subset=["foot_traffic"])

    mask = (local["foot_traffic"] >= 529) & (local["foot_traffic"] <= 1357)

    truth = bool(mask.any())

    if truth:
        expl = f"Found {mask.sum()} rows with foot traffic count between 529 and 1357."
    else:
        expl = f"No rows with foot traffic count between 529 and 1357 found."
    return truth, expl

def stmt_17(df: pd.DataFrame):
    """17. No sensors in the table are located in the park zone and have a foot traffic count less than 790."""
    needed = ["zone", "foot_traffic"]
    missing = set(needed) - set(df.columns)
    if missing:
        return False, f"Missing required columns: {missing}"

    local = df.dropna(subset=needed).copy()
    local["foot_traffic"] = pd.to_numeric(local["foot_traffic"], errors="coerce")
    local = local.dropna(subset=["foot_traffic"])

    antecedent = local["zone"].astype(str).str.strip().eq("park")
    consequent = local["foot_traffic"] >= 790

    viol = local[antecedent & ~(consequent)]

    truth = bool(viol.empty)

    if truth:
        expl = f"No violations found. Checked {len(local[antecedent])} applicable rows."
    else:
        preview = viol[["zone", "foot_traffic"]].to_dict(orient="records")
        expl = f"Found {len(viol)} violating rows. Violating rows: {preview}."

    return truth, expl

def stmt_18(df: pd.DataFrame):
    """18. If a sensor is located in the residential zone, then its foot traffic count is greater than 1000."""
    needed = ["zone", "foot_traffic"]
    missing = set(needed) - set(df.columns)
    if missing:
        return False, f"Missing required columns: {missing}"

    local = df.dropna(subset=needed).copy()
    local["foot_traffic"] = pd.to_numeric(local["foot_traffic"], errors="coerce")
    local = local.dropna(subset=["foot_traffic"])

    antecedent = local["zone"].astype(str).str.strip().eq("residential")
    consequent = local["foot_traffic"] > 1000

    viol = local[antecedent & ~(consequent)]

    truth = bool(viol.empty)

    if truth:
        expl = f"No violations found. Checked {len(local[antecedent])} applicable rows."
    else:
        preview = viol[["zone", "foot_traffic"]].to_dict(orient="records")
        expl = f"Found {len(viol)} violating rows. Violating rows: {preview}."

    return truth, expl

def stmt_19(df: pd.DataFrame):
    """19. All sensors in the table have a power usage between 113.6 and 434 kWh."""
    needed = ["power_use_kwh"]
    missing = set(needed) - set(df.columns)
    if missing:
        return False, f"Missing required columns: {missing}"

    local = df.dropna(subset=needed).copy()
    local["power_use_kwh"] = pd.to_numeric(local["power_use_kwh"], errors="coerce")
    local = local.dropna(subset=["power_use_kwh"])

    mask = (local["power_use_kwh"] >= 113.6) & (local["power_use_kwh"] <= 434)

    truth = bool(mask.all())

    if truth:
        expl = f"All rows have power usage between 113.6 and 434 kWh."
    else:
        expl = f"Some rows have power usage outside 113.6-434 kWh range."
    return truth, expl

def stmt_20(df: pd.DataFrame):
    """20. There exists at least one sensor in the table that has a power usage greater than 200 kWh."""
    needed = ["power_use_kwh"]
    missing = set(needed) - set(df.columns)
    if missing:
        return False, f"Missing required columns: {missing}"

    local = df.dropna(subset=needed).copy()
    local["power_use_kwh"] = pd.to_numeric(local["power_use_kwh"], errors="coerce")
    local = local.dropna(subset=["power_use_kwh"])

    mask = local["power_use_kwh"] > 200

    truth = bool(mask.any())

    if truth:
        expl = f"Found at least one row with power usage greater than 200 kWh."
    else:
        expl = f"No rows with power usage greater than 200 kWh found."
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
    main("/content/drive/MyDrive/RA2026/July_Final_Setup_Results/GPT-3-Tables/table_37.csv")