import pandas as pd

def print_result(statement_no: int, description: str, truth: bool, explanation: str):
    status = "TRUE" if truth else "FALSE"
    print(f"\nStatement {statement_no}: {status}")
    print(f"  - {description}")
    print(f"  - Explanation: {explanation}")

def stmt_1(df: pd.DataFrame):
    """1. All residential zones have an average temperature between 23.1 and 28.2 degrees Celsius."""

    needed = ["zone", "avg_temp_c"]
    missing = set(needed) - set(df.columns)
    if missing:
        return False, f"Missing required columns: {missing}"

    local = df[df["zone"] == "residential"].copy()
    local["avg_temp_c"] = pd.to_numeric(local["avg_temp_c"], errors="coerce")
    local = local.dropna(subset=["avg_temp_c"])

    truth = bool(local["avg_temp_c"].between(23.1, 28.2, inclusive="both").all())

    if truth:
        expl = f"No violations found. Checked {len(local)} residential zones."
    else:
        preview = local[["zone", "avg_temp_c"]].to_dict(orient="records")
        expl = f"Found {len(local)} violating residential zones. Violating zones: {preview}."

    return truth, expl

def stmt_2(df: pd.DataFrame):
    """2. There exists at least one industrial zone with an average humidity above 63%."""

    needed = ["zone", "avg_humidity"]
    missing = set(needed) - set(df.columns)
    if missing:
        return False, f"Missing required columns: {missing}"

    local = df[df["zone"] == "industrial"].copy()
    local["avg_humidity"] = pd.to_numeric(local["avg_humidity"], errors="coerce")
    local = local.dropna(subset=["avg_humidity"])

    truth = bool(local["avg_humidity"] > 63).any()

    if truth:
        expl = f"No violations found. Checked {len(local)} industrial zones."
    else:
        preview = local[["zone", "avg_humidity"]].to_dict(orient="records")
        expl = f"Found {len(local)} violating industrial zones. Violating zones: {preview}."

    return truth, expl

def stmt_3(df: pd.DataFrame):
    """3. For all zones with foot traffic above 1000, the average power use is above 250 kWh."""

    needed = ["foot_traffic", "power_use_kwh"]
    missing = set(needed) - set(df.columns)
    if missing:
        return False, f"Missing required columns: {missing}"

    local = df.copy()
    local["foot_traffic"] = pd.to_numeric(local["foot_traffic"], errors="coerce")
    local["power_use_kwh"] = pd.to_numeric(local["power_use_kwh"], errors="coerce")
    local = local.dropna(subset=needed)

    antecedent = local["foot_traffic"] > 1000
    consequent = local["power_use_kwh"] > 250

    viol = local[antecedent & ~(consequent)]

    truth = bool(viol.empty)

    if truth:
        expl = f"No violations found. Checked {len(local)} zones with foot traffic above 1000."
    else:
        preview = viol[["zone", "foot_traffic", "power_use_kwh"]].to_dict(orient="records")
        expl = f"Found {len(viol)} violating zones. Violating zones: {preview}."

    return truth, expl

def stmt_4(df: pd.DataFrame):
    """4. If a zone has an average temperature above 25 degrees Celsius, then its average humidity is above 57%."""

    needed = ["avg_temp_c", "avg_humidity"]
    missing = set(needed) - set(df.columns)
    if missing:
        return False, f"Missing required columns: {missing}"

    local = df.copy()
    local["avg_temp_c"] = pd.to_numeric(local["avg_temp_c"], errors="coerce")
    local["avg_humidity"] = pd.to_numeric(local["avg_humidity"], errors="coerce")
    local = local.dropna(subset=needed)

    antecedent = local["avg_temp_c"] > 25
    consequent = local["avg_humidity"] > 57

    viol = local[antecedent & ~(consequent)]

    truth = bool(viol.empty)

    if truth:
        expl = f"No violations found. Checked {len(local)} zones with average temperature above 25 degrees Celsius."
    else:
        preview = viol[["zone", "avg_temp_c", "avg_humidity"]].to_dict(orient="records")
        expl = f"Found {len(viol)} violating zones. Violating zones: {preview}."

    return truth, expl

