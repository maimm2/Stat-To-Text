import pandas as pd

def print_result(statement_no: int, description: str, truth: bool, explanation: str):
    status = "TRUE" if truth else "FALSE"
    print(f"\nStatement {statement_no}: {status}")
    print(f"  - {description}")
    print(f"  - Explanation: {explanation}")

def stmt_1(df: pd.DataFrame):
    """1. All buses in the table have an average speed of at least 46.5 kph."""

    needed = ["vehicle_type", "avg_speed_kph"]
    missing = set(needed) - set(df.columns)
    if missing:
        return False, f"Missing required columns: {missing}"

    local = df.dropna(subset=needed).copy()
    local["avg_speed_kph"] = pd.to_numeric(local["avg_speed_kph"], errors="coerce")
    local = local.dropna(subset=["avg_speed_kph"])

    antecedent = local["vehicle_type"].astype(str).str.strip().eq("bus")
    consequent = local["avg_speed_kph"] >= 46.5

    viol = local[antecedent & ~(consequent)]

    truth = bool(viol.empty)

    if truth:
        expl = f"No violations found. Checked {len(local[antecedent])} applicable rows."
    else:
        preview = viol[["vehicle_type", "avg_speed_kph"]].to_dict(orient="records")
        expl = f"Found {len(viol)} violating rows. Violating rows: {preview}."

    return truth, expl

def stmt_2(df: pd.DataFrame):
    """2. There exists at least one vehicle in the table that is a truck."""

    needed = ["vehicle_type"]
    missing = set(needed) - set(df.columns)
    if missing:
        return False, f"Missing required columns: {missing}"

    local = df.dropna(subset=needed).copy()
    antecedent = local["vehicle_type"].astype(str).str.strip().eq("truck")

    viol = local[antecedent]

    truth = bool(viol.empty)

    if truth:
        expl = f"No violating rows found."
    else:
        preview = viol[["vehicle_type"]].to_dict(orient="records")
        expl = f"Found {len(viol)} violating rows. Violating rows: {preview}."

    return truth, expl

def stmt_3(df: pd.DataFrame):
    """3. Most vehicles in the table have a fuel usage of less than 40 liters."""

    needed = ["fuel_used_l"]
    missing = set(needed) - set(df.columns)
    if missing:
        return False, f"Missing required columns: {missing}"

    local = df.dropna(subset=needed).copy()
    local["fuel_used_l"] = pd.to_numeric(local["fuel_used_l"], errors="coerce")
    local = local.dropna(subset=["fuel_used_l"])

    consequent = local["fuel_used_l"] < 40

    viol = local[~consequent]

    truth = bool(viol.empty)

    if truth:
        expl = f"No violating rows found. Checked {len(local)} rows."
    else:
        preview = viol[["fuel_used_l"]].to_dict(orient="records")
        expl = f"Found {len(viol)} violating rows. Violating rows: {preview}."

    return truth, expl

def stmt_4(df: pd.DataFrame):
    """4. No vehicles in the table have a delay of more than 27 minutes."""

    needed = ["delay_minutes"]
    missing = set(needed) - set(df.columns)
    if missing:
        return False, f"Missing required columns: {missing}"

    local = df.dropna(subset=needed).copy()
    local["delay_minutes"] = pd.to_numeric(local["delay_minutes"], errors="coerce")
    local = local.dropna(subset=["delay_minutes"])

    consequent = local["delay_minutes"] <= 27

    viol = local[~consequent]

    truth = bool(viol.empty)

    if truth:
        expl = f"No violating rows found. Checked {len(local)} rows."
    else:
        preview = viol[["delay_minutes"]].to_dict(orient="records")
        expl = f"Found {len(viol)} violating rows. Violating rows: {preview}."

    return truth, expl

