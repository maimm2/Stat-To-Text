import pandas as pd

def print_result(statement_no: int, description: str, truth: bool, explanation: str):
    status = "TRUE" if truth else "FALSE"
    print(f"\nStatement {statement_no}: {status}")
    print(f"  - {description}")
    print(f"  - Explanation: {explanation}")

def stmt_1(df: pd.DataFrame):
    """1. All vehicles in the table are either vans, trucks, or buses."""
    needed = ["vehicle_type"]
    missing = set(needed) - set(df.columns)
    if missing:
        return False, f"Missing required columns: {missing}"

    local = df.copy()
    local["vehicle_type"] = local["vehicle_type"].astype(str).str.strip().str.lower()
    local["vehicle_type"] = local["vehicle_type"].str.isin(["van", "truck", "bus"])

    viol = local[~local["vehicle_type"]]
    truth = bool(viol.empty)

    if truth:
        expl = f"No violations found. Checked {len(local)} rows."
    else:
        preview = viol.to_dict(orient="records")
        expl = f"Found {len(viol)} violating rows. Violating rows: {preview}."

    return truth, expl

def stmt_2(df: pd.DataFrame):
    """2. There exists at least one vehicle in the table that is a van."""
    needed = ["vehicle_type"]
    missing = set(needed) - set(df.columns)
    if missing:
        return False, f"Missing required columns: {missing}"

    local = df.copy()
    local["vehicle_type"] = local["vehicle_type"].astype(str).str.strip().str.lower()
    local["vehicle_type"] = local["vehicle_type"].str.isin(["van"])

    viol = local[local["vehicle_type"]]
    truth = bool(viol.empty)

    if truth:
        expl = f"No violations found. Checked {len(local)} rows."
    else:
        preview = viol.to_dict(orient="records")
        expl = f"Found {len(viol)} violating rows. Violating rows: {preview}."

    return truth, expl

def stmt_3(df: pd.DataFrame):
    """3. For all vehicles with a distance traveled greater than 200 km, the average speed is greater than 55 kph."""
    needed = ["distance_km", "avg_speed_kph"]
    missing = set(needed) - set(df.columns)
    if missing:
        return False, f"Missing required columns: {missing}"

    local = df.copy()
    local["distance_km"] = pd.to_numeric(local["distance_km"], errors="coerce")
    local["avg_speed_kph"] = pd.to_numeric(local["avg_speed_kph"], errors="coerce")
    local = local.dropna(subset=needed)

    antecedent = (local["distance_km"] > 200)
    consequent = (local["avg_speed_kph"] > 55)

    viol = local[antecedent & ~(consequent)]
    truth = bool(viol.empty)

    if truth:
        expl = f"No violations found. Checked {len(local)} rows."
    else:
        preview = viol[needed].to_dict(orient="records")
        expl = f"Found {len(viol)} violating rows. Violating rows: {preview}."

    return truth, expl

def stmt_4(df: pd.DataFrame):
    """4. Most vehicles in the table have a delay of 10 minutes or less."""
    needed = ["delay_minutes"]
    missing = set(needed) - set(df.columns)
    if missing:
        return False, f"Missing required columns: {missing}"

    local = df.copy()
    local["delay_minutes"] = pd.to_numeric(local["delay_minutes"], errors="coerce")
    local = local.dropna(subset=needed)

    mask = (local["delay_minutes"] <= 10)
    truth = local[mask].shape[0] > local.shape[0] / 2

    if truth:
        expl = f"Most vehicles have a delay of 10 minutes or less. Checked {len(local)} rows."
    else:
        preview = local[~mask][needed].to_dict(orient="records")
        expl = f"Most vehicles do not have a delay of 10 minutes or less. Violating rows: {preview}."

    return truth, expl

def stmt_5(df: pd.DataFrame):
    """5. No vehicles in the table have a delay of more than 28 minutes."""
    needed = ["delay_minutes"]
    missing = set(needed) - set(df.columns)
    if missing:
        return False, f"Missing required columns: {missing}"

    local = df.copy()
    local["delay_minutes"] = pd.to_numeric(local["delay_minutes"], errors="coerce")
    local = local.dropna(subset=needed)

    mask = (local["delay_minutes"] <= 28)
    truth = bool(mask.all())

    if truth:
        expl = f"No vehicles have a delay of more than 28 minutes. Checked {len(local)} rows."
    else:
        preview = local[~mask][needed].to_dict(orient="records")
        expl = f"Found {len(local[~mask])} violating rows. Violating rows: {preview}."

    return truth, expl

