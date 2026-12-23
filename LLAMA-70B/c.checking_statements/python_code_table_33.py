import pandas as pd

def print_result(statement_no: int, description: str, truth: bool, explanation: str):
    status = "TRUE" if truth else "FALSE"
    print(f"\nStatement {statement_no}: {status}")
    print(f"  - {description}")
    print(f"  - Explanation: {explanation}")

def stmt_1(df: pd.DataFrame):
    """1. All vehicles in the table have a distance traveled of over 90 km."""
    needed = ["distance_km"]
    missing = set(needed) - set(df.columns)
    if missing:
        return False, f"Missing required columns: {missing}"

    local = df.dropna(subset=needed).copy()
    local["distance_km"] = pd.to_numeric(local["distance_km"], errors="coerce")
    local = local.dropna(subset=["distance_km"])

    mask = (local["distance_km"] > 90)
    truth = bool(mask.all())

    if truth:
        expl = f"No violations found. Checked {len(local)} rows."
    else:
        preview = local[needed][~mask].to_dict(orient="records")
        expl = f"Found {len(local[~mask])} violating rows. Violating rows: {preview}."

    return truth, expl

def stmt_2(df: pd.DataFrame):
    """2. There exists at least one van in the table that traveled over 200 km."""
    needed = ["vehicle_type", "distance_km"]
    missing = set(needed) - set(df.columns)
    if missing:
        return False, f"Missing required columns: {missing}"

    local = df.dropna(subset=needed).copy()
    local["distance_km"] = pd.to_numeric(local["distance_km"], errors="coerce")
    local = local.dropna(subset=["distance_km"])

    vehicle_type_norm = local["vehicle_type"].astype(str).str.strip().str.lower()
    van = vehicle_type_norm.eq("van")
    mask = (local["distance_km"] > 200)
    truth = bool((van & mask).any())

    if truth:
        expl = f"Found at least one van that traveled over 200 km."
    else:
        expl = f"No van in the table traveled over 200 km."

    return truth, expl

def stmt_3(df: pd.DataFrame):
    """3. Most vehicles in the table have an average speed of over 50 kph."""
    needed = ["avg_speed_kph"]
    missing = set(needed) - set(df.columns)
    if missing:
        return False, f"Missing required columns: {missing}"

    local = df.dropna(subset=needed).copy()
    local["avg_speed_kph"] = pd.to_numeric(local["avg_speed_kph"], errors="coerce")
    local = local.dropna(subset=["avg_speed_kph"])

    mask = (local["avg_speed_kph"] > 50)
    truth = bool(mask.sum() > len(local) / 2)

    if truth:
        expl = f"Most vehicles have an average speed of over 50 kph."
    else:
        expl = f"Not most vehicles have an average speed of over 50 kph."

    return truth, expl

def stmt_4(df: pd.DataFrame):
    """4. If a vehicle is a truck, then its fuel used is over 10 liters."""
    needed = ["vehicle_type", "fuel_used_l"]
    missing = set(needed) - set(df.columns)
    if missing:
        return False, f"Missing required columns: {missing}"

    local = df.dropna(subset=needed).copy()
    local["fuel_used_l"] = pd.to_numeric(local["fuel_used_l"], errors="coerce")
    local = local.dropna(subset=["fuel_used_l"])

    vehicle_type_norm = local["vehicle_type"].astype(str).str.strip().str.lower()
    truck = vehicle_type_norm.eq("truck")
    consequent = local["fuel_used_l"] > 10
    viol = local[truck & ~(consequent)]

    truth = bool(viol.empty)

    if truth:
        expl = f"No violations found. Checked {len(local[truck])} trucks."
    else:
        preview = viol[needed].to_dict(orient="records")
        expl = f"Found {len(viol)} violating trucks. Violating trucks: {preview}."

    return truth, expl