def stmt_5(df: pd.DataFrame):
    """5. If a vehicle is a bus, then its average speed is at least 46.5 kph."""

    needed = ["vehicle_type", "avg_speed_kph"]
    missing = set(needed) - set(df.columns)
    if missing:
        return False, f"Missing required columns: {missing}"

    local = df.dropna(subset=needed).copy()
    local["avg_speed_kph"] = pd.to_numeric(local["avg_speed_kph"], errors="coerce")
    local = local.dropna(subset=["avg_speed_kph"])

    antecedent = local["vehicle_type"].astype(str).str.strip().eq("bus")
    consequent = local["avg_speed_kph"] >= 46.5

    viol = local[antecedent & ~(consequent)]

    truth = bool(viol.empty)

    if truth:
        expl = f"No violations found. Checked {len(local[antecedent])} applicable rows."
    else:
        preview = viol[["vehicle_type", "avg_speed_kph"]].to_dict(orient="records")
        expl = f"Found {len(viol)} violating rows. Violating rows: {preview}."

    return truth, expl

def stmt_6(df: pd.DataFrame):
    """6. All vehicles with a delay of 8 minutes or more have a weather condition of cloudy, clear, or rain."""

    needed = ["delay_minutes", "weather"]
    missing = set(needed) - set(df.columns)
    if missing:
        return False, f"Missing required columns: {missing}"

    local = df.dropna(subset=needed).copy()
    local["delay_minutes"] = pd.to_numeric(local["delay_minutes"], errors="coerce")
    local = local.dropna(subset=["delay_minutes"])
    local["weather"] = local["weather"].astype(str).str.strip().str.lower()

    antecedent = local["delay_minutes"] >= 8
    consequent = local["weather"].isin(["cloudy", "clear", "rain"])

    viol = local[antecedent & ~(consequent)]

    truth = bool(viol.empty)

    if truth:
        expl = f"No violations found. Checked {len(local[antecedent])} applicable rows."
    else:
        preview = viol[["delay_minutes", "weather"]].to_dict(orient="records")
        expl = f"Found {len(viol)} violating rows. Violating rows: {preview}."

    return truth, expl

def stmt_7(df: pd.DataFrame):
    """7. There exists at least one vehicle in the table that has a delay of 11 minutes or more."""

    needed = ["delay_minutes"]
    missing = set(needed) - set(df.columns)
    if missing:
        return False, f"Missing required columns: {missing}"

    local = df.dropna(subset=needed).copy()
    local["delay_minutes"] = pd.to_numeric(local["delay_minutes"], errors="coerce")
    local = local.dropna(subset=["delay_minutes"])

    antecedent = local["delay_minutes"] >= 11

    viol = local[antecedent]

    truth = bool(viol.empty)

    if truth:
        expl = f"No violating rows found."
    else:
        preview = viol[["delay_minutes"]].to_dict(orient="records")
        expl = f"Found {len(viol)} violating rows. Violating rows: {preview}."

    return truth, expl

def stmt_8(df: pd.DataFrame):
    """8. For all vehicles with a fuel usage of less than 30 liters, their average speed is at least 52.4 kph."""

    needed = ["fuel_used_l", "avg_speed_kph"]
    missing = set(needed) - set(df.columns)
    if missing:
        return False, f"Missing required columns: {missing}"

    local = df.dropna(subset=needed).copy()
    local["fuel_used_l"] = pd.to_numeric(local["fuel_used_l"], errors="coerce")
    local = local.dropna(subset=["fuel_used_l"])
    local["avg_speed_kph"] = pd.to_numeric(local["avg_speed_kph"], errors="coerce")
    local = local.dropna(subset=["avg_speed_kph"])

    antecedent = local["fuel_used_l"] < 30
    consequent = local["avg_speed_kph"] >= 52.4

    viol = local[antecedent & ~(consequent)]

    truth = bool(viol.empty)

    if truth:
        expl = f"No violations found. Checked {len(local[antecedent])} applicable rows."
    else:
        preview = viol[["fuel_used_l", "avg_speed_kph"]].to_dict(orient="records")
        expl = f"Found {len(viol)} violating rows. Violating rows: {preview}."

    return truth, expl

