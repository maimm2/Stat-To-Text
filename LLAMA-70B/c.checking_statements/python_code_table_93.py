import pandas as pd

def print_result(statement_no: int, description: str, truth: bool, explanation: str):
    status = "TRUE" if truth else "FALSE"
    print(f"\nStatement {statement_no}: {status}")
    print(f"  - {description}")
    print(f"  - Explanation: {explanation}")

def stmt_1(df: pd.DataFrame):
    """1. All vehicles in the data have a distance traveled of less than 250 km."""
    needed = ["distance_km"]
    missing = set(needed) - set(df.columns)
    if missing:
        return False, f"Missing required columns: {missing}"

    local = df.dropna(subset=needed).copy()
    local["distance_km"] = pd.to_numeric(local["distance_km"], errors="coerce")
    local = local.dropna(subset=["distance_km"])

    mask = (local["distance_km"] < 250)
    truth = bool(mask.all())

    if truth:
        expl = f"No violations found. Checked {len(local)} rows."
    else:
        preview = local[~mask][needed].to_dict(orient="records")
        expl = f"Found {len(local[~mask])} violating rows. Violating rows: {preview}."

    return truth, expl

def stmt_2(df: pd.DataFrame):
    """2. There exists at least one bus that traveled more than 200 km."""
    needed = ["vehicle_type", "distance_km"]
    missing = set(needed) - set(df.columns)
    if missing:
        return False, f"Missing required columns: {missing}"

    local = df.dropna(subset=needed).copy()
    local["distance_km"] = pd.to_numeric(local["distance_km"], errors="coerce")
    local = local.dropna(subset=["distance_km"])

    vehicle_type_norm = local["vehicle_type"].astype(str).str.strip().str.lower()
    bus = vehicle_type_norm.eq("bus")
    mask = (local["distance_km"] > 200)
    truth = bool((bus & mask).any())

    if truth:
        expl = f"Found at least one bus that traveled more than 200 km."
    else:
        expl = f"No bus traveled more than 200 km."

    return truth, expl

def stmt_3(df: pd.DataFrame):
    """3. Most vehicles in the data have an average speed of between 50-60 kph."""
    needed = ["avg_speed_kph"]
    missing = set(needed) - set(df.columns)
    if missing:
        return False, f"Missing required columns: {missing}"

    local = df.dropna(subset=needed).copy()
    local["avg_speed_kph"] = pd.to_numeric(local["avg_speed_kph"], errors="coerce")
    local = local.dropna(subset=["avg_speed_kph"])

    mask = (local["avg_speed_kph"].between(50, 60, inclusive="both"))
    truth = bool(mask.sum() > len(local) / 2)

    if truth:
        expl = f"Most vehicles have an average speed of between 50-60 kph."
    else:
        expl = f"Not most vehicles have an average speed of between 50-60 kph."

    return truth, expl

def stmt_4(df: pd.DataFrame):
    """4. If a vehicle is a truck, then its fuel used is less than 40 liters."""
    needed = ["vehicle_type", "fuel_used_l"]
    missing = set(needed) - set(df.columns)
    if missing:
        return False, f"Missing required columns: {missing}"

    local = df.dropna(subset=needed).copy()
    local["fuel_used_l"] = pd.to_numeric(local["fuel_used_l"], errors="coerce")
    local = local.dropna(subset=["fuel_used_l"])

    vehicle_type_norm = local["vehicle_type"].astype(str).str.strip().str.lower()
    truck = vehicle_type_norm.eq("truck")
    consequent = (local["fuel_used_l"] < 40)

    viol = local[truck & ~(consequent)]

    truth = bool(viol.empty)

    if truth:
        expl = f"No violations found. Checked {len(local[truck])} trucks."
    else:
        preview = viol[needed].to_dict(orient="records")
        expl = f"Found {len(viol)} violating trucks. Violating trucks: {preview}."

    return truth, expl

def stmt_5(df: pd.DataFrame):
    """5. No vehicle in the data has a delay of more than 30 minutes."""
    needed = ["delay_minutes"]
    missing = set(needed) - set(df.columns)
    if missing:
        return False, f"Missing required columns: {missing}"

    local = df.dropna(subset=needed).copy()
    local["delay_minutes"] = pd.to_numeric(local["delay_minutes"], errors="coerce")
    local = local.dropna(subset=["delay_minutes"])

    mask = (local["delay_minutes"] > 30)
    truth = bool(~mask.any())

    if truth:
        expl = f"No vehicle has a delay of more than 30 minutes."
    else:
        preview = local[mask][needed].to_dict(orient="records")
        expl = f"Found {len(local[mask])} vehicles with a delay of more than 30 minutes. Vehicles: {preview}."

    return truth, expl

