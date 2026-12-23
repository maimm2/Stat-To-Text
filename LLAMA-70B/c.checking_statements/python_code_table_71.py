import pandas as pd

def print_result(statement_no: int, description: str, truth: bool, explanation: str):
    status = "TRUE" if truth else "FALSE"
    print(f"\nStatement {statement_no}: {status}")
    print(f"  - {description}")
    print(f"  - Explanation: {explanation}")

def stmt_1(df: pd.DataFrame):
    """1. All individuals in the table have a cholesterol level greater than 169 mg/dL."""
    needed = ["cholesterol_mg_dl"]
    missing = set(needed) - set(df.columns)
    if missing:
        return False, f"Missing required columns: {missing}"

    local = df.dropna(subset=needed).copy()
    local["cholesterol_mg_dl"] = pd.to_numeric(local["cholesterol_mg_dl"], errors="coerce")
    local = local.dropna(subset=["cholesterol_mg_dl"])

    mask = local["cholesterol_mg_dl"] > 169
    truth = bool(mask.all())

    if truth:
        expl = f"No violations found. Checked {len(local)} rows."
    else:
        preview = local[~mask][needed].to_dict(orient="records")
        expl = f"Found {len(local[~mask])} violating rows. Violating rows: {preview}."

    return truth, expl

def stmt_2(df: pd.DataFrame):
    """2. There exists at least one individual with a diagnosis of asthma who is 72 years old."""
    needed = ["diagnosis", "age"]
    missing = set(needed) - set(df.columns)
    if missing:
        return False, f"Missing required columns: {missing}"

    local = df.dropna(subset=needed).copy()
    local["age"] = pd.to_numeric(local["age"], errors="coerce")
    local = local.dropna(subset=["age"])

    diagnosis_norm = local["diagnosis"].astype(str).str.strip().str.lower()
    asthma = diagnosis_norm.eq("asthma")
    mask = asthma & (local["age"] == 72)
    truth = bool(mask.any())

    if truth:
        expl = f"Found at least one matching row."
    else:
        expl = f"No matching rows found. Checked {len(local)} rows."

    return truth, expl

def stmt_3(df: pd.DataFrame):
    """3. For all individuals with a diagnosis of hypertension, their systolic blood pressure is greater than 140."""
    needed = ["diagnosis", "bp_systolic"]
    missing = set(needed) - set(df.columns)
    if missing:
        return False, f"Missing required columns: {missing}"

    local = df.dropna(subset=needed).copy()
    local["bp_systolic"] = pd.to_numeric(local["bp_systolic"], errors="coerce")
    local = local.dropna(subset=["bp_systolic"])

    diagnosis_norm = local["diagnosis"].astype(str).str.strip().str.lower()
    hypertension = diagnosis_norm.eq("hypertension")
    applicable = local[hypertension]
    mask = applicable["bp_systolic"] > 140
    truth = bool(mask.all())

    if truth:
        expl = f"No violations found. Checked {len(applicable)} applicable rows."
    else:
        preview = applicable[~mask][needed].to_dict(orient="records")
        expl = f"Found {len(applicable[~mask])} violating rows. Violating rows: {preview}."

    return truth, expl

def stmt_4(df: pd.DataFrame):
    """4. If an individual is a smoker, then their BMI is greater than 22."""
    needed = ["smoker", "bmi"]
    missing = set(needed) - set(df.columns)
    if missing:
        return False, f"Missing required columns: {missing}"

    local = df.dropna(subset=needed).copy()
    local["bmi"] = pd.to_numeric(local["bmi"], errors="coerce")
    local = local.dropna(subset=["bmi"])

    col_norm = local["smoker"].astype(str).str.strip().str.lower()
    smoker_yes = col_norm.isin(["yes", "y", "true", "t", "1"])
    consequent = local["bmi"] > 22
    viol = local[smoker_yes & ~(consequent)]

    truth = bool(viol.empty)

    if truth:
        expl = f"No violations found. Checked {len(local[smoker_yes])} applicable rows."
    else:
        preview = viol[needed].to_dict(orient="records")
        expl = f"Found {len(viol)} violating rows. Violating rows: {preview}."

    return truth, expl

