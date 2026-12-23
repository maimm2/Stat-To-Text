import pandas as pd

def print_result(statement_no: int, description: str, truth: bool, explanation: str):
    status = "TRUE" if truth else "FALSE"
    print(f"\nStatement {statement_no}: {status}")
    print(f"  - {description}")
    print(f"  - Explanation: {explanation}")

def stmt_1(df: pd.DataFrame):
    """1. All vehicles in the table are either trucks, buses, or vans."""

    needed = ["vehicle_type"]
    missing = set(needed) - set(df.columns)
    if missing:
        return False, f"Missing required columns: {missing}"

    local = df.copy()
    local["vehicle_type"] = pd.to_numeric(local["vehicle_type"], errors="coerce")
    local = local.dropna(subset=["vehicle_type"])

    truth = bool(local["vehicle_type"].isin([1, 2, 3]).all())

    if truth:
        expl = f"All vehicles are either trucks, buses, or vans."
    else:
        preview = local[["vehicle_type"]].to_dict(orient="records")
        expl = f"Found {len(local)} vehicles that are not trucks, buses, or vans. Vehicles: {preview}."

    return truth, expl

def stmt_2(df: pd.DataFrame):
    """2. There exists at least one vehicle in the table that is a truck."""

    needed = ["vehicle_type"]
    missing = set(needed) - set(df.columns)
    if missing:
        return False, f"Missing required columns: {missing}"

    local = df.copy()
    local["vehicle_type"] = pd.to_numeric(local["vehicle_type"], errors="coerce")
    local = local.dropna(subset=["vehicle_type"])

    truth = bool(local["vehicle_type"].isin([1]).any())

    if truth:
        expl = f"There exists at least one truck in the table."
    else:
        expl = f"No trucks found in the table."

    return truth, expl

def stmt_3(df: pd.DataFrame):
    """3. For all vehicles with a distance traveled greater than 150 km, their average speed is greater than 50 kph."""

    needed = ["distance_km", "avg_speed_kph"]
    missing = set(needed) - set(df.columns)
    if missing:
        return False, f"Missing required columns: {missing}"

    local = df.copy()
    local["distance_km"] = pd.to_numeric(local["distance_km"], errors="coerce")
    local["avg_speed_kph"] = pd.to_numeric(local["avg_speed_kph"], errors="coerce")
    local = local.dropna(subset=needed)

    antecedent = local["distance_km"] > 150
    consequent = local["avg_speed_kph"] > 50

    viol = local[antecedent & ~(consequent)]

    truth = bool(viol.empty)

    if truth:
        expl = f"No violations found. Checked {len(local[antecedent])} applicable rows."
    else:
        preview = viol[needed].to_dict(orient="records")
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

    truth = bool(local["delay_minutes"] < 20).all()

    if truth:
        expl = f"Most vehicles have a delay of less than 20 minutes."
    else:
        preview = local[["delay_minutes"]].to_dict(orient="records")
        expl = f"Found {len(local)} vehicles that have a delay of 20 minutes or more. Vehicles: {preview}."

    return truth, expl

def stmt_5(df: pd.DataFrame):
    """5. No vehicles in the table have a delay of more than 30 minutes."""

    needed = ["delay_minutes"]
    missing = set(needed) - set(df.columns)
    if missing:
        return False, f"Missing required columns: {missing}"

    local = df.copy()
    local["delay_minutes"] = pd.to_numeric(local["delay_minutes"], errors="coerce")
    local = local.dropna(subset=needed)

    truth = bool(local["delay_minutes"] <= 30).all()

    if truth:
        expl = f"No vehicles have a delay of more than 30 minutes."
    else:
        preview = local[["delay_minutes"]].to_dict(orient="records")
        expl = f"Found {len(local)} vehicles that have a delay of more than 30 minutes. Vehicles: {preview}."

    return truth, expl

def stmt_6(df: pd.DataFrame):
    """6. If a vehicle is a bus, then its average speed is greater than 55 kph."""

    needed = ["vehicle_type", "avg_speed_kph"]
    missing = set(needed) - set(df.columns)
    if missing:
        return False, f"Missing required columns: {missing}"

    local = df.copy()
    local["vehicle_type"] = pd.to_numeric(local["vehicle_type"], errors="coerce")
    local["avg_speed_kph"] = pd.to_numeric(local["avg_speed_kph"], errors="coerce")
    local = local.dropna(subset=needed)

    antecedent = local["vehicle_type"] == 2
    consequent = local["avg_speed_kph"] > 55

    viol = local[antecedent & ~(consequent)]

    truth = bool(viol.empty)

    if truth:
        expl = f"No violations found. Checked {len(local[antecedent])} applicable rows."
    else:
        preview = viol[needed].to_dict(orient="records")
        expl = f"Found {len(viol)} violating rows. Violating rows: {preview}."

    return truth, expl

