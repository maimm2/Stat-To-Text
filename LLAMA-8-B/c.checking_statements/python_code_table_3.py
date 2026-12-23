import pandas as pd

def print_result(statement_no: int, description: str, truth: bool, explanation: str):
    status = "TRUE" if truth else "FALSE"
    print(f"\nStatement {statement_no}: {status}")
    print(f"  - {description}")
    print(f"  - Explanation: {explanation}")

def stmt_1(df: pd.DataFrame):
    """1. All vehicles in the table are either trucks, vans, or buses."""
    needed = ["vehicle_type"]
    missing = set(needed) - set(df.columns)
    if missing:
        return False, f"Missing required columns: {missing}"

    local = df.copy()
    local["vehicle_type"] = local["vehicle_type"].astype(str).str.strip().str.lower()
    local["vehicle_type"] = local["vehicle_type"].str.isin(["truck", "van", "bus"])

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
    """3. For all vehicles with a distance traveled greater than 150 km, their average speed is greater than 55 kph."""
    needed = ["distance_km", "avg_speed_kph"]
    missing = set(needed) - set(df.columns)
    if missing:
        return False, f"Missing required columns: {missing}"

    local = df.copy()
    local["distance_km"] = pd.to_numeric(local["distance_km"], errors="coerce")
    local["avg_speed_kph"] = pd.to_numeric(local["avg_speed_kph"], errors="coerce")
    local = local.dropna(subset=needed)

    antecedent = (local["distance_km"] > 150)
    consequent = (local["avg_speed_kph"] > 55)

    viol = local[antecedent & ~(consequent)]

    truth = bool(viol.empty)

    if truth:
        expl = f"No violations found. Checked {len(local)} rows."
    else:
        preview = viol[["distance_km", "avg_speed_kph"]].to_dict(orient="records")
        expl = f"Found {len(viol)} violating rows. Violating rows: {preview}."

    return truth, expl

def stmt_4(df: pd.DataFrame):
    """4. Most vehicles in the table have a delay of less than 20 minutes."""
    needed = ["delay_minutes"]
    missing = set(needed) - set(df.columns)
    if missing:
        return False, f"Missing required columns: {missing}"

    local = df.copy()
    local["delay_minutes"] = pd.to_numeric(local["delay_minutes"], errors="coerce")
    local = local.dropna(subset=needed)

    viol = local[local["delay_minutes"] >= 20]

    truth = bool(viol.empty)

    if truth:
        expl = f"No violations found. Checked {len(local)} rows."
    else:
        preview = viol[["delay_minutes"]].to_dict(orient="records")
        expl = f"Found {len(viol)} violating rows. Violating rows: {preview}."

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

    viol = local[local["delay_minutes"] > 28]

    truth = bool(viol.empty)

    if truth:
        expl = f"No violations found. Checked {len(local)} rows."
    else:
        preview = viol[["delay_minutes"]].to_dict(orient="records")
        expl = f"Found {len(viol)} violating rows. Violating rows: {preview}."

    return truth, expl

def stmt_6(df: pd.DataFrame):
    """6. If a vehicle is a truck, then its fuel usage is greater than 30 liters."""
    needed = ["vehicle_type", "fuel_used_l"]
    missing = set(needed) - set(df.columns)
    if missing:
        return False, f"Missing required columns: {missing}"

    local = df.copy()
    local["vehicle_type"] = local["vehicle_type"].astype(str).str.strip().str.lower()
    local["vehicle_type"] = local["vehicle_type"].str.isin(["truck"])
    local["fuel_used_l"] = pd.to_numeric(local["fuel_used_l"], errors="coerce")
    local = local.dropna(subset=needed)

    antecedent = local["vehicle_type"]
    consequent = (local["fuel_used_l"] > 30)

    viol = local[antecedent & ~(consequent)]

    truth = bool(viol.empty)

    if truth:
        expl = f"No violations found. Checked {len(local)} rows."
    else:
        preview = viol[["vehicle_type", "fuel_used_l"]].to_dict(orient="records")
        expl = f"Found {len(viol)} violating rows. Violating rows: {preview}."

    return truth, expl