def stmt_5(df: pd.DataFrame):
    """5. No vehicle in the table has a delay of over 30 minutes and clear weather."""
    needed = ["delay_minutes", "weather"]
    missing = set(needed) - set(df.columns)
    if missing:
        return False, f"Missing required columns: {missing}"

    local = df.dropna(subset=needed).copy()
    local["delay_minutes"] = pd.to_numeric(local["delay_minutes"], errors="coerce")
    local = local.dropna(subset=["delay_minutes"])

    weather_norm = local["weather"].astype(str).str.strip().str.lower()
    clear_weather = weather_norm.eq("clear")
    mask = (local["delay_minutes"] > 30) & clear_weather
    truth = bool(mask.sum() == 0)

    if truth:
        expl = f"No vehicle has a delay of over 30 minutes and clear weather."
    else:
        preview = local[needed][mask].to_dict(orient="records")
        expl = f"Found {len(local[mask])} vehicles with a delay of over 30 minutes and clear weather. Vehicles: {preview}."

    return truth, expl

def stmt_6(df: pd.DataFrame):
    """6. All buses in the table have a fuel used of over 7 liters."""
    needed = ["vehicle_type", "fuel_used_l"]
    missing = set(needed) - set(df.columns)
    if missing:
        return False, f"Missing required columns: {missing}"

    local = df.dropna(subset=needed).copy()
    local["fuel_used_l"] = pd.to_numeric(local["fuel_used_l"], errors="coerce")
    local = local.dropna(subset=["fuel_used_l"])

    vehicle_type_norm = local["vehicle_type"].astype(str).str.strip().str.lower()
    bus = vehicle_type_norm.eq("bus")
    mask = local["fuel_used_l"] > 7
    truth = bool(mask[bus].all())

    if truth:
        expl = f"All buses have a fuel used of over 7 liters."
    else:
        preview = local[needed][bus & ~mask].to_dict(orient="records")
        expl = f"Found {len(local[bus & ~mask])} buses with a fuel used of 7 liters or less. Buses: {preview}."

    return truth, expl

def stmt_7(df: pd.DataFrame):
    """7. There exists at least one vehicle in the table that traveled over 240 km and had a delay of over 20 minutes."""
    needed = ["distance_km", "delay_minutes"]
    missing = set(needed) - set(df.columns)
    if missing:
        return False, f"Missing required columns: {missing}"

    local = df.dropna(subset=needed).copy()
    local["distance_km"] = pd.to_numeric(local["distance_km"], errors="coerce")
    local["delay_minutes"] = pd.to_numeric(local["delay_minutes"], errors="coerce")
    local = local.dropna(subset=["distance_km", "delay_minutes"])

    mask = (local["distance_km"] > 240) & (local["delay_minutes"] > 20)
    truth = bool(mask.any())

    if truth:
        expl = f"Found at least one vehicle that traveled over 240 km and had a delay of over 20 minutes."
    else:
        expl = f"No vehicle in the table traveled over 240 km and had a delay of over 20 minutes."

    return truth, expl

def stmt_8(df: pd.DataFrame):
    """8. Most vehicles in the table have a delay of over 10 minutes."""
    needed = ["delay_minutes"]
    missing = set(needed) - set(df.columns)
    if missing:
        return False, f"Missing required columns: {missing}"

    local = df.dropna(subset=needed).copy()
    local["delay_minutes"] = pd.to_numeric(local["delay_minutes"], errors="coerce")
    local = local.dropna(subset=["delay_minutes"])

    mask = (local["delay_minutes"] > 10)
    truth = bool(mask.sum() > len(local) / 2)

    if truth:
        expl = f"Most vehicles have a delay of over 10 minutes."
    else:
        expl = f"Not most vehicles have a delay of over 10 minutes."

    return truth, expl