def stmt_5(df: pd.DataFrame):
    """5. Most individuals in the table have a systolic blood pressure greater than 120."""
    needed = ["bp_systolic"]
    missing = set(needed) - set(df.columns)
    if missing:
        return False, f"Missing required columns: {missing}"

    local = df.dropna(subset=needed).copy()
    local["bp_systolic"] = pd.to_numeric(local["bp_systolic"], errors="coerce")
    local = local.dropna(subset=["bp_systolic"])

    mask = local["bp_systolic"] > 120
    truth = bool(mask.sum() > len(local) / 2)

    if truth:
        expl = f"Found {mask.sum()} matching rows out of {len(local)}."
    else:
        expl = f"Found {mask.sum()} matching rows out of {len(local)}, which is not most."

    return truth, expl

def stmt_6(df: pd.DataFrame):
    """6. No individual in the table has a diastolic blood pressure greater than 100 and is a non-smoker."""
    needed = ["bp_diastolic", "smoker"]
    missing = set(needed) - set(df.columns)
    if missing:
        return False, f"Missing required columns: {missing}"

    local = df.dropna(subset=needed).copy()
    local["bp_diastolic"] = pd.to_numeric(local["bp_diastolic"], errors="coerce")
    local = local.dropna(subset=["bp_diastolic"])

    col_norm = local["smoker"].astype(str).str.strip().str.lower()
    smoker_no = ~(col_norm.isin(["yes", "y", "true", "t", "1"]))
    mask = (local["bp_diastolic"] > 100) & smoker_no
    truth = bool(mask.sum() == 0)

    if truth:
        expl = f"No matching rows found. Checked {len(local)} rows."
    else:
        preview = local[mask][needed].to_dict(orient="records")
        expl = f"Found {mask.sum()} matching rows. Matching rows: {preview}."

    return truth, expl

def stmt_7(df: pd.DataFrame):
    """7. All individuals with a diagnosis of arthritis have a BMI greater than 26."""
    needed = ["diagnosis", "bmi"]
    missing = set(needed) - set(df.columns)
    if missing:
        return False, f"Missing required columns: {missing}"

    local = df.dropna(subset=needed).copy()
    local["bmi"] = pd.to_numeric(local["bmi"], errors="coerce")
    local = local.dropna(subset=["bmi"])

    diagnosis_norm = local["diagnosis"].astype(str).str.strip().str.lower()
    arthritis = diagnosis_norm.eq("arthritis")
    applicable = local[arthritis]
    mask = applicable["bmi"] > 26
    truth = bool(mask.all())

    if truth:
        expl = f"No violations found. Checked {len(applicable)} applicable rows."
    else:
        preview = applicable[~mask][needed].to_dict(orient="records")
        expl = f"Found {len(applicable[~mask])} violating rows. Violating rows: {preview}."

    return truth, expl

def stmt_8(df: pd.DataFrame):
    """8. There exists at least one individual with a diagnosis of migraine who is 27 years old."""
    needed = ["diagnosis", "age"]
    missing = set(needed) - set(df.columns)
    if missing:
        return False, f"Missing required columns: {missing}"

    local = df.dropna(subset=needed).copy()
    local["age"] = pd.to_numeric(local["age"], errors="coerce")
    local = local.dropna(subset=["age"])

    diagnosis_norm = local["diagnosis"].astype(str).str.strip().str.lower()
    migraine = diagnosis_norm.eq("migraine")
    mask = migraine & (local["age"] == 27)
    truth = bool(mask.any())

    if truth:
        expl = f"Found at least one matching row."
    else:
        expl = f"No matching rows found. Checked {len(local)} rows."

    return truth, expl

