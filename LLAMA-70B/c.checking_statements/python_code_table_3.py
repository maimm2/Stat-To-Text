import pandas as pd

def print_result(statement_no: int, description: str, truth: bool, explanation: str):
    status = "TRUE" if truth else "FALSE"
    print(f"\nStatement {statement_no}: {status}")
    print(f"  - {description}")
    print(f"  - Explanation: {explanation}")

def stmt_1(df: pd.DataFrame):
    """1. All vehicles in the table have a distance traveled of less than 250 km."""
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
    """2. There exists at least one bus in the table that traveled more than 200 km."""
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
        expl = f"No bus found that traveled more than 200 km."

    return truth, expl

def stmt_3(df: pd.DataFrame):
    """3. If a vehicle is a truck, then its average speed is less than 62 kph."""
    needed = ["vehicle_type", "avg_speed_kph"]
    missing = set(needed) - set(df.columns)
    if missing:
        return False, f"Missing required columns: {missing}"

    local = df.dropna(subset=needed).copy()
    local["avg_speed_kph"] = pd.to_numeric(local["avg_speed_kph"], errors="coerce")
    local = local.dropna(subset=["avg_speed_kph"])

    vehicle_type_norm = local["vehicle_type"].astype(str).str.strip().str.lower()
    truck = vehicle_type_norm.eq("truck")
    consequent = (local["avg_speed_kph"] < 62)
    viol = local[truck & ~(consequent)]

    truth = bool(viol.empty)

    if truth:
        expl = f"No violations found. Checked {len(local[truck])} trucks."
    else:
        preview = viol[needed].to_dict(orient="records")
        expl = f"Found {len(viol)} violating trucks. Violating trucks: {preview}."

    return truth, expl

def stmt_4(df: pd.DataFrame):
    """4. Most vehicles in the table have a fuel usage of less than 50 liters."""
    needed = ["fuel_used_l"]
    missing = set(needed) - set(df.columns)
    if missing:
        return False, f"Missing required columns: {missing}"

    local = df.dropna(subset=needed).copy()
    local["fuel_used_l"] = pd.to_numeric(local["fuel_used_l"], errors="coerce")
    local = local.dropna(subset=["fuel_used_l"])

    mask = (local["fuel_used_l"] < 50)
    truth = bool(mask.sum() > len(local) / 2)

    if truth:
        expl = f"Most vehicles have a fuel usage of less than 50 liters."
    else:
        expl = f"Most vehicles do not have a fuel usage of less than 50 liters."

    return truth, expl

def stmt_5(df: pd.DataFrame):
    """5. No vehicle in the table has a delay of more than 30 minutes."""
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
    """6. All vehicles that traveled in clear weather have a delay of less than 15 minutes."""
    needed = ["weather", "delay_minutes"]
    missing = set(needed) - set(df.columns)
    if missing:
        return False, f"Missing required columns: {missing}"

    local = df.dropna(subset=needed).copy()
    local["delay_minutes"] = pd.to_numeric(local["delay_minutes"], errors="coerce")
    local = local.dropna(subset=["delay_minutes"])

    weather_norm = local["weather"].astype(str).str.strip().str.lower()
    clear_weather = weather_norm.eq("clear")
    mask = (local["delay_minutes"] < 15)
    truth = bool(mask[clear_weather].all())

    if truth:
        expl = f"All vehicles that traveled in clear weather have a delay of less than 15 minutes."
    else:
        preview = local[clear_weather & ~(mask)][needed].to_dict(orient="records")
        expl = f"Found {len(local[clear_weather & ~(mask)])} vehicles that traveled in clear weather and have a delay of 15 minutes or more. Vehicles: {preview}."

    return truth, expl