def stmt_7(df: pd.DataFrame):
    """7. All vehicles that travel a distance of more than 200 km have an average speed of less than 60 kph."""
    needed = ["distance_km", "avg_speed_kph"]
    missing = set(needed) - set(df.columns)
    if missing:
        return False, f"Missing required columns: {missing}"

    local = df.copy()
    local["distance_km"] = pd.to_numeric(local["distance_km"], errors="coerce")
    local["avg_speed_kph"] = pd.to_numeric(local["avg_speed_kph"], errors="coerce")
    local = local.dropna(subset=needed)

    antecedent = (local["distance_km"] > 200)
    consequent = (local["avg_speed_kph"] < 60)

    viol = local[antecedent & ~(consequent)]

    truth = bool(viol.empty)

    if truth:
        expl = f"No violations found. Checked {len(local)} rows."
    else:
        preview = viol[["distance_km", "avg_speed_kph"]].to_dict(orient="records")
        expl = f"Found {len(viol)} violating rows. Violating rows: {preview}."

    return truth, expl

def stmt_8(df: pd.DataFrame):
    """8. There exists at least one vehicle in the table that has a delay of exactly 15 minutes."""
    needed = ["delay_minutes"]
    missing = set(needed) - set(df.columns)
    if missing:
        return False, f"Missing required columns: {missing}"

    local = df.copy()
    local["delay_minutes"] = pd.to_numeric(local["delay_minutes"], errors="coerce")
    local = local.dropna(subset=needed)

    viol = local[local["delay_minutes"] == 15]

    truth = bool(viol.empty)

    if truth:
        expl = f"No violations found. Checked {len(local)} rows."
    else:
        preview = viol[["delay_minutes"]].to_dict(orient="records")
        expl = f"Found {len(viol)} violating rows. Violating rows: {preview}."

    return truth, expl

def stmt_9(df: pd.DataFrame):
    """9. For all vehicles with a weather condition of 'rain', their average speed is less than 58 kph."""
    needed = ["weather", "avg_speed_kph"]
    missing = set(needed) - set(df.columns)
    if missing:
        return False, f"Missing required columns: {missing}"

    local = df.copy()
    local["weather"] = local["weather"].astype(str).str.strip().str.lower()
    local["weather"] = local["weather"].str.isin(["rain"])
    local["avg_speed_kph"] = pd.to_numeric(local["avg_speed_kph"], errors="coerce")
    local = local.dropna(subset=needed)

    antecedent = local["weather"]
    consequent = (local["avg_speed_kph"] < 58)

    viol = local[antecedent & ~(consequent)]

    truth = bool(viol.empty)

    if truth:
        expl = f"No violations found. Checked {len(local)} rows."
    else:
        preview = viol[["weather", "avg_speed_kph"]].to_dict(orient="records")
        expl = f"Found {len(viol)} violating rows. Violating rows: {preview}."

    return truth, expl

def stmt_10(df: pd.DataFrame):
    """10. Most vehicles in the table travel a distance of less than 180 km."""
    needed = ["distance_km"]
    missing = set(needed) - set(df.columns)
    if missing:
        return False, f"Missing required columns: {missing}"

    local = df.copy()
    local["distance_km"] = pd.to_numeric(local["distance_km"], errors="coerce")
    local = local.dropna(subset=needed)

    viol = local[local["distance_km"] >= 180]

    truth = bool(viol.empty)

    if truth:
        expl = f"No violations found. Checked {len(local)} rows."
    else:
        preview = viol[["distance_km"]].to_dict(orient="records")
        expl = f"Found {len(viol)} violating rows. Violating rows: {preview}."

    return truth, expl

def stmt_11(df: pd.DataFrame):
    """11. If a vehicle is a bus, then its fuel usage is greater than 40 liters."""
    needed = ["vehicle_type", "fuel_used_l"]
    missing = set(needed) - set(df.columns)
    if missing:
        return False, f"Missing required columns: {missing}"

    local = df.copy()
    local["vehicle_type"] = local["vehicle_type"].astype(str).str.strip().str.lower()
    local["vehicle_type"] = local["vehicle_type"].str.isin(["bus"])
    local["fuel_used_l"] = pd.to_numeric(local["fuel_used_l"], errors="coerce")
    local = local.dropna(subset=needed)

    antecedent = local["vehicle_type"]
    consequent = (local["fuel_used_l"] > 40)

    viol = local[antecedent & ~(consequent)]

    truth = bool(viol.empty)

    if truth:
        expl = f"No violations found. Checked {len(local)} rows."
    else:
        preview = viol[["vehicle_type", "fuel_used_l"]].to_dict(orient="records")
        expl = f"Found {len(viol)} violating rows. Violating rows: {preview}."

    return truth, expl