def stmt_9(df: pd.DataFrame):
    """9. For all individuals with a systolic blood pressure greater than 140, their cholesterol level is greater than 200 mg/dL."""
    needed = ["bp_systolic", "cholesterol_mg_dl"]
    missing = set(needed) - set(df.columns)
    if missing:
        return False, f"Missing required columns: {missing}"

    local = df.dropna(subset=needed).copy()
    local["bp_systolic"] = pd.to_numeric(local["bp_systolic"], errors="coerce")
    local["cholesterol_mg_dl"] = pd.to_numeric(local["cholesterol_mg_dl"], errors="coerce")
    local = local.dropna(subset=["bp_systolic", "cholesterol_mg_dl"])

    applicable = local[local["bp_systolic"] > 140]
    mask = applicable["cholesterol_mg_dl"] > 200
    truth = bool(mask.all())

    if truth:
        expl = f"No violations found. Checked {len(applicable)} applicable rows."
    else:
        preview = applicable[~mask][needed].to_dict(orient="records")
        expl = f"Found {len(applicable[~mask])} violating rows. Violating rows: {preview}."

    return truth, expl

def stmt_10(df: pd.DataFrame):
    """10. If an individual has a diagnosis of asthma, then their age is either less than 30 or greater than 70."""
    needed = ["diagnosis", "age"]
    missing = set(needed) - set(df.columns)
    if missing:
        return False, f"Missing required columns: {missing}"

    local = df.dropna(subset=needed).copy()
    local["age"] = pd.to_numeric(local["age"], errors="coerce")
    local = local.dropna(subset=["age"])

    diagnosis_norm = local["diagnosis"].astype(str).str.strip().str.lower()
    asthma = diagnosis_norm.eq("asthma")
    consequent = (local["age"] < 30) | (local["age"] > 70)
    viol = local[asthma & ~(consequent)]

    truth = bool(viol.empty)

    if truth:
        expl = f"No violations found. Checked {len(local[asthma])} applicable rows."
    else:
        preview = viol[needed].to_dict(orient="records")
        expl = f"Found {len(viol)} violating rows. Violating rows: {preview}."

    return truth, expl

def stmt_11(df: pd.DataFrame):
    """11. Most individuals in the table have a BMI greater than 25."""
    needed = ["bmi"]
    missing = set(needed) - set(df.columns)
    if missing:
        return False, f"Missing required columns: {missing}"

    local = df.dropna(subset=needed).copy()
    local["bmi"] = pd.to_numeric(local["bmi"], errors="coerce")
    local = local.dropna(subset=["bmi"])

    mask = local["bmi"] > 25
    truth = bool(mask.sum() > len(local) / 2)

    if truth:
        expl = f"Found {mask.sum()} matching rows out of {len(local)}."
    else:
        expl = f"Found {mask.sum()} matching rows out of {len(local)}, which is not most."

    return truth, expl

def stmt_12(df: pd.DataFrame):
    """12. No individual in the table has a cholesterol level less than 170 mg/dL and is a non-smoker."""
    needed = ["cholesterol_mg_dl", "smoker"]
    missing = set(needed) - set(df.columns)
    if missing:
        return False, f"Missing required columns: {missing}"

    local = df.dropna(subset=needed).copy()
    local["cholesterol_mg_dl"] = pd.to_numeric(local["cholesterol_mg_dl"], errors="coerce")
    local = local.dropna(subset=["cholesterol_mg_dl"])

    col_norm = local["smoker"].astype(str).str.strip().str.lower()
    smoker_no = ~(col_norm.isin(["yes", "y", "true", "t", "1"]))
    mask = (local["cholesterol_mg_dl"] < 170) & smoker_no
    truth = bool(mask.sum() == 0)

    if truth:
        expl = f"No matching rows found. Checked {len(local)} rows."
    else:
        preview = local[mask][needed].to_dict(orient="records")
        expl = f"Found {mask.sum()} matching rows. Matching rows: {preview}."

    return truth, expl