def stmt_7(df: pd.DataFrame):
    """7. All vehicles that travel more than 200 km have a fuel usage of more than 40 liters."""

    needed = ["distance_km", "fuel_used_l"]
    missing = set(needed) - set(df.columns)
    if missing:
        return False, f"Missing required columns: {missing}"

    local = df.copy()
    local["distance_km"] = pd.to_numeric(local["distance_km"], errors="coerce")
    local["fuel_used_l"] = pd.to_numeric(local["fuel_used_l"], errors="coerce")
    local = local.dropna(subset=needed)

    antecedent = local["distance_km"] > 200
    consequent = local["fuel_used_l"] > 40

    viol = local[antecedent & ~(consequent)]

    truth = bool(viol.empty)

    if truth:
        expl = f"No violations found. Checked {len(local[antecedent])} applicable rows."
    else:
        preview = viol[needed].to_dict(orient="records")
        expl = f"Found {len(viol)} violating rows. Violating rows: {preview}."

    return truth, expl

def stmt_8(df: pd.DataFrame):
    """8. There exists at least one vehicle in the table that has a delay of exactly 17 minutes."""

    needed = ["delay_minutes"]
    missing = set(needed) - set(df.columns)
    if missing:
        return False, f"Missing required columns: {missing}"

    local = df.copy()
    local["delay_minutes"] = pd.to_numeric(local["delay_minutes"], errors="coerce")
    local = local.dropna(subset=needed)

    truth = bool(local["delay_minutes"] == 17).any()

    if truth:
        expl = f"There exists at least one vehicle with a delay of exactly 17 minutes."
    else:
        expl = f"No vehicles have a delay of exactly 17 minutes."

    return truth, expl

def stmt_9(df: pd.DataFrame):
    """9. For all vehicles with a weather condition of 'clear', their average speed is greater than 50 kph."""

    needed = ["weather", "avg_speed_kph"]
    missing = set(needed) - set(df.columns)
    if missing:
        return False, f"Missing required columns: {missing}"

    local = df.copy()
    local["weather"] = local["weather"].astype(str).str.strip().str.lower()
    local["avg_speed_kph"] = pd.to_numeric(local["avg_speed_kph"], errors="coerce")
    local = local.dropna(subset=needed)

    antecedent = local["weather"] == "clear"
    consequent = local["avg_speed_kph"] > 50

    viol = local[antecedent & ~(consequent)]

    truth = bool(viol.empty)

    if truth:
        expl = f"No violations found. Checked {len(local[antecedent])} applicable rows."
    else:
        preview = viol[needed].to_dict(orient="records")
        expl = f"Found {len(viol)} violating rows. Violating rows: {preview}."

    return truth, expl

def stmt_10(df: pd.DataFrame):
    """10. Most vehicles in the table travel a distance of more than 150 km."""

    needed = ["distance_km"]
    missing = set(needed) - set(df.columns)
    if missing:
        return False, f"Missing required columns: {missing}"

    local = df.copy()
    local["distance_km"] = pd.to_numeric(local["distance_km"], errors="coerce")
    local = local.dropna(subset=needed)

    truth = bool(local["distance_km"] > 150).all()

    if truth:
        expl = f"Most vehicles travel a distance of more than 150 km."
    else:
        preview = local[["distance_km"]].to_dict(orient="records")
        expl = f"Found {len(local)} vehicles that travel a distance of 150 km or less. Vehicles: {preview}."

    return truth, expl

