import pandas as pd

def print_result(statement_no: int, description: str, truth: bool, explanation: str):
    status = "TRUE" if truth else "FALSE"
    print(f"\nStatement {statement_no}: {status}")
    print(f"  - {description}")
    print(f"  - Explanation: {explanation}")

def stmt_1(df: pd.DataFrame):
    """1. All sensors in the table are located in either industrial, residential, park, or downtown zones."""
    needed = ["zone"]
    missing = set(needed) - set(df.columns)
    if missing:
        return False, f"Missing required columns: {missing}"

    local = df.dropna(subset=needed).copy()
    zone_norm = local["zone"].astype(str).str.strip().str.lower()
    zones = zone_norm.isin(["industrial", "residential", "park", "downtown"])

    truth = bool(zones.all())

    if truth:
        expl = f"All zones are valid: {zones.value_counts()}."
    else:
        preview = zones[~zones].to_dict(orient="records")
        expl = f"Found {len(preview)} invalid zones. Invalid zones: {preview}."

    return truth, expl

def stmt_2(df: pd.DataFrame):
    """2. There exists at least one sensor in the table that measures an average temperature of 28.5 degrees Celsius."""
    needed = ["avg_temp_c"]
    missing = set(needed) - set(df.columns)
    if missing:
        return False, f"Missing required columns: {missing}"

    local = df.dropna(subset=needed).copy()
    local["avg_temp_c"] = pd.to_numeric(local["avg_temp_c"], errors="coerce")
    local = local.dropna(subset=["avg_temp_c"])

    truth = bool(local["avg_temp_c"].eq(28.5).any())

    if truth:
        expl = f"Found a sensor with avg_temp_c = 28.5."
    else:
        expl = f"No sensor with avg_temp_c = 28.5 found."

    return truth, expl

def stmt_3(df: pd.DataFrame):
    """3. For all sensors in the table, if the zone is residential, then the average humidity is less than 65%."""
    needed = ["zone", "avg_humidity"]
    missing = set(needed) - set(df.columns)
    if missing:
        return False, f"Missing required columns: {missing}"

    local = df.dropna(subset=needed).copy()
    local["zone"] = local["zone"].astype(str).str.strip().str.lower()
    local["avg_humidity"] = pd.to_numeric(local["avg_humidity"], errors="coerce")
    local = local.dropna(subset=["avg_humidity"])

    antecedent = local["zone"].eq("residential")
    consequent = local["avg_humidity"] < 65

    viol = local[antecedent & ~consequent]

    truth = bool(viol.empty)

    if truth:
        expl = f"No violations found. Checked {len(local[antecedent])} residential rows."
    else:
        preview = viol[["zone", "avg_humidity"]].to_dict(orient="records")
        expl = f"Found {len(viol)} violating rows. Violating rows: {preview}."

    return truth, expl

def stmt_4(df: pd.DataFrame):
    """4. Most sensors in the table are located in residential zones."""
    needed = ["zone"]
    missing = set(needed) - set(df.columns)
    if missing:
        return False, f"Missing required columns: {missing}"

    local = df.dropna(subset=needed).copy()
    zone_norm = local["zone"].astype(str).str.strip().str.lower()
    zones = zone_norm.isin(["industrial", "residential", "park", "downtown"])

    truth = bool(zones.eq("residential").value_counts().idxmax() > len(zones) / 2)

    if truth:
        expl = f"Most zones are residential: {zones.value_counts()}."
    else:
        preview = zones.value_counts().to_dict()
        expl = f"Most zones are not residential: {preview}."

    return truth, expl

def stmt_5(df: pd.DataFrame):
    """5. No sensors in the table are located in both industrial and downtown zones."""
    needed = ["zone"]
    missing = set(needed) - set(df.columns)
    if missing:
        return False, f"Missing required columns: {missing}"

    local = df.dropna(subset=needed).copy()
    zone_norm = local["zone"].astype(str).str.strip().str.lower()
    zones = zone_norm.isin(["industrial", "residential", "park", "downtown"])

    truth = bool((zones.eq("industrial") & zones.eq("downtown")).all())

    if truth:
        expl = f"No sensors are in both industrial and downtown zones."
    else:
        preview = zones[(zones.eq("industrial") & zones.eq("downtown"))].to_dict(orient="records")
        expl = f"Found {len(preview)} sensors in both industrial and downtown zones: {preview}."

    return truth, expl

