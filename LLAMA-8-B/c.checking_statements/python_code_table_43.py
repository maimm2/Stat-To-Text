import pandas as pd

def print_result(statement_no: int, description: str, truth: bool, explanation: str):
    status = "TRUE" if truth else "FALSE"
    print(f"\nStatement {statement_no}: {status}")
    print(f"  - {description}")
    print(f"  - Explanation: {explanation}")

def stmt_1(df: pd.DataFrame):
    """1. All bus routes have an average speed less than 60 kph."""

    needed = ["vehicle_type", "avg_speed_kph"]
    missing = set(needed) - set(df.columns)
    if missing:
        return False, f"Missing required columns: {missing}"

    local = df.dropna(subset=needed).copy()
    local["avg_speed_kph"] = pd.to_numeric(local["avg_speed_kph"], errors="coerce")
    local = local.dropna(subset=["avg_speed_kph"])

    bus_routes = local[local["vehicle_type"].astype(str).str.strip().eq("bus")]
    truth = bool(bus_routes["avg_speed_kph"].lt(60).all())

    if truth:
        expl = f"No violations found. Checked {len(bus_routes)} bus routes."
    else:
        preview = bus_routes[["vehicle_type", "avg_speed_kph"]].to_dict(orient="records")
        expl = f"Found {len(bus_routes)} violating bus routes. Violating bus routes: {preview}."

    return truth, expl

def stmt_2(df: pd.DataFrame):
    """2. There exists at least one van route with a delay of 24 minutes."""

    needed = ["vehicle_type", "delay_minutes"]
    missing = set(needed) - set(df.columns)
    if missing:
        return False, f"Missing required columns: {missing}"

    local = df.dropna(subset=needed).copy()
    local["delay_minutes"] = pd.to_numeric(local["delay_minutes"], errors="coerce")
    local = local.dropna(subset=["delay_minutes"])

    van_routes = local[local["vehicle_type"].astype(str).str.strip().eq("van")]
    truth = bool(van_routes["delay_minutes"].eq(24).any())

    if truth:
        expl = f"No violations found. Checked {len(van_routes)} van routes."
    else:
        preview = van_routes[["vehicle_type", "delay_minutes"]].to_dict(orient="records")
        expl = f"Found {len(van_routes)} violating van routes. Violating van routes: {preview}."

    return truth, expl

def stmt_3(df: pd.DataFrame):
    """3. For all routes with a delay of 25 minutes, the weather is either rainy or windy."""

    needed = ["delay_minutes", "weather"]
    missing = set(needed) - set(df.columns)
    if missing:
        return False, f"Missing required columns: {missing}"

    local = df.dropna(subset=needed).copy()
    local["delay_minutes"] = pd.to_numeric(local["delay_minutes"], errors="coerce")
    local = local.dropna(subset=["delay_minutes"])

    local["weather"] = local["weather"].astype(str).str.strip().str.lower()
    weather_ok = local["weather"].isin(["rainy", "windy"])

    viol = local[(local["delay_minutes"].eq(25)) & ~(weather_ok)]
    truth = bool(viol.empty)

    if truth:
        expl = f"No violations found. Checked {len(local)} routes."
    else:
        preview = viol[["delay_minutes", "weather"]].to_dict(orient="records")
        expl = f"Found {len(viol)} violating rows. Violating rows: {preview}."

    return truth, expl

def stmt_4(df: pd.DataFrame):
    """4. If a route has a delay of 3 minutes, then the weather is not rainy."""

    needed = ["delay_minutes", "weather"]
    missing = set(needed) - set(df.columns)
    if missing:
        return False, f"Missing required columns: {missing}"

    local = df.dropna(subset=needed).copy()
    local["delay_minutes"] = pd.to_numeric(local["delay_minutes"], errors="coerce")
    local = local.dropna(subset=["delay_minutes"])

    local["weather"] = local["weather"].astype(str).str.strip().str.lower()
    weather_ok = local["weather"].isin(["cloudy", "clear", "windy"])

    antecedent = local["delay_minutes"].eq(3)
    consequent = weather_ok
    viol = local[antecedent & ~(consequent)]
    truth = bool(viol.empty)

    if truth:
        expl = f"No violations found. Checked {len(local)} routes."
    else:
        preview = viol[["delay_minutes", "weather"]].to_dict(orient="records")
        expl = f"Found {len(viol)} violating rows. Violating rows: {preview}."

    return truth, expl