def stmt_7(df: pd.DataFrame):
    """7. If a vehicle is a van, then its average speed is greater than 50 kph."""
    needed = ["vehicle_type", "avg_speed_kph"]
    missing = set(needed) - set(df.columns)
    if missing:
        return False, f"Missing required columns: {missing}"

    local = df.dropna(subset=needed).copy()
    local["avg_speed_kph"] = pd.to_numeric(local["avg_speed_kph"], errors="coerce")
    local = local.dropna(subset=["avg_speed_kph"])

    vehicle_type_norm = local["vehicle_type"].astype(str).str.strip().str.lower()
    van = vehicle_type_norm.eq("van")
    consequent = (local["avg_speed_kph"] > 50)
    viol = local[van & ~(consequent)]

    truth = bool(viol.empty)

    if truth:
        expl = f"No violations found. Checked {len(local[van])} vans."
    else:
        preview = viol[needed].to_dict(orient="records")
        expl = f"Found {len(viol)} violating vans. Violating vans: {preview}."

    return truth, expl

def stmt_8(df: pd.DataFrame):
    """8. There exists at least one vehicle in the table that traveled in windy weather and had a delay of more than 15 minutes."""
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
    truth = bool((windy_weather & mask).any())

    if truth:
        expl = f"Found at least one vehicle that traveled in windy weather and had a delay of more than 15 minutes."
    else:
        expl = f"No vehicle found that traveled in windy weather and had a delay of more than 15 minutes."

    return truth, expl

def stmt_9(df: pd.DataFrame):
    """9. All buses in the table have a fuel usage of more than 30 liters."""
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
    truth = bool(mask[bus].all())

    if truth:
        expl = f"All buses have a fuel usage of more than 30 liters."
    else:
        preview = local[bus & ~(mask)][needed].to_dict(orient="records")
        expl = f"Found {len(local[bus & ~(mask)])} buses that have a fuel usage of 30 liters or less. Buses: {preview}."

    return truth, expl

def stmt_10(df: pd.DataFrame):
    """10. Most vehicles in the table have an average speed of less than 65 kph."""
    needed = ["avg_speed_kph"]
    missing = set(needed) - set(df.columns)
    if missing:
        return False, f"Missing required columns: {missing}"

    local = df.dropna(subset=needed).copy()
    local["avg_speed_kph"] = pd.to_numeric(local["avg_speed_kph"], errors="coerce")
    local = local.dropna(subset=["avg_speed_kph"])

    mask = (local["avg_speed_kph"] < 65)
    truth = bool(mask.sum() > len(local) / 2)

    if truth:
        expl = f"Most vehicles have an average speed of less than 65 kph."
    else:
        expl = f"Most vehicles do not have an average speed of less than 65 kph."

    return truth, expl

def stmt_11(df: pd.DataFrame):
    """11. If a vehicle traveled in rainy weather, then its delay is greater than 10 minutes."""
    needed = ["weather", "delay_minutes"]
    missing = set(needed) - set(df.columns)
    if missing:
        return False, f"Missing required columns: {missing}"

    local = df.dropna(subset=needed).copy()
    local["delay_minutes"] = pd.to_numeric(local["delay_minutes"], errors="coerce")
    local = local.dropna(subset=["delay_minutes"])

    weather_norm = local["weather"].astype(str).str.strip().str.lower()
    rainy_weather = weather_norm.eq("rain")
    consequent = (local["delay_minutes"] > 10)
    viol = local[rainy_weather & ~(consequent)]

    truth = bool(viol.empty)

    if truth:
        expl = f"No violations found. Checked {len(local[rainy_weather])} vehicles that traveled in rainy weather."
    else:
        preview = viol[needed].to_dict(orient="records")
        expl = f"Found {len(viol)} violating vehicles that traveled in rainy weather. Violating vehicles: {preview}."

    return truth, expl