def stmt_6(df: pd.DataFrame):
    """6. If a vehicle has a delay of 10 minutes or less, then it is traveling in rain."""
    needed = ["delay_minutes", "weather"]
    missing = set(needed) - set(df.columns)
    if missing:
        return False, f"Missing required columns: {missing}"

    local = df.copy()
    local["delay_minutes"] = pd.to_numeric(local["delay_minutes"], errors="coerce")
    local["weather"] = local["weather"].astype(str).str.strip().str.lower()
    local["weather"] = local["weather"].str.isin(["rain"])

    antecedent = (local["delay_minutes"] <= 10)
    consequent = (local["weather"])

    viol = local[antecedent & ~(consequent)]
    truth = bool(viol.empty)

    if truth:
        expl = f"No violations found. Checked {len(local)} rows."
    else:
        preview = viol[needed].to_dict(orient="records")
        expl = f"Found {len(viol)} violating rows. Violating rows: {preview}."

    return truth, expl

def stmt_7(df: pd.DataFrame):
    """7. All vehicles traveling in rain have a delay of 10 minutes or more."""
    needed = ["weather", "delay_minutes"]
    missing = set(needed) - set(df.columns)
    if missing:
        return False, f"Missing required columns: {missing}"

    local = df.copy()
    local["weather"] = local["weather"].astype(str).str.strip().str.lower()
    local["weather"] = local["weather"].str.isin(["rain"])
    local["delay_minutes"] = pd.to_numeric(local["delay_minutes"], errors="coerce")

    antecedent = (local["weather"])
    consequent = (local["delay_minutes"] > 10)

    viol = local[antecedent & ~(consequent)]
    truth = bool(viol.empty)

    if truth:
        expl = f"No violations found. Checked {len(local)} rows."
    else:
        preview = viol[needed].to_dict(orient="records")
        expl = f"Found {len(viol)} violating rows. Violating rows: {preview}."

    return truth, expl

def stmt_8(df: pd.DataFrame):
    """8. There exists at least one vehicle in the table that is traveling in clear weather."""
    needed = ["weather"]
    missing = set(needed) - set(df.columns)
    if missing:
        return False, f"Missing required columns: {missing}"

    local = df.copy()
    local["weather"] = local["weather"].astype(str).str.strip().str.lower()
    local["weather"] = local["weather"].str.isin(["clear"])

    viol = local[local["weather"]]
    truth = bool(viol.empty)

    if truth:
        expl = f"No vehicles are traveling in clear weather. Checked {len(local)} rows."
    else:
        preview = viol.to_dict(orient="records")
        expl = f"Found {len(viol)} violating rows. Violating rows: {preview}."

    return truth, expl

def stmt_9(df: pd.DataFrame):
    """9. For all vehicles with an average speed greater than 58 kph, the fuel used is less than 40 liters."""
    needed = ["avg_speed_kph", "fuel_used_l"]
    missing = set(needed) - set(df.columns)
    if missing:
        return False, f"Missing required columns: {missing}"

    local = df.copy()
    local["avg_speed_kph"] = pd.to_numeric(local["avg_speed_kph"], errors="coerce")
    local["fuel_used_l"] = pd.to_numeric(local["fuel_used_l"], errors="coerce")
    local = local.dropna(subset=needed)

    antecedent = (local["avg_speed_kph"] > 58)
    consequent = (local["fuel_used_l"] < 40)

    viol = local[antecedent & ~(consequent)]
    truth = bool(viol.empty)

    if truth:
        expl = f"No violations found. Checked {len(local)} rows."
    else:
        preview = viol[needed].to_dict(orient="records")
        expl = f"Found {len(viol)} violating rows. Violating rows: {preview}."

    return truth, expl

def stmt_10(df: pd.DataFrame):
    """10. Most vehicles in the table have a fuel usage of 30 liters or less."""
    needed = ["fuel_used_l"]
    missing = set(needed) - set(df.columns)
    if missing:
        return False, f"Missing required columns: {missing}"

    local = df.copy()
    local["fuel_used_l"] = pd.to_numeric(local["fuel_used_l"], errors="coerce")
    local = local.dropna(subset=needed)

    mask = (local["fuel_used_l"] <= 30)
    truth = local[mask].shape[0] > local.shape[0] / 2

    if truth:
        expl = f"Most vehicles have a fuel usage of 30 liters or less. Checked {len(local)} rows."
    else:
        preview = local[~mask][needed].to_dict(orient="records")
        expl = f"Most vehicles do not have a fuel usage of 30 liters or less. Violating rows: {preview}."

    return truth, expl

