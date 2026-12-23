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

    truth = bool((local[bus]["distance_km"] > 200).any())

    if truth:
        expl = f"Found at least one bus that traveled more than 200 km."
    else:
        expl = f"No bus traveled more than 200 km."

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

    truth = bool((local["avg_speed_kph"] < 60).sum() > len(local) / 2)

    if truth:
        expl = f"Most vehicles have an average speed of less than 60 kph."
    else:
        expl = f"Not most vehicles have an average speed of less than 60 kph."

    return truth, expl

def stmt_4(df: pd.DataFrame):
    """4. If a vehicle is a van, then its fuel used is less than 50 liters."""
    needed = ["vehicle_type", "fuel_used_l"]
    missing = set(needed) - set(df.columns)
    if missing:
        return False, f"Missing required columns: {missing}"

    local = df.dropna(subset=needed).copy()
    local["fuel_used_l"] = pd.to_numeric(local["fuel_used_l"], errors="coerce")
    local = local.dropna(subset=["fuel_used_l"])

    vehicle_type_norm = local["vehicle_type"].astype(str).str.strip().str.lower()
    van = vehicle_type_norm.eq("van")

    antecedent = van
    consequent = local["fuel_used_l"] < 50

    viol = local[antecedent & ~(consequent)]

    truth = bool(viol.empty)

    if truth:
        expl = f"No violations found. Checked {len(local[van])} vans."
    else:
        preview = viol[needed].to_dict(orient="records")
        expl = f"Found {len(viol)} violating rows. Violating rows: {preview}."

    return truth, expl

def stmt_5(df: pd.DataFrame):
    """5. No vehicle in the data has a delay of more than 30 minutes in clear weather."""
    needed = ["delay_minutes", "weather"]
    missing = set(needed) - set(df.columns)
    if missing:
        return False, f"Missing required columns: {missing}"

    local = df.dropna(subset=needed).copy()
    local["delay_minutes"] = pd.to_numeric(local["delay_minutes"], errors="coerce")
    local = local.dropna(subset=["delay_minutes"])

    weather_norm = local["weather"].astype(str).str.strip().str.lower()
    clear_weather = weather_norm.eq("clear")

    antecedent = clear_weather
    consequent = local["delay_minutes"] <= 30

    viol = local[antecedent & ~(consequent)]

    truth = bool(viol.empty)

    if truth:
        expl = f"No violations found. Checked {len(local[clear_weather])} rows in clear weather."
    else:
        preview = viol[needed].to_dict(orient="records")
        expl = f"Found {len(viol)} violating rows. Violating rows: {preview}."

    return truth, expl

def stmt_6(df: pd.DataFrame):
    """6. All trucks in the data have a distance traveled of more than 130 km."""
    needed = ["vehicle_type", "distance_km"]
    missing = set(needed) - set(df.columns)
    if missing:
        return False, f"Missing required columns: {missing}"

    local = df.dropna(subset=needed).copy()
    local["distance_km"] = pd.to_numeric(local["distance_km"], errors="coerce")
    local = local.dropna(subset=["distance_km"])

    vehicle_type_norm = local["vehicle_type"].astype(str).str.strip().str.lower()
    truck = vehicle_type_norm.eq("truck")

    truth = bool((local[truck]["distance_km"] > 130).all())

    if truth:
        expl = f"All trucks have a distance traveled of more than 130 km."
    else:
        preview = local[truck][local[truck]["distance_km"] <= 130][needed].to_dict(orient="records")
        expl = f"Found {len(local[truck][local[truck]['distance_km'] <= 130])} violating rows. Violating rows: {preview}."

    return truth, expl

def stmt_7(df: pd.DataFrame):
    """7. There exists at least one vehicle that traveled more than 150 km in windy weather."""
    needed = ["distance_km", "weather"]
    missing = set(needed) - set(df.columns)
    if missing:
        return False, f"Missing required columns: {missing}"

    local = df.dropna(subset=needed).copy()
    local["distance_km"] = pd.to_numeric(local["distance_km"], errors="coerce")
    local = local.dropna(subset=["distance_km"])

    weather_norm = local["weather"].astype(str).str.strip().str.lower()
    windy_weather = weather_norm.eq("windy")

    truth = bool((local[windy_weather]["distance_km"] > 150).any())

    if truth:
        expl = f"Found at least one vehicle that traveled more than 150 km in windy weather."
    else:
        expl = f"No vehicle traveled more than 150 km in windy weather."

    return truth, expl

