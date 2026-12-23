import pandas as pd

def print_result(statement_no: int, description: str, truth: bool, explanation: str):
    status = "TRUE" if truth else "FALSE"
    print(f"\nStatement {statement_no}: {status}")
    print(f"  - {description}")
    print(f"  - Explanation: {explanation}")

def stmt_1(df: pd.DataFrame):
    """1. All individuals in the table have a cholesterol level greater than 179 mg/dl."""
    needed = ["cholesterol_mg_dl"]
    missing = set(needed) - set(df.columns)
    if missing:
        return False, f"Missing required columns: {missing}"
    local = df.dropna(subset=needed).copy()
    local["cholesterol_mg_dl"] = pd.to_numeric(local["cholesterol_mg_dl"], errors="coerce")
    local = local.dropna(subset=["cholesterol_mg_dl"])
    mask = local["cholesterol_mg_dl"] > 179
    truth = bool(mask.all())
    if truth:
        expl = f"No violations found. Checked {len(local)} rows."
    else:
        preview = local[~mask][needed].to_dict(orient="records")
        expl = f"Found {len(local[~mask])} violating rows. Violating rows: {preview}."
    return truth, expl

def stmt_2(df: pd.DataFrame):
    """2. There exists at least one individual with a diagnosis of diabetes who is 24 years old."""
    needed = ["diagnosis", "age"]
    missing = set(needed) - set(df.columns)
    if missing:
        return False, f"Missing required columns: {missing}"
    local = df.dropna(subset=needed).copy()
    local["age"] = pd.to_numeric(local["age"], errors="coerce")
    local = local.dropna(subset=["age"])
    diagnosis_norm = local["diagnosis"].astype(str).str.strip().str.lower()
    mask = (diagnosis_norm.eq("diabetes")) & (local["age"] == 24)
    truth = bool(mask.any())
    if truth:
        expl = f"Found at least one matching row."
    else:
        expl = f"No matching rows found. Checked {len(local)} rows."
    return truth, expl

def stmt_3(df: pd.DataFrame):
    """3. For all individuals with a diagnosis of hypertension, their age is greater than 45."""
    needed = ["diagnosis", "age"]
    missing = set(needed) - set(df.columns)
    if missing:
        return False, f"Missing required columns: {missing}"
    local = df.dropna(subset=needed).copy()
    local["age"] = pd.to_numeric(local["age"], errors="coerce")
    local = local.dropna(subset=["age"])
    diagnosis_norm = local["diagnosis"].astype(str).str.strip().str.lower()
    antecedent = diagnosis_norm.eq("hypertension")
    consequent = local["age"] > 45
    viol = local[antecedent & ~(consequent)]
    truth = bool(viol.empty)
    if truth:
        expl = f"No violations found. Checked {len(local[antecedent])} applicable rows."
    else:
        preview = viol[needed].to_dict(orient="records")
        expl = f"Found {len(viol)} violating rows. Violating rows: {preview}."
    return truth, expl

def stmt_4(df: pd.DataFrame):
    """4. If an individual is a smoker, then their BMI is greater than 20."""
    needed = ["smoker", "bmi"]
    missing = set(needed) - set(df.columns)
    if missing:
        return False, f"Missing required columns: {missing}"
    local = df.dropna(subset=needed).copy()
    local["bmi"] = pd.to_numeric(local["bmi"], errors="coerce")
    local = local.dropna(subset=["bmi"])
    smoker_yes = local["smoker"].astype(str).str.strip().str.lower().isin(["yes", "y", "true", "t", "1"])
    antecedent = smoker_yes
    consequent = local["bmi"] > 20
    viol = local[antecedent & ~(consequent)]
    truth = bool(viol.empty)
    if truth:
        expl = f"No violations found. Checked {len(local[antecedent])} applicable rows."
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
    """6. No individual in the table has a diastolic blood pressure less than 70."""
    needed = ["bp_diastolic"]
    missing = set(needed) - set(df.columns)
    if missing:
        return False, f"Missing required columns: {missing}"
    local = df.dropna(subset=needed).copy()
    local["bp_diastolic"] = pd.to_numeric(local["bp_diastolic"], errors="coerce")
    local = local.dropna(subset=["bp_diastolic"])
    mask = local["bp_diastolic"] < 70
    truth = bool(mask.sum() == 0)
    if truth:
        expl = f"No matching rows found. Checked {len(local)} rows."
    else:
        preview = local[mask][needed].to_dict(orient="records")
        expl = f"Found {mask.sum()} matching rows. Matching rows: {preview}."
    return truth, expl

