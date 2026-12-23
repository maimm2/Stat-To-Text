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
    truth = bool((local["distance_km"] < 250).all())
    if truth:
        expl = f"No violations found. Checked {len(local)} rows."
    else:
        preview = local[needed].to_dict(orient="records")
        expl = f"Found {len(local[local['distance_km'] >= 250])} violating rows. Violating rows: {preview}."
    return truth, expl

def stmt_2(df: pd.DataFrame):
    """2. There exists at least one bus in the data that traveled more than 200 km."""
    needed = ["vehicle_type", "distance_km"]
    missing = set(needed) - set(df.columns)
    if missing:
        return False, f"Missing required columns: {missing}"
    local = df.dropna(subset=needed).copy()
    local["distance_km"] = pd.to_numeric(local["distance_km"], errors="coerce")
    local = local.dropna(subset=["distance_km"])
    vehicle_type_norm = local["vehicle_type"].astype(str).str.strip().str.lower()
    bus = vehicle_type_norm.eq("bus")
    truth = bool((local[bus]["distance_km"] > 200).any())
    if truth:
        expl = f"Found at least one bus that traveled more than 200 km."
    else:
        expl = f"No bus in the data traveled more than 200 km."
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
    truth = bool((local["avg_speed_kph"] < 60).mean() > 0.5)
    if truth:
        expl = f"Most vehicles have an average speed of less than 60 kph."
    else:
        expl = f"Most vehicles do not have an average speed of less than 60 kph."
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
    consequent = local["fuel_used_l"] < 40
    viol = local[truck & ~(consequent)]
    truth = bool(viol.empty)
    if truth:
        expl = f"No truck in the data used 40 liters or more of fuel."
    else:
        preview = viol[needed].to_dict(orient="records")
        expl = f"Found {len(viol)} trucks that used 40 liters or more of fuel. Violating rows: {preview}."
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
    truth = bool((local["delay_minutes"] <= 30).all())
    if truth:
        expl = f"No vehicle in the data has a delay of more than 30 minutes."
    else:
        preview = local[needed].to_dict(orient="records")
        expl = f"Found {len(local[local['delay_minutes'] > 30])} vehicles with a delay of more than 30 minutes. Violating rows: {preview}."
    return truth, expl

def stmt_6(df: pd.DataFrame):
    """6. All vehicles that traveled in clear weather have an average speed of more than 50 kph."""
    needed = ["weather", "avg_speed_kph"]
    missing = set(needed) - set(df.columns)
    if missing:
        return False, f"Missing required columns: {missing}"
    local = df.dropna(subset=needed).copy()
    local["avg_speed_kph"] = pd.to_numeric(local["avg_speed_kph"], errors="coerce")
    local = local.dropna(subset=["avg_speed_kph"])
    weather_norm = local["weather"].astype(str).str.strip().str.lower()
    clear_weather = weather_norm.eq("clear")
    truth = bool((local[clear_weather]["avg_speed_kph"] > 50).all())
    if truth:
        expl = f"All vehicles that traveled in clear weather have an average speed of more than 50 kph."
    else:
        preview = local[clear_weather][needed].to_dict(orient="records")
        expl = f"Found {len(local[clear_weather & ~(local['avg_speed_kph'] > 50)])} vehicles that traveled in clear weather with an average speed of 50 kph or less. Violating rows: {preview}."
    return truth, expl

def stmt_7(df: pd.DataFrame):
    """7. There exists at least one van in the data that traveled more than 190 km."""
    needed = ["vehicle_type", "distance_km"]
    missing = set(needed) - set(df.columns)
    if missing:
        return False, f"Missing required columns: {missing}"
    local = df.dropna(subset=needed).copy()
    local["distance_km"] = pd.to_numeric(local["distance_km"], errors="coerce")
    local = local.dropna(subset=["distance_km"])
    vehicle_type_norm = local["vehicle_type"].astype(str).str.strip().str.lower()
    van = vehicle_type_norm.eq("van")
    truth = bool((local[van]["distance_km"] > 190).any())
    if truth:
        expl = f"Found at least one van that traveled more than 190 km."
    else:
        expl = f"No van in the data traveled more than 190 km."
    return truth, expl

def stmt_8(df: pd.DataFrame):
    """8. Most buses in the data have a fuel used of more than 20 liters."""
    needed = ["vehicle_type", "fuel_used_l"]
    missing = set(needed) - set(df.columns)
    if missing:
        return False, f"Missing required columns: {missing}"
    local = df.dropna(subset=needed).copy()
    local["fuel_used_l"] = pd.to_numeric(local["fuel_used_l"], errors="coerce")
    local = local.dropna(subset=["fuel_used_l"])
    vehicle_type_norm = local["vehicle_type"].astype(str).str.strip().str.lower()
    bus = vehicle_type_norm.eq("bus")
    truth = bool((local[bus]["fuel_used_l"] > 20).mean() > 0.5)
    if truth:
        expl = f"Most buses in the data have a fuel used of more than 20 liters."
    else:
        expl = f"Most buses in the data do not have a fuel used of more than 20 liters."
    return truth, expl