def stmt_6(df: pd.DataFrame):
    """6. If a sensor is located in a park zone, then its average temperature is greater than 24 degrees Celsius."""
    needed = ["zone", "avg_temp_c"]
    missing = set(needed) - set(df.columns)
    if missing:
        return False, f"Missing required columns: {missing}"

    local = df.dropna(subset=needed).copy()
    local["zone"] = local["zone"].astype(str).str.strip().str.lower()
    local["avg_temp_c"] = pd.to_numeric(local["avg_temp_c"], errors="coerce")
    local = local.dropna(subset=["avg_temp_c"])

    antecedent = local["zone"].eq("park")
    consequent = local["avg_temp_c"] > 24

    viol = local[antecedent & ~consequent]

    truth = bool(viol.empty)

    if truth:
        expl = f"No violations found. Checked {len(local[antecedent])} park rows."
    else:
        preview = viol[["zone", "avg_temp_c"]].to_dict(orient="records")
        expl = f"Found {len(viol)} violating rows. Violating rows: {preview}."

    return truth, expl

def stmt_7(df: pd.DataFrame):
    """7. All sensors in the table have an average humidity of at least 50%."""
    needed = ["avg_humidity"]
    missing = set(needed) - set(df.columns)
    if missing:
        return False, f"Missing required columns: {missing}"

    local = df.dropna(subset=needed).copy()
    local["avg_humidity"] = pd.to_numeric(local["avg_humidity"], errors="coerce")
    local = local.dropna(subset=["avg_humidity"])

    truth = bool(local["avg_humidity"].ge(50).all())

    if truth:
        expl = f"All avg_humidity values are >= 50."
    else:
        preview = local[~local["avg_humidity"].ge(50)].to_dict(orient="records")
        expl = f"Found {len(preview)} avg_humidity values < 50: {preview}."

    return truth, expl

def stmt_8(df: pd.DataFrame):
    """8. There exists at least one sensor in the table that measures an average noise level of 70 decibels or more."""
    needed = ["noise_db"]
    missing = set(needed) - set(df.columns)
    if missing:
        return False, f"Missing required columns: {missing}"

    local = df.dropna(subset=needed).copy()
    local["noise_db"] = pd.to_numeric(local["noise_db"], errors="coerce")
    local = local.dropna(subset=["noise_db"])

    truth = bool(local["noise_db"].ge(70).any())

    if truth:
        expl = f"Found a sensor with noise_db >= 70."
    else:
        expl = f"No sensor with noise_db >= 70 found."

    return truth, expl

def stmt_9(df: pd.DataFrame):
    """9. For all sensors in the table, if the average temperature is greater than 25 degrees Celsius, then the average humidity is less than 60%."""
    needed = ["avg_temp_c", "avg_humidity"]
    missing = set(needed) - set(df.columns)
    if missing:
        return False, f"Missing required columns: {missing}"

    local = df.dropna(subset=needed).copy()
    local["avg_temp_c"] = pd.to_numeric(local["avg_temp_c"], errors="coerce")
    local["avg_humidity"] = pd.to_numeric(local["avg_humidity"], errors="coerce")
    local = local.dropna(subset=["avg_temp_c", "avg_humidity"])

    antecedent = local["avg_temp_c"] > 25
    consequent = local["avg_humidity"] < 60

    viol = local[antecedent & ~consequent]

    truth = bool(viol.empty)

    if truth:
        expl = f"No violations found. Checked {len(local[antecedent])} rows with avg_temp_c > 25."
    else:
        preview = viol[["avg_temp_c", "avg_humidity"]].to_dict(orient="records")
        expl = f"Found {len(viol)} violating rows. Violating rows: {preview}."

    return truth, expl

def stmt_10(df: pd.DataFrame):
    """10. Most sensors in the table have a foot traffic of at least 500 individuals."""
    needed = ["foot_traffic"]
    missing = set(needed) - set(df.columns)
    if missing:
        return False, f"Missing required columns: {missing}"

    local = df.dropna(subset=needed).copy()
    local["foot_traffic"] = pd.to_numeric(local["foot_traffic"], errors="coerce")
    local = local.dropna(subset=["foot_traffic"])

    truth = bool(local["foot_traffic"].ge(500).value_counts().idxmax() > len(local["foot_traffic"]) / 2)

    if truth:
        expl = f"Most foot_traffic values are >= 500."
    else:
        preview = local["foot_traffic"].value_counts().to_dict()
        expl = f"Most foot_traffic values are not >= 500: {preview}."

    return truth, expl

