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
    local["vehicle_type"] = local["vehicle_type"].str.lower().str.contains("van|bus|truck")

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
    local["vehicle_type"] = local["vehicle_type"].str.lower().str.contains("van")

    truth = bool(local["vehicle_type"].any())

    if truth:
        expl = f"There exists at least one vehicle that is a van."
    else:
        expl = f"No vans found in the table."

    return truth, expl

def stmt_3(df: pd.DataFrame):
    """3. For all vehicles with a distance traveled greater than 100 km, the average speed is greater than 50 kph."""

    needed = ["distance_km", "avg_speed_kph"]
    missing = set(needed) - set(df.columns)
    if missing:
        return False, f"Missing required columns: {missing}"

    local = df.copy()
    local["distance_km"] = pd.to_numeric(local["distance_km"], errors="coerce")
    local["avg_speed_kph"] = pd.to_numeric(local["avg_speed_kph"], errors="coerce")
    local = local.dropna(subset=needed)

    antecedent = (local["distance_km"] > 100)
    consequent = (local["avg_speed_kph"] > 50)

    viol = local[antecedent & ~(consequent)]

    truth = bool(viol.empty)

    if truth:
        expl = f"No violations found. Checked {len(local[antecedent])} applicable rows."
    else:
        preview = viol[["distance_km", "avg_speed_kph"]].to_dict(orient="records")
        expl = f"Found {len(viol)} violating rows. Violating rows: {preview}."

    return truth, expl

def stmt_4(df: pd.DataFrame):
    """4. Most vehicles in the table have a delay of less than 25 minutes."""

    needed = ["delay_minutes"]
    missing = set(needed) - set(df.columns)
    if missing:
        return False, f"Missing required columns: {missing}"

    local = df.copy()
    local["delay_minutes"] = pd.to_numeric(local["delay_minutes"], errors="coerce")
    local = local.dropna(subset=needed)

    truth = bool(local["delay_minutes"].lt(25).value_counts().index[0] == True)

    if truth:
        expl = f"Most vehicles have a delay of less than 25 minutes."
    else:
        preview = local[local["delay_minutes"].ge(25)].to_dict(orient="records")
        expl = f"Most vehicles do not have a delay of less than 25 minutes. Violating rows: {preview}."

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
    """6. If a vehicle has a delay of more than 20 minutes, then it is not traveling in clear weather."""

    needed = ["delay_minutes", "weather"]
    missing = set(needed) - set(df.columns)
    if missing:
        return False, f"Missing required columns: {missing}"

    local = df.copy()
    local["delay_minutes"] = pd.to_numeric(local["delay_minutes"], errors="coerce")
    local["weather"] = local["weather"].astype(str).str.strip().str.lower()
    local["weather"] = local["weather"].str.lower().str.contains("clear")

    antecedent = (local["delay_minutes"] > 20)
    consequent = (local["weather"])

    viol = local[antecedent & ~(consequent)]

    truth = bool(viol.empty)

    if truth:
        expl = f"No violations found. Checked {len(local[antecedent])} applicable rows."
    else:
        preview = viol[["delay_minutes", "weather"]].to_dict(orient="records")
        expl = f"Found {len(viol)} violating rows. Violating rows: {preview}."

    return truth, expl

def stmt_7(df: pd.DataFrame):
    """7. All vehicles traveling in clear weather have an average speed greater than 50 kph."""

    needed = ["weather", "avg_speed_kph"]
    missing = set(needed) - set(df.columns)
    if missing:
        return False, f"Missing required columns: {missing}"

    local = df.copy()
    local["weather"] = local["weather"].astype(str).str.strip().str.lower()
    local["weather"] = local["weather"].str.lower().str.contains("clear")
    local["avg_speed_kph"] = pd.to_numeric(local["avg_speed_kph"], errors="coerce")
    local = local.dropna(subset=needed)

    antecedent = (local["weather"])
    consequent = (local["avg_speed_kph"] > 50)

    viol = local[antecedent & ~(consequent)]

    truth = bool(viol.empty)

    if truth:
        expl = f"No violations found. Checked {len(local[antecedent])} applicable rows."
    else:
        preview = viol[["weather", "avg_speed_kph"]].to_dict(orient="records")
        expl = f"Found {len(viol)} violating rows. Violating rows: {preview}."

    return truth, expl

