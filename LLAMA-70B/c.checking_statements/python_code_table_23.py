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
    """2. There exists at least one bus that traveled more than 150 km."""
    needed = ["vehicle_type", "distance_km"]
    missing = set(needed) - set(df.columns)
    if missing:
        return False, f"Missing required columns: {missing}"

    local = df.dropna(subset=needed).copy()
    local["distance_km"] = pd.to_numeric(local["distance_km"], errors="coerce")
    local = local.dropna(subset=["distance_km"])

    vehicle_type_norm = local["vehicle_type"].astype(str).str.strip().str.lower()
    bus = vehicle_type_norm.eq("bus")
    mask = (local["distance_km"] > 150)
    truth = bool((bus & mask).any())

    if truth:
        expl = f"Found at least one bus that traveled more than 150 km."
    else:
        expl = f"No buses traveled more than 150 km."

    return truth, expl

def stmt_3(df: pd.DataFrame):
    """3. Most trucks in the data have an average speed of less than 55 kph."""
    needed = ["vehicle_type", "avg_speed_kph"]
    missing = set(needed) - set(df.columns)
    if missing:
        return False, f"Missing required columns: {missing}"

    local = df.dropna(subset=needed).copy()
    local["avg_speed_kph"] = pd.to_numeric(local["avg_speed_kph"], errors="coerce")
    local = local.dropna(subset=["avg_speed_kph"])

    vehicle_type_norm = local["vehicle_type"].astype(str).str.strip().str.lower()
    truck = vehicle_type_norm.eq("truck")
    mask = (local["avg_speed_kph"] < 55)
    truth = bool((truck & mask).sum() >= (truck.sum() / 2))

    if truth:
        expl = f"Most trucks have an average speed of less than 55 kph."
    else:
        preview = local[truck & ~mask][needed].to_dict(orient="records")
        expl = f"Found {len(local[truck & ~mask])} trucks with average speed of 55 kph or more. Violating rows: {preview}."

    return truth, expl

def stmt_4(df: pd.DataFrame):
    """4. If a vehicle is a van, then its fuel used is greater than 20 liters."""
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
        expl = f"No vans have fuel used of 20 liters or less."
    else:
        preview = viol[needed].to_dict(orient="records")
        expl = f"Found {len(viol)} vans with fuel used of 20 liters or less. Violating rows: {preview}."

    return truth, expl

def stmt_5(df: pd.DataFrame):
    """5. No buses in the data have a delay of more than 25 minutes."""
    needed = ["vehicle_type", "delay_minutes"]
    missing = set(needed) - set(df.columns)
    if missing:
        return False, f"Missing required columns: {missing}"

    local = df.dropna(subset=needed).copy()
    local["delay_minutes"] = pd.to_numeric(local["delay_minutes"], errors="coerce")
    local = local.dropna(subset=["delay_minutes"])

    vehicle_type_norm = local["vehicle_type"].astype(str).str.strip().str.lower()
    bus = vehicle_type_norm.eq("bus")
    mask = (local["delay_minutes"] > 25)
    truth = bool((bus & mask).empty)

    if truth:
        expl = f"No buses have a delay of more than 25 minutes."
    else:
        preview = local[bus & mask][needed].to_dict(orient="records")
        expl = f"Found {len(local[bus & mask])} buses with a delay of more than 25 minutes. Violating rows: {preview}."

    return truth, expl

def stmt_6(df: pd.DataFrame):
    """6. All vehicles that traveled in clear weather have an average speed of less than 60 kph."""
    needed = ["weather", "avg_speed_kph"]
    missing = set(needed) - set(df.columns)
    if missing:
        return False, f"Missing required columns: {missing}"

    local = df.dropna(subset=needed).copy()
    local["avg_speed_kph"] = pd.to_numeric(local["avg_speed_kph"], errors="coerce")
    local = local.dropna(subset=["avg_speed_kph"])

    weather_norm = local["weather"].astype(str).str.strip().str.lower()
    clear_weather = weather_norm.eq("clear")
    mask = (local["avg_speed_kph"] < 60)
    truth = bool((clear_weather & mask).all())

    if truth:
        expl = f"All vehicles that traveled in clear weather have an average speed of less than 60 kph."
    else:
        preview = local[clear_weather & ~mask][needed].to_dict(orient="records")
        expl = f"Found {len(local[clear_weather & ~mask])} vehicles that traveled in clear weather with average speed of 60 kph or more. Violating rows: {preview}."

    return truth, expl