def stmt_5(df: pd.DataFrame):
    """5. Most routes have a fuel usage of less than 30 liters."""

    needed = ["fuel_used_l"]
    missing = set(needed) - set(df.columns)
    if missing:
        return False, f"Missing required columns: {missing}"

    local = df.dropna(subset=needed).copy()
    local["fuel_used_l"] = pd.to_numeric(local["fuel_used_l"], errors="coerce")
    local = local.dropna(subset=["fuel_used_l"])

    truth = bool(local["fuel_used_l"].lt(30).value_counts().index[0] == True)

    if truth:
        expl = f"No violations found. Checked {len(local)} routes."
    else:
        preview = local[["fuel_used_l"]].to_dict(orient="records")
        expl = f"Found {len(local)} violating rows. Violating rows: {preview}."

    return truth, expl

def stmt_6(df: pd.DataFrame):
    """6. No routes with a delay of 28 minutes have a weather condition of clear."""

    needed = ["delay_minutes", "weather"]
    missing = set(needed) - set(df.columns)
    if missing:
        return False, f"Missing required columns: {missing}"

    local = df.dropna(subset=needed).copy()
    local["delay_minutes"] = pd.to_numeric(local["delay_minutes"], errors="coerce")
    local = local.dropna(subset=["delay_minutes"])

    local["weather"] = local["weather"].astype(str).str.strip().str.lower()
    weather_ok = local["weather"].isin(["cloudy", "windy", "rainy"])

    viol = local[(local["delay_minutes"].eq(28)) & (weather_ok)]
    truth = bool(viol.empty)

    if truth:
        expl = f"No violations found. Checked {len(local)} routes."
    else:
        preview = viol[["delay_minutes", "weather"]].to_dict(orient="records")
        expl = f"Found {len(viol)} violating rows. Violating rows: {preview}."

    return truth, expl

def stmt_7(df: pd.DataFrame):
    """7. If a route is a bus, then its average speed is less than 55 kph."""

    needed = ["vehicle_type", "avg_speed_kph"]
    missing = set(needed) - set(df.columns)
    if missing:
        return False, f"Missing required columns: {missing}"

    local = df.dropna(subset=needed).copy()
    local["avg_speed_kph"] = pd.to_numeric(local["avg_speed_kph"], errors="coerce")
    local = local.dropna(subset=["avg_speed_kph"])

    antecedent = local["vehicle_type"].astype(str).str.strip().eq("bus")
    consequent = local["avg_speed_kph"].lt(55)

    viol = local[antecedent & ~(consequent)]
    truth = bool(viol.empty)

    if truth:
        expl = f"No violations found. Checked {len(local)} routes."
    else:
        preview = viol[["vehicle_type", "avg_speed_kph"]].to_dict(orient="records")
        expl = f"Found {len(viol)} violating rows. Violating rows: {preview}."

    return truth, expl

def stmt_8(df: pd.DataFrame):
    """8. There exists at least one route with a distance of 200 km."""

    needed = ["distance_km"]
    missing = set(needed) - set(df.columns)
    if missing:
        return False, f"Missing required columns: {missing}"

    local = df.dropna(subset=needed).copy()
    local["distance_km"] = pd.to_numeric(local["distance_km"], errors="coerce")
    local = local.dropna(subset=["distance_km"])

    truth = bool(local["distance_km"].eq(200).any())

    if truth:
        expl = f"No violations found. Checked {len(local)} routes."
    else:
        preview = local[["distance_km"]].to_dict(orient="records")
        expl = f"Found {len(local)} violating rows. Violating rows: {preview}."

    return truth, expl