def stmt_8(df: pd.DataFrame):
    """8. There exists at least one vehicle in the table that is traveling in windy weather."""

    needed = ["weather"]
    missing = set(needed) - set(df.columns)
    if missing:
        return False, f"Missing required columns: {missing}"

    local = df.copy()
    local["weather"] = local["weather"].astype(str).str.strip().str.lower()
    local["weather"] = local["weather"].str.lower().str.contains("windy")

    truth = bool(local["weather"].any())

    if truth:
        expl = f"There exists at least one vehicle that is traveling in windy weather."
    else:
        expl = f"No vehicles are traveling in windy weather."

    return truth, expl

def stmt_9(df: pd.DataFrame):
    """9. For all vehicles with a fuel usage of more than 30 liters, the delay is greater than 15 minutes."""

    needed = ["fuel_used_l", "delay_minutes"]
    missing = set(needed) - set(df.columns)
    if missing:
        return False, f"Missing required columns: {missing}"

    local = df.copy()
    local["fuel_used_l"] = pd.to_numeric(local["fuel_used_l"], errors="coerce")
    local["delay_minutes"] = pd.to_numeric(local["delay_minutes"], errors="coerce")
    local = local.dropna(subset=needed)

    antecedent = (local["fuel_used_l"] > 30)
    consequent = (local["delay_minutes"] > 15)

    viol = local[antecedent & ~(consequent)]

    truth = bool(viol.empty)

    if truth:
        expl = f"No violations found. Checked {len(local[antecedent])} applicable rows."
    else:
        preview = viol[["fuel_used_l", "delay_minutes"]].to_dict(orient="records")
        expl = f"Found {len(viol)} violating rows. Violating rows: {preview}."

    return truth, expl

def stmt_10(df: pd.DataFrame):
    """10. Most vehicles in the table are not traveling in rainy weather."""

    needed = ["weather"]
    missing = set(needed) - set(df.columns)
    if missing:
        return False, f"Missing required columns: {missing}"

    local = df.copy()
    local["weather"] = local["weather"].astype(str).str.strip().str.lower()
    local["weather"] = local["weather"].str.lower().str.contains("rain")

    truth = bool(local["weather"].ne(True).value_counts().index[0] == True)

    if truth:
        expl = f"Most vehicles are not traveling in rainy weather."
    else:
        preview = local[local["weather"]].to_dict(orient="records")
        expl = f"Most vehicles are traveling in rainy weather. Violating rows: {preview}."

    return truth, expl

def stmt_11(df: pd.DataFrame):
    """11. If a vehicle is a truck, then its average speed is less than 60 kph."""

    needed = ["vehicle_type", "avg_speed_kph"]
    missing = set(needed) - set(df.columns)
    if missing:
        return False, f"Missing required columns: {missing}"

    local = df.copy()
    local["vehicle_type"] = local["vehicle_type"].astype(str).str.strip().str.lower()
    local["vehicle_type"] = local["vehicle_type"].str.lower().str.contains("truck")
    local["avg_speed_kph"] = pd.to_numeric(local["avg_speed_kph"], errors="coerce")
    local = local.dropna(subset=needed)

    antecedent = (local["vehicle_type"])
    consequent = (local["avg_speed_kph"] < 60)

    viol = local[antecedent & ~(consequent)]

    truth = bool(viol.empty)

    if truth:
        expl = f"No violations found. Checked {len(local[antecedent])} applicable rows."
    else:
        preview = viol[["vehicle_type", "avg_speed_kph"]].to_dict(orient="records")
        expl = f"Found {len(viol)} violating rows. Violating rows: {preview}."

    return truth, expl

