import pandas as pd

def print_result(statement_no: int, description: str, truth: bool, explanation: str):
    status = "TRUE" if truth else "FALSE"
    print(f"\nStatement {statement_no}: {status}")
    print(f"  - {description}")
    print(f"  - Explanation: {explanation}")

def stmt_1(df: pd.DataFrame):
    """1. All farms with organic crops have a soil quality index greater than 68."""
    needed = ["organic", "soil_quality_index"]
    missing = set(needed) - set(df.columns)
    if missing:
        return False, f"Missing required columns: {missing}"

    local = df.dropna(subset=needed).copy()
    local["soil_quality_index"] = pd.to_numeric(local["soil_quality_index"], errors="coerce")
    local = local.dropna(subset=["soil_quality_index"])

    col_norm = local["organic"].astype(str).str.strip().str.lower()
    organic_yes = col_norm.isin(["yes", "y", "true", "t", "1"])
    mask = local["soil_quality_index"] > 68

    truth = bool((local[organic_yes][~mask]).empty)

    if truth:
        expl = f"No violations found. Checked {len(local[organic_yes])} applicable rows."
    else:
        preview = local[organic_yes][~mask][needed].to_dict(orient="records")
        expl = f"Found {len(local[organic_yes][~mask])} violating rows. Violating rows: {preview}."

    return truth, expl

def stmt_2(df: pd.DataFrame):
    """2. There exists at least one farm with a yield of over 400 tons per acre."""
    needed = ["yield_tons"]
    missing = set(needed) - set(df.columns)
    if missing:
        return False, f"Missing required columns: {missing}"

    local = df.dropna(subset=needed).copy()
    local["yield_tons"] = pd.to_numeric(local["yield_tons"], errors="coerce")
    local = local.dropna(subset=["yield_tons"])

    mask = local["yield_tons"] > 400

    truth = bool(mask.any())

    if truth:
        expl = f"Found at least one farm with a yield of over 400 tons per acre."
    else:
        expl = f"No farms with a yield of over 400 tons per acre found."

    return truth, expl

def stmt_3(df: pd.DataFrame):
    """3. Most farms with soybean crops have an acreage of less than 150 acres."""
    needed = ["crop_type", "acreage"]
    missing = set(needed) - set(df.columns)
    if missing:
        return False, f"Missing required columns: {missing}"

    local = df.dropna(subset=needed).copy()
    local["acreage"] = pd.to_numeric(local["acreage"], errors="coerce")
    local = local.dropna(subset=["acreage"])

    crop_norm = local["crop_type"].astype(str).str.strip().str.lower()
    soybean_yes = crop_norm.eq("soybean")
    mask = local["acreage"] < 150

    truth = bool((local[soybean_yes][~mask]).shape[0] <= local[soybean_yes][mask].shape[0])

    if truth:
        expl = f"Most farms with soybean crops have an acreage of less than 150 acres."
    else:
        preview = local[soybean_yes][~mask][needed].to_dict(orient="records")
        expl = f"Found {len(local[soybean_yes][~mask])} farms with soybean crops and an acreage of 150 acres or more. Farms: {preview}."

    return truth, expl

def stmt_4(df: pd.DataFrame):
    """4. If a farm uses irrigation for more than 17 hours per week, then its yield is greater than 350 tons."""
    needed = ["irrigation_hours_week", "yield_tons"]
    missing = set(needed) - set(df.columns)
    if missing:
        return False, f"Missing required columns: {missing}"

    local = df.dropna(subset=needed).copy()
    local["irrigation_hours_week"] = pd.to_numeric(local["irrigation_hours_week"], errors="coerce")
    local["yield_tons"] = pd.to_numeric(local["yield_tons"], errors="coerce")
    local = local.dropna(subset=["irrigation_hours_week", "yield_tons"])

    antecedent = local["irrigation_hours_week"] > 17
    consequent = local["yield_tons"] > 350

    viol = local[antecedent & ~(consequent)]

    truth = bool(viol.empty)

    if truth:
        expl = f"No violations found. Checked {len(local[antecedent])} applicable rows."
    else:
        preview = viol[needed].to_dict(orient="records")
        expl = f"Found {len(viol)} violating rows. Violating rows: {preview}."

    return truth, expl