def stmt_9(df: pd.DataFrame):
    """9. If a vehicle is a bus, then its distance traveled is more than 100 km."""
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
        expl = f"No bus in the data traveled 100 km or less."
    else:
        preview = viol[needed].to_dict(orient="records")
        expl = f"Found {len(viol)} buses that traveled 100 km or less. Violating rows: {preview}."
    return truth, expl

def stmt_10(df: pd.DataFrame):
    """10. All vehicles that traveled in windy weather have a delay of more than 5 minutes."""
    needed = ["weather", "delay_minutes"]
    missing = set(needed) - set(df.columns)
    if missing:
        return False, f"Missing required columns: {missing}"
    local = df.dropna(subset=needed).copy()
    local["delay_minutes"] = pd.to_numeric(local["delay_minutes"], errors="coerce")
    local = local.dropna(subset=["delay_minutes"])
    weather_norm = local["weather"].astype(str).str.strip().str.lower()
    windy_weather = weather_norm.eq("windy")
    truth = bool((local[windy_weather]["delay_minutes"] > 5).all())
    if truth:
        expl = f"All vehicles that traveled in windy weather have a delay of more than 5 minutes."
    else:
        preview = local[windy_weather][needed].to_dict(orient="records")
        expl = f"Found {len(local[windy_weather & ~(local['delay_minutes'] > 5)])} vehicles that traveled in windy weather with a delay of 5 minutes or less. Violating rows: {preview}."
    return truth, expl

def stmt_11(df: pd.DataFrame):
    """11. There exists at least one truck in the data that traveled less than 150 km."""
    needed = ["vehicle_type", "distance_km"]
    missing = set(needed) - set(df.columns)
    if missing:
        return False, f"Missing required columns: {missing}"
    local = df.dropna(subset=needed).copy()
    local["distance_km"] = pd.to_numeric(local["distance_km"], errors="coerce")
    local = local.dropna(subset=["distance_km"])
    vehicle_type_norm = local["vehicle_type"].astype(str).str.strip().str.lower()
    truck = vehicle_type_norm.eq("truck")
    truth = bool((local[truck]["distance_km"] < 150).any())
    if truth:
        expl = f"Found at least one truck that traveled less than 150 km."
    else:
        expl = f"No truck in the data traveled less than 150 km."
    return truth, expl

def stmt_12(df: pd.DataFrame):
    """12. Most vehicles in the data have a delay of less than 15 minutes."""
    needed = ["delay_minutes"]
    missing = set(needed) - set(df.columns)
    if missing:
        return False, f"Missing required columns: {missing}"
    local = df.dropna(subset=needed).copy()
    local["delay_minutes"] = pd.to_numeric(local["delay_minutes"], errors="coerce")
    local = local.dropna(subset=["delay_minutes"])
    truth = bool((local["delay_minutes"] < 15).mean() > 0.5)
    if truth:
        expl = f"Most vehicles in the data have a delay of less than 15 minutes."
    else:
        expl = f"Most vehicles in the data do not have a delay of less than 15 minutes."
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
    consequent = local["avg_speed_kph"] < 65
    viol = local[van & ~(consequent)]
    truth = bool(viol.empty)
    if truth:
        expl = f"No van in the data has an average speed of 65 kph or more."
    else:
        preview = viol[needed].to_dict(orient="records")
        expl = f"Found {len(viol)} vans with an average speed of 65 kph or more. Violating rows: {preview}."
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
    truth = bool((local["fuel_used_l"] <= 50).all())
    if truth:
        expl = f"No vehicle in the data has a fuel used of more than 50 liters."
    else:
        preview = local[needed].to_dict(orient="records")
        expl = f"Found {len(local[local['fuel_used_l'] > 50])} vehicles with a fuel used of more than 50 liters. Violating rows: {preview}."
    return truth, expl

def stmt_15(df: pd.DataFrame):
    """15. All vehicles that traveled in cloudy weather have an average speed of less than 65 kph."""
    needed = ["weather", "avg_speed_kph"]
    missing = set(needed) - set(df.columns)
    if missing:
        return False, f"Missing required columns: {missing}"
    local = df.dropna(subset=needed).copy()
    local["avg_speed_kph"] = pd.to_numeric(local["avg_speed_kph"], errors="coerce")
    local = local.dropna(subset=["avg_speed_kph"])
    weather_norm = local["weather"].astype(str).str.strip().str.lower()
    cloudy_weather = weather_norm.eq("cloudy")
    truth = bool((local[cloudy_weather]["avg_speed_kph"] < 65).all())
    if truth:
        expl = f"All vehicles that traveled in cloudy weather have an average speed of less than 65 kph."
    else:
        preview = local[cloudy_weather][needed].to_dict(orient="records")
        expl = f"Found {len(local[cloudy_weather & ~(local['avg_speed_kph'] < 65)])} vehicles that traveled in cloudy weather with an average speed of 65 kph or more. Violating rows: {preview}."
    return truth, expl