def stmt_11(df: pd.DataFrame):
    """11. If a vehicle is a truck, then its fuel usage is greater than 30 liters."""

    needed = ["vehicle_type", "fuel_used_l"]
    missing = set(needed) - set(df.columns)
    if missing:
        return False, f"Missing required columns: {missing}"

    local = df.copy()
    local["vehicle_type"] = pd.to_numeric(local["vehicle_type"], errors="coerce")
    local["fuel_used_l"] = pd.to_numeric(local["fuel_used_l"], errors="coerce")
    local = local.dropna(subset=needed)

    antecedent = local["vehicle_type"] == 1
    consequent = local["fuel_used_l"] > 30

    viol = local[antecedent & ~(consequent)]

    truth = bool(viol.empty)

    if truth:
        expl = f"No violations found. Checked {len(local[antecedent])} applicable rows."
    else:
        preview = viol[needed].to_dict(orient="records")
        expl = f"Found {len(viol)} violating rows. Violating rows: {preview}."

    return truth, expl

def stmt_12(df: pd.DataFrame):
    """12. Every vehicle with a delay of less than 15 minutes has a weather condition of either 'clear' or 'cloudy'."""

    needed = ["delay_minutes", "weather"]
    missing = set(needed) - set(df.columns)
    if missing:
        return False, f"Missing required columns: {missing}"

    local = df.copy()
    local["delay_minutes"] = pd.to_numeric(local["delay_minutes"], errors="coerce")
    local["weather"] = local["weather"].astype(str).str.strip().str.lower()
    local = local.dropna(subset=needed)

    antecedent = local["delay_minutes"] < 15
    consequent = local["weather"].isin(["clear", "cloudy"])

    viol = local[antecedent & ~(consequent)]

    truth = bool(viol.empty)

    if truth:
        expl = f"No violations found. Checked {len(local[antecedent])} applicable rows."
    else:
        preview = viol[needed].to_dict(orient="records")
        expl = f"Found {len(viol)} violating rows. Violating rows: {preview}."

    return truth, expl

def stmt_13(df: pd.DataFrame):
    """13. For all vehicles with a distance traveled of more than 200 km, their delay is less than 25 minutes."""

    needed = ["distance_km", "delay_minutes"]
    missing = set(needed) - set(df.columns)
    if missing:
        return False, f"Missing required columns: {missing}"

    local = df.copy()
    local["distance_km"] = pd.to_numeric(local["distance_km"], errors="coerce")
    local["delay_minutes"] = pd.to_numeric(local["delay_minutes"], errors="coerce")
    local = local.dropna(subset=needed)

    antecedent = local["distance_km"] > 200
    consequent = local["delay_minutes"] < 25

    viol = local[antecedent & ~(consequent)]

    truth = bool(viol.empty)

    if truth:
        expl = f"No violations found. Checked {len(local[antecedent])} applicable rows."
    else:
        preview = viol[needed].to_dict(orient="records")
        expl = f"Found {len(viol)} violating rows. Violating rows: {preview}."

    return truth, expl

def stmt_14(df: pd.DataFrame):
    """14. There exists at least one vehicle in the table that has a weather condition of 'rain'."""

    needed = ["weather"]
    missing = set(needed) - set(df.columns)
    if missing:
        return False, f"Missing required columns: {missing}"

    local = df.copy()
    local["weather"] = local["weather"].astype(str).str.strip().str.lower()
    local = local.dropna(subset=needed)

    truth = bool(local["weather"].isin(["rain"]).any())

    if truth:
        expl = f"There exists at least one vehicle with a weather condition of 'rain'."
    else:
        expl = f"No vehicles have a weather condition of 'rain'."

    return truth, expl

def stmt_15(df: pd.DataFrame):
    """15. If a vehicle travels a distance of more than 250 km, then its delay is less than 20 minutes."""

    needed = ["distance_km", "delay_minutes"]
    missing = set(needed) - set(df.columns)
    if missing:
        return False, f"Missing required columns: {missing}"

    local = df.copy()
    local["distance_km"] = pd.to_numeric(local["distance_km"], errors="coerce")
    local["delay_minutes"] = pd.to_numeric(local["delay_minutes"], errors="coerce")
    local = local.dropna(subset=needed)

    antecedent = local["distance_km"] > 250
    consequent = local["delay_minutes"] < 20

    viol = local[antecedent & ~(consequent)]

    truth = bool(viol.empty)

    if truth:
        expl = f"No violations found. Checked {len(local[antecedent])} applicable rows."
    else:
        preview = viol[needed].to_dict(orient="records")
        expl = f"Found {len(viol)} violating rows. Violating rows: {preview}."

    return truth, expl