def stmt_5(df: pd.DataFrame):
    """5. Most zones with average temperatures above 24 degrees Celsius have an average humidity above 55%."""

    needed = ["avg_temp_c", "avg_humidity"]
    missing = set(needed) - set(df.columns)
    if missing:
        return False, f"Missing required columns: {missing}"

    local = df.copy()
    local["avg_temp_c"] = pd.to_numeric(local["avg_temp_c"], errors="coerce")
    local["avg_humidity"] = pd.to_numeric(local["avg_humidity"], errors="coerce")
    local = local.dropna(subset=needed)

    antecedent = local["avg_temp_c"] > 24
    consequent = local["avg_humidity"] > 55

    viol = local[antecedent & ~(consequent)]

    truth = bool(viol.empty)

    if truth:
        expl = f"No violations found. Checked {len(local)} zones with average temperature above 24 degrees Celsius."
    else:
        preview = viol[["zone", "avg_temp_c", "avg_humidity"]].to_dict(orient="records")
        expl = f"Found {len(viol)} violating zones. Violating zones: {preview}."

    return truth, expl

def stmt_6(df: pd.DataFrame):
    """6. No zones with average temperatures below 22 degrees Celsius have an average humidity above 65%."""

    needed = ["avg_temp_c", "avg_humidity"]
    missing = set(needed) - set(df.columns)
    if missing:
        return False, f"Missing required columns: {missing}"

    local = df.copy()
    local["avg_temp_c"] = pd.to_numeric(local["avg_temp_c"], errors="coerce")
    local["avg_humidity"] = pd.to_numeric(local["avg_humidity"], errors="coerce")
    local = local.dropna(subset=needed)

    antecedent = local["avg_temp_c"] < 22
    consequent = local["avg_humidity"] > 65

    viol = local[antecedent & consequent]

    truth = bool(viol.empty)

    if truth:
        expl = f"No violations found. Checked {len(local)} zones with average temperature below 22 degrees Celsius."
    else:
        preview = viol[["zone", "avg_temp_c", "avg_humidity"]].to_dict(orient="records")
        expl = f"Found {len(viol)} violating zones. Violating zones: {preview}."

    return truth, expl

def stmt_7(df: pd.DataFrame):
    """7. If a zone is a park, then its average temperature is below 25 degrees Celsius."""

    needed = ["zone", "avg_temp_c"]
    missing = set(needed) - set(df.columns)
    if missing:
        return False, f"Missing required columns: {missing}"

    local = df.copy()
    local["avg_temp_c"] = pd.to_numeric(local["avg_temp_c"], errors="coerce")
    local = local.dropna(subset=needed)

    antecedent = local["zone"] == "park"
    consequent = local["avg_temp_c"] < 25

    viol = local[antecedent & ~(consequent)]

    truth = bool(viol.empty)

    if truth:
        expl = f"No violations found. Checked {len(local)} park zones."
    else:
        preview = viol[["zone", "avg_temp_c"]].to_dict(orient="records")
        expl = f"Found {len(viol)} violating park zones. Violating zones: {preview}."

    return truth, expl

def stmt_8(df: pd.DataFrame):
    """8. All zones with average temperatures above 25 degrees Celsius have an average power use above 260 kWh."""

    needed = ["avg_temp_c", "power_use_kwh"]
    missing = set(needed) - set(df.columns)
    if missing:
        return False, f"Missing required columns: {missing}"

    local = df.copy()
    local["avg_temp_c"] = pd.to_numeric(local["avg_temp_c"], errors="coerce")
    local["power_use_kwh"] = pd.to_numeric(local["power_use_kwh"], errors="coerce")
    local = local.dropna(subset=needed)

    antecedent = local["avg_temp_c"] > 25
    consequent = local["power_use_kwh"] > 260

    viol = local[antecedent & ~(consequent)]

    truth = bool(viol.empty)

    if truth:
        expl = f"No violations found. Checked {len(local)} zones with average temperature above 25 degrees Celsius."
    else:
        preview = viol[["zone", "avg_temp_c", "power_use_kwh"]].to_dict(orient="records")
        expl = f"Found {len(viol)} violating zones. Violating zones: {preview}."

    return truth, expl