def stmt_12(df: pd.DataFrame):
    """12. All vehicles traveling in cloudy weather have a delay of more than 15 minutes."""

    needed = ["weather", "delay_minutes"]
    missing = set(needed) - set(df.columns)
    if missing:
        return False, f"Missing required columns: {missing}"

    local = df.copy()
    local["weather"] = local["weather"].astype(str).str.strip().str.lower()
    local["weather"] = local["weather"].str.lower().str.contains("cloudy")
    local["delay_minutes"] = pd.to_numeric(local["delay_minutes"], errors="coerce")
    local = local.dropna(subset=needed)

    antecedent = (local["weather"])
    consequent = (local["delay_minutes"] > 15)

    viol = local[antecedent & ~(consequent)]

    truth = bool(viol.empty)

    if truth:
        expl = f"No violations found. Checked {len(local[antecedent])} applicable rows."
    else:
        preview = viol[["weather", "delay_minutes"]].to_dict(orient="records")
        expl = f"Found {len(viol)} violating rows. Violating rows: {preview}."

    return truth, expl

def stmt_13(df: pd.DataFrame):
    """13. There exists at least one vehicle in the table that is traveling in clear weather."""

    needed = ["weather"]
    missing = set(needed) - set(df.columns)
    if missing:
        return False, f"Missing required columns: {missing}"

    local = df.copy()
    local["weather"] = local["weather"].astype(str).str.strip().str.lower()
    local["weather"] = local["weather"].str.lower().str.contains("clear")

    truth = bool(local["weather"].any())

    if truth:
        expl = f"There exists at least one vehicle that is traveling in clear weather."
    else:
        expl = f"No vehicles are traveling in clear weather."

    return truth, expl

def stmt_14(df: pd.DataFrame):
    """14. For all vehicles with a delay of more than 20 minutes, the fuel usage is greater than 20 liters."""

    needed = ["delay_minutes", "fuel_used_l"]
    missing = set(needed) - set(df.columns)
    if missing:
        return False, f"Missing required columns: {missing}"

    local = df.copy()
    local["delay_minutes"] = pd.to_numeric(local["delay_minutes"], errors="coerce")
    local["fuel_used_l"] = pd.to_numeric(local["fuel_used_l"], errors="coerce")
    local = local.dropna(subset=needed)

    antecedent = (local["delay_minutes"] > 20)
    consequent = (local["fuel_used_l"] > 20)

    viol = local[antecedent & ~(consequent)]

    truth = bool(viol.empty)

    if truth:
        expl = f"No violations found. Checked {len(local[antecedent])} applicable rows."
    else:
        preview = viol[["delay_minutes", "fuel_used_l"]].to_dict(orient="records")
        expl = f"Found {len(viol)} violating rows. Violating rows: {preview}."

    return truth, expl

def stmt_15(df: pd.DataFrame):
    """15. No vehicles in the table have a delay of more than 30 minutes and are traveling in clear weather."""

    needed = ["delay_minutes", "weather"]
    missing = set(needed) - set(df.columns)
    if missing:
        return False, f"Missing required columns: {missing}"

    local = df.copy()
    local["delay_minutes"] = pd.to_numeric(local["delay_minutes"], errors="coerce")
    local["weather"] = local["weather"].astype(str).str.strip().str.lower()
    local["weather"] = local["weather"].str.lower().str.contains("clear")
    local = local.dropna(subset=needed)

    antecedent = (local["delay_minutes"] > 30) & (local["weather"])
    viol = local[antecedent]

    truth = bool(viol.empty)

    if truth:
        expl = f"No vehicles have a delay of more than 30 minutes and are traveling in clear weather."
    else:
        preview = viol[["delay_minutes", "weather"]].to_dict(orient="records")
        expl = f"Found {len(viol)} vehicles with a delay of more than 30 minutes and are traveling in clear weather. Violating rows: {preview}."

    return truth, expl