def stmt_12(df: pd.DataFrame):
    """12. No vehicle in the table has a fuel usage of more than 50 liters and traveled less than 150 km."""
    needed = ["fuel_used_l", "distance_km"]
    missing = set(needed) - set(df.columns)
    if missing:
        return False, f"Missing required columns: {missing}"

    local = df.dropna(subset=needed).copy()
    local["fuel_used_l"] = pd.to_numeric(local["fuel_used_l"], errors="coerce")
    local["distance_km"] = pd.to_numeric(local["distance_km"], errors="coerce")
    local = local.dropna(subset=["fuel_used_l", "distance_km"])

    mask = (local["fuel_used_l"] > 50) & (local["distance_km"] < 150)
    truth = bool(~mask.any())

    if truth:
        expl = f"No vehicle has a fuel usage of more than 50 liters and traveled less than 150 km."
    else:
        preview = local[mask][needed].to_dict(orient="records")
        expl = f"Found {len(local[mask])} vehicles that have a fuel usage of more than 50 liters and traveled less than 150 km. Vehicles: {preview}."

    return truth, expl

def stmt_13(df: pd.DataFrame):
    """13. All vehicles that traveled more than 200 km have a fuel usage of more than 30 liters."""
    needed = ["distance_km", "fuel_used_l"]
    missing = set(needed) - set(df.columns)
    if missing:
        return False, f"Missing required columns: {missing}"

    local = df.dropna(subset=needed).copy()
    local["distance_km"] = pd.to_numeric(local["distance_km"], errors="coerce")
    local["fuel_used_l"] = pd.to_numeric(local["fuel_used_l"], errors="coerce")
    local = local.dropna(subset=["distance_km", "fuel_used_l"])

    mask = (local["distance_km"] > 200)
    consequent = (local["fuel_used_l"] > 30)
    truth = bool(consequent[mask].all())

    if truth:
        expl = f"All vehicles that traveled more than 200 km have a fuel usage of more than 30 liters."
    else:
        preview = local[mask & ~(consequent)][needed].to_dict(orient="records")
        expl = f"Found {len(local[mask & ~(consequent)])} vehicles that traveled more than 200 km and have a fuel usage of 30 liters or less. Vehicles: {preview}."

    return truth, expl

def stmt_14(df: pd.DataFrame):
    """14. There exists at least one vehicle in the table that traveled in cloudy weather and had a delay of less than 10 minutes."""
    needed = ["weather", "delay_minutes"]
    missing = set(needed) - set(df.columns)
    if missing:
        return False, f"Missing required columns: {missing}"

    local = df.dropna(subset=needed).copy()
    local["delay_minutes"] = pd.to_numeric(local["delay_minutes"], errors="coerce")
    local = local.dropna(subset=["delay_minutes"])

    weather_norm = local["weather"].astype(str).str.strip().str.lower()
    cloudy_weather = weather_norm.eq("cloudy")
    mask = (local["delay_minutes"] < 10)
    truth = bool((cloudy_weather & mask).any())

    if truth:
        expl = f"Found at least one vehicle that traveled in cloudy weather and had a delay of less than 10 minutes."
    else:
        expl = f"No vehicle found that traveled in cloudy weather and had a delay of less than 10 minutes."

    return truth, expl

def stmt_15(df: pd.DataFrame):
    """15. If a vehicle is a truck, then its fuel usage is less than 40 liters."""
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

def stmt_16(df: pd.DataFrame):
    """16. Most vehicles in the table have a delay of less than 20 minutes."""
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
        expl = f"Most vehicles do not have a delay of less than 20 minutes."

    return truth, expl