def stmt_9(df: pd.DataFrame):
    """9. If a vehicle is a van, then its average speed is at least 48.7 kph."""

    needed = ["vehicle_type", "avg_speed_kph"]
    missing = set(needed) - set(df.columns)
    if missing:
        return False, f"Missing required columns: {missing}"

    local = df.dropna(subset=needed).copy()
    local["avg_speed_kph"] = pd.to_numeric(local["avg_speed_kph"], errors="coerce")
    local = local.dropna(subset=["avg_speed_kph"])

    antecedent = local["vehicle_type"].astype(str).str.strip().eq("van")
    consequent = local["avg_speed_kph"] >= 48.7

    viol = local[antecedent & ~(consequent)]

    truth = bool(viol.empty)

    if truth:
        expl = f"No violations found. Checked {len(local[antecedent])} applicable rows."
    else:
        preview = viol[["vehicle_type", "avg_speed_kph"]].to_dict(orient="records")
        expl = f"Found {len(viol)} violating rows. Violating rows: {preview}."

    return truth, expl

def stmt_10(df: pd.DataFrame):
    """10. Most vehicles in the table have a distance traveled of less than 250 kilometers."""

    needed = ["distance_km"]
    missing = set(needed) - set(df.columns)
    if missing:
        return False, f"Missing required columns: {missing}"

    local = df.dropna(subset=needed).copy()
    local["distance_km"] = pd.to_numeric(local["distance_km"], errors="coerce")
    local = local.dropna(subset=["distance_km"])

    consequent = local["distance_km"] < 250

    viol = local[~consequent]

    truth = bool(viol.empty)

    if truth:
        expl = f"No violating rows found. Checked {len(local)} rows."
    else:
        preview = viol[["distance_km"]].to_dict(orient="records")
        expl = f"Found {len(viol)} violating rows. Violating rows: {preview}."

    return truth, expl

def stmt_11(df: pd.DataFrame):
    """11. No vehicles in the table have a delay of 25 minutes or more and a weather condition of cloudy."""

    needed = ["delay_minutes", "weather"]
    missing = set(needed) - set(df.columns)
    if missing:
        return False, f"Missing required columns: {missing}"

    local = df.dropna(subset=needed).copy()
    local["delay_minutes"] = pd.to_numeric(local["delay_minutes"], errors="coerce")
    local = local.dropna(subset=["delay_minutes"])
    local["weather"] = local["weather"].astype(str).str.strip().str.lower()

    antecedent = (local["delay_minutes"] >= 25) & (local["weather"].eq("cloudy"))

    viol = local[antecedent]

    truth = bool(viol.empty)

    if truth:
        expl = f"No violating rows found."
    else:
        preview = viol[["delay_minutes", "weather"]].to_dict(orient="records")
        expl = f"Found {len(viol)} violating rows. Violating rows: {preview}."

    return truth, expl

def stmt_12(df: pd.DataFrame):
    """12. If a vehicle has a delay of 6 minutes or less, then its weather condition is cloudy or clear."""

    needed = ["delay_minutes", "weather"]
    missing = set(needed) - set(df.columns)
    if missing:
        return False, f"Missing required columns: {missing}"

    local = df.dropna(subset=needed).copy()
    local["delay_minutes"] = pd.to_numeric(local["delay_minutes"], errors="coerce")
    local = local.dropna(subset=["delay_minutes"])
    local["weather"] = local["weather"].astype(str).str.strip().str.lower()

    antecedent = local["delay_minutes"] <= 6
    consequent = local["weather"].isin(["cloudy", "clear"])

    viol = local[antecedent & ~(consequent)]

    truth = bool(viol.empty)

    if truth:
        expl = f"No violations found. Checked {len(local[antecedent])} applicable rows."
    else:
        preview = viol[["delay_minutes", "weather"]].to_dict(orient="records")
        expl = f"Found {len(viol)} violating rows. Violating rows: {preview}."

    return truth, expl