def stmt_16(df: pd.DataFrame):
    """16. All vehicles that travel a distance of more than 150 km have an average speed of more than 50 kph."""

    needed = ["distance_km", "avg_speed_kph"]
    missing = set(needed) - set(df.columns)
    if missing:
        return False, f"Missing required columns: {missing}"

    local = df.copy()
    local["distance_km"] = pd.to_numeric(local["distance_km"], errors="coerce")
    local["avg_speed_kph"] = pd.to_numeric(local["avg_speed_kph"], errors="coerce")
    local = local.dropna(subset=needed)

    antecedent = local["distance_km"] > 150
    consequent = local["avg_speed_kph"] > 50

    viol = local[antecedent & ~(consequent)]

    truth = bool(viol.empty)

    if truth:
        expl = f"No violations found. Checked {len(local[antecedent])} applicable rows."
    else:
        preview = viol[needed].to_dict(orient="records")
        expl = f"Found {len(viol)} violating rows. Violating rows: {preview}."

    return truth, expl

def stmt_17(df: pd.DataFrame):
    """17. There exists at least one vehicle in the table that has a delay of exactly 9 minutes."""

    needed = ["delay_minutes"]
    missing = set(needed) - set(df.columns)
    if missing:
        return False, f"Missing required columns: {missing}"

    local = df.copy()
    local["delay_minutes"] = pd.to_numeric(local["delay_minutes"], errors="coerce")
    local = local.dropna(subset=needed)

    truth = bool(local["delay_minutes"] == 9).any()

    if truth:
        expl = f"There exists at least one vehicle with a delay of exactly 9 minutes."
    else:
        expl = f"No vehicles have a delay of exactly 9 minutes."

    return truth, expl

def stmt_18(df: pd.DataFrame):
    """18. For all vehicles with a fuel usage of more than 40 liters, their distance traveled is more than 200 km."""

    needed = ["fuel_used_l", "distance_km"]
    missing = set(needed) - set(df.columns)
    if missing:
        return False, f"Missing required columns: {missing}"

    local = df.copy()
    local["fuel_used_l"] = pd.to_numeric(local["fuel_used_l"], errors="coerce")
    local["distance_km"] = pd.to_numeric(local["distance_km"], errors="coerce")
    local = local.dropna(subset=needed)

    antecedent = local["fuel_used_l"] > 40
    consequent = local["distance_km"] > 200

    viol = local[antecedent & ~(consequent)]

    truth = bool(viol.empty)

    if truth:
        expl = f"No violations found. Checked {len(local[antecedent])} applicable rows."
    else:
        preview = viol[needed].to_dict(orient="records")
        expl = f"Found {len(viol)} violating rows. Violating rows: {preview}."

    return truth, expl

def stmt_19(df: pd.DataFrame):
    """19. Most vehicles in the table have a delay of less than 25 minutes."""

    needed = ["delay_minutes"]
    missing = set(needed) - set(df.columns)
    if missing:
        return False, f"Missing required columns: {missing}"

    local = df.copy()
    local["delay_minutes"] = pd.to_numeric(local["delay_minutes"], errors="coerce")
    local = local.dropna(subset=needed)

    truth = bool(local["delay_minutes"] < 25).all()

    if truth:
        expl = f"Most vehicles have a delay of less than 25 minutes."
    else:
        preview = local[["delay_minutes"]].to_dict(orient="records")
        expl = f"Found {len(local)} vehicles that have a delay of 25 minutes or more. Vehicles: {preview}."

    return truth, expl

def stmt_20(df: pd.DataFrame):
    """20. If a vehicle is a van, then its average speed is greater than 55 kph."""

    needed = ["vehicle_type", "avg_speed_kph"]
    missing = set(needed) - set(df.columns)
    if missing:
        return False, f"Missing required columns: {missing}"

    local = df.copy()
    local["vehicle_type"] = pd.to_numeric(local["vehicle_type"], errors="coerce")
    local["avg_speed_kph"] = pd.to_numeric(local["avg_speed_kph"], errors="coerce")
    local = local.dropna(subset=needed)

    antecedent = local["vehicle_type"] == 3
    consequent = local["avg_speed_kph"] > 55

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

    # Do not check for a global expected column list.
    # Each statement function should define its own needed columns.
    # If a required column is missing, that statement should return False with an explanation.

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
    main("/content/drive/MyDrive/RA2026/July_Final_Setup_Results/GPT-3-Tables/table_23.csv")