def stmt_9(df: pd.DataFrame):
    """9. If a vehicle is a van, then its average speed is less than 65 kph."""
    needed = ["vehicle_type", "avg_speed_kph"]
    missing = set(needed) - set(df.columns)
    if missing:
        return False, f"Missing required columns: {missing}"

    local = df.dropna(subset=needed).copy()
    local["avg_speed_kph"] = pd.to_numeric(local["avg_speed_kph"], errors="coerce")
    local = local.dropna(subset=["avg_speed_kph"])

    vehicle_type_norm = local["vehicle_type"].astype(str).str.strip().str.lower()
    van = vehicle_type_norm.eq("van")
    consequent = local["avg_speed_kph"] < 65
    viol = local[van & ~(consequent)]

    truth = bool(viol.empty)

    if truth:
        expl = f"No violations found. Checked {len(local[van])} vans."
    else:
        preview = viol[needed].to_dict(orient="records")
        expl = f"Found {len(viol)} violating vans. Violating vans: {preview}."

    return truth, expl

def stmt_10(df: pd.DataFrame):
    """10. All vehicles in the table with a distance traveled of over 200 km have a delay of over 15 minutes."""
    needed = ["distance_km", "delay_minutes"]
    missing = set(needed) - set(df.columns)
    if missing:
        return False, f"Missing required columns: {missing}"

    local = df.dropna(subset=needed).copy()
    local["distance_km"] = pd.to_numeric(local["distance_km"], errors="coerce")
    local["delay_minutes"] = pd.to_numeric(local["delay_minutes"], errors="coerce")
    local = local.dropna(subset=["distance_km", "delay_minutes"])

    antecedent = local["distance_km"] > 200
    consequent = local["delay_minutes"] > 15
    viol = local[antecedent & ~(consequent)]

    truth = bool(viol.empty)

    if truth:
        expl = f"No violations found. Checked {len(local[antecedent])} vehicles."
    else:
        preview = viol[needed].to_dict(orient="records")
        expl = f"Found {len(viol)} violating vehicles. Violating vehicles: {preview}."

    return truth, expl

def stmt_11(df: pd.DataFrame):
    """11. There exists at least one truck in the table that traveled over 220 km and had a delay of over 15 minutes."""
    needed = ["vehicle_type", "distance_km", "delay_minutes"]
    missing = set(needed) - set(df.columns)
    if missing:
        return False, f"Missing required columns: {missing}"

    local = df.dropna(subset=needed).copy()
    local["distance_km"] = pd.to_numeric(local["distance_km"], errors="coerce")
    local["delay_minutes"] = pd.to_numeric(local["delay_minutes"], errors="coerce")
    local = local.dropna(subset=["distance_km", "delay_minutes"])

    vehicle_type_norm = local["vehicle_type"].astype(str).str.strip().str.lower()
    truck = vehicle_type_norm.eq("truck")
    mask = (local["distance_km"] > 220) & (local["delay_minutes"] > 15)
    truth = bool((truck & mask).any())

    if truth:
        expl = f"Found at least one truck that traveled over 220 km and had a delay of over 15 minutes."
    else:
        expl = f"No truck in the table traveled over 220 km and had a delay of over 15 minutes."

    return truth, expl

def stmt_12(df: pd.DataFrame):
    """12. No vehicle in the table has a fuel used of over 40 liters and an average speed of over 60 kph."""
    needed = ["fuel_used_l", "avg_speed_kph"]
    missing = set(needed) - set(df.columns)
    if missing:
        return False, f"Missing required columns: {missing}"

    local = df.dropna(subset=needed).copy()
    local["fuel_used_l"] = pd.to_numeric(local["fuel_used_l"], errors="coerce")
    local["avg_speed_kph"] = pd.to_numeric(local["avg_speed_kph"], errors="coerce")
    local = local.dropna(subset=["fuel_used_l", "avg_speed_kph"])

    mask = (local["fuel_used_l"] > 40) & (local["avg_speed_kph"] > 60)
    truth = bool(mask.sum() == 0)

    if truth:
        expl = f"No vehicle has a fuel used of over 40 liters and an average speed of over 60 kph."
    else:
        preview = local[needed][mask].to_dict(orient="records")
        expl = f"Found {len(local[mask])} vehicles with a fuel used of over 40 liters and an average speed of over 60 kph. Vehicles: {preview}."

    return truth, expl