def stmt_13(df: pd.DataFrame):
    """13. All individuals with a diagnosis of diabetes have a systolic blood pressure greater than 140."""
    needed = ["diagnosis", "bp_systolic"]
    missing = set(needed) - set(df.columns)
    if missing:
        return False, f"Missing required columns: {missing}"

    local = df.dropna(subset=needed).copy()
    local["bp_systolic"] = pd.to_numeric(local["bp_systolic"], errors="coerce")
    local = local.dropna(subset=["bp_systolic"])

    diagnosis_norm = local["diagnosis"].astype(str).str.strip().str.lower()
    diabetes = diagnosis_norm.eq("diabetes")
    applicable = local[diabetes]
    mask = applicable["bp_systolic"] > 140
    truth = bool(mask.all())

    if truth:
        expl = f"No violations found. Checked {len(applicable)} applicable rows."
    else:
        preview = applicable[~mask][needed].to_dict(orient="records")
        expl = f"Found {len(applicable[~mask])} violating rows. Violating rows: {preview}."

    return truth, expl

def stmt_14(df: pd.DataFrame):
    """14. There exists at least one individual with a diagnosis of hypertension who is 63 years old."""
    needed = ["diagnosis", "age"]
    missing = set(needed) - set(df.columns)
    if missing:
        return False, f"Missing required columns: {missing}"

    local = df.dropna(subset=needed).copy()
    local["age"] = pd.to_numeric(local["age"], errors="coerce")
    local = local.dropna(subset=["age"])

    diagnosis_norm = local["diagnosis"].astype(str).str.strip().str.lower()
    hypertension = diagnosis_norm.eq("hypertension")
    mask = hypertension & (local["age"] == 63)
    truth = bool(mask.any())

    if truth:
        expl = f"Found at least one matching row."
    else:
        expl = f"No matching rows found. Checked {len(local)} rows."

    return truth, expl

def stmt_15(df: pd.DataFrame):
    """15. For all individuals with a BMI greater than 30, their systolic blood pressure is greater than 140."""
    needed = ["bmi", "bp_systolic"]
    missing = set(needed) - set(df.columns)
    if missing:
        return False, f"Missing required columns: {missing}"

    local = df.dropna(subset=needed).copy()
    local["bmi"] = pd.to_numeric(local["bmi"], errors="coerce")
    local["bp_systolic"] = pd.to_numeric(local["bp_systolic"], errors="coerce")
    local = local.dropna(subset=["bmi", "bp_systolic"])

    applicable = local[local["bmi"] > 30]
    mask = applicable["bp_systolic"] > 140
    truth = bool(mask.all())

    if truth:
        expl = f"No violations found. Checked {len(applicable)} applicable rows."
    else:
        preview = applicable[~mask][needed].to_dict(orient="records")
        expl = f"Found {len(applicable[~mask])} violating rows. Violating rows: {preview}."

    return truth, expl

def stmt_16(df: pd.DataFrame):
    """16. If an individual is a non-smoker, then their age is either less than 30 or greater than 60."""
    needed = ["smoker", "age"]
    missing = set(needed) - set(df.columns)
    if missing:
        return False, f"Missing required columns: {missing}"

    local = df.dropna(subset=needed).copy()
    local["age"] = pd.to_numeric(local["age"], errors="coerce")
    local = local.dropna(subset=["age"])

    col_norm = local["smoker"].astype(str).str.strip().str.lower()
    smoker_no = ~(col_norm.isin(["yes", "y", "true", "t", "1"]))
    consequent = (local["age"] < 30) | (local["age"] > 60)
    viol = local[smoker_no & ~(consequent)]

    truth = bool(viol.empty)

    if truth:
        expl = f"No violations found. Checked {len(local[smoker_no])} applicable rows."
    else:
        preview = viol[needed].to_dict(orient="records")
        expl = f"Found {len(viol)} violating rows. Violating rows: {preview}."

    return truth, expl