def stmt_7(df: pd.DataFrame):
    """7. All individuals with a BMI greater than 30 have a diagnosis of diabetes or hypertension."""
    needed = ["bmi", "diagnosis"]
    missing = set(needed) - set(df.columns)
    if missing:
        return False, f"Missing required columns: {missing}"
    local = df.dropna(subset=needed).copy()
    local["bmi"] = pd.to_numeric(local["bmi"], errors="coerce")
    local = local.dropna(subset=["bmi"])
    diagnosis_norm = local["diagnosis"].astype(str).str.strip().str.lower()
    antecedent = local["bmi"] > 30
    consequent = diagnosis_norm.isin(["diabetes", "hypertension"])
    viol = local[antecedent & ~(consequent)]
    truth = bool(viol.empty)
    if truth:
        expl = f"No violations found. Checked {len(local[antecedent])} applicable rows."
    else:
        preview = viol[needed].to_dict(orient="records")
        expl = f"Found {len(viol)} violating rows. Violating rows: {preview}."
    return truth, expl

def stmt_8(df: pd.DataFrame):
    """8. There exists at least one individual with a diagnosis of asthma who is 77 years old."""
    needed = ["diagnosis", "age"]
    missing = set(needed) - set(df.columns)
    if missing:
        return False, f"Missing required columns: {missing}"
    local = df.dropna(subset=needed).copy()
    local["age"] = pd.to_numeric(local["age"], errors="coerce")
    local = local.dropna(subset=["age"])
    diagnosis_norm = local["diagnosis"].astype(str).str.strip().str.lower()
    mask = (diagnosis_norm.eq("asthma")) & (local["age"] == 77)
    truth = bool(mask.any())
    if truth:
        expl = f"Found at least one matching row."
    else:
        expl = f"No matching rows found. Checked {len(local)} rows."
    return truth, expl

def stmt_9(df: pd.DataFrame):
    """9. For all individuals with a diagnosis of arthritis, their age is greater than 50."""
    needed = ["diagnosis", "age"]
    missing = set(needed) - set(df.columns)
    if missing:
        return False, f"Missing required columns: {missing}"
    local = df.dropna(subset=needed).copy()
    local["age"] = pd.to_numeric(local["age"], errors="coerce")
    local = local.dropna(subset=["age"])
    diagnosis_norm = local["diagnosis"].astype(str).str.strip().str.lower()
    antecedent = diagnosis_norm.eq("arthritis")
    consequent = local["age"] > 50
    viol = local[antecedent & ~(consequent)]
    truth = bool(viol.empty)
    if truth:
        expl = f"No violations found. Checked {len(local[antecedent])} applicable rows."
    else:
        preview = viol[needed].to_dict(orient="records")
        expl = f"Found {len(viol)} violating rows. Violating rows: {preview}."
    return truth, expl

def stmt_10(df: pd.DataFrame):
    """10. If an individual has a cholesterol level greater than 230 mg/dl, then they are a smoker."""
    needed = ["cholesterol_mg_dl", "smoker"]
    missing = set(needed) - set(df.columns)
    if missing:
        return False, f"Missing required columns: {missing}"
    local = df.dropna(subset=needed).copy()
    local["cholesterol_mg_dl"] = pd.to_numeric(local["cholesterol_mg_dl"], errors="coerce")
    local = local.dropna(subset=["cholesterol_mg_dl"])
    smoker_yes = local["smoker"].astype(str).str.strip().str.lower().isin(["yes", "y", "true", "t", "1"])
    antecedent = local["cholesterol_mg_dl"] > 230
    consequent = smoker_yes
    viol = local[antecedent & ~(consequent)]
    truth = bool(viol.empty)
    if truth:
        expl = f"No violations found. Checked {len(local[antecedent])} applicable rows."
    else:
        preview = viol[needed].to_dict(orient="records")
        expl = f"Found {len(viol)} violating rows. Violating rows: {preview}."
    return truth, expl

def stmt_11(df: pd.DataFrame):
    """11. Most individuals in the table have a systolic blood pressure less than 155."""
    needed = ["bp_systolic"]
    missing = set(needed) - set(df.columns)
    if missing:
        return False, f"Missing required columns: {missing}"
    local = df.dropna(subset=needed).copy()
    local["bp_systolic"] = pd.to_numeric(local["bp_systolic"], errors="coerce")
    local = local.dropna(subset=["bp_systolic"])
    mask = local["bp_systolic"] < 155
    truth = bool(mask.sum() > len(local) / 2)
    if truth:
        expl = f"Found {mask.sum()} matching rows out of {len(local)}."
    else:
        expl = f"Found {mask.sum()} matching rows out of {len(local)}, which is not most."
    return truth, expl

