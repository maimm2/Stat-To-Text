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
    """2. There exists at least one van that traveled more than 90 km."""
    needed = ["vehicle_type", "distance_km"]
    missing = set(needed) - set(df.columns)
    if missing:
        return False, f"Missing required columns: {missing}"

    local = df.dropna(subset=needed).copy()
    local["distance_km"] = pd.to_numeric(local["distance_km"], errors="coerce")
    local = local.dropna(subset=["distance_km"])

    vehicle_type_norm = local["vehicle_type"].astype(str).str.strip().str.lower()
    van = vehicle_type_norm.eq("van")
    mask = (local["distance_km"] > 90)
    truth = bool((van & mask).any())

    if truth:
        expl = f"Found at least one van that traveled more than 90 km."
    else:
        expl = f"No van traveled more than 90 km."

    return truth, expl

def stmt_3(df: pd.DataFrame):
    """3. Most vehicles in the data have an average speed of less than 60 kph."""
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

def stmt_4(df: pd.DataFrame):
    """4. If a vehicle is a truck, then its average speed is less than 65 kph."""
    needed = ["vehicle_type", "avg_speed_kph"]
    missing = set(needed) - set(df.columns)
    if missing:
        return False, f"Missing required columns: {missing}"

    local = df.dropna(subset=needed).copy()
    local["avg_speed_kph"] = pd.to_numeric(local["avg_speed_kph"], errors="coerce")
    local = local.dropna(subset=["avg_speed_kph"])

    vehicle_type_norm = local["vehicle_type"].astype(str).str.strip().str.lower()
    truck = vehicle_type_norm.eq("truck")
    consequent = (local["avg_speed_kph"] < 65)
    viol = local[truck & ~(consequent)]

    truth = bool(viol.empty)

    if truth:
        expl = f"No violations found. Checked {len(local[truck])} trucks."
    else:
        preview = viol[needed].to_dict(orient="records")
        expl = f"Found {len(viol)} violating trucks. Violating trucks: {preview}."

    return truth, expl

def stmt_5(df: pd.DataFrame):
    """5. All vehicles that traveled in clear weather have an average speed of less than 65 kph."""
    needed = ["weather", "avg_speed_kph"]
    missing = set(needed) - set(df.columns)
    if missing:
        return False, f"Missing required columns: {missing}"

    local = df.dropna(subset=needed).copy()
    local["avg_speed_kph"] = pd.to_numeric(local["avg_speed_kph"], errors="coerce")
    local = local.dropna(subset=["avg_speed_kph"])

    weather_norm = local["weather"].astype(str).str.strip().str.lower()
    clear_weather = weather_norm.eq("clear")
    mask = (local["avg_speed_kph"] < 65)
    truth = bool(mask[clear_weather].all())

    if truth:
        expl = f"All vehicles in clear weather have an average speed of less than 65 kph."
    else:
        preview = local[clear_weather & ~mask][needed].to_dict(orient="records")
        expl = f"Found {len(local[clear_weather & ~mask])} violating vehicles. Violating vehicles: {preview}."

    return truth, expl

def stmt_6(df: pd.DataFrame):
    """6. There exists at least one bus that used less than 15 liters of fuel."""
    needed = ["vehicle_type", "fuel_used_l"]
    missing = set(needed) - set(df.columns)
    if missing:
        return False, f"Missing required columns: {missing}"

    local = df.dropna(subset=needed).copy()
    local["fuel_used_l"] = pd.to_numeric(local["fuel_used_l"], errors="coerce")
    local = local.dropna(subset=["fuel_used_l"])

    vehicle_type_norm = local["vehicle_type"].astype(str).str.strip().str.lower()
    bus = vehicle_type_norm.eq("bus")
    mask = (local["fuel_used_l"] < 15)
    truth = bool((bus & mask).any())

    if truth:
        expl = f"Found at least one bus that used less than 15 liters of fuel."
    else:
        expl = f"No bus used less than 15 liters of fuel."

    return truth, expl