def stmt_11(df: pd.DataFrame):
    """11. If a sensor is located in a downtown zone, then its average temperature is less than 26 degrees Celsius."""
    needed = ["zone", "avg_temp_c"]
    missing = set(needed) - set(df.columns)
    if missing:
        return False, f"Missing required columns: {missing}"

    local = df.dropna(subset=needed).copy()
    local["zone"] = local["zone"].astype(str).str.strip().str.lower()
    local["avg_temp_c"] = pd.to_numeric(local["avg_temp_c"], errors="coerce")
    local = local.dropna(subset=["avg_temp_c"])

    antecedent = local["zone"].eq("downtown")
    consequent = local["avg_temp_c"] < 26

    viol = local[antecedent & ~consequent]

    truth = bool(viol.empty)

    if truth:
        expl = f"No violations found. Checked {len(local[antecedent])} downtown rows."
    else:
        preview = viol[["zone", "avg_temp_c"]].to_dict(orient="records")
        expl = f"Found {len(viol)} violating rows. Violating rows: {preview}."

    return truth, expl

def stmt_12(df: pd.DataFrame):
    """12. Every sensor in the table has a power usage of at least 100 kilowatt-hours."""
    needed = ["power_use_kwh"]
    missing = set(needed) - set(df.columns)
    if missing:
        return False, f"Missing required columns: {missing}"

    local = df.dropna(subset=needed).copy()
    local["power_use_kwh"] = pd.to_numeric(local["power_use_kwh"], errors="coerce")
    local = local.dropna(subset=["power_use_kwh"])

    truth = bool(local["power_use_kwh"].ge(100).all())

    if truth:
        expl = f"All power_use_kwh values are >= 100."
    else:
        preview = local[~local["power_use_kwh"].ge(100)].to_dict(orient="records")
        expl = f"Found {len(preview)} power_use_kwh values < 100: {preview}."

    return truth, expl

def stmt_13(df: pd.DataFrame):
    """13. For all sensors in the table, if the average temperature is less than 22 degrees Celsius, then the average humidity is greater than 55%."""
    needed = ["avg_temp_c", "avg_humidity"]
    missing = set(needed) - set(df.columns)
    if missing:
        return False, f"Missing required columns: {missing}"

    local = df.dropna(subset=needed).copy()
    local["avg_temp_c"] = pd.to_numeric(local["avg_temp_c"], errors="coerce")
    local["avg_humidity"] = pd.to_numeric(local["avg_humidity"], errors="coerce")
    local = local.dropna(subset=["avg_temp_c", "avg_humidity"])

    antecedent = local["avg_temp_c"] < 22
    consequent = local["avg_humidity"] > 55

    viol = local[antecedent & ~consequent]

    truth = bool(viol.empty)

    if truth:
        expl = f"No violations found. Checked {len(local[antecedent])} rows with avg_temp_c < 22."
    else:
        preview = viol[["avg_temp_c", "avg_humidity"]].to_dict(orient="records")
        expl = f"Found {len(viol)} violating rows. Violating rows: {preview}."

    return truth, expl

def stmt_14(df: pd.DataFrame):
    """14. There exists at least one sensor in the table that measures an average PM2.5 level of 20 or more."""
    needed = ["pm25"]
    missing = set(needed) - set(df.columns)
    if missing:
        return False, f"Missing required columns: {missing}"

    local = df.dropna(subset=needed).copy()
    local["pm25"] = pd.to_numeric(local["pm25"], errors="coerce")
    local = local.dropna(subset=["pm25"])

    truth = bool(local["pm25"].ge(20).any())

    if truth:
        expl = f"Found a sensor with pm25 >= 20."
    else:
        expl = f"No sensor with pm25 >= 20 found."

    return truth, expl

def stmt_15(df: pd.DataFrame):
    """15. If a sensor is located in a residential zone, then its average temperature is less than 25 degrees Celsius."""
    needed = ["zone", "avg_temp_c"]
    missing = set(needed) - set(df.columns)
    if missing:
        return False, f"Missing required columns: {missing}"

    local = df.dropna(subset=needed).copy()
    local["zone"] = local["zone"].astype(str).str.strip().str.lower()
    local["avg_temp_c"] = pd.to_numeric(local["avg_temp_c"], errors="coerce")
    local = local.dropna(subset=["avg_temp_c"])

    antecedent = local["zone"].eq("residential")
    consequent = local["avg_temp_c"] < 25

    viol = local[antecedent & ~consequent]

    truth = bool(viol.empty)

    if truth:
        expl = f"No violations found. Checked {len(local[antecedent])} residential rows."
    else:
        preview = viol[["zone", "avg_temp_c"]].to_dict(orient="records")
        expl = f"Found {len(viol)} violating rows. Violating rows: {preview}."

    return truth, expl

