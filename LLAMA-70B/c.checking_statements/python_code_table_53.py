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
    """2. There exists at least one van that traveled a distance of over 200 km."""
    needed = ["vehicle_type", "distance_km"]
    missing = set(needed) - set(df.columns)
    if missing:
        return False, f"Missing required columns: {missing}"

    local = df.dropna(subset=needed).copy()
    local["distance_km"] = pd.to_numeric(local["distance_km"], errors="coerce")
    local = local.dropna(subset=["distance_km"])

    vehicle_type_norm = local["vehicle_type"].astype(str).str.strip().str.lower()
    van = vehicle_type_norm.eq("van")

    truth = bool((local[van]["distance_km"] > 200).any())

    if truth:
        expl = f"Found at least one van that traveled a distance of over 200 km."
    else:
        expl = f"No vans traveled a distance of over 200 km."

    return truth, expl

def stmt_3(df: pd.DataFrame):
    """3. Most vehicles in the data have an average speed of less than 65 kph."""
    needed = ["avg_speed_kph"]
    missing = set(needed) - set(df.columns)
    if missing:
        return False, f"Missing required columns: {missing}"

    local = df.dropna(subset=needed).copy()
    local["avg_speed_kph"] = pd.to_numeric(local["avg_speed_kph"], errors="coerce")
    local = local.dropna(subset=["avg_speed_kph"])

    truth = bool((local["avg_speed_kph"] < 65).sum() > len(local) / 2)

    if truth:
        expl = f"Most vehicles have an average speed of less than 65 kph."
    else:
        expl = f"Not most vehicles have an average speed of less than 65 kph."

    return truth, expl

def stmt_4(df: pd.DataFrame):
    """4. If a vehicle is a bus, then its fuel used is greater than 20 liters."""
    needed = ["vehicle_type", "fuel_used_l"]
    missing = set(needed) - set(df.columns)
    if missing:
        return False, f"Missing required columns: {missing}"

    local = df.dropna(subset=needed).copy()
    local["fuel_used_l"] = pd.to_numeric(local["fuel_used_l"], errors="coerce")
    local = local.dropna(subset=["fuel_used_l"])

    vehicle_type_norm = local["vehicle_type"].astype(str).str.strip().str.lower()
    bus = vehicle_type_norm.eq("bus")

    antecedent = bus
    consequent = local["fuel_used_l"] > 20

    viol = local[antecedent & ~(consequent)]

    truth = bool(viol.empty)

    if truth:
        expl = f"No violations found. Checked {len(local[bus])} buses."
    else:
        preview = viol[needed].to_dict(orient="records")
        expl = f"Found {len(viol)} violating rows. Violating rows: {preview}."

    return truth, expl

def stmt_5(df: pd.DataFrame):
    """5. No trucks in the data have a delay time of more than 22 minutes."""
    needed = ["vehicle_type", "delay_minutes"]
    missing = set(needed) - set(df.columns)
    if missing:
        return False, f"Missing required columns: {missing}"

    local = df.dropna(subset=needed).copy()
    local["delay_minutes"] = pd.to_numeric(local["delay_minutes"], errors="coerce")
    local = local.dropna(subset=["delay_minutes"])

    vehicle_type_norm = local["vehicle_type"].astype(str).str.strip().str.lower()
    truck = vehicle_type_norm.eq("truck")

    truth = bool((local[truck]["delay_minutes"] <= 22).all())

    if truth:
        expl = f"No trucks have a delay time of more than 22 minutes."
    else:
        preview = local[truck][local[truck]["delay_minutes"] > 22][needed].to_dict(orient="records")
        expl = f"Found {len(local[truck][local[truck]['delay_minutes'] > 22])} violating rows. Violating rows: {preview}."

    return truth, expl

def stmt_6(df: pd.DataFrame):
    """6. All vehicles that traveled in clear weather have a delay time of less than 22 minutes."""
    needed = ["weather", "delay_minutes"]
    missing = set(needed) - set(df.columns)
    if missing:
        return False, f"Missing required columns: {missing}"

    local = df.dropna(subset=needed).copy()
    local["delay_minutes"] = pd.to_numeric(local["delay_minutes"], errors="coerce")
    local = local.dropna(subset=["delay_minutes"])

    weather_norm = local["weather"].astype(str).str.strip().str.lower()
    clear = weather_norm.eq("clear")

    truth = bool((local[clear]["delay_minutes"] < 22).all())

    if truth:
        expl = f"All vehicles that traveled in clear weather have a delay time of less than 22 minutes."
    else:
        preview = local[clear][local[clear]["delay_minutes"] >= 22][needed].to_dict(orient="records")
        expl = f"Found {len(local[clear][local[clear]['delay_minutes'] >= 22])} violating rows. Violating rows: {preview}."

    return truth, expl