def stmt_6(df: pd.DataFrame):
    """6. All vehicles that traveled in windy weather have a distance of less than 240 km."""
    needed = ["weather", "distance_km"]
    missing = set(needed) - set(df.columns)
    if missing:
        return False, f"Missing required columns: {missing}"

    local = df.dropna(subset=needed).copy()
    local["distance_km"] = pd.to_numeric(local["distance_km"], errors="coerce")
    local = local.dropna(subset=["distance_km"])

    weather_norm = local["weather"].astype(str).str.strip().str.lower()
    windy = weather_norm.eq("windy")
    consequent = (local["distance_km"] < 240)

    viol = local[windy & ~(consequent)]

    truth = bool(viol.empty)

    if truth:
        expl = f"No violations found. Checked {len(local[windy])} vehicles that traveled in windy weather."
    else:
        preview = viol[needed].to_dict(orient="records")
        expl = f"Found {len(viol)} violating vehicles. Violating vehicles: {preview}."

    return truth, expl

def stmt_7(df: pd.DataFrame):
    """7. There exists at least one van that traveled more than 120 km."""
    needed = ["vehicle_type", "distance_km"]
    missing = set(needed) - set(df.columns)
    if missing:
        return False, f"Missing required columns: {missing}"

    local = df.dropna(subset=needed).copy()
    local["distance_km"] = pd.to_numeric(local["distance_km"], errors="coerce")
    local = local.dropna(subset=["distance_km"])

    vehicle_type_norm = local["vehicle_type"].astype(str).str.strip().str.lower()
    van = vehicle_type_norm.eq("van")
    mask = (local["distance_km"] > 120)
    truth = bool((van & mask).any())

    if truth:
        expl = f"Found at least one van that traveled more than 120 km."
    else:
        expl = f"No van traveled more than 120 km."

    return truth, expl

def stmt_8(df: pd.DataFrame):
    """8. Most buses in the data have a fuel used of more than 30 liters."""
    needed = ["vehicle_type", "fuel_used_l"]
    missing = set(needed) - set(df.columns)
    if missing:
        return False, f"Missing required columns: {missing}"

    local = df.dropna(subset=needed).copy()
    local["fuel_used_l"] = pd.to_numeric(local["fuel_used_l"], errors="coerce")
    local = local.dropna(subset=["fuel_used_l"])

    vehicle_type_norm = local["vehicle_type"].astype(str).str.strip().str.lower()
    bus = vehicle_type_norm.eq("bus")
    mask = (local["fuel_used_l"] > 30)
    truth = bool(mask[bus].sum() > len(local[bus]) / 2)

    if truth:
        expl = f"Most buses have a fuel used of more than 30 liters."
    else:
        expl = f"Not most buses have a fuel used of more than 30 liters."

    return truth, expl

def stmt_9(df: pd.DataFrame):
    """9. If a vehicle is a bus, then its average speed is greater than 50 kph."""
    needed = ["vehicle_type", "avg_speed_kph"]
    missing = set(needed) - set(df.columns)
    if missing:
        return False, f"Missing required columns: {missing}"

    local = df.dropna(subset=needed).copy()
    local["avg_speed_kph"] = pd.to_numeric(local["avg_speed_kph"], errors="coerce")
    local = local.dropna(subset=["avg_speed_kph"])

    vehicle_type_norm = local["vehicle_type"].astype(str).str.strip().str.lower()
    bus = vehicle_type_norm.eq("bus")
    consequent = (local["avg_speed_kph"] > 50)

    viol = local[bus & ~(consequent)]

    truth = bool(viol.empty)

    if truth:
        expl = f"No violations found. Checked {len(local[bus])} buses."
    else:
        preview = viol[needed].to_dict(orient="records")
        expl = f"Found {len(viol)} violating buses. Violating buses: {preview}."

    return truth, expl

def stmt_10(df: pd.DataFrame):
    """10. All vehicles that used more than 40 liters of fuel have a distance of less than 200 km."""
    needed = ["fuel_used_l", "distance_km"]
    missing = set(needed) - set(df.columns)
    if missing:
        return False, f"Missing required columns: {missing}"

    local = df.dropna(subset=needed).copy()
    local["fuel_used_l"] = pd.to_numeric(local["fuel_used_l"], errors="coerce")
    local["distance_km"] = pd.to_numeric(local["distance_km"], errors="coerce")
    local = local.dropna(subset=["fuel_used_l", "distance_km"])

    antecedent = (local["fuel_used_l"] > 40)
    consequent = (local["distance_km"] < 200)

    viol = local[antecedent & ~(consequent)]

    truth = bool(viol.empty)

    if truth:
        expl = f"No violations found. Checked {len(local[antecedent])} vehicles that used more than 40 liters of fuel."
    else:
        preview = viol[needed].to_dict(orient="records")
        expl = f"Found {len(viol)} violating vehicles. Violating vehicles: {preview}."

    return truth, expl