def stmt_9(df: pd.DataFrame):
    """9. There exists at least one residential zone with an average temperature above 25 degrees Celsius."""

    needed = ["zone", "avg_temp_c"]
    missing = set(needed) - set(df.columns)
    if missing:
        return False, f"Missing required columns: {missing}"

    local = df[df["zone"] == "residential"].copy()
    local["avg_temp_c"] = pd.to_numeric(local["avg_temp_c"], errors="coerce")
    local = local.dropna(subset=["avg_temp_c"])

    truth = bool(local["avg_temp_c"] > 25).any()

    if truth:
        expl = f"No violations found. Checked {len(local)} residential zones."
    else:
        preview = local[["zone", "avg_temp_c"]].to_dict(orient="records")
        expl = f"Found {len(local)} violating residential zones. Violating zones: {preview}."

    return truth, expl

def stmt_10(df: pd.DataFrame):
    """10. For all zones with average temperatures above 24 degrees Celsius, the average power use is above 270 kWh."""

    needed = ["avg_temp_c", "power_use_kwh"]
    missing = set(needed) - set(df.columns)
    if missing:
        return False, f"Missing required columns: {missing}"

    local = df.copy()
    local["avg_temp_c"] = pd.to_numeric(local["avg_temp_c"], errors="coerce")
    local["power_use_kwh"] = pd.to_numeric(local["power_use_kwh"], errors="coerce")
    local = local.dropna(subset=needed)

    antecedent = local["avg_temp_c"] > 24
    consequent = local["power_use_kwh"] > 270

    viol = local[antecedent & ~(consequent)]

    truth = bool(viol.empty)

    if truth:
        expl = f"No violations found. Checked {len(local)} zones with average temperature above 24 degrees Celsius."
    else:
        preview = viol[["zone", "avg_temp_c", "power_use_kwh"]].to_dict(orient="records")
        expl = f"Found {len(viol)} violating zones. Violating zones: {preview}."

    return truth, expl

def stmt_11(df: pd.DataFrame):
    """11. If a zone has an average temperature above 26 degrees Celsius, then its average humidity is above 60%."""

    needed = ["avg_temp_c", "avg_humidity"]
    missing = set(needed) - set(df.columns)
    if missing:
        return False, f"Missing required columns: {missing}"

    local = df.copy()
    local["avg_temp_c"] = pd.to_numeric(local["avg_temp_c"], errors="coerce")
    local["avg_humidity"] = pd.to_numeric(local["avg_humidity"], errors="coerce")
    local = local.dropna(subset=needed)

    antecedent = local["avg_temp_c"] > 26
    consequent = local["avg_humidity"] > 60

    viol = local[antecedent & ~(consequent)]

    truth = bool(viol.empty)

    if truth:
        expl = f"No violations found. Checked {len(local)} zones with average temperature above 26 degrees Celsius."
    else:
        preview = viol[["zone", "avg_temp_c", "avg_humidity"]].to_dict(orient="records")
        expl = f"Found {len(viol)} violating zones. Violating zones: {preview}."

    return truth, expl

def stmt_12(df: pd.DataFrame):
    """12. Most zones with average temperatures above 24 degrees Celsius have an average power use above 280 kWh."""

    needed = ["avg_temp_c", "power_use_kwh"]
    missing = set(needed) - set(df.columns)
    if missing:
        return False, f"Missing required columns: {missing}"

    local = df.copy()
    local["avg_temp_c"] = pd.to_numeric(local["avg_temp_c"], errors="coerce")
    local["power_use_kwh"] = pd.to_numeric(local["power_use_kwh"], errors="coerce")
    local = local.dropna(subset=needed)

    antecedent = local["avg_temp_c"] > 24
    consequent = local["power_use_kwh"] > 280

    viol = local[antecedent & ~(consequent)]

    truth = bool(viol.empty)

    if truth:
        expl = f"No violations found. Checked {len(local)} zones with average temperature above 24 degrees Celsius."
    else:
        preview = viol[["zone", "avg_temp_c", "power_use_kwh"]].to_dict(orient="records")
        expl = f"Found {len(viol)} violating zones. Violating zones: {preview}."

    return truth, expl