def stmt_12(df: pd.DataFrame):
    """12. All vehicles that travel a distance of less than 100 km have an average speed of more than 55 kph."""
    needed = ["distance_km", "avg_speed_kph"]
    missing = set(needed) - set(df.columns)
    if missing:
        return False, f"Missing required columns: {missing}"

    local = df.copy()
    local["distance_km"] = pd.to_numeric(local["distance_km"], errors="coerce")
    local["avg_speed_kph"] = pd.to_numeric(local["avg_speed_kph"], errors="coerce")
    local = local.dropna(subset=needed)

    antecedent = (local["distance_km"] < 100)
    consequent = (local["avg_speed_kph"] > 55)

    viol = local[antecedent & ~(consequent)]

    truth = bool(viol.empty)

    if truth:
        expl = f"No violations found. Checked {len(local)} rows."
    else:
        preview = viol[["distance_km", "avg_speed_kph"]].to_dict(orient="records")
        expl = f"Found {len(viol)} violating rows. Violating rows: {preview}."

    return truth, expl

def stmt_13(df: pd.DataFrame):
    """13. There exists at least one vehicle in the table that has a weather condition of 'clear'."""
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
        expl = f"No violations found. Checked {len(local)} rows."
    else:
        preview = viol.to_dict(orient="records")
        expl = f"Found {len(viol)} violating rows. Violating rows: {preview}."

    return truth, expl

def stmt_14(df: pd.DataFrame):
    """14. For all vehicles with a delay of less than 10 minutes, their average speed is greater than 60 kph."""
    needed = ["delay_minutes", "avg_speed_kph"]
    missing = set(needed) - set(df.columns)
    if missing:
        return False, f"Missing required columns: {missing}"

    local = df.copy()
    local["delay_minutes"] = pd.to_numeric(local["delay_minutes"], errors="coerce")
    local["avg_speed_kph"] = pd.to_numeric(local["avg_speed_kph"], errors="coerce")
    local = local.dropna(subset=needed)

    antecedent = (local["delay_minutes"] < 10)
    consequent = (local["avg_speed_kph"] > 60)

    viol = local[antecedent & ~(consequent)]

    truth = bool(viol.empty)

    if truth:
        expl = f"No violations found. Checked {len(local)} rows."
    else:
        preview = viol[["delay_minutes", "avg_speed_kph"]].to_dict(orient="records")
        expl = f"Found {len(viol)} violating rows. Violating rows: {preview}."

    return truth, expl

def stmt_15(df: pd.DataFrame):
    """15. No vehicles in the table have a delay of exactly 22 minutes."""
    needed = ["delay_minutes"]
    missing = set(needed) - set(df.columns)
    if missing:
        return False, f"Missing required columns: {missing}"

    local = df.copy()
    local["delay_minutes"] = pd.to_numeric(local["delay_minutes"], errors="coerce")
    local = local.dropna(subset=needed)

    viol = local[local["delay_minutes"] == 22]

    truth = bool(viol.empty)

    if truth:
        expl = f"No violations found. Checked {len(local)} rows."
    else:
        preview = viol[["delay_minutes"]].to_dict(orient="records")
        expl = f"Found {len(viol)} violating rows. Violating rows: {preview}."

    return truth, expl