def stmt_5(df: pd.DataFrame):
    """5. No farm with wheat crops has an irrigation time of less than 11 hours per week."""
    needed = ["crop_type", "irrigation_hours_week"]
    missing = set(needed) - set(df.columns)
    if missing:
        return False, f"Missing required columns: {missing}"

    local = df.dropna(subset=needed).copy()
    local["irrigation_hours_week"] = pd.to_numeric(local["irrigation_hours_week"], errors="coerce")
    local = local.dropna(subset=["irrigation_hours_week"])

    crop_norm = local["crop_type"].astype(str).str.strip().str.lower()
    wheat_yes = crop_norm.eq("wheat")
    mask = local["irrigation_hours_week"] < 11

    truth = bool((local[wheat_yes][mask]).empty)

    if truth:
        expl = f"No farms with wheat crops have an irrigation time of less than 11 hours per week."
    else:
        preview = local[wheat_yes][mask][needed].to_dict(orient="records")
        expl = f"Found {len(local[wheat_yes][mask])} farms with wheat crops and an irrigation time of less than 11 hours per week. Farms: {preview}."

    return truth, expl

def stmt_6(df: pd.DataFrame):
    """6. All farms with a soil quality index greater than 80 use organic practices."""
    needed = ["soil_quality_index", "organic"]
    missing = set(needed) - set(df.columns)
    if missing:
        return False, f"Missing required columns: {missing}"

    local = df.dropna(subset=needed).copy()
    local["soil_quality_index"] = pd.to_numeric(local["soil_quality_index"], errors="coerce")
    local = local.dropna(subset=["soil_quality_index"])

    col_norm = local["organic"].astype(str).str.strip().str.lower()
    organic_yes = col_norm.isin(["yes", "y", "true", "t", "1"])
    mask = local["soil_quality_index"] > 80

    truth = bool((local[mask][~organic_yes]).empty)

    if truth:
        expl = f"All farms with a soil quality index greater than 80 use organic practices."
    else:
        preview = local[mask][~organic_yes][needed].to_dict(orient="records")
        expl = f"Found {len(local[mask][~organic_yes])} farms with a soil quality index greater than 80 that do not use organic practices. Farms: {preview}."

    return truth, expl

def stmt_7(df: pd.DataFrame):
    """7. There exists at least one farm with a fertilizer usage of over 1000 kg."""
    needed = ["fertilizer_kg"]
    missing = set(needed) - set(df.columns)
    if missing:
        return False, f"Missing required columns: {missing}"

    local = df.dropna(subset=needed).copy()
    local["fertilizer_kg"] = pd.to_numeric(local["fertilizer_kg"], errors="coerce")
    local = local.dropna(subset=["fertilizer_kg"])

    mask = local["fertilizer_kg"] > 1000

    truth = bool(mask.any())

    if truth:
        expl = f"Found at least one farm with a fertilizer usage of over 1000 kg."
    else:
        expl = f"No farms with a fertilizer usage of over 1000 kg found."

    return truth, expl

def stmt_8(df: pd.DataFrame):
    """8. Most farms with rice crops have an acreage of over 100 acres."""
    needed = ["crop_type", "acreage"]
    missing = set(needed) - set(df.columns)
    if missing:
        return False, f"Missing required columns: {missing}"

    local = df.dropna(subset=needed).copy()
    local["acreage"] = pd.to_numeric(local["acreage"], errors="coerce")
    local = local.dropna(subset=["acreage"])

    crop_norm = local["crop_type"].astype(str).str.strip().str.lower()
    rice_yes = crop_norm.eq("rice")
    mask = local["acreage"] > 100

    truth = bool((local[rice_yes][~mask]).shape[0] <= local[rice_yes][mask].shape[0])

    if truth:
        expl = f"Most farms with rice crops have an acreage of over 100 acres."
    else:
        preview = local[rice_yes][~mask][needed].to_dict(orient="records")
        expl = f"Found {len(local[rice_yes][~mask])} farms with rice crops and an acreage of 100 acres or less. Farms: {preview}."

    return truth, expl