def stmt_13(df: pd.DataFrame):
    """13. No zones with average temperatures above 25 degrees Celsius have an average humidity below 55%."""

    needed = ["avg_temp_c", "avg_humidity"]
    missing = set(needed) - set(df.columns)
    if missing:
        return False, f"Missing required columns: {missing}"

    local = df.copy()
    local["avg_temp_c"] = pd.to_numeric(local["avg_temp_c"], errors="coerce")
    local["avg_humidity"] = pd.to_numeric(local["avg_humidity"], errors="coerce")
    local = local.dropna(subset=needed)

    antecedent = local["avg_temp_c"] > 25
    consequent = local["avg_humidity"] < 55

    viol = local[antecedent & consequent]

    truth = bool(viol.empty)

    if truth:
        expl = f"No violations found. Checked {len(local)} zones with average temperature above 25 degrees Celsius."
    else:
        preview = viol[["zone", "avg_temp_c", "avg_humidity"]].to_dict(orient="records")
        expl = f"Found {len(viol)} violating zones. Violating zones: {preview}."

    return truth, expl

def stmt_14(df: pd.DataFrame):
    """14. If a zone is industrial, then its average temperature is above 24.5 degrees Celsius."""

    needed = ["zone", "avg_temp_c"]
    missing = set(needed) - set(df.columns)
    if missing:
        return False, f"Missing required columns: {missing}"

    local = df.copy()
    local["avg_temp_c"] = pd.to_numeric(local["avg_temp_c"], errors="coerce")
    local = local.dropna(subset=needed)

    antecedent = local["zone"] == "industrial"
    consequent = local["avg_temp_c"] > 24.5

    viol = local[antecedent & ~(consequent)]

    truth = bool(viol.empty)

    if truth:
        expl = f"No violations found. Checked {len(local)} industrial zones."
    else:
        preview = viol[["zone", "avg_temp_c"]].to_dict(orient="records")
        expl = f"Found {len(viol)} violating industrial zones. Violating zones: {preview}."

    return truth, expl

def stmt_15(df: pd.DataFrame):
    """15. All zones with average temperatures above 25 degrees Celsius have an average temperature above 24.5 degrees Celsius."""

    needed = ["avg_temp_c"]
    missing = set(needed) - set(df.columns)
    if missing:
        return False, f"Missing required columns: {missing}"

    local = df.copy()
    local["avg_temp_c"] = pd.to_numeric(local["avg_temp_c"], errors="coerce")
    local = local.dropna(subset=["avg_temp_c"])

    antecedent = local["avg_temp_c"] > 25
    consequent = local["avg_temp_c"] > 24.5

    viol = local[antecedent & ~(consequent)]

    truth = bool(viol.empty)

    if truth:
        expl = f"No violations found. Checked {len(local)} zones with average temperature above 25 degrees Celsius."
    else:
        preview = viol[["zone", "avg_temp_c"]].to_dict(orient="records")
        expl = f"Found {len(viol)} violating zones. Violating zones: {preview}."

    return truth, expl

def stmt_16(df: pd.DataFrame):
    """16. There exists at least one zone with an average temperature above 26 degrees Celsius and an average humidity above 62%."""

    needed = ["avg_temp_c", "avg_humidity"]
    missing = set(needed) - set(df.columns)
    if missing:
        return False, f"Missing required columns: {missing}"

    local = df.copy()
    local["avg_temp_c"] = pd.to_numeric(local["avg_temp_c"], errors="coerce")
    local["avg_humidity"] = pd.to_numeric(local["avg_humidity"], errors="coerce")
    local = local.dropna(subset=needed)

    truth = bool((local["avg_temp_c"] > 26) & (local["avg_humidity"] > 62)).any()

    if truth:
        expl = f"No violations found. Checked {len(local)} zones."
    else:
        preview = local[["zone", "avg_temp_c", "avg_humidity"]].to_dict(orient="records")
        expl = f"Found {len(local)} violating zones. Violating zones: {preview}."

    return truth, expl