def stmt_12(df: pd.DataFrame):
    """12. All individuals with a diagnosis of diabetes have a BMI greater than 24."""
    needed = ["diagnosis", "bmi"]
    missing = set(needed) - set(df.columns)
    if missing:
        return False, f"Missing required columns: {missing}"
    local = df.dropna(subset=needed).copy()
    local["bmi"] = pd.to_numeric(local["bmi"], errors="coerce")
    local = local.dropna(subset=["bmi"])
    diagnosis_norm = local["diagnosis"].astype(str).str.strip().str.lower()
    antecedent = diagnosis_norm.eq("diabetes")
    consequent = local["bmi"] > 24
    viol = local[antecedent & ~(consequent)]
    truth = bool(viol.empty)
    if truth:
        expl = f"No violations found. Checked {len(local[antecedent])} applicable rows."
    else:
        preview = viol[needed].to_dict(orient="records")
        expl = f"Found {len(viol)} violating rows. Violating rows: {preview}."
    return truth, expl

def stmt_13(df: pd.DataFrame):
    """13. There exists at least one individual with a diagnosis of hypertension who is 46 years old."""
    needed = ["diagnosis", "age"]
    missing = set(needed) - set(df.columns)
    if missing:
        return False, f"Missing required columns: {missing}"
    local = df.dropna(subset=needed).copy()
    local["age"] = pd.to_numeric(local["age"], errors="coerce")
    local = local.dropna(subset=["age"])
    diagnosis_norm = local["diagnosis"].astype(str).str.strip().str.lower()
    mask = (diagnosis_norm.eq("hypertension")) & (local["age"] == 46)
    truth = bool(mask.any())
    if truth:
        expl = f"Found at least one matching row."
    else:
        expl = f"No matching rows found. Checked {len(local)} rows."
    return truth, expl

def stmt_14(df: pd.DataFrame):
    """14. No individual in the table has a systolic blood pressure greater than 155 and is a non-smoker."""
    needed = ["bp_systolic", "smoker"]
    missing = set(needed) - set(df.columns)
    if missing:
        return False, f"Missing required columns: {missing}"
    local = df.dropna(subset=needed).copy()
    local["bp_systolic"] = pd.to_numeric(local["bp_systolic"], errors="coerce")
    local = local.dropna(subset=["bp_systolic"])
    smoker_yes = local["smoker"].astype(str).str.strip().str.lower().isin(["yes", "y", "true", "t", "1"])
    mask = (local["bp_systolic"] > 155) & ~(smoker_yes)
    truth = bool(mask.sum() == 0)
    if truth:
        expl = f"No matching rows found. Checked {len(local)} rows."
    else:
        preview = local[mask][needed].to_dict(orient="records")
        expl = f"Found {mask.sum()} matching rows. Matching rows: {preview}."
    return truth, expl

def stmt_15(df: pd.DataFrame):
    """15. For all individuals with a BMI less than 25, their age is less than 60."""
    needed = ["bmi", "age"]
    missing = set(needed) - set(df.columns)
    if missing:
        return False, f"Missing required columns: {missing}"
    local = df.dropna(subset=needed).copy()
    local["bmi"] = pd.to_numeric(local["bmi"], errors="coerce")
    local["age"] = pd.to_numeric(local["age"], errors="coerce")
    local = local.dropna(subset=["bmi", "age"])
    antecedent = local["bmi"] < 25
    consequent = local["age"] < 60
    viol = local[antecedent & ~(consequent)]
    truth = bool(viol.empty)
    if truth:
        expl = f"No violations found. Checked {len(local[antecedent])} applicable rows."
    else:
        preview = viol[needed].to_dict(orient="records")
        expl = f"Found {len(viol)} violating rows. Violating rows: {preview}."
    return truth, expl