def stmt_13(df: pd.DataFrame):
    """13. All vehicles with a delay of 9 minutes or more have a weather condition of cloudy, clear, or rain."""

    needed = ["delay_minutes", "weather"]
    missing = set(needed) - set(df.columns)
    if missing:
        return False, f"Missing required columns: {missing}"

    local = df.dropna(subset=needed).copy()
    local["delay_minutes"] = pd.to_numeric(local["delay_minutes"], errors="coerce")
    local = local.dropna(subset=["delay_minutes"])
    local["weather"] = local["weather"].astype(str).str.strip().str.lower()

    antecedent = local["delay_minutes"] >= 9
    consequent = local["weather"].isin(["cloudy", "clear", "rain"])

    viol = local[antecedent & ~(consequent)]

    truth = bool(viol.empty)

    if truth:
        expl = f"No violations found. Checked {len(local[antecedent])} applicable rows."
    else:
        preview = viol[["delay_minutes", "weather"]].to_dict(orient="records")
        expl = f"Found {len(viol)} violating rows. Violating rows: {preview}."

    return truth, expl

def stmt_14(df: pd.DataFrame):
    """14. There exists at least one vehicle in the table that has a delay of 3 minutes or less."""

    needed = ["delay_minutes"]
    missing = set(needed) - set(df.columns)
    if missing:
        return False, f"Missing required columns: {missing}"

    local = df.dropna(subset=needed).copy()
    local["delay_minutes"] = pd.to_numeric(local["delay_minutes"], errors="coerce")
    local = local.dropna(subset=["delay_minutes"])

    antecedent = local["delay_minutes"] <= 3

    viol = local[antecedent]

    truth = bool(viol.empty)

    if truth:
        expl = f"No violating rows found."
    else:
        preview = viol[["delay_minutes"]].to_dict(orient="records")
        expl = f"Found {len(viol)} violating rows. Violating rows: {preview}."

    return truth, expl

def stmt_15(df: pd.DataFrame):
    """15. For all vehicles with a fuel usage of at least 30 liters, their average speed is at least 47.2 kph."""

    needed = ["fuel_used_l", "avg_speed_kph"]
    missing = set(needed) - set(df.columns)
    if missing:
        return False, f"Missing required columns: {missing}"

    local = df.dropna(subset=needed).copy()
    local["fuel_used_l"] = pd.to_numeric(local["fuel_used_l"], errors="coerce")
    local = local.dropna(subset=["fuel_used_l"])
    local["avg_speed_kph"] = pd.to_numeric(local["avg_speed_kph"], errors="coerce")
    local = local.dropna(subset=["avg_speed_kph"])

    antecedent = local["fuel_used_l"] >= 30
    consequent = local["avg_speed_kph"] >= 47.2

    viol = local[antecedent & ~(consequent)]

    truth = bool(viol.empty)

    if truth:
        expl = f"No violations found. Checked {len(local[antecedent])} applicable rows."
    else:
        preview = viol[["fuel_used_l", "avg_speed_kph"]].to_dict(orient="records")
        expl = f"Found {len(viol)} violating rows. Violating rows: {preview}."

    return truth, expl

def stmt_16(df: pd.DataFrame):
    """16. If a vehicle is a truck, then its average speed is at least 52.4 kph."""

    needed = ["vehicle_type", "avg_speed_kph"]
    missing = set(needed) - set(df.columns)
    if missing:
        return False, f"Missing required columns: {missing}"

    local = df.dropna(subset=needed).copy()
    local["avg_speed_kph"] = pd.to_numeric(local["avg_speed_kph"], errors="coerce")
    local = local.dropna(subset=["avg_speed_kph"])

    antecedent = local["vehicle_type"].astype(str).str.strip().eq("truck")
    consequent = local["avg_speed_kph"] >= 52.4

    viol = local[antecedent & ~(consequent)]

    truth = bool(viol.empty)

    if truth:
        expl = f"No violations found. Checked {len(local[antecedent])} applicable rows."
    else:
        preview = viol[["vehicle_type", "avg_speed_kph"]].to_dict(orient="records")
        expl = f"Found {len(viol)} violating rows. Violating rows: {preview}."

    return truth, expl

