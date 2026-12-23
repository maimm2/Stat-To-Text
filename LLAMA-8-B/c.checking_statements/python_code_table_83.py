import pandas as pd

def print_result(statement_no: int, description: str, truth: bool, explanation: str):
    status = "TRUE" if truth else "FALSE"
    print(f"\nStatement {statement_no}: {status}")
    print(f"  - {description}")
    print(f"  - Explanation: {explanation}")

def stmt_1(df: pd.DataFrame):
    """1. All vehicles in the table are either vans, buses, or trucks."""
    needed = ["vehicle_type"]
    missing = set(needed) - set(df.columns)
    if missing:
        return False, f"Missing required columns: {missing}"

    local = df.copy()
    local["vehicle_type"] = local["vehicle_type"].astype(str).str.strip().str.lower()
    local["vehicle_type"] = local["vehicle_type"].str.isin(["van", "bus", "truck"])

    truth = bool(local["vehicle_type"].all())

    if truth:
        expl = f"All vehicles are either vans, buses, or trucks."
    else:
        preview = local[~local["vehicle_type"]].to_dict(orient="records")
        expl = f"Found {len(local[~local['vehicle_type']])} vehicles that are not vans, buses, or trucks. Violating rows: {preview}."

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
    """3. For all vehicles with a distance traveled greater than 200 km, the average speed is less than 60 kph."""
    needed = ["distance_km", "avg_speed_kph"]
    missing = set(needed) - set(df.columns)
    if missing:
        return False, f"Missing required columns: {missing}"

    local = df.copy()
    local["distance_km"] = pd.to_numeric(local["distance_km"], errors="coerce")
    local["avg_speed_kph"] = pd.to_numeric(local["avg_speed_kph"], errors="coerce")
    local = local.dropna(subset=needed)

    antecedent = (local["distance_km"] > 200)
    consequent = (local["avg_speed_kph"] < 60)

    viol = local[antecedent & ~(consequent)]

    truth = bool(viol.empty)

    if truth:
        expl = f"No violations found. Checked {len(local[antecedent])} applicable rows."
    else:
        preview = viol[["distance_km", "avg_speed_kph"]].to_dict(orient="records")
        expl = f"Found {len(viol)} violating rows. Violating rows: {preview}."

    return truth, expl

def stmt_4(df: pd.DataFrame):
    """4. Most vehicles in the table have a delay of 10 minutes or less."""
    needed = ["delay_minutes"]
    missing = set(needed) - set(df.columns)
    if missing:
        return False, f"Missing required columns: {missing}"

    local = df.copy()
    local["delay_minutes"] = pd.to_numeric(local["delay_minutes"], errors="coerce")
    local = local.dropna(subset=needed)

    truth = bool(local["delay_minutes"].le(10).value_counts().index[0] == True)

    if truth:
        expl = f"Most vehicles have a delay of 10 minutes or less."
    else:
        preview = local[local["delay_minutes"].gt(10)].to_dict(orient="records")
        expl = f"Most vehicles do not have a delay of 10 minutes or less. Violating rows: {preview}."

    return truth, expl

def stmt_5(df: pd.DataFrame):
    """5. No vehicles in the table have a delay of 30 minutes or more."""
    needed = ["delay_minutes"]
    missing = set(needed) - set(df.columns)
    if missing:
        return False, f"Missing required columns: {missing}"

    local = df.copy()
    local["delay_minutes"] = pd.to_numeric(local["delay_minutes"], errors="coerce")
    local = local.dropna(subset=needed)

    truth = bool(local["delay_minutes"].le(30).all())

    if truth:
        expl = f"No vehicles have a delay of 30 minutes or more."
    else:
        preview = local[local["delay_minutes"].gt(30)].to_dict(orient="records")
        expl = f"Found {len(local[local['delay_minutes'].gt(30]))} vehicles with a delay of 30 minutes or more. Violating rows: {preview}."

    return truth, expl

def stmt_6(df: pd.DataFrame):
    """6. If a vehicle has a delay of 20 minutes or more, then it is either a bus or a truck."""
    needed = ["delay_minutes", "vehicle_type"]
    missing = set(needed) - set(df.columns)
    if missing:
        return False, f"Missing required columns: {missing}"

    local = df.copy()
    local["delay_minutes"] = pd.to_numeric(local["delay_minutes"], errors="coerce")
    local["vehicle_type"] = local["vehicle_type"].astype(str).str.strip().str.lower()
    local["vehicle_type"] = local["vehicle_type"].str.isin(["bus", "truck"])

    antecedent = (local["delay_minutes"] >= 20)
    consequent = (local["vehicle_type"])

    viol = local[antecedent & ~(consequent)]

    truth = bool(viol.empty)

    if truth:
        expl = f"No violations found. Checked {len(local[antecedent])} applicable rows."
    else:
        preview = viol[["delay_minutes", "vehicle_type"]].to_dict(orient="records")
        expl = f"Found {len(viol)} violating rows. Violating rows: {preview}."

    return truth, expl