def stmt_11(df: pd.DataFrame):
    """11. There exists at least one truck that traveled more than 170 km."""
    needed = ["vehicle_type", "distance_km"]
    missing = set(needed) - set(df.columns)
    if missing:
        return False, f"Missing required columns: {missing}"

    local = df.dropna(subset=needed).copy()
    local["distance_km"] = pd.to_numeric(local["distance_km"], errors="coerce")
    local = local.dropna(subset=["distance_km"])

    vehicle_type_norm = local["vehicle_type"].astype(str).str.strip().str.lower()
    truck = vehicle_type_norm.eq("truck")
    mask = (local["distance_km"] > 170)
    truth = bool((truck & mask).any())

    if truth:
        expl = f"Found at least one truck that traveled more than 170 km."
    else:
        expl = f"No truck traveled more than 170 km."

    return truth, expl

def stmt_12(df: pd.DataFrame):
    """12. Most vehicles in the data have a delay of less than 20 minutes."""
    needed = ["delay_minutes"]
    missing = set(needed) - set(df.columns)
    if missing:
        return False, f"Missing required columns: {missing}"

    local = df.dropna(subset=needed).copy()
    local["delay_minutes"] = pd.to_numeric(local["delay_minutes"], errors="coerce")
    local = local.dropna(subset=["delay_minutes"])

    mask = (local["delay_minutes"] < 20)
    truth = bool(mask.sum() > len(local) / 2)

    if truth:
        expl = f"Most vehicles have a delay of less than 20 minutes."
    else:
        expl = f"Not most vehicles have a delay of less than 20 minutes."

    return truth, expl

def stmt_13(df: pd.DataFrame):
    """13. If a vehicle is a van, then its average speed is less than 65 kph."""
    needed = ["vehicle_type", "avg_speed_kph"]
    missing = set(needed) - set(df.columns)
    if missing:
        return False, f"Missing required columns: {missing}"

    local = df.dropna(subset=needed).copy()
    local["avg_speed_kph"] = pd.to_numeric(local["avg_speed_kph"], errors="coerce")
    local = local.dropna(subset=["avg_speed_kph"])

    vehicle_type_norm = local["vehicle_type"].astype(str).str.strip().str.lower()
    van = vehicle_type_norm.eq("van")
    consequent = (local["avg_speed_kph"] < 65)

    viol = local[van & ~(consequent)]

    truth = bool(viol.empty)

    if truth:
        expl = f"No violations found. Checked {len(local[van])} vans."
    else:
        preview = viol[needed].to_dict(orient="records")
        expl = f"Found {len(viol)} violating vans. Violating vans: {preview}."

    return truth, expl

def stmt_14(df: pd.DataFrame):
    """14. No vehicle in the data has a fuel used of more than 50 liters."""
    needed = ["fuel_used_l"]
    missing = set(needed) - set(df.columns)
    if missing:
        return False, f"Missing required columns: {missing}"

    local = df.dropna(subset=needed).copy()
    local["fuel_used_l"] = pd.to_numeric(local["fuel_used_l"], errors="coerce")
    local = local.dropna(subset=["fuel_used_l"])

    mask = (local["fuel_used_l"] > 50)
    truth = bool(~mask.any())

    if truth:
        expl = f"No vehicle has a fuel used of more than 50 liters."
    else:
        preview = local[mask][needed].to_dict(orient="records")
        expl = f"Found {len(local[mask])} vehicles with a fuel used of more than 50 liters. Vehicles: {preview}."

    return truth, expl

def stmt_15(df: pd.DataFrame):
    """15. All vehicles that traveled in clear weather have a distance of less than 210 km."""
    needed = ["weather", "distance_km"]
    missing = set(needed) - set(df.columns)
    if missing:
        return False, f"Missing required columns: {missing}"

    local = df.dropna(subset=needed).copy()
    local["distance_km"] = pd.to_numeric(local["distance_km"], errors="coerce")
    local = local.dropna(subset=["distance_km"])

    weather_norm = local["weather"].astype(str).str.strip().str.lower()
    clear = weather_norm.eq("clear")
    consequent = (local["distance_km"] < 210)

    viol = local[clear & ~(consequent)]

    truth = bool(viol.empty)

    if truth:
        expl = f"No violations found. Checked {len(local[clear])} vehicles that traveled in clear weather."
    else:
        preview = viol[needed].to_dict(orient="records")
        expl = f"Found {len(viol)} violating vehicles. Violating vehicles: {preview}."

    return truth, expl