def stmt_7(df: pd.DataFrame):
    """7. There exists at least one truck that used more than 50 liters of fuel."""
    needed = ["vehicle_type", "fuel_used_l"]
    missing = set(needed) - set(df.columns)
    if missing:
        return False, f"Missing required columns: {missing}"

    local = df.dropna(subset=needed).copy()
    local["fuel_used_l"] = pd.to_numeric(local["fuel_used_l"], errors="coerce")
    local = local.dropna(subset=["fuel_used_l"])

    vehicle_type_norm = local["vehicle_type"].astype(str).str.strip().str.lower()
    truck = vehicle_type_norm.eq("truck")
    mask = (local["fuel_used_l"] > 50)
    truth = bool((truck & mask).any())

    if truth:
        expl = f"Found at least one truck that used more than 50 liters of fuel."
    else:
        expl = f"No trucks used more than 50 liters of fuel."

    return truth, expl

def stmt_8(df: pd.DataFrame):
    """8. Most vehicles in the data have a delay of less than 20 minutes."""
    needed = ["delay_minutes"]
    missing = set(needed) - set(df.columns)
    if missing:
        return False, f"Missing required columns: {missing}"

    local = df.dropna(subset=needed).copy()
    local["delay_minutes"] = pd.to_numeric(local["delay_minutes"], errors="coerce")
    local = local.dropna(subset=["delay_minutes"])

    mask = (local["delay_minutes"] < 20)
    truth = bool(mask.sum() >= (len(local) / 2))

    if truth:
        expl = f"Most vehicles have a delay of less than 20 minutes."
    else:
        preview = local[~mask][needed].to_dict(orient="records")
        expl = f"Found {len(local[~mask])} vehicles with a delay of 20 minutes or more. Violating rows: {preview}."

    return truth, expl

def stmt_9(df: pd.DataFrame):
    """9. If a vehicle is a bus, then its distance traveled is greater than 100 km."""
    needed = ["vehicle_type", "distance_km"]
    missing = set(needed) - set(df.columns)
    if missing:
        return False, f"Missing required columns: {missing}"

    local = df.dropna(subset=needed).copy()
    local["distance_km"] = pd.to_numeric(local["distance_km"], errors="coerce")
    local = local.dropna(subset=["distance_km"])

    vehicle_type_norm = local["vehicle_type"].astype(str).str.strip().str.lower()
    bus = vehicle_type_norm.eq("bus")
    consequent = (local["distance_km"] > 100)

    viol = local[bus & ~(consequent)]

    truth = bool(viol.empty)

    if truth:
        expl = f"No buses have a distance traveled of 100 km or less."
    else:
        preview = viol[needed].to_dict(orient="records")
        expl = f"Found {len(viol)} buses with a distance traveled of 100 km or less. Violating rows: {preview}."

    return truth, expl

def stmt_10(df: pd.DataFrame):
    """10. All vehicles that used more than 40 liters of fuel have a distance traveled of more than 150 km."""
    needed = ["fuel_used_l", "distance_km"]
    missing = set(needed) - set(df.columns)
    if missing:
        return False, f"Missing required columns: {missing}"

    local = df.dropna(subset=needed).copy()
    local["fuel_used_l"] = pd.to_numeric(local["fuel_used_l"], errors="coerce")
    local["distance_km"] = pd.to_numeric(local["distance_km"], errors="coerce")
    local = local.dropna(subset=["fuel_used_l", "distance_km"])

    mask = (local["fuel_used_l"] > 40)
    consequent = (local["distance_km"] > 150)

    viol = local[mask & ~(consequent)]

    truth = bool(viol.empty)

    if truth:
        expl = f"No vehicles that used more than 40 liters of fuel have a distance traveled of 150 km or less."
    else:
        preview = viol[needed].to_dict(orient="records")
        expl = f"Found {len(viol)} vehicles that used more than 40 liters of fuel with a distance traveled of 150 km or less. Violating rows: {preview}."

    return truth, expl

