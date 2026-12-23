import pandas as pd

def print_result(statement_no: int, description: str, truth: bool, explanation: str):
    status = "TRUE" if truth else "FALSE"
    print(f"\nStatement {statement_no}: {status}")
    print(f"  - {description}")
    print(f"  - Explanation: {explanation}")

def stmt_1(df: pd.DataFrame):
    """1. All vehicles in the table are either vans, trucks, or buses."""
    needed = ["vehicle_type"]
    missing = set(needed) - set(df.columns)
    if missing:
        return False, f"Missing required columns: {missing}"

    local = df.copy()
    local["vehicle_type"] = local["vehicle_type"].astype(str).str.strip().str.lower()
    local["vehicle_type"] = local["vehicle_type"].str.isin(["van", "truck", "bus"])

    truth = bool(local["vehicle_type"].all())

    if truth:
        expl = f"All vehicles are either vans, trucks, or buses."
    else:
        preview = local[~local["vehicle_type"]].to_dict(orient="records")
        expl = f"Found {len(local[~local['vehicle_type']])} vehicles that are not vans, trucks, or buses. Violating rows: {preview}."

    return truth, expl

def stmt_2(df: pd.DataFrame):
    """2. There exists at least one vehicle in the table that is a van."""
    needed = ["vehicle_type"]
    missing = set(needed) - set(df.columns)
    if missing:
        return False, f"Missing required columns: {missing}"

    local = df.copy()
    local["vehicle_type"] = local["vehicle_type"].astype(str).str.strip().str.lower()
    local["vehicle_type"] = local["vehicle_type"].str.isin(["van"])

    truth = bool(local["vehicle_type"].any())

    if truth:
        expl = f"There exists at least one van in the table."
    else:
        expl = f"No vans found in the table."

    return truth, expl

def stmt_3(df: pd.DataFrame):
    """3. For all vehicles with a distance traveled greater than 140 km, their average speed is greater than 55 kph."""
    needed = ["distance_km", "avg_speed_kph"]
    missing = set(needed) - set(df.columns)
    if missing:
        return False, f"Missing required columns: {missing}"

    local = df.copy()
    local["distance_km"] = pd.to_numeric(local["distance_km"], errors="coerce")
    local["avg_speed_kph"] = pd.to_numeric(local["avg_speed_kph"], errors="coerce")
    local = local.dropna(subset=needed)

    antecedent = local["distance_km"] > 140
    consequent = local["avg_speed_kph"] > 55

    viol = local[antecedent & ~(consequent)]

    truth = bool(viol.empty)

    if truth:
        expl = f"No violations found. Checked {len(local[antecedent])} applicable rows."
    else:
        preview = viol[["distance_km", "avg_speed_kph"]].to_dict(orient="records")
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

    truth = bool(local["delay_minutes"].lt(20).value_counts().index[0] == True)

    if truth:
        expl = f"Most vehicles have a delay of less than 20 minutes."
    else:
        expl = f"Most vehicles do not have a delay of less than 20 minutes."

    return truth, expl

def stmt_5(df: pd.DataFrame):
    """5. No vehicles in the table have a delay of 0 minutes."""
    needed = ["delay_minutes"]
    missing = set(needed) - set(df.columns)
    if missing:
        return False, f"Missing required columns: {missing}"

    local = df.copy()
    local["delay_minutes"] = pd.to_numeric(local["delay_minutes"], errors="coerce")
    local = local.dropna(subset=needed)

    truth = bool(local["delay_minutes"].ne(0).all())

    if truth:
        expl = f"No vehicles have a delay of 0 minutes."
    else:
        preview = local[local["delay_minutes"] == 0].to_dict(orient="records")
        expl = f"Found {len(local[local['delay_minutes'] == 0])} vehicles with a delay of 0 minutes. Violating rows: {preview}."

    return truth, expl

def stmt_6(df: pd.DataFrame):
    """6. If a vehicle has a delay of more than 20 minutes, then its weather is either rainy or cloudy."""
    needed = ["delay_minutes", "weather"]
    missing = set(needed) - set(df.columns)
    if missing:
        return False, f"Missing required columns: {missing}"

    local = df.copy()
    local["delay_minutes"] = pd.to_numeric(local["delay_minutes"], errors="coerce")
    local["weather"] = local["weather"].astype(str).str.strip().str.lower()
    local["weather"] = local["weather"].str.isin(["rainy", "cloudy"])

    antecedent = local["delay_minutes"] > 20
    consequent = local["weather"]

    viol = local[antecedent & ~(consequent)]

    truth = bool(viol.empty)

    if truth:
        expl = f"No violations found. Checked {len(local[antecedent])} applicable rows."
    else:
        preview = viol[["delay_minutes", "weather"]].to_dict(orient="records")
        expl = f"Found {len(viol)} violating rows. Violating rows: {preview}."

    return truth, expl