def stmt_7(df: pd.DataFrame):
    """7. No vehicle in the data has a delay of more than 30 minutes."""
    needed = ["delay_minutes"]
    missing = set(needed) - set(df.columns)
    if missing:
        return False, f"Missing required columns: {missing}"

    local = df.dropna(subset=needed).copy()
    local["delay_minutes"] = pd.to_numeric(local["delay_minutes"], errors="coerce")
    local = local.dropna(subset=["delay_minutes"])

    mask = (local["delay_minutes"] > 30)
    truth = bool(mask.empty)

    if truth:
        expl = f"No vehicle has a delay of more than 30 minutes."
    else:
        preview = local[mask][needed].to_dict(orient="records")
        expl = f"Found {len(local[mask])} violating vehicles. Violating vehicles: {preview}."

    return truth, expl

def stmt_8(df: pd.DataFrame):
    """8. Most vehicles in the data have a fuel usage of less than 30 liters."""
    needed = ["fuel_used_l"]
    missing = set(needed) - set(df.columns)
    if missing:
        return False, f"Missing required columns: {missing}"

    local = df.dropna(subset=needed).copy()
    local["fuel_used_l"] = pd.to_numeric(local["fuel_used_l"], errors="coerce")
    local = local.dropna(subset=["fuel_used_l"])

    mask = (local["fuel_used_l"] < 30)
    truth = bool(mask.sum() > len(local) / 2)

    if truth:
        expl = f"Most vehicles have a fuel usage of less than 30 liters."
    else:
        expl = f"Not most vehicles have a fuel usage of less than 30 liters."

    return truth, expl

def stmt_9(df: pd.DataFrame):
    """9. If a vehicle is a van, then its fuel usage is greater than 20 liters."""
    needed = ["vehicle_type", "fuel_used_l"]
    missing = set(needed) - set(df.columns)
    if missing:
        return False, f"Missing required columns: {missing}"

    local = df.dropna(subset=needed).copy()
    local["fuel_used_l"] = pd.to_numeric(local["fuel_used_l"], errors="coerce")
    local = local.dropna(subset=["fuel_used_l"])

    vehicle_type_norm = local["vehicle_type"].astype(str).str.strip().str.lower()
    van = vehicle_type_norm.eq("van")
    consequent = (local["fuel_used_l"] > 20)
    viol = local[van & ~(consequent)]

    truth = bool(viol.empty)

    if truth:
        expl = f"No violations found. Checked {len(local[van])} vans."
    else:
        preview = viol[needed].to_dict(orient="records")
        expl = f"Found {len(viol)} violating vans. Violating vans: {preview}."

    return truth, expl

def stmt_10(df: pd.DataFrame):
    """10. All vehicles that traveled in windy weather have a delay of more than 15 minutes."""
    needed = ["weather", "delay_minutes"]
    missing = set(needed) - set(df.columns)
    if missing:
        return False, f"Missing required columns: {missing}"

    local = df.dropna(subset=needed).copy()
    local["delay_minutes"] = pd.to_numeric(local["delay_minutes"], errors="coerce")
    local = local.dropna(subset=["delay_minutes"])

    weather_norm = local["weather"].astype(str).str.strip().str.lower()
    windy_weather = weather_norm.eq("windy")
    mask = (local["delay_minutes"] > 15)
    truth = bool(mask[windy_weather].all())

    if truth:
        expl = f"All vehicles in windy weather have a delay of more than 15 minutes."
    else:
        preview = local[windy_weather & ~mask][needed].to_dict(orient="records")
        expl = f"Found {len(local[windy_weather & ~mask])} violating vehicles. Violating vehicles: {preview}."

    return truth, expl

def stmt_11(df: pd.DataFrame):
    """11. There exists at least one truck that traveled more than 160 km."""
    needed = ["vehicle_type", "distance_km"]
    missing = set(needed) - set(df.columns)
    if missing:
        return False, f"Missing required columns: {missing}"

    local = df.dropna(subset=needed).copy()
    local["distance_km"] = pd.to_numeric(local["distance_km"], errors="coerce")
    local = local.dropna(subset=["distance_km"])

    vehicle_type_norm = local["vehicle_type"].astype(str).str.strip().str.lower()
    truck = vehicle_type_norm.eq("truck")
    mask = (local["distance_km"] > 160)
    truth = bool((truck & mask).any())

    if truth:
        expl = f"Found at least one truck that traveled more than 160 km."
    else:
        expl = f"No truck traveled more than 160 km."

    return truth, expl