def stmt_16(df: pd.DataFrame):
    """16. There exists at least one bus that traveled more than 180 km."""
    needed = ["vehicle_type", "distance_km"]
    missing = set(needed) - set(df.columns)
    if missing:
        return False, f"Missing required columns: {missing}"

    local = df.dropna(subset=needed).copy()
    local["distance_km"] = pd.to_numeric(local["distance_km"], errors="coerce")
    local = local.dropna(subset=["distance_km"])

    vehicle_type_norm = local["vehicle_type"].astype(str).str.strip().str.lower()
    bus = vehicle_type_norm.eq("bus")
    mask = (local["distance_km"] > 180)
    truth = bool((bus & mask).any())

    if truth:
        expl = f"Found at least one bus that traveled more than 180 km."
    else:
        expl = f"No bus traveled more than 180 km."

    return truth, expl

def stmt_17(df: pd.DataFrame):
    """17. Most vehicles in the data have an average speed of less than 60 kph."""
    needed = ["avg_speed_kph"]
    missing = set(needed) - set(df.columns)
    if missing:
        return False, f"Missing required columns: {missing}"

    local = df.dropna(subset=needed).copy()
    local["avg_speed_kph"] = pd.to_numeric(local["avg_speed_kph"], errors="coerce")
    local = local.dropna(subset=["avg_speed_kph"])

    mask = (local["avg_speed_kph"] < 60)
    truth = bool(mask.sum() > len(local) / 2)

    if truth:
        expl = f"Most vehicles have an average speed of less than 60 kph."
    else:
        expl = f"Not most vehicles have an average speed of less than 60 kph."

    return truth, expl

def stmt_18(df: pd.DataFrame):
    """18. If a vehicle is a truck, then its delay is greater than 10 minutes."""
    needed = ["vehicle_type", "delay_minutes"]
    missing = set(needed) - set(df.columns)
    if missing:
        return False, f"Missing required columns: {missing}"

    local = df.dropna(subset=needed).copy()
    local["delay_minutes"] = pd.to_numeric(local["delay_minutes"], errors="coerce")
    local = local.dropna(subset=["delay_minutes"])

    vehicle_type_norm = local["vehicle_type"].astype(str).str.strip().str.lower()
    truck = vehicle_type_norm.eq("truck")
    consequent = (local["delay_minutes"] > 10)

    viol = local[truck & ~(consequent)]

    truth = bool(viol.empty)

    if truth:
        expl = f"No violations found. Checked {len(local[truck])} trucks."
    else:
        preview = viol[needed].to_dict(orient="records")
        expl = f"Found {len(viol)} violating trucks. Violating trucks: {preview}."

    return truth, expl

def stmt_19(df: pd.DataFrame):
    """19. All vehicles that used less than 20 liters of fuel have a distance of less than 240 km."""
    needed = ["fuel_used_l", "distance_km"]
    missing = set(needed) - set(df.columns)
    if missing:
        return False, f"Missing required columns: {missing}"

    local = df.dropna(subset=needed).copy()
    local["fuel_used_l"] = pd.to_numeric(local["fuel_used_l"], errors="coerce")
    local["distance_km"] = pd.to_numeric(local["distance_km"], errors="coerce")
    local = local.dropna(subset=["fuel_used_l", "distance_km"])

    antecedent = (local["fuel_used_l"] < 20)
    consequent = (local["distance_km"] < 240)

    viol = local[antecedent & ~(consequent)]

    truth = bool(viol.empty)

    if truth:
        expl = f"No violations found. Checked {len(local[antecedent])} vehicles that used less than 20 liters of fuel."
    else:
        preview = viol[needed].to_dict(orient="records")
        expl = f"Found {len(viol)} violating vehicles. Violating vehicles: {preview}."

    return truth, expl

def stmt_20(df: pd.DataFrame):
    """20. There exists at least one vehicle that traveled more than 230 km in rainy weather."""
    needed = ["weather", "distance_km"]
    missing = set(needed) - set(df.columns)
    if missing:
        return False, f"Missing required columns: {missing}"

    local = df.dropna(subset=needed).copy()
    local["distance_km"] = pd.to_numeric(local["distance_km"], errors="coerce")
    local = local.dropna(subset=["distance_km"])

    weather_norm = local["weather"].astype(str).str.strip().str.lower()
    rainy = weather_norm.eq("rainy")
    mask = (local["distance_km"] > 230)
    truth = bool((rainy & mask).any())

    if truth:
        expl = f"Found at least one vehicle that traveled more than 230 km in rainy weather."
    else:
        expl = f"No vehicle traveled more than 230 km in rainy weather."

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
    main("./GPT-3-Tables/table_93.csv")