def stmt_16(df: pd.DataFrame):
    """16. If a vehicle travels a distance of more than 220 km, then its fuel usage is less than 20 liters."""
    needed = ["distance_km", "fuel_used_l"]
    missing = set(needed) - set(df.columns)
    if missing:
        return False, f"Missing required columns: {missing}"

    local = df.copy()
    local["distance_km"] = pd.to_numeric(local["distance_km"], errors="coerce")
    local["fuel_used_l"] = pd.to_numeric(local["fuel_used_l"], errors="coerce")
    local = local.dropna(subset=needed)

    antecedent = (local["distance_km"] > 220)
    consequent = (local["fuel_used_l"] < 20)

    viol = local[antecedent & ~(consequent)]

    truth = bool(viol.empty)

    if truth:
        expl = f"No violations found. Checked {len(local)} rows."
    else:
        preview = viol[["distance_km", "fuel_used_l"]].to_dict(orient="records")
        expl = f"Found {len(viol)} violating rows. Violating rows: {preview}."

    return truth, expl

def stmt_17(df: pd.DataFrame):
    """17. All vehicles that travel a distance of more than 180 km have a delay of less than 20 minutes."""
    needed = ["distance_km", "delay_minutes"]
    missing = set(needed) - set(df.columns)
    if missing:
        return False, f"Missing required columns: {missing}"

    local = df.copy()
    local["distance_km"] = pd.to_numeric(local["distance_km"], errors="coerce")
    local["delay_minutes"] = pd.to_numeric(local["delay_minutes"], errors="coerce")
    local = local.dropna(subset=needed)

    antecedent = (local["distance_km"] > 180)
    consequent = (local["delay_minutes"] < 20)

    viol = local[antecedent & ~(consequent)]

    truth = bool(viol.empty)

    if truth:
        expl = f"No violations found. Checked {len(local)} rows."
    else:
        preview = viol[["distance_km", "delay_minutes"]].to_dict(orient="records")
        expl = f"Found {len(viol)} violating rows. Violating rows: {preview}."

    return truth, expl

def stmt_18(df: pd.DataFrame):
    """18. There exists at least one vehicle in the table that has a weather condition of 'windy'."""
    needed = ["weather"]
    missing = set(needed) - set(df.columns)
    if missing:
        return False, f"Missing required columns: {missing}"

    local = df.copy()
    local["weather"] = local["weather"].astype(str).str.strip().str.lower()
    local["weather"] = local["weather"].str.isin(["windy"])

    viol = local[local["weather"]]

    truth = bool(viol.empty)

    if truth:
        expl = f"No violations found. Checked {len(local)} rows."
    else:
        preview = viol.to_dict(orient="records")
        expl = f"Found {len(viol)} violating rows. Violating rows: {preview}."

    return truth, expl

def stmt_19(df: pd.DataFrame):
    """19. For all vehicles with a fuel usage of more than 40 liters, their average speed is less than 58 kph."""
    needed = ["fuel_used_l", "avg_speed_kph"]
    missing = set(needed) - set(df.columns)
    if missing:
        return False, f"Missing required columns: {missing}"

    local = df.copy()
    local["fuel_used_l"] = pd.to_numeric(local["fuel_used_l"], errors="coerce")
    local["avg_speed_kph"] = pd.to_numeric(local["avg_speed_kph"], errors="coerce")
    local = local.dropna(subset=needed)

    antecedent = (local["fuel_used_l"] > 40)
    consequent = (local["avg_speed_kph"] < 58)

    viol = local[antecedent & ~(consequent)]

    truth = bool(viol.empty)

    if truth:
        expl = f"No violations found. Checked {len(local)} rows."
    else:
        preview = viol[["fuel_used_l", "avg_speed_kph"]].to_dict(orient="records")
        expl = f"Found {len(viol)} violating rows. Violating rows: {preview}."

    return truth, expl

def stmt_20(df: pd.DataFrame):
    """20. Most vehicles in the table have a delay of less than 15 minutes."""
    needed = ["delay_minutes"]
    missing = set(needed) - set(df.columns)
    if missing:
        return False, f"Missing required columns: {missing}"

    local = df.copy()
    local["delay_minutes"] = pd.to_numeric(local["delay_minutes"], errors="coerce")
    local = local.dropna(subset=needed)

    viol = local[local["delay_minutes"] >= 15]

    truth = bool(viol.empty)

    if truth:
        expl = f"No violations found. Checked {len(local)} rows."
    else:
        preview = viol[["delay_minutes"]].to_dict(orient="records")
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
    main("/content/drive/MyDrive/RA2026/July_Final_Setup_Results/GPT-3-Tables/table_3.csv")