def stmt_9(df: pd.DataFrame):
    """9. For all routes with a fuel usage of 10 liters, the weather is either clear or cloudy."""

    needed = ["fuel_used_l", "weather"]
    missing = set(needed) - set(df.columns)
    if missing:
        return False, f"Missing required columns: {missing}"

    local = df.dropna(subset=needed).copy()
    local["fuel_used_l"] = pd.to_numeric(local["fuel_used_l"], errors="coerce")
    local = local.dropna(subset=["fuel_used_l"])

    local["weather"] = local["weather"].astype(str).str.strip().str.lower()
    weather_ok = local["weather"].isin(["clear", "cloudy"])

    viol = local[(local["fuel_used_l"].eq(10)) & ~(weather_ok)]
    truth = bool(viol.empty)

    if truth:
        expl = f"No violations found. Checked {len(local)} routes."
    else:
        preview = viol[["fuel_used_l", "weather"]].to_dict(orient="records")
        expl = f"Found {len(viol)} violating rows. Violating rows: {preview}."

    return truth, expl

def stmt_10(df: pd.DataFrame):
    """10. If a route has a delay of 12 minutes, then its weather is not windy."""

    needed = ["delay_minutes", "weather"]
    missing = set(needed) - set(df.columns)
    if missing:
        return False, f"Missing required columns: {missing}"

    local = df.dropna(subset=needed).copy()
    local["delay_minutes"] = pd.to_numeric(local["delay_minutes"], errors="coerce")
    local = local.dropna(subset=["delay_minutes"])

    local["weather"] = local["weather"].astype(str).str.strip().str.lower()
    weather_ok = local["weather"].isin(["cloudy", "clear", "rainy"])

    antecedent = local["delay_minutes"].eq(12)
    consequent = weather_ok
    viol = local[antecedent & ~(consequent)]
    truth = bool(viol.empty)

    if truth:
        expl = f"No violations found. Checked {len(local)} routes."
    else:
        preview = viol[["delay_minutes", "weather"]].to_dict(orient="records")
        expl = f"Found {len(viol)} violating rows. Violating rows: {preview}."

    return truth, expl

def stmt_11(df: pd.DataFrame):
    """11. All routes with a delay of 26 minutes have a weather condition of cloudy."""

    needed = ["delay_minutes", "weather"]
    missing = set(needed) - set(df.columns)
    if missing:
        return False, f"Missing required columns: {missing}"

    local = df.dropna(subset=needed).copy()
    local["delay_minutes"] = pd.to_numeric(local["delay_minutes"], errors="coerce")
    local = local.dropna(subset=["delay_minutes"])

    local["weather"] = local["weather"].astype(str).str.strip().str.lower()
    weather_ok = local["weather"].isin(["cloudy"])

    viol = local[(local["delay_minutes"].eq(26)) & ~(weather_ok)]
    truth = bool(viol.empty)

    if truth:
        expl = f"No violations found. Checked {len(local)} routes."
    else:
        preview = viol[["delay_minutes", "weather"]].to_dict(orient="records")
        expl = f"Found {len(viol)} violating rows. Violating rows: {preview}."

    return truth, expl

def stmt_12(df: pd.DataFrame):
    """12. There exists at least one route with a distance of 150 km."""

    needed = ["distance_km"]
    missing = set(needed) - set(df.columns)
    if missing:
        return False, f"Missing required columns: {missing}"

    local = df.dropna(subset=needed).copy()
    local["distance_km"] = pd.to_numeric(local["distance_km"], errors="coerce")
    local = local.dropna(subset=["distance_km"])

    truth = bool(local["distance_km"].eq(150).any())

    if truth:
        expl = f"No violations found. Checked {len(local)} routes."
    else:
        preview = local[["distance_km"]].to_dict(orient="records")
        expl = f"Found {len(local)} violating rows. Violating rows: {preview}."

    return truth, expl