def stmt_16(df: pd.DataFrame):
    """16. If an individual is a smoker, then their diastolic blood pressure is greater than 75."""
    needed = ["smoker", "bp_diastolic"]
    missing = set(needed) - set(df.columns)
    if missing:
        return False, f"Missing required columns: {missing}"
    local = df.dropna(subset=needed).copy()
    local["bp_diastolic"] = pd.to_numeric(local["bp_diastolic"], errors="coerce")
    local = local.dropna(subset=["bp_diastolic"])
    smoker_yes = local["smoker"].astype(str).str.strip().str.lower().isin(["yes", "y", "true", "t", "1"])
    antecedent = smoker_yes
    consequent = local["bp_diastolic"] > 75
    viol = local[antecedent & ~(consequent)]
    truth = bool(viol.empty)
    if truth:
        expl = f"No violations found. Checked {len(local[antecedent])} applicable rows."
    else:
        preview = viol[needed].to_dict(orient="records")
        expl = f"Found {len(viol)} violating rows. Violating rows: {preview}."
    return truth, expl

def stmt_17(df: pd.DataFrame):
    """17. Most individuals in the table have a cholesterol level greater than 200 mg/dl."""
    needed = ["cholesterol_mg_dl"]
    missing = set(needed) - set(df.columns)
    if missing:
        return False, f"Missing required columns: {missing}"
    local = df.dropna(subset=needed).copy()
    local["cholesterol_mg_dl"] = pd.to_numeric(local["cholesterol_mg_dl"], errors="coerce")
    local = local.dropna(subset=["cholesterol_mg_dl"])
    mask = local["cholesterol_mg_dl"] > 200
    truth = bool(mask.sum() > len(local) / 2)
    if truth:
        expl = f"Found {mask.sum()} matching rows out of {len(local)}."
    else:
        expl = f"Found {mask.sum()} matching rows out of {len(local)}, which is not most."
    return truth, expl

def stmt_18(df: pd.DataFrame):
    """18. All individuals with a diagnosis of asthma have a BMI less than 32."""
    needed = ["diagnosis", "bmi"]
    missing = set(needed) - set(df.columns)
    if missing:
        return False, f"Missing required columns: {missing}"
    local = df.dropna(subset=needed).copy()
    local["bmi"] = pd.to_numeric(local["bmi"], errors="coerce")
    local = local.dropna(subset=["bmi"])
    diagnosis_norm = local["diagnosis"].astype(str).str.strip().str.lower()
    antecedent = diagnosis_norm.eq("asthma")
    consequent = local["bmi"] < 32
    viol = local[antecedent & ~(consequent)]
    truth = bool(viol.empty)
    if truth:
        expl = f"No violations found. Checked {len(local[antecedent])} applicable rows."
    else:
        preview = viol[needed].to_dict(orient="records")
        expl = f"Found {len(viol)} violating rows. Violating rows: {preview}."
    return truth, expl

def stmt_19(df: pd.DataFrame):
    """19. There exists at least one individual with a diagnosis of diabetes who is 60 years old."""
    needed = ["diagnosis", "age"]
    missing = set(needed) - set(df.columns)
    if missing:
        return False, f"Missing required columns: {missing}"
    local = df.dropna(subset=needed).copy()
    local["age"] = pd.to_numeric(local["age"], errors="coerce")
    local = local.dropna(subset=["age"])
    diagnosis_norm = local["diagnosis"].astype(str).str.strip().str.lower()
    mask = (diagnosis_norm.eq("diabetes")) & (local["age"] == 60)
    truth = bool(mask.any())
    if truth:
        expl = f"Found at least one matching row."
    else:
        expl = f"No matching rows found. Checked {len(local)} rows."
    return truth, expl

def stmt_20(df: pd.DataFrame):
    """20. No individual in the table has a diastolic blood pressure less than 70 and is a non-smoker."""
    needed = ["bp_diastolic", "smoker"]
    missing = set(needed) - set(df.columns)
    if missing:
        return False, f"Missing required columns: {missing}"
    local = df.dropna(subset=needed).copy()
    local["bp_diastolic"] = pd.to_numeric(local["bp_diastolic"], errors="coerce")
    local = local.dropna(subset=["bp_diastolic"])
    smoker_yes = local["smoker"].astype(str).str.strip().str.lower().isin(["yes", "y", "true", "t", "1"])
    mask = (local["bp_diastolic"] < 70) & ~(smoker_yes)
    truth = bool(mask.sum() == 0)
    if truth:
        expl = f"No matching rows found. Checked {len(local)} rows."
    else:
        preview = local[mask][needed].to_dict(orient="records")
        expl = f"Found {mask.sum()} matching rows. Matching rows: {preview}."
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
    main("./GPT-3-Tables/table_21.csv")