def stmt_11(df: pd.DataFrame):
    """11. No vans in the data have an average speed of less than 50 kph."""
    needed = ["vehicle_type", "avg_speed_kph"]
    missing = set(needed) - set(df.columns)
    if missing:
        return False, f"Missing required columns: {missing}"

    local = df.dropna(subset=needed).copy()
    local["avg_speed_kph"] = pd.to_numeric(local["avg_speed_kph"], errors="coerce")
    local = local.dropna(subset=["avg_speed_kph"])

    vehicle_type_norm = local["vehicle_type"].astype(str).str.strip().str.lower()
    van = vehicle_type_norm.eq("van")
    mask = (local["avg_speed_kph"] < 50)
    truth = bool((van & mask).empty)

    if truth:
        expl = f"No vans have an average speed of less than 50 kph."
    else:
        preview = local[van & mask][needed].to_dict(orient="records")
        expl = f"Found {len(local[van & mask])} vans with an average speed of less than 50 kph. Violating rows: {preview}."

    return truth, expl

def stmt_12(df: pd.DataFrame):
    """12. There exists at least one vehicle that traveled in windy weather."""
    needed = ["weather"]
    missing = set(needed) - set(df.columns)
    if missing:
        return False, f"Missing required columns: {missing}"

    local = df.dropna(subset=needed).copy()

    weather_norm = local["weather"].astype(str).str.strip().str.lower()
    windy_weather = weather_norm.eq("windy")
    truth = bool(windy_weather.any())

    if truth:
        expl = f"Found at least one vehicle that traveled in windy weather."
    else:
        expl = f"No vehicles traveled in windy weather."

    return truth, expl

def stmt_13(df: pd.DataFrame):
    """13. Most trucks in the data have a fuel used of less than 40 liters."""
    needed = ["vehicle_type", "fuel_used_l"]
    missing = set(needed) - set(df.columns)
    if missing:
        return False, f"Missing required columns: {missing}"

    local = df.dropna(subset=needed).copy()
    local["fuel_used_l"] = pd.to_numeric(local["fuel_used_l"], errors="coerce")
    local = local.dropna(subset=["fuel_used_l"])

    vehicle_type_norm = local["vehicle_type"].astype(str).str.strip().str.lower()
    truck = vehicle_type_norm.eq("truck")
    mask = (local["fuel_used_l"] < 40)
    truth = bool((truck & mask).sum() >= (truck.sum() / 2))

    if truth:
        expl = f"Most trucks have a fuel used of less than 40 liters."
    else:
        preview = local[truck & ~mask][needed].to_dict(orient="records")
        expl = f"Found {len(local[truck & ~mask])} trucks with a fuel used of 40 liters or more. Violating rows: {preview}."

    return truth, expl

def stmt_14(df: pd.DataFrame):
    """14. If a vehicle is a bus, then its average speed is greater than 50 kph."""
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
        expl = f"No buses have an average speed of 50 kph or less."
    else:
        preview = viol[needed].to_dict(orient="records")
        expl = f"Found {len(viol)} buses with an average speed of 50 kph or less. Violating rows: {preview}."

    return truth, expl

def stmt_15(df: pd.DataFrame):
    """15. All vehicles that have a delay of more than 15 minutes have a distance traveled of more than 100 km."""
    needed = ["delay_minutes", "distance_km"]
    missing = set(needed) - set(df.columns)
    if missing:
        return False, f"Missing required columns: {missing}"

    local = df.dropna(subset=needed).copy()
    local["delay_minutes"] = pd.to_numeric(local["delay_minutes"], errors="coerce")
    local["distance_km"] = pd.to_numeric(local["distance_km"], errors="coerce")
    local = local.dropna(subset=["delay_minutes", "distance_km"])

    mask = (local["delay_minutes"] > 15)
    consequent = (local["distance_km"] > 100)

    viol = local[mask & ~(consequent)]

    truth = bool(viol.empty)

    if truth:
        expl = f"No vehicles with a delay of more than 15 minutes have a distance traveled of 100 km or less."
    else:
        preview = viol[needed].to_dict(orient="records")
        expl = f"Found {len(viol)} vehicles with a delay of more than 15 minutes and a distance traveled of 100 km or less. Violating rows: {preview}."

    return truth, expl