def stmt_13(df: pd.DataFrame):
    """13. For all routes with a delay of 15 minutes, the weather is clear."""

    needed = ["delay_minutes", "weather"]
    missing = set(needed) - set(df.columns)
    if missing:
        return False, f"Missing required columns: {missing}"

    local = df.dropna(subset=needed).copy()
    local["delay_minutes"] = pd.to_numeric(local["delay_minutes"], errors="coerce")
    local = local.dropna(subset=["delay_minutes"])

    local["weather"] = local["weather"].astype(str).str.strip().str.lower()
    weather_ok = local["weather"].isin(["clear"])

    viol = local[(local["delay_minutes"].eq(15)) & ~(weather_ok)]
    truth = bool(viol.empty)

    if truth:
        expl = f"No violations found. Checked {len(local)} routes."
    else:
        preview = viol[["delay_minutes", "weather"]].to_dict(orient="records")
        expl = f"Found {len(viol)} violating rows. Violating rows: {preview}."

    return truth, expl

def stmt_14(df: pd.DataFrame):
    """14. If a route is a truck, then its average speed is greater than 50 kph."""

    needed = ["vehicle_type", "avg_speed_kph"]
    missing = set(needed) - set(df.columns)
    if missing:
        return False, f"Missing required columns: {missing}"

    local = df.dropna(subset=needed).copy()
    local["avg_speed_kph"] = pd.to_numeric(local["avg_speed_kph"], errors="coerce")
    local = local.dropna(subset=["avg_speed_kph"])

    antecedent = local["vehicle_type"].astype(str).str.strip().eq("truck")
    consequent = local["avg_speed_kph"].gt(50)

    viol = local[antecedent & ~(consequent)]
    truth = bool(viol.empty)

    if truth:
        expl = f"No violations found. Checked {len(local)} routes."
    else:
        preview = viol[["vehicle_type", "avg_speed_kph"]].to_dict(orient="records")
        expl = f"Found {len(viol)} violating rows. Violating rows: {preview}."

    return truth, expl

def stmt_15(df: pd.DataFrame):
    """15. Most routes have a delay of less than 25 minutes."""

    needed = ["delay_minutes"]
    missing = set(needed) - set(df.columns)
    if missing:
        return False, f"Missing required columns: {missing}"

    local = df.dropna(subset=needed).copy()
    local["delay_minutes"] = pd.to_numeric(local["delay_minutes"], errors="coerce")
    local = local.dropna(subset=["delay_minutes"])

    truth = bool(local["delay_minutes"].lt(25).value_counts().index[0] == True)

    if truth:
        expl = f"No violations found. Checked {len(local)} routes."
    else:
        preview = local[["delay_minutes"]].to_dict(orient="records")
        expl = f"Found {len(local)} violating rows. Violating rows: {preview}."

    return truth, expl

def stmt_16(df: pd.DataFrame):
    """16. No routes with a delay of 3 minutes have a weather condition of cloudy."""

    needed = ["delay_minutes", "weather"]
    missing = set(needed) - set(df.columns)
    if missing:
        return False, f"Missing required columns: {missing}"

    local = df.dropna(subset=needed).copy()
    local["delay_minutes"] = pd.to_numeric(local["delay_minutes"], errors="coerce")
    local = local.dropna(subset=["delay_minutes"])

    local["weather"] = local["weather"].astype(str).str.strip().str.lower()
    weather_ok = local["weather"].isin(["clear", "windy", "rainy"])

    viol = local[(local["delay_minutes"].eq(3)) & (weather_ok)]
    truth = bool(viol.empty)

    if truth:
        expl = f"No violations found. Checked {len(local)} routes."
    else:
        preview = viol[["delay_minutes", "weather"]].to_dict(orient="records")
        expl = f"Found {len(viol)} violating rows. Violating rows: {preview}."

    return truth, expl