def stmt_7(df: pd.DataFrame):
    """7. All vehicles that travel a distance of 150 km or less have an average speed of 60 kph or more."""
    needed = ["distance_km", "avg_speed_kph"]
    missing = set(needed) - set(df.columns)
    if missing:
        return False, f"Missing required columns: {missing}"

    local = df.copy()
    local["distance_km"] = pd.to_numeric(local["distance_km"], errors="coerce")
    local["avg_speed_kph"] = pd.to_numeric(local["avg_speed_kph"], errors="coerce")
    local = local.dropna(subset=needed)

    antecedent = (local["distance_km"] <= 150)
    consequent = (local["avg_speed_kph"] >= 60)

    viol = local[antecedent & ~(consequent)]

    truth = bool(viol.empty)

    if truth:
        expl = f"No violations found. Checked {len(local[antecedent])} applicable rows."
    else:
        preview = viol[["distance_km", "avg_speed_kph"]].to_dict(orient="records")
        expl = f"Found {len(viol)} violating rows. Violating rows: {preview}."

    return truth, expl

def stmt_8(df: pd.DataFrame):
    """8. There exists at least one vehicle in the table that travels a distance of 250 km or more."""
    needed = ["distance_km"]
    missing = set(needed) - set(df.columns)
    if missing:
        return False, f"Missing required columns: {missing}"

    local = df.copy()
    local["distance_km"] = pd.to_numeric(local["distance_km"], errors="coerce")
    local = local.dropna(subset=needed)

    truth = bool(local["distance_km"].gt(250).any())

    if truth:
        expl = f"There exists at least one vehicle that travels a distance of 250 km or more."
    else:
        expl = f"No vehicles travel a distance of 250 km or more."

    return truth, expl

def stmt_9(df: pd.DataFrame):
    """9. For all vehicles with a fuel usage of 40 l or more, the average speed is less than 55 kph."""
    needed = ["fuel_used_l", "avg_speed_kph"]
    missing = set(needed) - set(df.columns)
    if missing:
        return False, f"Missing required columns: {missing}"

    local = df.copy()
    local["fuel_used_l"] = pd.to_numeric(local["fuel_used_l"], errors="coerce")
    local["avg_speed_kph"] = pd.to_numeric(local["avg_speed_kph"], errors="coerce")
    local = local.dropna(subset=needed)

    antecedent = (local["fuel_used_l"] >= 40)
    consequent = (local["avg_speed_kph"] < 55)

    viol = local[antecedent & ~(consequent)]

    truth = bool(viol.empty)

    if truth:
        expl = f"No violations found. Checked {len(local[antecedent])} applicable rows."
    else:
        preview = viol[["fuel_used_l", "avg_speed_kph"]].to_dict(orient="records")
        expl = f"Found {len(viol)} violating rows. Violating rows: {preview}."

    return truth, expl

def stmt_10(df: pd.DataFrame):
    """10. Most vehicles in the table travel a distance of 150 km or more."""
    needed = ["distance_km"]
    missing = set(needed) - set(df.columns)
    if missing:
        return False, f"Missing required columns: {missing}"

    local = df.copy()
    local["distance_km"] = pd.to_numeric(local["distance_km"], errors="coerce")
    local = local.dropna(subset=needed)

    truth = bool(local["distance_km"].gt(150).value_counts().index[0] == True)

    if truth:
        expl = f"Most vehicles travel a distance of 150 km or more."
    else:
        preview = local[local["distance_km"].le(150)].to_dict(orient="records")
        expl = f"Most vehicles do not travel a distance of 150 km or more. Violating rows: {preview}."

    return truth, expl

def stmt_11(df: pd.DataFrame):
    """11. If a vehicle has a fuel usage of 30 l or less, then it is a van."""
    needed = ["fuel_used_l", "vehicle_type"]
    missing = set(needed) - set(df.columns)
    if missing:
        return False, f"Missing required columns: {missing}"

    local = df.copy()
    local["fuel_used_l"] = pd.to_numeric(local["fuel_used_l"], errors="coerce")
    local["vehicle_type"] = local["vehicle_type"].astype(str).str.strip().str.lower()
    local["vehicle_type"] = local["vehicle_type"].str.isin(["van"])

    antecedent = (local["fuel_used_l"] <= 30)
    consequent = (local["vehicle_type"])

    viol = local[antecedent & ~(consequent)]

    truth = bool(viol.empty)

    if truth:
        expl = f"No violations found. Checked {len(local[antecedent])} applicable rows."
    else:
        preview = viol[["fuel_used_l", "vehicle_type"]].to_dict(orient="records")
        expl = f"Found {len(viol)} violating rows. Violating rows: {preview}."

    return truth, expl