def stmt_8(df: pd.DataFrame):
    """8. Most buses in the data have a fuel used of more than 10 liters."""
    needed = ["vehicle_type", "fuel_used_l"]
    missing = set(needed) - set(df.columns)
    if missing:
        return False, f"Missing required columns: {missing}"

    local = df.dropna(subset=needed).copy()
    local["fuel_used_l"] = pd.to_numeric(local["fuel_used_l"], errors="coerce")
    local = local.dropna(subset=["fuel_used_l"])

    vehicle_type_norm = local["vehicle_type"].astype(str).str.strip().str.lower()
    bus = vehicle_type_norm.eq("bus")

    truth = bool((local[bus]["fuel_used_l"] > 10).sum() > len(local[bus]) / 2)

    if truth:
        expl = f"Most buses have a fuel used of more than 10 liters."
    else:
        expl = f"Not most buses have a fuel used of more than 10 liters."

    return truth, expl

def stmt_9(df: pd.DataFrame):
    """9. If a vehicle has an average speed of more than 60 kph, then its delay is less than 20 minutes."""
    needed = ["avg_speed_kph", "delay_minutes"]
    missing = set(needed) - set(df.columns)
    if missing:
        return False, f"Missing required columns: {missing}"

    local = df.dropna(subset=needed).copy()
    local["avg_speed_kph"] = pd.to_numeric(local["avg_speed_kph"], errors="coerce")
    local["delay_minutes"] = pd.to_numeric(local["delay_minutes"], errors="coerce")
    local = local.dropna(subset=["avg_speed_kph", "delay_minutes"])

    antecedent = local["avg_speed_kph"] > 60
    consequent = local["delay_minutes"] < 20

    viol = local[antecedent & ~(consequent)]

    truth = bool(viol.empty)

    if truth:
        expl = f"No violations found. Checked {len(local[antecedent])} rows."
    else:
        preview = viol[needed].to_dict(orient="records")
        expl = f"Found {len(viol)} violating rows. Violating rows: {preview}."

    return truth, expl

def stmt_10(df: pd.DataFrame):
    """10. All vehicles in the data that have a delay of more than 20 minutes have an average speed of less than 55 kph."""
    needed = ["avg_speed_kph", "delay_minutes"]
    missing = set(needed) - set(df.columns)
    if missing:
        return False, f"Missing required columns: {missing}"

    local = df.dropna(subset=needed).copy()
    local["avg_speed_kph"] = pd.to_numeric(local["avg_speed_kph"], errors="coerce")
    local["delay_minutes"] = pd.to_numeric(local["delay_minutes"], errors="coerce")
    local = local.dropna(subset=["avg_speed_kph", "delay_minutes"])

    antecedent = local["delay_minutes"] > 20
    consequent = local["avg_speed_kph"] < 55

    viol = local[antecedent & ~(consequent)]

    truth = bool(viol.empty)

    if truth:
        expl = f"No violations found. Checked {len(local[antecedent])} rows."
    else:
        preview = viol[needed].to_dict(orient="records")
        expl = f"Found {len(viol)} violating rows. Violating rows: {preview}."

    return truth, expl

def stmt_11(df: pd.DataFrame):
    """11. There exists at least one vehicle that used more than 40 liters of fuel."""
    needed = ["fuel_used_l"]
    missing = set(needed) - set(df.columns)
    if missing:
        return False, f"Missing required columns: {missing}"

    local = df.dropna(subset=needed).copy()
    local["fuel_used_l"] = pd.to_numeric(local["fuel_used_l"], errors="coerce")
    local = local.dropna(subset=["fuel_used_l"])

    truth = bool((local["fuel_used_l"] > 40).any())

    if truth:
        expl = f"Found at least one vehicle that used more than 40 liters of fuel."
    else:
        expl = f"No vehicle used more than 40 liters of fuel."

    return truth, expl