def stmt_7(df: pd.DataFrame):
    """7. All vehicles with a fuel usage of more than 30 liters have a delay of more than 10 minutes."""
    needed = ["fuel_used_l", "delay_minutes"]
    missing = set(needed) - set(df.columns)
    if missing:
        return False, f"Missing required columns: {missing}"

    local = df.copy()
    local["fuel_used_l"] = pd.to_numeric(local["fuel_used_l"], errors="coerce")
    local["delay_minutes"] = pd.to_numeric(local["delay_minutes"], errors="coerce")
    local = local.dropna(subset=needed)

    antecedent = local["fuel_used_l"] > 30
    consequent = local["delay_minutes"] > 10

    viol = local[antecedent & ~(consequent)]

    truth = bool(viol.empty)

    if truth:
        expl = f"No violations found. Checked {len(local[antecedent])} applicable rows."
    else:
        preview = viol[["fuel_used_l", "delay_minutes"]].to_dict(orient="records")
        expl = f"Found {len(viol)} violating rows. Violating rows: {preview}."

    return truth, expl

def stmt_8(df: pd.DataFrame):
    """8. There exists at least one vehicle in the table that has a delay of more than 20 minutes."""
    needed = ["delay_minutes"]
    missing = set(needed) - set(df.columns)
    if missing:
        return False, f"Missing required columns: {missing}"

    local = df.copy()
    local["delay_minutes"] = pd.to_numeric(local["delay_minutes"], errors="coerce")
    local = local.dropna(subset=needed)

    truth = bool(local["delay_minutes"].gt(20).any())

    if truth:
        expl = f"There exists at least one vehicle with a delay of more than 20 minutes."
    else:
        expl = f"No vehicles have a delay of more than 20 minutes."

    return truth, expl

def stmt_9(df: pd.DataFrame):
    """9. For all vehicles with an average speed of more than 60 kph, their fuel usage is less than 20 liters."""
    needed = ["avg_speed_kph", "fuel_used_l"]
    missing = set(needed) - set(df.columns)
    if missing:
        return False, f"Missing required columns: {missing}"

    local = df.copy()
    local["avg_speed_kph"] = pd.to_numeric(local["avg_speed_kph"], errors="coerce")
    local["fuel_used_l"] = pd.to_numeric(local["fuel_used_l"], errors="coerce")
    local = local.dropna(subset=needed)

    antecedent = local["avg_speed_kph"] > 60
    consequent = local["fuel_used_l"] < 20

    viol = local[antecedent & ~(consequent)]

    truth = bool(viol.empty)

    if truth:
        expl = f"No violations found. Checked {len(local[antecedent])} applicable rows."
    else:
        preview = viol[["avg_speed_kph", "fuel_used_l"]].to_dict(orient="records")
        expl = f"Found {len(viol)} violating rows. Violating rows: {preview}."

    return truth, expl

def stmt_10(df: pd.DataFrame):
    """10. Most vehicles in the table have a weather condition of either clear or cloudy."""
    needed = ["weather"]
    missing = set(needed) - set(df.columns)
    if missing:
        return False, f"Missing required columns: {missing}"

    local = df.copy()
    local["weather"] = local["weather"].astype(str).str.strip().str.lower()
    local["weather"] = local["weather"].str.isin(["clear", "cloudy"])

    truth = bool(local["weather"].value_counts().index[0] == True)

    if truth:
        expl = f"Most vehicles have a weather condition of either clear or cloudy."
    else:
        expl = f"Most vehicles do not have a weather condition of either clear or cloudy."

    return truth, expl

def stmt_11(df: pd.DataFrame):
    """11. If a vehicle has a weather condition of rainy, then its delay is more than 10 minutes."""
    needed = ["weather", "delay_minutes"]
    missing = set(needed) - set(df.columns)
    if missing:
        return False, f"Missing required columns: {missing}"

    local = df.copy()
    local["weather"] = local["weather"].astype(str).str.strip().str.lower()
    local["weather"] = local["weather"].str.isin(["rainy"])
    local["delay_minutes"] = pd.to_numeric(local["delay_minutes"], errors="coerce")

    antecedent = local["weather"]
    consequent = local["delay_minutes"] > 10

    viol = local[antecedent & ~(consequent)]

    truth = bool(viol.empty)

    if truth:
        expl = f"No violations found. Checked {len(local[antecedent])} applicable rows."
    else:
        preview = viol[["weather", "delay_minutes"]].to_dict(orient="records")
        expl = f"Found {len(viol)} violating rows. Violating rows: {preview}."

    return truth, expl