def stmt_17(df: pd.DataFrame):
    """17. For all zones with average temperatures above 25 degrees Celsius, the average power use is above 290 kWh."""

    needed = ["avg_temp_c", "power_use_kwh"]
    missing = set(needed) - set(df.columns)
    if missing:
        return False, f"Missing required columns: {missing}"

    local = df.copy()
    local["avg_temp_c"] = pd.to_numeric(local["avg_temp_c"], errors="coerce")
    local["power_use_kwh"] = pd.to_numeric(local["power_use_kwh"], errors="coerce")
    local = local.dropna(subset=needed)

    antecedent = local["avg_temp_c"] > 25
    consequent = local["power_use_kwh"] > 290

    viol = local[antecedent & ~(consequent)]

    truth = bool(viol.empty)

    if truth:
        expl = f"No violations found. Checked {len(local)} zones with average temperature above 25 degrees Celsius."
    else:
        preview = viol[["zone", "avg_temp_c", "power_use_kwh"]].to_dict(orient="records")
        expl = f"Found {len(viol)} violating zones. Violating zones: {preview}."

    return truth, expl

def stmt_18(df: pd.DataFrame):
    """18. If a zone has an average temperature above 27 degrees Celsius, then its average humidity is above 63%."""

    needed = ["avg_temp_c", "avg_humidity"]
    missing = set(needed) - set(df.columns)
    if missing:
        return False, f"Missing required columns: {missing}"

    local = df.copy()
    local["avg_temp_c"] = pd.to_numeric(local["avg_temp_c"], errors="coerce")
    local["avg_humidity"] = pd.to_numeric(local["avg_humidity"], errors="coerce")
    local = local.dropna(subset=needed)

    antecedent = local["avg_temp_c"] > 27
    consequent = local["avg_humidity"] > 63

    viol = local[antecedent & ~(consequent)]

    truth = bool(viol.empty)

    if truth:
        expl = f"No violations found. Checked {len(local)} zones with average temperature above 27 degrees Celsius."
    else:
        preview = viol[["zone", "avg_temp_c", "avg_humidity"]].to_dict(orient="records")
        expl = f"Found {len(viol)} violating zones. Violating zones: {preview}."

    return truth, expl

def stmt_19(df: pd.DataFrame):
    """19. Most zones with average temperatures above 24 degrees Celsius have an average temperature above 24.5 degrees Celsius."""

    needed = ["avg_temp_c"]
    missing = set(needed) - set(df.columns)
    if missing:
        return False, f"Missing required columns: {missing}"

    local = df.copy()
    local["avg_temp_c"] = pd.to_numeric(local["avg_temp_c"], errors="coerce")
    local = local.dropna(subset=["avg_temp_c"])

    antecedent = local["avg_temp_c"] > 24
    consequent = local["avg_temp_c"] > 24.5

    viol = local[antecedent & ~(consequent)]

    truth = bool(viol.empty)

    if truth:
        expl = f"No violations found. Checked {len(local)} zones with average temperature above 24 degrees Celsius."
    else:
        preview = viol[["zone", "avg_temp_c"]].to_dict(orient="records")
        expl = f"Found {len(viol)} violating zones. Violating zones: {preview}."

    return truth, expl

def stmt_20(df: pd.DataFrame):
    """20. No zones with average temperatures above 25 degrees Celsius have an average power use below 260 kWh."""

    needed = ["avg_temp_c", "power_use_kwh"]
    missing = set(needed) - set(df.columns)
    if missing:
        return False, f"Missing required columns: {missing}"

    local = df.copy()
    local["avg_temp_c"] = pd.to_numeric(local["avg_temp_c"], errors="coerce")
    local["power_use_kwh"] = pd.to_numeric(local["power_use_kwh"], errors="coerce")
    local = local.dropna(subset=needed)

    antecedent = local["avg_temp_c"] > 25
    consequent = local["power_use_kwh"] < 260

    viol = local[antecedent & consequent]

    truth = bool(viol.empty)

    if truth:
        expl = f"No violations found. Checked {len(local)} zones with average temperature above 25 degrees Celsius."
    else:
        preview = viol[["zone", "avg_temp_c", "power_use_kwh"]].to_dict(orient="records")
        expl = f"Found {len(viol)} violating zones. Violating zones: {preview}."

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
    main("/content/drive/MyDrive/RA2026/July_Final_Setup_Results/GPT-3-Tables/table_27.csv")