def stmt_13(df: pd.DataFrame):
    """13. Most vehicles in the table have a fuel used of over 5 liters."""
    needed = ["fuel_used_l"]
    missing = set(needed) - set(df.columns)
    if missing:
        return False, f"Missing required columns: {missing}"

    local = df.dropna(subset=needed).copy()
    local["fuel_used_l"] = pd.to_numeric(local["fuel_used_l"], errors="coerce")
    local = local.dropna(subset=["fuel_used_l"])

    mask = (local["fuel_used_l"] > 5)
    truth = bool(mask.sum() > len(local) / 2)

    if truth:
        expl = f"Most vehicles have a fuel used of over 5 liters."
    else:
        expl = f"Not most vehicles have a fuel used of over 5 liters."

    return truth, expl

def stmt_14(df: pd.DataFrame):
    """14. If a vehicle is a bus, then its distance traveled is over 100 km."""
    needed = ["vehicle_type", "distance_km"]
    missing = set(needed) - set(df.columns)
    if missing:
        return False, f"Missing required columns: {missing}"

    local = df.dropna(subset=needed).copy()
    local["distance_km"] = pd.to_numeric(local["distance_km"], errors="coerce")
    local = local.dropna(subset=["distance_km"])

    vehicle_type_norm = local["vehicle_type"].astype(str).str.strip().str.lower()
    bus = vehicle_type_norm.eq("bus")
    consequent = local["distance_km"] > 100
    viol = local[bus & ~(consequent)]

    truth = bool(viol.empty)

    if truth:
        expl = f"No violations found. Checked {len(local[bus])} buses."
    else:
        preview = viol[needed].to_dict(orient="records")
        expl = f"Found {len(viol)} violating buses. Violating buses: {preview}."

    return truth, expl

def stmt_15(df: pd.DataFrame):
    """15. All vehicles in the table with a delay of over 25 minutes have a fuel used of over 10 liters."""
    needed = ["delay_minutes", "fuel_used_l"]
    missing = set(needed) - set(df.columns)
    if missing:
        return False, f"Missing required columns: {missing}"

    local = df.dropna(subset=needed).copy()
    local["delay_minutes"] = pd.to_numeric(local["delay_minutes"], errors="coerce")
    local["fuel_used_l"] = pd.to_numeric(local["fuel_used_l"], errors="coerce")
    local = local.dropna(subset=["delay_minutes", "fuel_used_l"])

    antecedent = local["delay_minutes"] > 25
    consequent = local["fuel_used_l"] > 10
    viol = local[antecedent & ~(consequent)]

    truth = bool(viol.empty)

    if truth:
        expl = f"No violations found. Checked {len(local[antecedent])} vehicles."
    else:
        preview = viol[needed].to_dict(orient="records")
        expl = f"Found {len(viol)} violating vehicles. Violating vehicles: {preview}."

    return truth, expl

def stmt_16(df: pd.DataFrame):
    """16. There exists at least one vehicle in the table that traveled over 160 km and had a delay of over 20 minutes."""
    needed = ["distance_km", "delay_minutes"]
    missing = set(needed) - set(df.columns)
    if missing:
        return False, f"Missing required columns: {missing}"

    local = df.dropna(subset=needed).copy()
    local["distance_km"] = pd.to_numeric(local["distance_km"], errors="coerce")
    local["delay_minutes"] = pd.to_numeric(local["delay_minutes"], errors="coerce")
    local = local.dropna(subset=["distance_km", "delay_minutes"])

    mask = (local["distance_km"] > 160) & (local["delay_minutes"] > 20)
    truth = bool(mask.any())

    if truth:
        expl = f"Found at least one vehicle that traveled over 160 km and had a delay of over 20 minutes."
    else:
        expl = f"No vehicle in the table traveled over 160 km and had a delay of over 20 minutes."

    return truth, expl