def stmt_17(df: pd.DataFrame):
    """17. If a route has a fuel usage of 30 liters, then its weather is not clear."""

    needed = ["fuel_used_l", "weather"]
    missing = set(needed) - set(df.columns)
    if missing:
        return False, f"Missing required columns: {missing}"

    local = df.dropna(subset=needed).copy()
    local["fuel_used_l"] = pd.to_numeric(local["fuel_used_l"], errors="coerce")
    local = local.dropna(subset=["fuel_used_l"])

    local["weather"] = local["weather"].astype(str).str.strip().str.lower()
    weather_ok = local["weather"].isin(["cloudy", "windy", "rainy"])

    antecedent = local["fuel_used_l"].eq(30)
    consequent = weather_ok
    viol = local[antecedent & ~(consequent)]
    truth = bool(viol.empty)

    if truth:
        expl = f"No violations found. Checked {len(local)} routes."
    else:
        preview = viol[["fuel_used_l", "weather"]].to_dict(orient="records")
        expl = f"Found {len(viol)} violating rows. Violating rows: {preview}."

    return truth, expl

def stmt_18(df: pd.DataFrame):
    """18. There exists at least one route with a delay of 24 minutes."""

    needed = ["delay_minutes"]
    missing = set(needed) - set(df.columns)
    if missing:
        return False, f"Missing required columns: {missing}"

    local = df.dropna(subset=needed).copy()
    local["delay_minutes"] = pd.to_numeric(local["delay_minutes"], errors="coerce")
    local = local.dropna(subset=["delay_minutes"])

    truth = bool(local["delay_minutes"].eq(24).any())

    if truth:
        expl = f"No violations found. Checked {len(local)} routes."
    else:
        preview = local[["delay_minutes"]].to_dict(orient="records")
        expl = f"Found {len(local)} violating rows. Violating rows: {preview}."

    return truth, expl

def stmt_19(df: pd.DataFrame):
    """19. For all routes with a distance of 200 km, the average speed is less than 55 kph."""

    needed = ["distance_km", "avg_speed_kph"]
    missing = set(needed) - set(df.columns)
    if missing:
        return False, f"Missing required columns: {missing}"

    local = df.dropna(subset=needed).copy()
    local["avg_speed_kph"] = pd.to_numeric(local["avg_speed_kph"], errors="coerce")
    local = local.dropna(subset=["avg_speed_kph"])

    local["distance_km"] = pd.to_numeric(local["distance_km"], errors="coerce")
    local = local.dropna(subset=["distance_km"])

    viol = local[(local["distance_km"].eq(200)) & (local["avg_speed_kph"].gt(55))]
    truth = bool(viol.empty)

    if truth:
        expl = f"No violations found. Checked {len(local)} routes."
    else:
        preview = viol[["distance_km", "avg_speed_kph"]].to_dict(orient="records")
        expl = f"Found {len(viol)} violating rows. Violating rows: {preview}."

    return truth, expl

def stmt_20(df: pd.DataFrame):
    """20. If a route has a delay of 8 minutes, then its weather is not windy."""

    needed = ["delay_minutes", "weather"]
    missing = set(needed) - set(df.columns)
    if missing:
        return False, f"Missing required columns: {missing}"

    local = df.dropna(subset=needed).copy()
    local["delay_minutes"] = pd.to_numeric(local["delay_minutes"], errors="coerce")
    local = local.dropna(subset=["delay_minutes"])

    local["weather"] = local["weather"].astype(str).str.strip().str.lower()
    weather_ok = local["weather"].isin(["cloudy", "clear", "rainy"])

    antecedent = local["delay_minutes"].eq(8)
    consequent = weather_ok
    viol = local[antecedent & ~(consequent)]
    truth = bool(viol.empty)

    if truth:
        expl = f"No violations found. Checked {len(local)} routes."
    else:
        preview = viol[["delay_minutes", "weather"]].to_dict(orient="records")
        expl = f"Found {len(viol)} violating rows. Violating rows: {preview}."

    return truth, expl

def main(file_path: str):
    try:
        df = pd.read_csv(file_path)
    except Exception as e:
        print(f"Error reading file '{file_path}': {e}")
        sys.exit(1)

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
    import sys
    main("/content/drive/MyDrive/RA2026/July_Final_Setup_Results/GPT-3-Tables/table_43.csv")