def stmt_9(df: pd.DataFrame):
    """9. If a farm has a yield of less than 300 tons, then its acreage is greater than 70 acres."""
    needed = ["yield_tons", "acreage"]
    missing = set(needed) - set(df.columns)
    if missing:
        return False, f"Missing required columns: {missing}"

    local = df.dropna(subset=needed).copy()
    local["yield_tons"] = pd.to_numeric(local["yield_tons"], errors="coerce")
    local["acreage"] = pd.to_numeric(local["acreage"], errors="coerce")
    local = local.dropna(subset=["yield_tons", "acreage"])

    antecedent = local["yield_tons"] < 300
    consequent = local["acreage"] > 70

    viol = local[antecedent & ~(consequent)]

    truth = bool(viol.empty)

    if truth:
        expl = f"No violations found. Checked {len(local[antecedent])} applicable rows."
    else:
        preview = viol[needed].to_dict(orient="records")
        expl = f"Found {len(viol)} violating rows. Violating rows: {preview}."

    return truth, expl

def stmt_10(df: pd.DataFrame):
    """10. All farms with corn crops have a fertilizer usage of less than 1000 kg."""
    needed = ["crop_type", "fertilizer_kg"]
    missing = set(needed) - set(df.columns)
    if missing:
        return False, f"Missing required columns: {missing}"

    local = df.dropna(subset=needed).copy()
    local["fertilizer_kg"] = pd.to_numeric(local["fertilizer_kg"], errors="coerce")
    local = local.dropna(subset=["fertilizer_kg"])

    crop_norm = local["crop_type"].astype(str).str.strip().str.lower()
    corn_yes = crop_norm.eq("corn")
    mask = local["fertilizer_kg"] < 1000

    truth = bool((local[corn_yes][~mask]).empty)

    if truth:
        expl = f"All farms with corn crops have a fertilizer usage of less than 1000 kg."
    else:
        preview = local[corn_yes][~mask][needed].to_dict(orient="records")
        expl = f"Found {len(local[corn_yes][~mask])} farms with corn crops and a fertilizer usage of 1000 kg or more. Farms: {preview}."

    return truth, expl

def stmt_11(df: pd.DataFrame):
    """11. There exists at least one farm with a soil quality index of less than 70."""
    needed = ["soil_quality_index"]
    missing = set(needed) - set(df.columns)
    if missing:
        return False, f"Missing required columns: {missing}"

    local = df.dropna(subset=needed).copy()
    local["soil_quality_index"] = pd.to_numeric(local["soil_quality_index"], errors="coerce")
    local = local.dropna(subset=["soil_quality_index"])

    mask = local["soil_quality_index"] < 70

    truth = bool(mask.any())

    if truth:
        expl = f"Found at least one farm with a soil quality index of less than 70."
    else:
        expl = f"No farms with a soil quality index of less than 70 found."

    return truth, expl

def stmt_12(df: pd.DataFrame):
    """12. Most farms with organic practices have a yield of over 300 tons."""
    needed = ["organic", "yield_tons"]
    missing = set(needed) - set(df.columns)
    if missing:
        return False, f"Missing required columns: {missing}"

    local = df.dropna(subset=needed).copy()
    local["yield_tons"] = pd.to_numeric(local["yield_tons"], errors="coerce")
    local = local.dropna(subset=["yield_tons"])

    col_norm = local["organic"].astype(str).str.strip().str.lower()
    organic_yes = col_norm.isin(["yes", "y", "true", "t", "1"])
    mask = local["yield_tons"] > 300

    truth = bool((local[organic_yes][~mask]).shape[0] <= local[organic_yes][mask].shape[0])

    if truth:
        expl = f"Most farms with organic practices have a yield of over 300 tons."
    else:
        preview = local[organic_yes][~mask][needed].to_dict(orient="records")
        expl = f"Found {len(local[organic_yes][~mask])} farms with organic practices and a yield of 300 tons or less. Farms: {preview}."

    return truth, expl