def stmt_11(df: pd.DataFrame):
    """11. If a vehicle has a fuel usage of 30 liters or less, then it is a truck."""
    needed = ["fuel_used_l", "vehicle_type"]
    missing = set(needed) - set(df.columns)
    if missing:
        return False, f"Missing required columns: {missing}"

    local = df.copy()
    local["fuel_used_l"] = pd.to_numeric(local["fuel_used_l"], errors="coerce")
    local["vehicle_type"] = local["vehicle_type"].astype(str).str.strip().str.lower()
    local["vehicle_type"] = local["vehicle_type"].str.isin(["truck"])

    antecedent = (local["fuel_used_l"] <= 30)
    consequent = (local["vehicle_type"])

    viol = local[antecedent & ~(consequent)]
    truth = bool(viol.empty)

    if truth:
        expl = f"No violations found. Checked {len(local)} rows."
    else:
        preview = viol[needed].to_dict(orient="records")
        expl = f"Found {len(viol)} violating rows. Violating rows: {preview}."

    return truth, expl

def stmt_12(df: pd.DataFrame):
    """12. All vehicles with a fuel usage of 30 liters or less are either trucks or vans."""
    needed = ["fuel_used_l", "vehicle_type"]
    missing = set(needed) - set(df.columns)
    if missing:
        return False, f"Missing required columns: {missing}"

    local = df.copy()
    local["fuel_used_l"] = pd.to_numeric(local["fuel_used_l"], errors="coerce")
    local["vehicle_type"] = local["vehicle_type"].astype(str).str.strip().str.lower()
    local["vehicle_type"] = local["vehicle_type"].str.isin(["truck", "van"])

    antecedent = (local["fuel_used_l"] <= 30)
    consequent = (local["vehicle_type"])

    viol = local[antecedent & ~(consequent)]
    truth = bool(viol.empty)

    if truth:
        expl = f"No violations found. Checked {len(local)} rows."
    else:
        preview = viol[needed].to_dict(orient="records")
        expl = f"Found {len(viol)} violating rows. Violating rows: {preview}."

    return truth, expl

def stmt_13(df: pd.DataFrame):
    """13. There exists at least one vehicle in the table that has a delay of 16 minutes or more."""
    needed = ["delay_minutes"]
    missing = set(needed) - set(df.columns)
    if missing:
        return False, f"Missing required columns: {missing}"

    local = df.copy()
    local["delay_minutes"] = pd.to_numeric(local["delay_minutes"], errors="coerce")
    local = local.dropna(subset=needed)

    viol = local[local["delay_minutes"] >= 16]
    truth = bool(viol.empty)

    if truth:
        expl = f"No vehicles have a delay of 16 minutes or more. Checked {len(local)} rows."
    else:
        preview = viol.to_dict(orient="records")
        expl = f"Found {len(viol)} violating rows. Violating rows: {preview}."

    return truth, expl

def stmt_14(df: pd.DataFrame):
    """14. For all vehicles with a delay of 16 minutes or more, the weather is either rain or windy."""
    needed = ["delay_minutes", "weather"]
    missing = set(needed) - set(df.columns)
    if missing:
        return False, f"Missing required columns: {missing}"

    local = df.copy()
    local["delay_minutes"] = pd.to_numeric(local["delay_minutes"], errors="coerce")
    local["weather"] = local["weather"].astype(str).str.strip().str.lower()
    local["weather"] = local["weather"].str.isin(["rain", "windy"])

    antecedent = (local["delay_minutes"] >= 16)
    consequent = (local["weather"])

    viol = local[antecedent & ~(consequent)]
    truth = bool(viol.empty)

    if truth:
        expl = f"No violations found. Checked {len(local)} rows."
    else:
        preview = viol[needed].to_dict(orient="records")
        expl = f"Found {len(viol)} violating rows. Violating rows: {preview}."

    return truth, expl

def stmt_15(df: pd.DataFrame):
    """15. If a vehicle has a delay of 16 minutes or more, then it is not traveling in clear weather."""
    needed = ["delay_minutes", "weather"]
    missing = set(needed) - set(df.columns)
    if missing:
        return False, f"Missing required columns: {missing}"

    local = df.copy()
    local["delay_minutes"] = pd.to_numeric(local["delay_minutes"], errors="coerce")
    local["weather"] = local["weather"].astype(str).str.strip().str.lower()
    local["weather"] = local["weather"].str.isin(["clear"])

    antecedent = (local["delay_minutes"] >= 16)
    consequent = (local["weather"])

    viol = local[antecedent & ~(consequent)]
    truth = bool(viol.empty)

    if truth:
        expl = f"No violations found. Checked {len(local)} rows."
    else:
        preview = viol[needed].to_dict(orient="records")
        expl = f"Found {len(viol)} violating rows. Violating rows: {preview}."

    return truth, expl