def stmt_12(df: pd.DataFrame):
    """12. All vehicles that travel a distance of 200 km or more have a delay of 10 minutes or more."""
    needed = ["distance_km", "delay_minutes"]
    missing = set(needed) - set(df.columns)
    if missing:
        return False, f"Missing required columns: {missing}"

    local = df.copy()
    local["distance_km"] = pd.to_numeric(local["distance_km"], errors="coerce")
    local["delay_minutes"] = pd.to_numeric(local["delay_minutes"], errors="coerce")
    local = local.dropna(subset=needed)

    antecedent = (local["distance_km"] > 200)
    consequent = (local["delay_minutes"] >= 10)

    viol = local[antecedent & ~(consequent)]

    truth = bool(viol.empty)

    if truth:
        expl = f"No violations found. Checked {len(local[antecedent])} applicable rows."
    else:
        preview = viol[["distance_km", "delay_minutes"]].to_dict(orient="records")
        expl = f"Found {len(viol)} violating rows. Violating rows: {preview}."

    return truth, expl

def stmt_13(df: pd.DataFrame):
    """13. There exists at least one vehicle in the table that has a delay of 25 minutes or more."""
    needed = ["delay_minutes"]
    missing = set(needed) - set(df.columns)
    if missing:
        return False, f"Missing required columns: {missing}"

    local = df.copy()
    local["delay_minutes"] = pd.to_numeric(local["delay_minutes"], errors="coerce")
    local = local.dropna(subset=needed)

    truth = bool(local["delay_minutes"].gt(25).any())

    if truth:
        expl = f"There exists at least one vehicle that has a delay of 25 minutes or more."
    else:
        expl = f"No vehicles have a delay of 25 minutes or more."

    return truth, expl

def stmt_14(df: pd.DataFrame):
    """14. For all vehicles with an average speed of 50 kph or less, the delay is 15 minutes or more."""
    needed = ["avg_speed_kph", "delay_minutes"]
    missing = set(needed) - set(df.columns)
    if missing:
        return False, f"Missing required columns: {missing}"

    local = df.copy()
    local["avg_speed_kph"] = pd.to_numeric(local["avg_speed_kph"], errors="coerce")
    local["delay_minutes"] = pd.to_numeric(local["delay_minutes"], errors="coerce")
    local = local.dropna(subset=needed)

    antecedent = (local["avg_speed_kph"] <= 50)
    consequent = (local["delay_minutes"] >= 15)

    viol = local[antecedent & ~(consequent)]

    truth = bool(viol.empty)

    if truth:
        expl = f"No violations found. Checked {len(local[antecedent])} applicable rows."
    else:
        preview = viol[["avg_speed_kph", "delay_minutes"]].to_dict(orient="records")
        expl = f"Found {len(viol)} violating rows. Violating rows: {preview}."

    return truth, expl

def stmt_15(df: pd.DataFrame):
    """15. No vehicles in the table have a delay of 5 minutes or less."""
    needed = ["delay_minutes"]
    missing = set(needed) - set(df.columns)
    if missing:
        return False, f"Missing required columns: {missing}"

    local = df.copy()
    local["delay_minutes"] = pd.to_numeric(local["delay_minutes"], errors="coerce")
    local = local.dropna(subset=needed)

    truth = bool(local["delay_minutes"].gt(5).all())

    if truth:
        expl = f"No vehicles have a delay of 5 minutes or less."
    else:
        preview = local[local["delay_minutes"].le(5)].to_dict(orient="records")
        expl = f"Found {len(local[local['delay_minutes'].le(5)])} vehicles with a delay of 5 minutes or less. Violating rows: {preview}."

    return truth, expl