def stmt_7(df: pd.DataFrame):
    """7. There exists at least one vehicle that traveled in windy weather and had a delay time of 16 minutes."""
    needed = ["weather", "delay_minutes"]
    missing = set(needed) - set(df.columns)
    if missing:
        return False, f"Missing required columns: {missing}"

    local = df.dropna(subset=needed).copy()
    local["delay_minutes"] = pd.to_numeric(local["delay_minutes"], errors="coerce")
    local = local.dropna(subset=["delay_minutes"])

    weather_norm = local["weather"].astype(str).str.strip().str.lower()
    windy = weather_norm.eq("windy")

    truth = bool((local[windy]["delay_minutes"] == 16).any())

    if truth:
        expl = f"Found at least one vehicle that traveled in windy weather and had a delay time of 16 minutes."
    else:
        expl = f"No vehicles traveled in windy weather and had a delay time of 16 minutes."

    return truth, expl

def stmt_8(df: pd.DataFrame):
    """8. Most vehicles in the data have a fuel used of less than 30 liters."""
    needed = ["fuel_used_l"]
    missing = set(needed) - set(df.columns)
    if missing:
        return False, f"Missing required columns: {missing}"

    local = df.dropna(subset=needed).copy()
    local["fuel_used_l"] = pd.to_numeric(local["fuel_used_l"], errors="coerce")
    local = local.dropna(subset=["fuel_used_l"])

    truth = bool((local["fuel_used_l"] < 30).sum() > len(local) / 2)

    if truth:
        expl = f"Most vehicles have a fuel used of less than 30 liters."
    else:
        expl = f"Not most vehicles have a fuel used of less than 30 liters."

    return truth, expl

def stmt_9(df: pd.DataFrame):
    """9. If a vehicle is a van, then its average speed is less than 70 kph."""
    needed = ["vehicle_type", "avg_speed_kph"]
    missing = set(needed) - set(df.columns)
    if missing:
        return False, f"Missing required columns: {missing}"

    local = df.dropna(subset=needed).copy()
    local["avg_speed_kph"] = pd.to_numeric(local["avg_speed_kph"], errors="coerce")
    local = local.dropna(subset=["avg_speed_kph"])

    vehicle_type_norm = local["vehicle_type"].astype(str).str.strip().str.lower()
    van = vehicle_type_norm.eq("van")

    antecedent = van
    consequent = local["avg_speed_kph"] < 70

    viol = local[antecedent & ~(consequent)]

    truth = bool(viol.empty)

    if truth:
        expl = f"No violations found. Checked {len(local[van])} vans."
    else:
        preview = viol[needed].to_dict(orient="records")
        expl = f"Found {len(viol)} violating rows. Violating rows: {preview}."

    return truth, expl

def stmt_10(df: pd.DataFrame):
    """10. All vehicles that traveled a distance of over 200 km have a fuel used of more than 15 liters."""
    needed = ["distance_km", "fuel_used_l"]
    missing = set(needed) - set(df.columns)
    if missing:
        return False, f"Missing required columns: {missing}"

    local = df.dropna(subset=needed).copy()
    local["distance_km"] = pd.to_numeric(local["distance_km"], errors="coerce")
    local["fuel_used_l"] = pd.to_numeric(local["fuel_used_l"], errors="coerce")
    local = local.dropna(subset=["distance_km", "fuel_used_l"])

    truth = bool((local[local["distance_km"] > 200]["fuel_used_l"] > 15).all())

    if truth:
        expl = f"All vehicles that traveled a distance of over 200 km have a fuel used of more than 15 liters."
    else:
        preview = local[(local["distance_km"] > 200) & (local["fuel_used_l"] <= 15)][needed].to_dict(orient="records")
        expl = f"Found {len(local[(local['distance_km'] > 200) & (local['fuel_used_l'] <= 15)])} violating rows. Violating rows: {preview}."

    return truth, expl