def stmt_16(df: pd.DataFrame):
    """16. All sensors in the table have a foot traffic of at least 500 individuals."""
    needed = ["foot_traffic"]
    missing = set(needed) - set(df.columns)
    if missing:
        return False, f"Missing required columns: {missing}"

    local = df.dropna(subset=needed).copy()
    local["foot_traffic"] = pd.to_numeric(local["foot_traffic"], errors="coerce")
    local = local.dropna(subset=["foot_traffic"])

    truth = bool(local["foot_traffic"].ge(500).all())

    if truth:
        expl = f"All foot_traffic values are >= 500."
    else:
        preview = local[~local["foot_traffic"].ge(500)].to_dict(orient="records")
        expl = f"Found {len(preview)} foot_traffic values < 500: {preview}."

    return truth, expl

def stmt_17(df: pd.DataFrame):
    """17. There exists at least one sensor in the table that measures an average noise level of 50 decibels or less."""
    needed = ["noise_db"]
    missing = set(needed) - set(df.columns)
    if missing:
        return False, f"Missing required columns: {missing}"

    local = df.dropna(subset=needed).copy()
    local["noise_db"] = pd.to_numeric(local["noise_db"], errors="coerce")
    local = local.dropna(subset=["noise_db"])

    truth = bool(local["noise_db"].le(50).any())

    if truth:
        expl = f"Found a sensor with noise_db <= 50."
    else:
        expl = f"No sensor with noise_db <= 50 found."

    return truth, expl

def stmt_18(df: pd.DataFrame):
    """18. For all sensors in the table, if the average temperature is greater than 27 degrees Celsius, then the average humidity is greater than 60%."""
    needed = ["avg_temp_c", "avg_humidity"]
    missing = set(needed) - set(df.columns)
    if missing:
        return False, f"Missing required columns: {missing}"

    local = df.dropna(subset=needed).copy()
    local["avg_temp_c"] = pd.to_numeric(local["avg_temp_c"], errors="coerce")
    local["avg_humidity"] = pd.to_numeric(local["avg_humidity"], errors="coerce")
    local = local.dropna(subset=["avg_temp_c", "avg_humidity"])

    antecedent = local["avg_temp_c"] > 27
    consequent = local["avg_humidity"] > 60

    viol = local[antecedent & ~consequent]

    truth = bool(viol.empty)

    if truth:
        expl = f"No violations found. Checked {len(local[antecedent])} rows with avg_temp_c > 27."
    else:
        preview = viol[["avg_temp_c", "avg_humidity"]].to_dict(orient="records")
        expl = f"Found {len(viol)} violating rows. Violating rows: {preview}."

    return truth, expl

def stmt_19(df: pd.DataFrame):
    """19. Most sensors in the table have a power usage of at least 300 kilowatt-hours."""
    needed = ["power_use_kwh"]
    missing = set(needed) - set(df.columns)
    if missing:
        return False, f"Missing required columns: {missing}"

    local = df.dropna(subset=needed).copy()
    local["power_use_kwh"] = pd.to_numeric(local["power_use_kwh"], errors="coerce")
    local = local.dropna(subset=["power_use_kwh"])

    truth = bool(local["power_use_kwh"].ge(300).value_counts().idxmax() > len(local["power_use_kwh"]) / 2)

    if truth:
        expl = f"Most power_use_kwh values are >= 300."
    else:
        preview = local["power_use_kwh"].value_counts().to_dict()
        expl = f"Most power_use_kwh values are not >= 300: {preview}."

    return truth, expl

def stmt_20(df: pd.DataFrame):
    """20. If a sensor is located in a park zone, then its average temperature is greater than 24 degrees Celsius."""
    needed = ["zone", "avg_temp_c"]
    missing = set(needed) - set(df.columns)
    if missing:
        return False, f"Missing required columns: {missing}"

    local = df.dropna(subset=needed).copy()
    local["zone"] = local["zone"].astype(str).str.strip().str.lower()
    local["avg_temp_c"] = pd.to_numeric(local["avg_temp_c"], errors="coerce")
    local = local.dropna(subset=["avg_temp_c"])

    antecedent = local["zone"].eq("park")
    consequent = local["avg_temp_c"] > 24

    viol = local[antecedent & ~consequent]

    truth = bool(viol.empty)

    if truth:
        expl = f"No violations found. Checked {len(local[antecedent])} park rows."
    else:
        preview = viol[["zone", "avg_temp_c"]].to_dict(orient="records")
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
    main("/content/drive/MyDrive/RA2026/July_Final_Setup_Results/GPT-3-Tables/table_17.csv")