def stmt_16(df: pd.DataFrame):
    """16. If a vehicle has a delay of 20 minutes or less, then it is a van."""
    needed = ["delay_minutes", "vehicle_type"]
    missing = set(needed) - set(df.columns)
    if missing:
        return False, f"Missing required columns: {missing}"

    local = df.copy()
    local["delay_minutes"] = pd.to_numeric(local["delay_minutes"], errors="coerce")
    local["vehicle_type"] = local["vehicle_type"].astype(str).str.strip().str.lower()
    local["vehicle_type"] = local["vehicle_type"].str.isin(["van"])

    antecedent = (local["delay_minutes"] <= 20)
    consequent = (local["vehicle_type"])

    viol = local[antecedent & ~(consequent)]

    truth = bool(viol.empty)

    if truth:
        expl = f"No violations found. Checked {len(local[antecedent])} applicable rows."
    else:
        preview = viol[["delay_minutes", "vehicle_type"]].to_dict(orient="records")
        expl = f"Found {len(viol)} violating rows. Violating rows: {preview}."

    return truth, expl

def stmt_17(df: pd.DataFrame):
    """17. All vehicles that travel a distance of 250 km or more have a fuel usage of 30 l or more."""
    needed = ["distance_km", "fuel_used_l"]
    missing = set(needed) - set(df.columns)
    if missing:
        return False, f"Missing required columns: {missing}"

    local = df.copy()
    local["distance_km"] = pd.to_numeric(local["distance_km"], errors="coerce")
    local["fuel_used_l"] = pd.to_numeric(local["fuel_used_l"], errors="coerce")
    local = local.dropna(subset=needed)

    antecedent = (local["distance_km"] > 250)
    consequent = (local["fuel_used_l"] >= 30)

    viol = local[antecedent & ~(consequent)]

    truth = bool(viol.empty)

    if truth:
        expl = f"No violations found. Checked {len(local[antecedent])} applicable rows."
    else:
        preview = viol[["distance_km", "fuel_used_l"]].to_dict(orient="records")
        expl = f"Found {len(viol)} violating rows. Violating rows: {preview}."

    return truth, expl

def stmt_18(df: pd.DataFrame):
    """18. There exists at least one vehicle in the table that has a delay of 10 minutes or less and travels a distance of 200 km or more."""
    needed = ["delay_minutes", "distance_km"]
    missing = set(needed) - set(df.columns)
    if missing:
        return False, f"Missing required columns: {missing}"

    local = df.copy()
    local["delay_minutes"] = pd.to_numeric(local["delay_minutes"], errors="coerce")
    local["distance_km"] = pd.to_numeric(local["distance_km"], errors="coerce")
    local = local.dropna(subset=needed)

    truth = bool((local["delay_minutes"] <= 10) & (local["distance_km"] > 200).any())

    if truth:
        expl = f"There exists at least one vehicle that has a delay of 10 minutes or less and travels a distance of 200 km or more."
    else:
        expl = f"No vehicles have a delay of 10 minutes or less and travel a distance of 200 km or more."

    return truth, expl

def stmt_19(df: pd.DataFrame):
    """19. For all vehicles with a fuel usage of 20 l or less, the average speed is 60 kph or more."""
    needed = ["fuel_used_l", "avg_speed_kph"]
    missing = set(needed) - set(df.columns)
    if missing:
        return False, f"Missing required columns: {missing}"

    local = df.copy()
    local["fuel_used_l"] = pd.to_numeric(local["fuel_used_l"], errors="coerce")
    local["avg_speed_kph"] = pd.to_numeric(local["avg_speed_kph"], errors="coerce")
    local = local.dropna(subset=needed)

    antecedent = (local["fuel_used_l"] <= 20)
    consequent = (local["avg_speed_kph"] >= 60)

    viol = local[antecedent & ~(consequent)]

    truth = bool(viol.empty)

    if truth:
        expl = f"No violations found. Checked {len(local[antecedent])} applicable rows."
    else:
        preview = viol[["fuel_used_l", "avg_speed_kph"]].to_dict(orient="records")
        expl = f"Found {len(viol)} violating rows. Violating rows: {preview}."

    return truth, expl

def stmt_20(df: pd.DataFrame):
    """20. Most vehicles in the table travel a distance of 200 km or more."""
    needed = ["distance_km"]
    missing = set(needed) - set(df.columns)
    if missing:
        return False, f"Missing required columns: {missing}"

    local = df.copy()
    local["distance_km"] = pd.to_numeric(local["distance_km"], errors="coerce")
    local = local.dropna(subset=needed)

    truth = bool(local["distance_km"].gt(200).value_counts().index[0] == True)

    if truth:
        expl = f"Most vehicles travel a distance of 200 km or more."
    else:
        preview = local[local["distance_km"].le(200)].to_dict(orient="records")
        expl = f"Most vehicles do not travel a distance of 200 km or more. Violating rows: {preview}."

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
    main("/content/drive/MyDrive/RA2026/July_Final_Setup_Results/GPT-3-Tables/table_83.csv")