def stmt_13(df: pd.DataFrame):
    """13. If a farm uses more than 800 kg of fertilizer, then its yield is greater than 350 tons."""
    needed = ["fertilizer_kg", "yield_tons"]
    missing = set(needed) - set(df.columns)
    if missing:
        return False, f"Missing required columns: {missing}"

    local = df.dropna(subset=needed).copy()
    local["fertilizer_kg"] = pd.to_numeric(local["fertilizer_kg"], errors="coerce")
    local["yield_tons"] = pd.to_numeric(local["yield_tons"], errors="coerce")
    local = local.dropna(subset=["fertilizer_kg", "yield_tons"])

    antecedent = local["fertilizer_kg"] > 800
    consequent = local["yield_tons"] > 350

    viol = local[antecedent & ~(consequent)]

    truth = bool(viol.empty)

    if truth:
        expl = f"No violations found. Checked {len(local[antecedent])} applicable rows."
    else:
        preview = viol[needed].to_dict(orient="records")
        expl = f"Found {len(viol)} violating rows. Violating rows: {preview}."

    return truth, expl

def stmt_14(df: pd.DataFrame):
    """14. No farm with a soil quality index of less than 70 uses organic practices."""
    needed = ["soil_quality_index", "organic"]
    missing = set(needed) - set(df.columns)
    if missing:
        return False, f"Missing required columns: {missing}"

    local = df.dropna(subset=needed).copy()
    local["soil_quality_index"] = pd.to_numeric(local["soil_quality_index"], errors="coerce")
    local = local.dropna(subset=["soil_quality_index"])

    col_norm = local["organic"].astype(str).str.strip().str.lower()
    organic_yes = col_norm.isin(["yes", "y", "true", "t", "1"])
    mask = local["soil_quality_index"] < 70

    truth = bool((local[mask][organic_yes]).empty)

    if truth:
        expl = f"No farms with a soil quality index of less than 70 use organic practices."
    else:
        preview = local[mask][organic_yes][needed].to_dict(orient="records")
        expl = f"Found {len(local[mask][organic_yes])} farms with a soil quality index of less than 70 that use organic practices. Farms: {preview}."

    return truth, expl

def stmt_15(df: pd.DataFrame):
    """15. All farms with a yield of over 400 tons have an acreage of over 100 acres."""
    needed = ["yield_tons", "acreage"]
    missing = set(needed) - set(df.columns)
    if missing:
        return False, f"Missing required columns: {missing}"

    local = df.dropna(subset=needed).copy()
    local["yield_tons"] = pd.to_numeric(local["yield_tons"], errors="coerce")
    local["acreage"] = pd.to_numeric(local["acreage"], errors="coerce")
    local = local.dropna(subset=["yield_tons", "acreage"])

    mask = local["yield_tons"] > 400

    truth = bool((local[mask][local["acreage"] <= 100]).empty)

    if truth:
        expl = f"All farms with a yield of over 400 tons have an acreage of over 100 acres."
    else:
        preview = local[mask][local["acreage"] <= 100][needed].to_dict(orient="records")
        expl = f"Found {len(local[mask][local['acreage'] <= 100])} farms with a yield of over 400 tons and an acreage of 100 acres or less. Farms: {preview}."

    return truth, expl

def stmt_16(df: pd.DataFrame):
    """16. There exists at least one farm with an irrigation time of less than 10 hours per week."""
    needed = ["irrigation_hours_week"]
    missing = set(needed) - set(df.columns)
    if missing:
        return False, f"Missing required columns: {missing}"

    local = df.dropna(subset=needed).copy()
    local["irrigation_hours_week"] = pd.to_numeric(local["irrigation_hours_week"], errors="coerce")
    local = local.dropna(subset=["irrigation_hours_week"])

    mask = local["irrigation_hours_week"] < 10

    truth = bool(mask.any())

    if truth:
        expl = f"Found at least one farm with an irrigation time of less than 10 hours per week."
    else:
        expl = f"No farms with an irrigation time of less than 10 hours per week found."

    return truth, expl