def stmt_16(df: pd.DataFrame):
    """16. There exists at least one bus in the data that traveled more than 230 km."""
    needed = ["vehicle_type", "distance_km"]
    missing = set(needed) - set(df.columns)
    if missing:
        return False, f"Missing required columns: {missing}"
    local = df.dropna(subset=needed).copy()
    local["distance_km"] = pd.to_numeric(local["distance_km"], errors="coerce")
    local = local.dropna(subset=["distance_km"])
    vehicle_type_norm = local["vehicle_type"].astype(str).str.strip().str.lower()
    bus = vehicle_type_norm.eq("bus")
    truth = bool((local[bus]["distance_km"] > 230).any())
    if truth:
        expl = f"Found at least one bus that traveled more than 230 km."
    else:
        expl = f"No bus in the data traveled more than 230 km."
    return truth, expl

def stmt_17(df: pd.DataFrame):
    """17. Most vehicles in the data have an average speed of more than 45 kph."""
    needed = ["avg_speed_kph"]
    missing = set(needed) - set(df.columns)
    if missing:
        return False, f"Missing required columns: {missing}"
    local = df.dropna(subset=needed).copy()
    local["avg_speed_kph"] = pd.to_numeric(local["avg_speed_kph"], errors="coerce")
    local = local.dropna(subset=["avg_speed_kph"])
    truth = bool((local["avg_speed_kph"] > 45).mean() > 0.5)
    if truth:
        expl = f"Most vehicles in the data have an average speed of more than 45 kph."
    else:
        expl = f"Most vehicles in the data do not have an average speed of more than 45 kph."
    return truth, expl

def stmt_18(df: pd.DataFrame):
    """18. If a vehicle is a truck, then its delay is more than 5 minutes."""
    needed = ["vehicle_type", "delay_minutes"]
    missing = set(needed) - set(df.columns)
    if missing:
        return False, f"Missing required columns: {missing}"
    local = df.dropna(subset=needed).copy()
    local["delay_minutes"] = pd.to_numeric(local["delay_minutes"], errors="coerce")
    local = local.dropna(subset=["delay_minutes"])
    vehicle_type_norm = local["vehicle_type"].astype(str).str.strip().str.lower()
    truck = vehicle_type_norm.eq("truck")
    consequent = local["delay_minutes"] > 5
    viol = local[truck & ~(consequent)]
    truth = bool(viol.empty)
    if truth:
        expl = f"No truck in the data has a delay of 5 minutes or less."
    else:
        preview = viol[needed].to_dict(orient="records")
        expl = f"Found {len(viol)} trucks with a delay of 5 minutes or less. Violating rows: {preview}."
    return truth, expl

def stmt_19(df: pd.DataFrame):
    """19. All vehicles that traveled in rainy weather have a delay of more than 5 minutes."""
    needed = ["weather", "delay_minutes"]
    missing = set(needed) - set(df.columns)
    if missing:
        return False, f"Missing required columns: {missing}"
    local = df.dropna(subset=needed).copy()
    local["delay_minutes"] = pd.to_numeric(local["delay_minutes"], errors="coerce")
    local = local.dropna(subset=["delay_minutes"])
    weather_norm = local["weather"].astype(str).str.strip().str.lower()
    rainy_weather = weather_norm.eq("rainy")
    truth = bool((local[rainy_weather]["delay_minutes"] > 5).all())
    if truth:
        expl = f"All vehicles that traveled in rainy weather have a delay of more than 5 minutes."
    else:
        preview = local[rainy_weather][needed].to_dict(orient="records")
        expl = f"Found {len(local[rainy_weather & ~(local['delay_minutes'] > 5)])} vehicles that traveled in rainy weather with a delay of 5 minutes or less. Violating rows: {preview}."
    return truth, expl

def stmt_20(df: pd.DataFrame):
    """20. There exists at least one van in the data that traveled more than 140 km."""
    needed = ["vehicle_type", "distance_km"]
    missing = set(needed) - set(df.columns)
    if missing:
        return False, f"Missing required columns: {missing}"
    local = df.dropna(subset=needed).copy()
    local["distance_km"] = pd.to_numeric(local["distance_km"], errors="coerce")
    local = local.dropna(subset=["distance_km"])
    vehicle_type_norm = local["vehicle_type"].astype(str).str.strip().str.lower()
    van = vehicle_type_norm.eq("van")
    truth = bool((local[van]["distance_km"] > 140).any())
    if truth:
        expl = f"Found at least one van that traveled more than 140 km."
    else:
        expl = f"No van in the data traveled more than 140 km."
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
    main("./GPT-3-Tables/table_13.csv")