def stmt_17(df: pd.DataFrame):
    """17. All vehicles that traveled in clear weather have an average speed of more than 55 kph."""
    needed = ["weather", "avg_speed_kph"]
    missing = set(needed) - set(df.columns)
    if missing:
        return False, f"Missing required columns: {missing}"

    local = df.dropna(subset=needed).copy()
    local["avg_speed_kph"] = pd.to_numeric(local["avg_speed_kph"], errors="coerce")
    local = local.dropna(subset=["avg_speed_kph"])

    weather_norm = local["weather"].astype(str).str.strip().str.lower()
    clear_weather = weather_norm.eq("clear")
    mask = (local["avg_speed_kph"] > 55)
    truth = bool(mask[clear_weather].all())

    if truth:
        expl = f"All vehicles that traveled in clear weather have an average speed of more than 55 kph."
    else:
        preview = local[clear_weather & ~(mask)][needed].to_dict(orient="records")
        expl = f"Found {len(local[clear_weather & ~(mask)])} vehicles that traveled in clear weather and have an average speed of 55 kph or less. Vehicles: {preview}."

    return truth, expl

def stmt_18(df: pd.DataFrame):
    """18. There exists at least one vehicle in the table that traveled more than 150 km and had a delay of less than 10 minutes."""
    needed = ["distance_km", "delay_minutes"]
    missing = set(needed) - set(df.columns)
    if missing:
        return False, f"Missing required columns: {missing}"

    local = df.dropna(subset=needed).copy()
    local["distance_km"] = pd.to_numeric(local["distance_km"], errors="coerce")
    local["delay_minutes"] = pd.to_numeric(local["delay_minutes"], errors="coerce")
    local = local.dropna(subset=["distance_km", "delay_minutes"])

    mask = (local["distance_km"] > 150) & (local["delay_minutes"] < 10)
    truth = bool(mask.any())

    if truth:
        expl = f"Found at least one vehicle that traveled more than 150 km and had a delay of less than 10 minutes."
    else:
        expl = f"No vehicle found that traveled more than 150 km and had a delay of less than 10 minutes."

    return truth, expl

def stmt_19(df: pd.DataFrame):
    """19. No vehicle in the table has an average speed of more than 65 kph and traveled less than 100 km."""
    needed = ["avg_speed_kph", "distance_km"]
    missing = set(needed) - set(df.columns)
    if missing:
        return False, f"Missing required columns: {missing}"

    local = df.dropna(subset=needed).copy()
    local["avg_speed_kph"] = pd.to_numeric(local["avg_speed_kph"], errors="coerce")
    local["distance_km"] = pd.to_numeric(local["distance_km"], errors="coerce")
    local = local.dropna(subset=["avg_speed_kph", "distance_km"])

    mask = (local["avg_speed_kph"] > 65) & (local["distance_km"] < 100)
    truth = bool(~mask.any())

    if truth:
        expl = f"No vehicle has an average speed of more than 65 kph and traveled less than 100 km."
    else:
        preview = local[mask][needed].to_dict(orient="records")
        expl = f"Found {len(local[mask])} vehicles that have an average speed of more than 65 kph and traveled less than 100 km. Vehicles: {preview}."

    return truth, expl

def stmt_20(df: pd.DataFrame):
    """20. If a vehicle traveled in windy weather, then its fuel usage is less than 50 liters."""
    needed = ["weather", "fuel_used_l"]
    missing = set(needed) - set(df.columns)
    if missing:
        return False, f"Missing required columns: {missing}"

    local = df.dropna(subset=needed).copy()
    local["fuel_used_l"] = pd.to_numeric(local["fuel_used_l"], errors="coerce")
    local = local.dropna(subset=["fuel_used_l"])

    weather_norm = local["weather"].astype(str).str.strip().str.lower()
    windy_weather = weather_norm.eq("windy")
    consequent = (local["fuel_used_l"] < 50)
    viol = local[windy_weather & ~(consequent)]

    truth = bool(viol.empty)

    if truth:
        expl = f"No violations found. Checked {len(local[windy_weather])} vehicles that traveled in windy weather."
    else:
        preview = viol[needed].to_dict(orient="records")
        expl = f"Found {len(viol)} violating vehicles that traveled in windy weather. Violating vehicles: {preview}."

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
    main("./GPT-3-Tables/table_3.csv")