def stmt_17(df: pd.DataFrame):
    """17. Most farms with wheat crops have a soil quality index of over 70."""
    needed = ["crop_type", "soil_quality_index"]
    missing = set(needed) - set(df.columns)
    if missing:
        return False, f"Missing required columns: {missing}"

    local = df.dropna(subset=needed).copy()
    local["soil_quality_index"] = pd.to_numeric(local["soil_quality_index"], errors="coerce")
    local = local.dropna(subset=["soil_quality_index"])

    crop_norm = local["crop_type"].astype(str).str.strip().str.lower()
    wheat_yes = crop_norm.eq("wheat")
    mask = local["soil_quality_index"] > 70

    truth = bool((local[wheat_yes][~mask]).shape[0] <= local[wheat_yes][mask].shape[0])

    if truth:
        expl = f"Most farms with wheat crops have a soil quality index of over 70."
    else:
        preview = local[wheat_yes][~mask][needed].to_dict(orient="records")
        expl = f"Found {len(local[wheat_yes][~mask])} farms with wheat crops and a soil quality index of 70 or less. Farms: {preview}."

    return truth, expl

def stmt_18(df: pd.DataFrame):
    """18. If a farm has an acreage of over 140 acres, then its yield is greater than 350 tons."""
    needed = ["acreage", "yield_tons"]
    missing = set(needed) - set(df.columns)
    if missing:
        return False, f"Missing required columns: {missing}"

    local = df.dropna(subset=needed).copy()
    local["acreage"] = pd.to_numeric(local["acreage"], errors="coerce")
    local["yield_tons"] = pd.to_numeric(local["yield_tons"], errors="coerce")
    local = local.dropna(subset=["acreage", "yield_tons"])

    antecedent = local["acreage"] > 140
    consequent = local["yield_tons"] > 350

    viol = local[antecedent & ~(consequent)]

    truth = bool(viol.empty)

    if truth:
        expl = f"No violations found. Checked {len(local[antecedent])} applicable rows."
    else:
        preview = viol[needed].to_dict(orient="records")
        expl = f"Found {len(viol)} violating rows. Violating rows: {preview}."

    return truth, expl

def stmt_19(df: pd.DataFrame):
    """19. All farms with a fertilizer usage of less than 600 kg have a yield of less than 300 tons."""
    needed = ["fertilizer_kg", "yield_tons"]
    missing = set(needed) - set(df.columns)
    if missing:
        return False, f"Missing required columns: {missing}"

    local = df.dropna(subset=needed).copy()
    local["fertilizer_kg"] = pd.to_numeric(local["fertilizer_kg"], errors="coerce")
    local["yield_tons"] = pd.to_numeric(local["yield_tons"], errors="coerce")
    local = local.dropna(subset=["fertilizer_kg", "yield_tons"])

    mask = local["fertilizer_kg"] < 600

    truth = bool((local[mask][local["yield_tons"] >= 300]).empty)

    if truth:
        expl = f"All farms with a fertilizer usage of less than 600 kg have a yield of less than 300 tons."
    else:
        preview = local[mask][local["yield_tons"] >= 300][needed].to_dict(orient="records")
        expl = f"Found {len(local[mask][local['yield_tons'] >= 300])} farms with a fertilizer usage of less than 600 kg and a yield of 300 tons or more. Farms: {preview}."

    return truth, expl

def stmt_20(df: pd.DataFrame):
    """20. There exists at least one farm with a soil quality index greater than 80."""
    needed = ["soil_quality_index"]
    missing = set(needed) - set(df.columns)
    if missing:
        return False, f"Missing required columns: {missing}"

    local = df.dropna(subset=needed).copy()
    local["soil_quality_index"] = pd.to_numeric(local["soil_quality_index"], errors="coerce")
    local = local.dropna(subset=["soil_quality_index"])

    mask = local["soil_quality_index"] > 80

    truth = bool(mask.any())

    if truth:
        expl = f"Found at least one farm with a soil quality index greater than 80."
    else:
        expl = f"No farms with a soil quality index greater than 80 found."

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
    main("./GPT-3-Tables/table_78.csv")