def stmt_12(df: pd.DataFrame):
    """12. Most vehicles in the data have an average speed of more than 45 kph."""
    needed = ["avg_speed_kph"]
    missing = set(needed) - set(df.columns)
    if missing:
        return False, f"Missing required columns: {missing}"

    local = df.dropna(subset=needed).copy()
    local["avg_speed_kph"] = pd.to_numeric(local["avg_speed_kph"], errors="coerce")
    local = local.dropna(subset=["avg_speed_kph"])

    mask = (local["avg_speed_kph"] > 45)
    truth = bool(mask.sum() > len(local) / 2)

    if truth:
        expl = f"Most vehicles have an average speed of more than 45 kph."
    else:
        expl = f"Not most vehicles have an average speed of more than 45 kph."

    return truth, expl

def stmt_13(df: pd.DataFrame):
    """13. If a vehicle is a bus, then its distance traveled is less than 150 km."""
    needed = ["vehicle_type", "distance_km"]
    missing = set(needed) - set(df.columns)
    if missing:
        return False, f"Missing required columns: {missing}"

    local = df.dropna(subset=needed).copy()
    local["distance_km"] = pd.to_numeric(local["distance_km"], errors="coerce")
    local = local.dropna(subset=["distance_km"])

    vehicle_type_norm = local["vehicle_type"].astype(str).str.strip().str.lower()
    bus = vehicle_type_norm.eq("bus")
    consequent = (local["distance_km"] < 150)
    viol = local[bus & ~(consequent)]

    truth = bool(viol.empty)

    if truth:
        expl = f"No violations found. Checked {len(local[bus])} buses."
    else:
        preview = viol[needed].to_dict(orient="records")
        expl = f"Found {len(viol)} violating buses. Violating buses: {preview}."

    return truth, expl

def stmt_14(df: pd.DataFrame):
    """14. All vehicles that used more than 35 liters of fuel have an average speed of less than 60 kph."""
    needed = ["fuel_used_l", "avg_speed_kph"]
    missing = set(needed) - set(df.columns)
    if missing:
        return False, f"Missing required columns: {missing}"

    local = df.dropna(subset=needed).copy()
    local["fuel_used_l"] = pd.to_numeric(local["fuel_used_l"], errors="coerce")
    local["avg_speed_kph"] = pd.to_numeric(local["avg_speed_kph"], errors="coerce")
    local = local.dropna(subset=["fuel_used_l", "avg_speed_kph"])

    mask = (local["fuel_used_l"] > 35)
    mask2 = (local["avg_speed_kph"] < 60)
    truth = bool(mask2[mask].all())

    if truth:
        expl = f"All vehicles that used more than 35 liters of fuel have an average speed of less than 60 kph."
    else:
        preview = local[mask & ~mask2][needed].to_dict(orient="records")
        expl = f"Found {len(local[mask & ~mask2])} violating vehicles. Violating vehicles: {preview}."

    return truth, expl

def stmt_15(df: pd.DataFrame):
    """15. There exists at least one van that had a delay of less than 10 minutes."""
    needed = ["vehicle_type", "delay_minutes"]
    missing = set(needed) - set(df.columns)
    if missing:
        return False, f"Missing required columns: {missing}"

    local = df.dropna(subset=needed).copy()
    local["delay_minutes"] = pd.to_numeric(local["delay_minutes"], errors="coerce")
    local = local.dropna(subset=["delay_minutes"])

    vehicle_type_norm = local["vehicle_type"].astype(str).str.strip().str.lower()
    van = vehicle_type_norm.eq("van")
    mask = (local["delay_minutes"] < 10)
    truth = bool((van & mask).any())

    if truth:
        expl = f"Found at least one van that had a delay of less than 10 minutes."
    else:
        expl = f"No van had a delay of less than 10 minutes."

    return truth, expl