def stmt_16(df: pd.DataFrame):
    """16. All vehicles traveling in windy weather have a delay of 13 minutes or more."""
    needed = ["weather", "delay_minutes"]
    missing = set(needed) - set(df.columns)
    if missing:
        return False, f"Missing required columns: {missing}"

    local = df.copy()
    local["weather"] = local["weather"].astype(str).str.strip().str.lower()
    local["weather"] = local["weather"].str.isin(["windy"])
    local["delay_minutes"] = pd.to_numeric(local["delay_minutes"], errors="coerce")

    antecedent = (local["weather"])
    consequent = (local["delay_minutes"] >= 13)

    viol = local[antecedent & ~(consequent)]
    truth = bool(viol.empty)

    if truth:
        expl = f"No violations found. Checked {len(local)} rows."
    else:
        preview = viol[needed].to_dict(orient="records")
        expl = f"Found {len(viol)} violating rows. Violating rows: {preview}."

    return truth, expl

def stmt_17(df: pd.DataFrame):
    """17. There exists at least one vehicle in the table that has a delay of 13 minutes or more and is traveling in windy weather."""
    needed = ["weather", "delay_minutes"]
    missing = set(needed) - set(df.columns)
    if missing:
        return False, f"Missing required columns: {missing}"

    local = df.copy()
    local["weather"] = local["weather"].astype(str).str.strip().str.lower()
    local["weather"] = local["weather"].str.isin(["windy"])
    local["delay_minutes"] = pd.to_numeric(local["delay_minutes"], errors="coerce")

    viol = local[(local["weather"]) & (local["delay_minutes"] >= 13)]
    truth = bool(viol.empty)

    if truth:
        expl = f"No vehicles have a delay of 13 minutes or more and are traveling in windy weather. Checked {len(local)} rows."
    else:
        preview = viol.to_dict(orient="records")
        expl = f"Found {len(viol)} violating rows. Violating rows: {preview}."

    return truth, expl

def stmt_18(df: pd.DataFrame):
    """18. For all vehicles with a delay of 13 minutes or more, the average speed is less than 57 kph."""
    needed = ["delay_minutes", "avg_speed_kph"]
    missing = set(needed) - set(df.columns)
    if missing:
        return False, f"Missing required columns: {missing}"

    local = df.copy()
    local["delay_minutes"] = pd.to_numeric(local["delay_minutes"], errors="coerce")
    local["avg_speed_kph"] = pd.to_numeric(local["avg_speed_kph"], errors="coerce")
    local = local.dropna(subset=needed)

    antecedent = (local["delay_minutes"] >= 13)
    consequent = (local["avg_speed_kph"] < 57)

    viol = local[antecedent & ~(consequent)]
    truth = bool(viol.empty)

    if truth:
        expl = f"No violations found. Checked {len(local)} rows."
    else:
        preview = viol[needed].to_dict(orient="records")
        expl = f"Found {len(viol)} violating rows. Violating rows: {preview}."

    return truth, expl

def stmt_19(df: pd.DataFrame):
    """19. Most vehicles in the table have a distance traveled of 200 km or less."""
    needed = ["distance_km"]
    missing = set(needed) - set(df.columns)
    if missing:
        return False, f"Missing required columns: {missing}"

    local = df.copy()
    local["distance_km"] = pd.to_numeric(local["distance_km"], errors="coerce")
    local = local.dropna(subset=needed)

    mask = (local["distance_km"] <= 200)
    truth = local[mask].shape[0] > local.shape[0] / 2

    if truth:
        expl = f"Most vehicles have a distance traveled of 200 km or less. Checked {len(local)} rows."
    else:
        preview = local[~mask][needed].to_dict(orient="records")
        expl = f"Most vehicles do not have a distance traveled of 200 km or less. Violating rows: {preview}."

    return truth, expl

def stmt_20(df: pd.DataFrame):
    """20. If a vehicle has a distance traveled of 200 km or less, then it is a bus."""
    needed = ["distance_km", "vehicle_type"]
    missing = set(needed) - set(df.columns)
    if missing:
        return False, f"Missing required columns: {missing}"

    local = df.copy()
    local["distance_km"] = pd.to_numeric(local["distance_km"], errors="coerce")
    local["vehicle_type"] = local["vehicle_type"].astype(str).str.strip().str.lower()
    local["vehicle_type"] = local["vehicle_type"].str.isin(["bus"])

    antecedent = (local["distance_km"] <= 200)
    consequent = (local["vehicle_type"])

    viol = local[antecedent & ~(consequent)]
    truth = bool(viol.empty)

    if truth:
        expl = f"No violations found. Checked {len(local)} rows."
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
    main("/content/drive/MyDrive/RA2026/July_Final_Setup_Results/GPT-3-Tables/table_93.csv")