def stmt_12(df: pd.DataFrame):
    """12. No vehicle in the data has an average speed of more than 65 kph in cloudy weather."""
    needed = ["avg_speed_kph", "weather"]
    missing = set(needed) - set(df.columns)
    if missing:
        return False, f"Missing required columns: {missing}"

    local = df.dropna(subset=needed).copy()
    local["avg_speed_kph"] = pd.to_numeric(local["avg_speed_kph"], errors="coerce")
    local = local.dropna(subset=["avg_speed_kph"])

    weather_norm = local["weather"].astype(str).str.strip().str.lower()
    cloudy_weather = weather_norm.eq("cloudy")

    antecedent = cloudy_weather
    consequent = local["avg_speed_kph"] <= 65

    viol = local[antecedent & ~(consequent)]

    truth = bool(viol.empty)

    if truth:
        expl = f"No violations found. Checked {len(local[cloudy_weather])} rows in cloudy weather."
    else:
        preview = viol[needed].to_dict(orient="records")
        expl = f"Found {len(viol)} violating rows. Violating rows: {preview}."

    return truth, expl

def stmt_13(df: pd.DataFrame):
    """13. All vehicles in the data that have a distance traveled of more than 200 km have a fuel used of more than 20 liters."""
    needed = ["distance_km", "fuel_used_l"]
    missing = set(needed) - set(df.columns)
    if missing:
        return False, f"Missing required columns: {missing}"

    local = df.dropna(subset=needed).copy()
    local["distance_km"] = pd.to_numeric(local["distance_km"], errors="coerce")
    local["fuel_used_l"] = pd.to_numeric(local["fuel_used_l"], errors="coerce")
    local = local.dropna(subset=["distance_km", "fuel_used_l"])

    antecedent = local["distance_km"] > 200
    consequent = local["fuel_used_l"] > 20

    viol = local[antecedent & ~(consequent)]

    truth = bool(viol.empty)

    if truth:
        expl = f"No violations found. Checked {len(local[antecedent])} rows."
    else:
        preview = viol[needed].to_dict(orient="records")
        expl = f"Found {len(viol)} violating rows. Violating rows: {preview}."

    return truth, expl

def stmt_14(df: pd.DataFrame):
    """14. Most vehicles in the data have a delay of more than 10 minutes."""
    needed = ["delay_minutes"]
    missing = set(needed) - set(df.columns)
    if missing:
        return False, f"Missing required columns: {missing}"

    local = df.dropna(subset=needed).copy()
    local["delay_minutes"] = pd.to_numeric(local["delay_minutes"], errors="coerce")
    local = local.dropna(subset=["delay_minutes"])

    truth = bool((local["delay_minutes"] > 10).sum() > len(local) / 2)

    if truth:
        expl = f"Most vehicles have a delay of more than 10 minutes."
    else:
        expl = f"Not most vehicles have a delay of more than 10 minutes."

    return truth, expl

def stmt_15(df: pd.DataFrame):
    """15. If a vehicle is a bus, then its average speed is less than 65 kph."""
    needed = ["vehicle_type", "avg_speed_kph"]
    missing = set(needed) - set(df.columns)
    if missing:
        return False, f"Missing required columns: {missing}"

    local = df.dropna(subset=needed).copy()
    local["avg_speed_kph"] = pd.to_numeric(local["avg_speed_kph"], errors="coerce")
    local = local.dropna(subset=["avg_speed_kph"])

    vehicle_type_norm = local["vehicle_type"].astype(str).str.strip().str.lower()
    bus = vehicle_type_norm.eq("bus")

    antecedent = bus
    consequent = local["avg_speed_kph"] < 65

    viol = local[antecedent & ~(consequent)]

    truth = bool(viol.empty)

    if truth:
        expl = f"No violations found. Checked {len(local[bus])} buses."
    else:
        preview = viol[needed].to_dict(orient="records")
        expl = f"Found {len(viol)} violating rows. Violating rows: {preview}."

    return truth, expl

def stmt_16(df: pd.DataFrame):
    """16. There exists at least one vehicle that traveled more than 100 km in clear weather."""
    needed = ["distance_km", "weather"]
    missing = set(needed) - set(df.columns)
    if missing:
        return False, f"Missing required columns: {missing}"

    local = df.dropna(subset=needed).copy()
    local["distance_km"] = pd.to_numeric(local["distance_km"], errors="coerce")
    local = local.dropna(subset=["distance_km"])

    weather_norm = local["weather"].astype(str).str.strip().str.lower()
    clear_weather = weather_norm.eq("clear")

    truth = bool((local[clear_weather]["distance_km"] > 100).any())

    if truth:
        expl = f"Found at least one vehicle that traveled more than 100 km in clear weather."
    else:
        expl = f"No vehicle traveled more than 100 km in clear weather."

    return truth, expl