def stmt_16(df: pd.DataFrame):
    """16. If a vehicle has a delay of more than 25 minutes, then it is not a bus."""

    needed = ["delay_minutes", "vehicle_type"]
    missing = set(needed) - set(df.columns)
    if missing:
        return False, f"Missing required columns: {missing}"

    local = df.copy()
    local["delay_minutes"] = pd.to_numeric(local["delay_minutes"], errors="coerce")
    local["vehicle_type"] = local["vehicle_type"].astype(str).str.strip().str.lower()
    local["vehicle_type"] = local["vehicle_type"].str.lower().str.contains("bus")
    local = local.dropna(subset=needed)

    antecedent = (local["delay_minutes"] > 25)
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
    """17. All vehicles traveling in windy weather have a delay of more than 15 minutes."""

    needed = ["weather", "delay_minutes"]
    missing = set(needed) - set(df.columns)
    if missing:
        return False, f"Missing required columns: {missing}"

    local = df.copy()
    local["weather"] = local["weather"].astype(str).str.strip().str.lower()
    local["weather"] = local["weather"].str.lower().str.contains("windy")
    local["delay_minutes"] = pd.to_numeric(local["delay_minutes"], errors="coerce")
    local = local.dropna(subset=needed)

    antecedent = (local["weather"])
    consequent = (local["delay_minutes"] > 15)

    viol = local[antecedent & ~(consequent)]

    truth = bool(viol.empty)

    if truth:
        expl = f"No violations found. Checked {len(local[antecedent])} applicable rows."
    else:
        preview = viol[["weather", "delay_minutes"]].to_dict(orient="records")
        expl = f"Found {len(viol)} violating rows. Violating rows: {preview}."

    return truth, expl

def stmt_18(df: pd.DataFrame):
    """18. There exists at least one vehicle in the table that has a delay of more than 20 minutes."""

    needed = ["delay_minutes"]
    missing = set(needed) - set(df.columns)
    if missing:
        return False, f"Missing required columns: {missing}"

    local = df.copy()
    local["delay_minutes"] = pd.to_numeric(local["delay_minutes"], errors="coerce")
    local = local.dropna(subset=needed)

    truth = bool(local["delay_minutes"].gt(20).any())

    if truth:
        expl = f"There exists at least one vehicle that has a delay of more than 20 minutes."
    else:
        expl = f"No vehicles have a delay of more than 20 minutes."

    return truth, expl

def stmt_19(df: pd.DataFrame):
    """19. For all vehicles with a fuel usage of more than 40 liters, the delay is greater than 20 minutes."""

    needed = ["fuel_used_l", "delay_minutes"]
    missing = set(needed) - set(df.columns)
    if missing:
        return False, f"Missing required columns: {missing}"

    local = df.copy()
    local["fuel_used_l"] = pd.to_numeric(local["fuel_used_l"], errors="coerce")
    local["delay_minutes"] = pd.to_numeric(local["delay_minutes"], errors="coerce")
    local = local.dropna(subset=needed)

    antecedent = (local["fuel_used_l"] > 40)
    consequent = (local["delay_minutes"] > 20)

    viol = local[antecedent & ~(consequent)]

    truth = bool(viol.empty)

    if truth:
        expl = f"No violations found. Checked {len(local[antecedent])} applicable rows."
    else:
        preview = viol[["fuel_used_l", "delay_minutes"]].to_dict(orient="records")
        expl = f"Found {len(viol)} violating rows. Violating rows: {preview}."

    return truth, expl

def stmt_20(df: pd.DataFrame):
    """20. Most vehicles in the table have a delay of more than 10 minutes."""

    needed = ["delay_minutes"]
    missing = set(needed) - set(df.columns)
    if missing:
        return False, f"Missing required columns: {missing}"

    local = df.copy()
    local["delay_minutes"] = pd.to_numeric(local["delay_minutes"], errors="coerce")
    local = local.dropna(subset=needed)

    truth = bool(local["delay_minutes"].gt(10).value_counts().index[0] == True)

    if truth:
        expl = f"Most vehicles have a delay of more than 10 minutes."
    else:
        preview = local[local["delay_minutes"].le(10)].to_dict(orient="records")
        expl = f"Most vehicles do not have a delay of more than 10 minutes. Violating rows: {preview}."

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
    main("/content/drive/MyDrive/RA2026/July_Final_Setup_Results/GPT-3-Tables/table_63.csv")