def stmt_17(df: pd.DataFrame):
    """17. Most individuals in the table have a diastolic blood pressure greater than 80."""
    needed = ["bp_diastolic"]
    missing = set(needed) - set(df.columns)
    if missing:
        return False, f"Missing required columns: {missing}"

    local = df.dropna(subset=needed).copy()
    local["bp_diastolic"] = pd.to_numeric(local["bp_diastolic"], errors="coerce")
    local = local.dropna(subset=["bp_diastolic"])

    mask = local["bp_diastolic"] > 80
    truth = bool(mask.sum() > len(local) / 2)

    if truth:
        expl = f"Found {mask.sum()} matching rows out of {len(local)}."
    else:
        expl = f"Found {mask.sum()} matching rows out of {len(local)}, which is not most."

    return truth, expl

def stmt_18(df: pd.DataFrame):
    """18. No individual in the table has a systolic blood pressure less than 120 and is a smoker."""
    needed = ["bp_systolic", "smoker"]
    missing = set(needed) - set(df.columns)
    if missing:
        return False, f"Missing required columns: {missing}"

    local = df.dropna(subset=needed).copy()
    local["bp_systolic"] = pd.to_numeric(local["bp_systolic"], errors="coerce")
    local = local.dropna(subset=["bp_systolic"])

    col_norm = local["smoker"].astype(str).str.strip().str.lower()
    smoker_yes = col_norm.isin(["yes", "y", "true", "t", "1"])
    mask = (local["bp_systolic"] < 120) & smoker_yes
    truth = bool(mask.sum() == 0)

    if truth:
        expl = f"No matching rows found. Checked {len(local)} rows."
    else:
        preview = local[mask][needed].to_dict(orient="records")
        expl = f"Found {mask.sum()} matching rows. Matching rows: {preview}."

    return truth, expl

def stmt_19(df: pd.DataFrame):
    """19. All individuals with a diagnosis of migraine have a BMI greater than 26."""
    needed = ["diagnosis", "bmi"]
    missing = set(needed) - set(df.columns)
    if missing:
        return False, f"Missing required columns: {missing}"

    local = df.dropna(subset=needed).copy()
    local["bmi"] = pd.to_numeric(local["bmi"], errors="coerce")
    local = local.dropna(subset=["bmi"])

    diagnosis_norm = local["diagnosis"].astype(str).str.strip().str.lower()
    migraine = diagnosis_norm.eq("migraine")
    applicable = local[migraine]
    mask = applicable["bmi"] > 26
    truth = bool(mask.all())

    if truth:
        expl = f"No violations found. Checked {len(applicable)} applicable rows."
    else:
        preview = applicable[~mask][needed].to_dict(orient="records")
        expl = f"Found {len(applicable[~mask])} violating rows. Violating rows: {preview}."

    return truth, expl

def stmt_20(df: pd.DataFrame):
    """20. There exists at least one individual with a diagnosis of arthritis who is 64 years old."""
    needed = ["diagnosis", "age"]
    missing = set(needed) - set(df.columns)
    if missing:
        return False, f"Missing required columns: {missing}"

    local = df.dropna(subset=needed).copy()
    local["age"] = pd.to_numeric(local["age"], errors="coerce")
    local = local.dropna(subset=["age"])

    diagnosis_norm = local["diagnosis"].astype(str).str.strip().str.lower()
    arthritis = diagnosis_norm.eq("arthritis")
    mask = arthritis & (local["age"] == 64)
    truth = bool(mask.any())

    if truth:
        expl = f"Found at least one matching row."
    else:
        expl = f"No matching rows found. Checked {len(local)} rows."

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
    main("./GPT-3-Tables/table_71.csv")