def stmt_11(df: pd.DataFrame):
    """11. There exists at least one bus that traveled a distance of over 180 km."""
    needed = ["vehicle_type", "distance_km"]
    missing = set(needed) - set(df.columns)
    if missing:
        return False, f"Missing required columns: {missing}"

    local = df.dropna(subset=needed).copy()
    local["distance_km"] = pd.to_numeric(local["distance_km"], errors="coerce")
    local = local.dropna(subset=["distance_km"])

    vehicle_type_norm = local["vehicle_type"].astype(str).str.strip().str.lower()
    bus = vehicle_type_norm.eq("bus")

    truth = bool((local[bus]["distance_km"] > 180).any())

    if truth:
        expl = f"Found at least one bus that traveled a distance of over 180 km."
    else:
        expl = f"No buses traveled a distance of over 180 km."

    return truth, expl

def stmt_12(df: pd.DataFrame):
    """12. No vehicles in the data have an average speed of more than 70 kph."""
    needed = ["avg_speed_kph"]
    missing = set(needed) - set(df.columns)
    if missing:
        return False, f"Missing required columns: {missing}"

    local = df.dropna(subset=needed).copy()
    local["avg_speed_kph"] = pd.to_numeric(local["avg_speed_kph"], errors="coerce")
    local = local.dropna(subset=["avg_speed_kph"])

    truth = bool((local["avg_speed_kph"] <= 70).all())

    if truth:
        expl = f"No vehicles have an average speed of more than 70 kph."
    else:
        preview = local[local["avg_speed_kph"] > 70][needed].to_dict(orient="records")
        expl = f"Found {len(local[local['avg_speed_kph'] > 70])} violating rows. Violating rows: {preview}."

    return truth, expl

def stmt_13(df: pd.DataFrame):
    """13. All trucks in the data have a distance traveled of less than 240 km."""
    needed = ["vehicle_type", "distance_km"]
    missing = set(needed) - set(df.columns)
    if missing:
        return False, f"Missing required columns: {missing}"

    local = df.dropna(subset=needed).copy()
    local["distance_km"] = pd.to_numeric(local["distance_km"], errors="coerce")
    local = local.dropna(subset=["distance_km"])

    vehicle_type_norm = local["vehicle_type"].astype(str).str.strip().str.lower()
    truck = vehicle_type_norm.eq("truck")

    truth = bool((local[truck]["distance_km"] < 240).all())

    if truth:
        expl = f"All trucks have a distance traveled of less than 240 km."
    else:
        preview = local[truck][local[truck]["distance_km"] >= 240][needed].to_dict(orient="records")
        expl = f"Found {len(local[truck][local[truck]['distance_km'] >= 240])} violating rows. Violating rows: {preview}."

    return truth, expl

def stmt_14(df: pd.DataFrame):
    """14. Most vehicles in the data have a delay time of less than 20 minutes."""
    needed = ["delay_minutes"]
    missing = set(needed) - set(df.columns)
    if missing:
        return False, f"Missing required columns: {missing}"

    local = df.dropna(subset=needed).copy()
    local["delay_minutes"] = pd.to_numeric(local["delay_minutes"], errors="coerce")
    local = local.dropna(subset=["delay_minutes"])

    truth = bool((local["delay_minutes"] < 20).sum() > len(local) / 2)

    if truth:
        expl = f"Most vehicles have a delay time of less than 20 minutes."
    else:
        expl = f"Not most vehicles have a delay time of less than 20 minutes."

    return truth, expl

def stmt_15(df: pd.DataFrame):
    """15. If a vehicle traveled in rainy weather, then its delay time is greater than 10 minutes."""
    needed = ["weather", "delay_minutes"]
    missing = set(needed) - set(df.columns)
    if missing:
        return False, f"Missing required columns: {missing}"

    local = df.dropna(subset=needed).copy()
    local["delay_minutes"] = pd.to_numeric(local["delay_minutes"], errors="coerce")
    local = local.dropna(subset=["delay_minutes"])

    weather_norm = local["weather"].astype(str).str.strip().str.lower()
    rainy = weather_norm.eq("rainy")

    antecedent = rainy
    consequent = local["delay_minutes"] > 10

    viol = local[antecedent & ~(consequent)]

    truth = bool(viol.empty)

    if truth:
        expl = f"No violations found. Checked {len(local[rainy])} vehicles that traveled in rainy weather."
    else:
        preview = viol[needed].to_dict(orient="records")
        expl = f"Found {len(viol)} violating rows. Violating rows: {preview}."

    return truth, expl