def stmt_12(df: pd.DataFrame):
    """12. All vehicles with a distance traveled of more than 200 km have an average speed of more than 55 kph."""
    needed = ["distance_km", "avg_speed_kph"]
    missing = set(needed) - set(df.columns)
    if missing:
        return False, f"Missing required columns: {missing}"

    local = df.copy()
    local["distance_km"] = pd.to_numeric(local["distance_km"], errors="coerce")
    local["avg_speed_kph"] = pd.to_numeric(local["avg_speed_kph"], errors="coerce")
    local = local.dropna(subset=needed)

    antecedent = local["distance_km"] > 200
    consequent = local["avg_speed_kph"] > 55

    viol = local[antecedent & ~(consequent)]

    truth = bool(viol.empty)

    if truth:
        expl = f"No violations found. Checked {len(local[antecedent])} applicable rows."
    else:
        preview = viol[["distance_km", "avg_speed_kph"]].to_dict(orient="records")
        expl = f"Found {len(viol)} violating rows. Violating rows: {preview}."

    return truth, expl

def stmt_13(df: pd.DataFrame):
    """13. There exists at least one vehicle in the table that has a weather condition of clear."""
    needed = ["weather"]
    missing = set(needed) - set(df.columns)
    if missing:
        return False, f"Missing required columns: {missing}"

    local = df.copy()
    local["weather"] = local["weather"].astype(str).str.strip().str.lower()
    local["weather"] = local["weather"].str.isin(["clear"])

    truth = bool(local["weather"].any())

    if truth:
        expl = f"There exists at least one vehicle with a weather condition of clear."
    else:
        expl = f"No vehicles have a weather condition of clear."

    return truth, expl

def stmt_14(df: pd.DataFrame):
    """14. For all vehicles with a delay of more than 10 minutes, their fuel usage is more than 10 liters."""
    needed = ["delay_minutes", "fuel_used_l"]
    missing = set(needed) - set(df.columns)
    if missing:
        return False, f"Missing required columns: {missing}"

    local = df.copy()
    local["delay_minutes"] = pd.to_numeric(local["delay_minutes"], errors="coerce")
    local["fuel_used_l"] = pd.to_numeric(local["fuel_used_l"], errors="coerce")
    local = local.dropna(subset=needed)

    antecedent = local["delay_minutes"] > 10
    consequent = local["fuel_used_l"] > 10

    viol = local[antecedent & ~(consequent)]

    truth = bool(viol.empty)

    if truth:
        expl = f"No violations found. Checked {len(local[antecedent])} applicable rows."
    else:
        preview = viol[["delay_minutes", "fuel_used_l"]].to_dict(orient="records")
        expl = f"Found {len(viol)} violating rows. Violating rows: {preview}."

    return truth, expl

def stmt_15(df: pd.DataFrame):
    """15. No vehicles in the table have a delay of more than 30 minutes and a weather condition of clear."""
    needed = ["delay_minutes", "weather"]
    missing = set(needed) - set(df.columns)
    if missing:
        return False, f"Missing required columns: {missing}"

    local = df.copy()
    local["delay_minutes"] = pd.to_numeric(local["delay_minutes"], errors="coerce")
    local["weather"] = local["weather"].astype(str).str.strip().str.lower()
    local["weather"] = local["weather"].str.isin(["clear"])

    truth = bool((local["delay_minutes"] > 30) & local["weather"].all())

    if truth:
        expl = f"No vehicles have a delay of more than 30 minutes and a weather condition of clear."
    else:
        preview = local[(local["delay_minutes"] > 30) & local["weather"]].to_dict(orient="records")
        expl = f"Found {len(local[(local['delay_minutes'] > 30) & local['weather']])} vehicles with a delay of more than 30 minutes and a weather condition of clear. Violating rows: {preview}."

    return truth, expl