def stmt_17(df: pd.DataFrame):
    """17. Most vehicles in the table have an average speed of over 55 kph."""
    needed = ["avg_speed_kph"]
    missing = set(needed) - set(df.columns)
    if missing:
        return False, f"Missing required columns: {missing}"

    local = df.dropna(subset=needed).copy()
    local["avg_speed_kph"] = pd.to_numeric(local["avg_speed_kph"], errors="coerce")
    local = local.dropna(subset=["avg_speed_kph"])

    mask = (local["avg_speed_kph"] > 55)
    truth = bool(mask.sum() > len(local) / 2)

    if truth:
        expl = f"Most vehicles have an average speed of over 55 kph."
    else:
        expl = f"Not most vehicles have an average speed of over 55 kph."

    return truth, expl

def stmt_18(df: pd.DataFrame):
    """18. If a vehicle is a truck, then its distance traveled is over 90 km."""
    needed = ["vehicle_type", "distance_km"]
    missing = set(needed) - set(df.columns)
    if missing:
        return False, f"Missing required columns: {missing}"

    local = df.dropna(subset=needed).copy()
    local["distance_km"] = pd.to_numeric(local["distance_km"], errors="coerce")
    local = local.dropna(subset=["distance_km"])

    vehicle_type_norm = local["vehicle_type"].astype(str).str.strip().str.lower()
    truck = vehicle_type_norm.eq("truck")
    consequent = local["distance_km"] > 90
    viol = local[truck & ~(consequent)]

    truth = bool(viol.empty)

    if truth:
        expl = f"No violations found. Checked {len(local[truck])} trucks."
    else:
        preview = viol[needed].to_dict(orient="records")
        expl = f"Found {len(viol)} violating trucks. Violating trucks: {preview}."

    return truth, expl

def stmt_19(df: pd.DataFrame):
    """19. No vehicle in the table has a fuel used of over 30 liters and an average speed of over 65 kph."""
    needed = ["fuel_used_l", "avg_speed_kph"]
    missing = set(needed) - set(df.columns)
    if missing:
        return False, f"Missing required columns: {missing}"

    local = df.dropna(subset=needed).copy()
    local["fuel_used_l"] = pd.to_numeric(local["fuel_used_l"], errors="coerce")
    local["avg_speed_kph"] = pd.to_numeric(local["avg_speed_kph"], errors="coerce")
    local = local.dropna(subset=["fuel_used_l", "avg_speed_kph"])

    mask = (local["fuel_used_l"] > 30) & (local["avg_speed_kph"] > 65)
    truth = bool(mask.sum() == 0)

    if truth:
        expl = f"No vehicle has a fuel used of over 30 liters and an average speed of over 65 kph."
    else:
        preview = local[needed][mask].to_dict(orient="records")
        expl = f"Found {len(local[mask])} vehicles with a fuel used of over 30 liters and an average speed of over 65 kph. Vehicles: {preview}."

    return truth, expl

def stmt_20(df: pd.DataFrame):
    """20. All vehicles in the table with a distance traveled of over 140 km have a delay of over 5 minutes."""
    needed = ["distance_km", "delay_minutes"]
    missing = set(needed) - set(df.columns)
    if missing:
        return False, f"Missing required columns: {missing}"

    local = df.dropna(subset=needed).copy()
    local["distance_km"] = pd.to_numeric(local["distance_km"], errors="coerce")
    local["delay_minutes"] = pd.to_numeric(local["delay_minutes"], errors="coerce")
    local = local.dropna(subset=["distance_km", "delay_minutes"])

    antecedent = local["distance_km"] > 140
    consequent = local["delay_minutes"] > 5
    viol = local[antecedent & ~(consequent)]

    truth = bool(viol.empty)

    if truth:
        expl = f"No violations found. Checked {len(local[antecedent])} vehicles."
    else:
        preview = viol[needed].to_dict(orient="records")
        expl = f"Found {len(viol)} violating vehicles. Violating vehicles: {preview}."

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
    main("./GPT-3-Tables/table_33.csv")