def stmt_16(df: pd.DataFrame):
    """16. There exists at least one vehicle that traveled in cloudy weather and had a delay time of 4 minutes."""
    needed = ["weather", "delay_minutes"]
    missing = set(needed) - set(df.columns)
    if missing:
        return False, f"Missing required columns: {missing}"

    local = df.dropna(subset=needed).copy()
    local["delay_minutes"] = pd.to_numeric(local["delay_minutes"], errors="coerce")
    local = local.dropna(subset=["delay_minutes"])

    weather_norm = local["weather"].astype(str).str.strip().str.lower()
    cloudy = weather_norm.eq("cloudy")

    truth = bool((local[cloudy]["delay_minutes"] == 4).any())

    if truth:
        expl = f"Found at least one vehicle that traveled in cloudy weather and had a delay time of 4 minutes."
    else:
        expl = f"No vehicles traveled in cloudy weather and had a delay time of 4 minutes."

    return truth, expl

def stmt_17(df: pd.DataFrame):
    """17. All vehicles that have a fuel used of more than 40 liters have a distance traveled of over 150 km."""
    needed = ["fuel_used_l", "distance_km"]
    missing = set(needed) - set(df.columns)
    if missing:
        return False, f"Missing required columns: {missing}"

    local = df.dropna(subset=needed).copy()
    local["fuel_used_l"] = pd.to_numeric(local["fuel_used_l"], errors="coerce")
    local["distance_km"] = pd.to_numeric(local["distance_km"], errors="coerce")
    local = local.dropna(subset=["fuel_used_l", "distance_km"])

    truth = bool((local[local["fuel_used_l"] > 40]["distance_km"] > 150).all())

    if truth:
        expl = f"All vehicles that have a fuel used of more than 40 liters have a distance traveled of over 150 km."
    else:
        preview = local[(local["fuel_used_l"] > 40) & (local["distance_km"] <= 150)][needed].to_dict(orient="records")
        expl = f"Found {len(local[(local['fuel_used_l'] > 40) & (local['distance_km'] <= 150)])} violating rows. Violating rows: {preview}."

    return truth, expl

def stmt_18(df: pd.DataFrame):
    """18. No buses in the data have a fuel used of less than 20 liters."""
    needed = ["vehicle_type", "fuel_used_l"]
    missing = set(needed) - set(df.columns)
    if missing:
        return False, f"Missing required columns: {missing}"

    local = df.dropna(subset=needed).copy()
    local["fuel_used_l"] = pd.to_numeric(local["fuel_used_l"], errors="coerce")
    local = local.dropna(subset=["fuel_used_l"])

    vehicle_type_norm = local["vehicle_type"].astype(str).str.strip().str.lower()
    bus = vehicle_type_norm.eq("bus")

    truth = bool((local[bus]["fuel_used_l"] >= 20).all())

    if truth:
        expl = f"No buses have a fuel used of less than 20 liters."
    else:
        preview = local[bus][local[bus]["fuel_used_l"] < 20][needed].to_dict(orient="records")
        expl = f"Found {len(local[bus][local[bus]['fuel_used_l'] < 20])} violating rows. Violating rows: {preview}."

    return truth, expl

def stmt_19(df: pd.DataFrame):
    """19. Most vehicles in the data have an average speed of more than 45 kph."""
    needed = ["avg_speed_kph"]
    missing = set(needed) - set(df.columns)
    if missing:
        return False, f"Missing required columns: {missing}"

    local = df.dropna(subset=needed).copy()
    local["avg_speed_kph"] = pd.to_numeric(local["avg_speed_kph"], errors="coerce")
    local = local.dropna(subset=["avg_speed_kph"])

    truth = bool((local["avg_speed_kph"] > 45).sum() > len(local) / 2)

    if truth:
        expl = f"Most vehicles have an average speed of more than 45 kph."
    else:
        expl = f"Not most vehicles have an average speed of more than 45 kph."

    return truth, expl

def stmt_20(df: pd.DataFrame):
    """20. If a vehicle is a truck, then its fuel used is greater than 10 liters."""
    needed = ["vehicle_type", "fuel_used_l"]
    missing = set(needed) - set(df.columns)
    if missing:
        return False, f"Missing required columns: {missing}"

    local = df.dropna(subset=needed).copy()
    local["fuel_used_l"] = pd.to_numeric(local["fuel_used_l"], errors="coerce")
    local = local.dropna(subset=["fuel_used_l"])

    vehicle_type_norm = local["vehicle_type"].astype(str).str.strip().str.lower()
    truck = vehicle_type_norm.eq("truck")

    antecedent = truck
    consequent = local["fuel_used_l"] > 10

    viol = local[antecedent & ~(consequent)]

    truth = bool(viol.empty)

    if truth:
        expl = f"No violations found. Checked {len(local[truck])} trucks."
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
    main("./GPT-3-Tables/table_53.csv")