def stmt_16(df: pd.DataFrame):
    """16. No vehicle in the data has an average speed of more than 70 kph."""
    needed = ["avg_speed_kph"]
    missing = set(needed) - set(df.columns)
    if missing:
        return False, f"Missing required columns: {missing}"

    local = df.dropna(subset=needed).copy()
    local["avg_speed_kph"] = pd.to_numeric(local["avg_speed_kph"], errors="coerce")
    local = local.dropna(subset=["avg_speed_kph"])

    mask = (local["avg_speed_kph"] > 70)
    truth = bool(mask.empty)

    if truth:
        expl = f"No vehicle has an average speed of more than 70 kph."
    else:
        preview = local[mask][needed].to_dict(orient="records")
        expl = f"Found {len(local[mask])} violating vehicles. Violating vehicles: {preview}."

    return truth, expl

def stmt_17(df: pd.DataFrame):
    """17. Most vehicles in the data have a delay of more than 10 minutes."""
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
        expl = f"Most vehicles have a delay of more than 10 minutes."
    else:
        expl = f"Not most vehicles have a delay of more than 10 minutes."

    return truth, expl

def stmt_18(df: pd.DataFrame):
    """18. If a vehicle traveled in clear weather, then its delay is less than 25 minutes."""
    needed = ["weather", "delay_minutes"]
    missing = set(needed) - set(df.columns)
    if missing:
        return False, f"Missing required columns: {missing}"

    local = df.dropna(subset=needed).copy()
    local["delay_minutes"] = pd.to_numeric(local["delay_minutes"], errors="coerce")
    local = local.dropna(subset=["delay_minutes"])

    weather_norm = local["weather"].astype(str).str.strip().str.lower()
    clear_weather = weather_norm.eq("clear")
    consequent = (local["delay_minutes"] < 25)
    viol = local[clear_weather & ~(consequent)]

    truth = bool(viol.empty)

    if truth:
        expl = f"No violations found. Checked {len(local[clear_weather])} vehicles in clear weather."
    else:
        preview = viol[needed].to_dict(orient="records")
        expl = f"Found {len(viol)} violating vehicles. Violating vehicles: {preview}."

    return truth, expl

def stmt_19(df: pd.DataFrame):
    """19. All vehicles that traveled more than 100 km have a fuel usage of more than 10 liters."""
    needed = ["distance_km", "fuel_used_l"]
    missing = set(needed) - set(df.columns)
    if missing:
        return False, f"Missing required columns: {missing}"

    local = df.dropna(subset=needed).copy()
    local["distance_km"] = pd.to_numeric(local["distance_km"], errors="coerce")
    local["fuel_used_l"] = pd.to_numeric(local["fuel_used_l"], errors="coerce")
    local = local.dropna(subset=["distance_km", "fuel_used_l"])

    mask = (local["distance_km"] > 100)
    mask2 = (local["fuel_used_l"] > 10)
    truth = bool(mask2[mask].all())

    if truth:
        expl = f"All vehicles that traveled more than 100 km have a fuel usage of more than 10 liters."
    else:
        preview = local[mask & ~mask2][needed].to_dict(orient="records")
        expl = f"Found {len(local[mask & ~mask2])} violating vehicles. Violating vehicles: {preview}."

    return truth, expl

def stmt_20(df: pd.DataFrame):
    """20. There exists at least one truck that had a delay of less than 15 minutes."""
    needed = ["vehicle_type", "delay_minutes"]
    missing = set(needed) - set(df.columns)
    if missing:
        return False, f"Missing required columns: {missing}"

    local = df.dropna(subset=needed).copy()
    local["delay_minutes"] = pd.to_numeric(local["delay_minutes"], errors="coerce")
    local = local.dropna(subset=["delay_minutes"])

    vehicle_type_norm = local["vehicle_type"].astype(str).str.strip().str.lower()
    truck = vehicle_type_norm.eq("truck")
    mask = (local["delay_minutes"] < 15)
    truth = bool((truck & mask).any())

    if truth:
        expl = f"Found at least one truck that had a delay of less than 15 minutes."
    else:
        expl = f"No truck had a delay of less than 15 minutes."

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
    main("./GPT-3-Tables/table_63.csv")