def stmt_16(df: pd.DataFrame):
    """16. If a vehicle has a fuel usage of more than 40 liters, then its delay is more than 10 minutes."""
    needed = ["fuel_used_l", "delay_minutes"]
    missing = set(needed) - set(df.columns)
    if missing:
        return False, f"Missing required columns: {missing}"

    local = df.copy()
    local["fuel_used_l"] = pd.to_numeric(local["fuel_used_l"], errors="coerce")
    local["delay_minutes"] = pd.to_numeric(local["delay_minutes"], errors="coerce")

    antecedent = local["fuel_used_l"] > 40
    consequent = local["delay_minutes"] > 10

    viol = local[antecedent & ~(consequent)]

    truth = bool(viol.empty)

    if truth:
        expl = f"No violations found. Checked {len(local[antecedent])} applicable rows."
    else:
        preview = viol[["fuel_used_l", "delay_minutes"]].to_dict(orient="records")
        expl = f"Found {len(viol)} violating rows. Violating rows: {preview}."

    return truth, expl

def stmt_17(df: pd.DataFrame):
    """17. All vehicles with a distance traveled of more than 150 km have a delay of more than 5 minutes."""
    needed = ["distance_km", "delay_minutes"]
    missing = set(needed) - set(df.columns)
    if missing:
        return False, f"Missing required columns: {missing}"

    local = df.copy()
    local["distance_km"] = pd.to_numeric(local["distance_km"], errors="coerce")
    local["delay_minutes"] = pd.to_numeric(local["delay_minutes"], errors="coerce")
    local = local.dropna(subset=needed)

    antecedent = local["distance_km"] > 150
    consequent = local["delay_minutes"] > 5

    viol = local[antecedent & ~(consequent)]

    truth = bool(viol.empty)

    if truth:
        expl = f"No violations found. Checked {len(local[antecedent])} applicable rows."
    else:
        preview = viol[["distance_km", "delay_minutes"]].to_dict(orient="records")
        expl = f"Found {len(viol)} violating rows. Violating rows: {preview}."

    return truth, expl

def stmt_18(df: pd.DataFrame):
    """18. There exists at least one vehicle in the table that has a delay of exactly 10 minutes."""
    needed = ["delay_minutes"]
    missing = set(needed) - set(df.columns)
    if missing:
        return False, f"Missing required columns: {missing}"

    local = df.copy()
    local["delay_minutes"] = pd.to_numeric(local["delay_minutes"], errors="coerce")
    local = local.dropna(subset=needed)

    truth = bool(local["delay_minutes"].eq(10).any())

    if truth:
        expl = f"There exists at least one vehicle with a delay of exactly 10 minutes."
    else:
        expl = f"No vehicles have a delay of exactly 10 minutes."

    return truth, expl

def stmt_19(df: pd.DataFrame):
    """19. For all vehicles with an average speed of more than 60 kph, their distance traveled is more than 150 km."""
    needed = ["avg_speed_kph", "distance_km"]
    missing = set(needed) - set(df.columns)
    if missing:
        return False, f"Missing required columns: {missing}"

    local = df.copy()
    local["avg_speed_kph"] = pd.to_numeric(local["avg_speed_kph"], errors="coerce")
    local["distance_km"] = pd.to_numeric(local["distance_km"], errors="coerce")
    local = local.dropna(subset=needed)

    antecedent = local["avg_speed_kph"] > 60
    consequent = local["distance_km"] > 150

    viol = local[antecedent & ~(consequent)]

    truth = bool(viol.empty)

    if truth:
        expl = f"No violations found. Checked {len(local[antecedent])} applicable rows."
    else:
        preview = viol[["avg_speed_kph", "distance_km"]].to_dict(orient="records")
        expl = f"Found {len(viol)} violating rows. Violating rows: {preview}."

    return truth, expl

def stmt_20(df: pd.DataFrame):
    """20. Most vehicles in the table have a delay of more than 5 minutes."""
    needed = ["delay_minutes"]
    missing = set(needed) - set(df.columns)
    if missing:
        return False, f"Missing required columns: {missing}"

    local = df.copy()
    local["delay_minutes"] = pd.to_numeric(local["delay_minutes"], errors="coerce")
    local = local.dropna(subset=needed)

    truth = bool(local["delay_minutes"].gt(5).value_counts().index[0] == True)

    if truth:
        expl = f"Most vehicles have a delay of more than 5 minutes."
    else:
        expl = f"Most vehicles do not have a delay of more than 5 minutes."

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
    main("/content/drive/MyDrive/RA2026/July_Final_Setup_Results/GPT-3-Tables/table_33.csv")