def stmt_17(df: pd.DataFrame):
    """17. All vehicles in the data that have a fuel used of more than 30 liters have a distance traveled of more than 150 km."""
    needed = ["distance_km", "fuel_used_l"]
    missing = set(needed) - set(df.columns)
    if missing:
        return False, f"Missing required columns: {missing}"

    local = df.dropna(subset=needed).copy()
    local["distance_km"] = pd.to_numeric(local["distance_km"], errors="coerce")
    local["fuel_used_l"] = pd.to_numeric(local["fuel_used_l"], errors="coerce")
    local = local.dropna(subset=["distance_km", "fuel_used_l"])

    antecedent = local["fuel_used_l"] > 30
    consequent = local["distance_km"] > 150

    viol = local[antecedent & ~(consequent)]

    truth = bool(viol.empty)

    if truth:
        expl = f"No violations found. Checked {len(local[antecedent])} rows."
    else:
        preview = viol[needed].to_dict(orient="records")
        expl = f"Found {len(viol)} violating rows. Violating rows: {preview}."

    return truth, expl

def stmt_18(df: pd.DataFrame):
    """18. No vehicle in the data has a delay of less than 5 minutes in rainy weather."""
    needed = ["delay_minutes", "weather"]
    missing = set(needed) - set(df.columns)
    if missing:
        return False, f"Missing required columns: {missing}"

    local = df.dropna(subset=needed).copy()
    local["delay_minutes"] = pd.to_numeric(local["delay_minutes"], errors="coerce")
    local = local.dropna(subset=["delay_minutes"])

    weather_norm = local["weather"].astype(str).str.strip().str.lower()
    rainy_weather = weather_norm.eq("rainy")

    antecedent = rainy_weather
    consequent = local["delay_minutes"] >= 5

    viol = local[antecedent & ~(consequent)]

    truth = bool(viol.empty)

    if truth:
        expl = f"No violations found. Checked {len(local[rainy_weather])} rows in rainy weather."
    else:
        preview = viol[needed].to_dict(orient="records")
        expl = f"Found {len(viol)} violating rows. Violating rows: {preview}."

    return truth, expl

def stmt_19(df: pd.DataFrame):
    """19. Most vehicles in the data have an average speed of less than 55 kph in windy weather."""
    needed = ["avg_speed_kph", "weather"]
    missing = set(needed) - set(df.columns)
    if missing:
        return False, f"Missing required columns: {missing}"

    local = df.dropna(subset=needed).copy()
    local["avg_speed_kph"] = pd.to_numeric(local["avg_speed_kph"], errors="coerce")
    local = local.dropna(subset=["avg_speed_kph"])

    weather_norm = local["weather"].astype(str).str.strip().str.lower()
    windy_weather = weather_norm.eq("windy")

    truth = bool((local[windy_weather]["avg_speed_kph"] < 55).sum() > len(local[windy_weather]) / 2)

    if truth:
        expl = f"Most vehicles have an average speed of less than 55 kph in windy weather."
    else:
        expl = f"Not most vehicles have an average speed of less than 55 kph in windy weather."

    return truth, expl

def stmt_20(df: pd.DataFrame):
    """20. If a vehicle has a distance traveled of more than 150 km, then its fuel used is more than 10 liters."""
    needed = ["distance_km", "fuel_used_l"]
    missing = set(needed) - set(df.columns)
    if missing:
        return False, f"Missing required columns: {missing}"

    local = df.dropna(subset=needed).copy()
    local["distance_km"] = pd.to_numeric(local["distance_km"], errors="coerce")
    local["fuel_used_l"] = pd.to_numeric(local["fuel_used_l"], errors="coerce")
    local = local.dropna(subset=["distance_km", "fuel_used_l"])

    antecedent = local["distance_km"] > 150
    consequent = local["fuel_used_l"] > 10

    viol = local[antecedent & ~(consequent)]

    truth = bool(viol.empty)

    if truth:
        expl = f"No violations found. Checked {len(local[antecedent])} rows."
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
    main("./GPT-3-Tables/table_43.csv")