def stmt_17(df: pd.DataFrame):
    """17. Most vehicles in the table have a delay of 8 minutes or less."""

    needed = ["delay_minutes"]
    missing = set(needed) - set(df.columns)
    if missing:
        return False, f"Missing required columns: {missing}"

    local = df.dropna(subset=needed).copy()
    local["delay_minutes"] = pd.to_numeric(local["delay_minutes"], errors="coerce")
    local = local.dropna(subset=["delay_minutes"])

    consequent = local["delay_minutes"] <= 8

    viol = local[~consequent]

    truth = bool(viol.empty)

    if truth:
        expl = f"No violating rows found. Checked {len(local)} rows."
    else:
        preview = viol[["delay_minutes"]].to_dict(orient="records")
        expl = f"Found {len(viol)} violating rows. Violating rows: {preview}."

    return truth, expl

def stmt_18(df: pd.DataFrame):
    """18. No vehicles in the table have a delay of 18 minutes or more and a weather condition of clear."""

    needed = ["delay_minutes", "weather"]
    missing = set(needed) - set(df.columns)
    if missing:
        return False, f"Missing required columns: {missing}"

    local = df.dropna(subset=needed).copy()
    local["delay_minutes"] = pd.to_numeric(local["delay_minutes"], errors="coerce")
    local = local.dropna(subset=["delay_minutes"])
    local["weather"] = local["weather"].astype(str).str.strip().str.lower()

    antecedent = (local["delay_minutes"] >= 18) & (local["weather"].eq("clear"))

    viol = local[antecedent]

    truth = bool(viol.empty)

    if truth:
        expl = f"No violating rows found."
    else:
        preview = viol[["delay_minutes", "weather"]].to_dict(orient="records")
        expl = f"Found {len(viol)} violating rows. Violating rows: {preview}."

    return truth, expl

def stmt_19(df: pd.DataFrame):
    """19. If a vehicle has a delay of 7 minutes or more, then its weather condition is cloudy, windy, or rain."""

    needed = ["delay_minutes", "weather"]
    missing = set(needed) - set(df.columns)
    if missing:
        return False, f"Missing required columns: {missing}"

    local = df.dropna(subset=needed).copy()
    local["delay_minutes"] = pd.to_numeric(local["delay_minutes"], errors="coerce")
    local = local.dropna(subset=["delay_minutes"])
    local["weather"] = local["weather"].astype(str).str.strip().str.lower()

    antecedent = local["delay_minutes"] >= 7
    consequent = local["weather"].isin(["cloudy", "windy", "rain"])

    viol = local[antecedent & ~(consequent)]

    truth = bool(viol.empty)

    if truth:
        expl = f"No violations found. Checked {len(local[antecedent])} applicable rows."
    else:
        preview = viol[["delay_minutes", "weather"]].to_dict(orient="records")
        expl = f"Found {len(viol)} violating rows. Violating rows: {preview}."

    return truth, expl

def stmt_20(df: pd.DataFrame):
    """20. All vehicles with a delay of 4 minutes or less have a weather condition of cloudy or clear."""

    needed = ["delay_minutes", "weather"]
    missing = set(needed) - set(df.columns)
    if missing:
        return False, f"Missing required columns: {missing}"

    local = df.dropna(subset=needed).copy()
    local["delay_minutes"] = pd.to_numeric(local["delay_minutes"], errors="coerce")
    local = local.dropna(subset=["delay_minutes"])
    local["weather"] = local["weather"].astype(str).str.strip().str.lower()

    antecedent = local["delay_minutes"] <= 4
    consequent = local["weather"].isin(["cloudy", "clear"])

    viol = local[antecedent & ~(consequent)]

    truth = bool(viol.empty)

    if truth:
        expl = f"No violations found. Checked {len(local[antecedent])} applicable rows."
    else:
        preview = viol[["delay_minutes", "weather"]].to_dict(orient="records")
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
    main("/content/drive/MyDrive/PhD2020/Year6/Spring2026/RA2026/July_Final_Setup_Results/GPT-3-Tables/table_13.csv")