def stmt_16(df: pd.DataFrame):
    """16. There exists at least one vehicle that used less than 10 liters of fuel."""
    needed = ["fuel_used_l"]
    missing = set(needed) - set(df.columns)
    if missing:
        return False, f"Missing required columns: {missing}"

    local = df.dropna(subset=needed).copy()
    local["fuel_used_l"] = pd.to_numeric(local["fuel_used_l"], errors="coerce")
    local = local.dropna(subset=["fuel_used_l"])

    mask = (local["fuel_used_l"] < 10)
    truth = bool(mask.any())

    if truth:
        expl = f"Found at least one vehicle that used less than 10 liters of fuel."
    else:
        expl = f"No vehicles used less than 10 liters of fuel."

    return truth, expl

def stmt_17(df: pd.DataFrame):
    """17. No vehicles in the data have an average speed of more than 65 kph."""
    needed = ["avg_speed_kph"]
    missing = set(needed) - set(df.columns)
    if missing:
        return False, f"Missing required columns: {missing}"

    local = df.dropna(subset=needed).copy()
    local["avg_speed_kph"] = pd.to_numeric(local["avg_speed_kph"], errors="coerce")
    local = local.dropna(subset=["avg_speed_kph"])

    mask = (local["avg_speed_kph"] > 65)
    truth = bool(mask.empty)

    if truth:
        expl = f"No vehicles have an average speed of more than 65 kph."
    else:
        preview = local[mask][needed].to_dict(orient="records")
        expl = f"Found {len(local[mask])} vehicles with an average speed of more than 65 kph. Violating rows: {preview}."

    return truth, expl

def stmt_18(df: pd.DataFrame):
    """18. Most vehicles in the data have a fuel used of less than 30 liters."""
    needed = ["fuel_used_l"]
    missing = set(needed) - set(df.columns)
    if missing:
        return False, f"Missing required columns: {missing}"

    local = df.dropna(subset=needed).copy()
    local["fuel_used_l"] = pd.to_numeric(local["fuel_used_l"], errors="coerce")
    local = local.dropna(subset=["fuel_used_l"])

    mask = (local["fuel_used_l"] < 30)
    truth = bool(mask.sum() >= (len(local) / 2))

    if truth:
        expl = f"Most vehicles have a fuel used of less than 30 liters."
    else:
        preview = local[~mask][needed].to_dict(orient="records")
        expl = f"Found {len(local[~mask])} vehicles with a fuel used of 30 liters or more. Violating rows: {preview}."

    return truth, expl

def stmt_19(df: pd.DataFrame):
    """19. If a vehicle is a truck, then its distance traveled is greater than 90 km."""
    needed = ["vehicle_type", "distance_km"]
    missing = set(needed) - set(df.columns)
    if missing:
        return False, f"Missing required columns: {missing}"

    local = df.dropna(subset=needed).copy()
    local["distance_km"] = pd.to_numeric(local["distance_km"], errors="coerce")
    local = local.dropna(subset=["distance_km"])

    vehicle_type_norm = local["vehicle_type"].astype(str).str.strip().str.lower()
    truck = vehicle_type_norm.eq("truck")
    consequent = (local["distance_km"] > 90)

    viol = local[truck & ~(consequent)]

    truth = bool(viol.empty)

    if truth:
        expl = f"No trucks have a distance traveled of 90 km or less."
    else:
        preview = viol[needed].to_dict(orient="records")
        expl = f"Found {len(viol)} trucks with a distance traveled of 90 km or less. Violating rows: {preview}."

    return truth, expl

def stmt_20(df: pd.DataFrame):
    """20. All vehicles that traveled in rainy weather have a delay of less than 30 minutes."""
    needed = ["weather", "delay_minutes"]
    missing = set(needed) - set(df.columns)
    if missing:
        return False, f"Missing required columns: {missing}"

    local = df.dropna(subset=needed).copy()
    local["delay_minutes"] = pd.to_numeric(local["delay_minutes"], errors="coerce")
    local = local.dropna(subset=["delay_minutes"])

    weather_norm = local["weather"].astype(str).str.strip().str.lower()
    rainy_weather = weather_norm.eq("rainy")
    mask = (local["delay_minutes"] < 30)
    truth = bool((rainy_weather & mask).all())

    if truth:
        expl = f"All vehicles that traveled in rainy weather have a delay of less than 30 minutes."
    else:
        preview = local[rainy_weather & ~mask][needed].to_dict(orient="records")
        expl = f"Found {len(local[rainy_weather & ~mask])} vehicles that traveled in rainy weather with a delay of 30 minutes or more. Violating rows: {preview}."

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
    main("./GPT-3-Tables/table_23.csv")