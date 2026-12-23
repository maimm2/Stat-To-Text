import pandas as pd

def print_result(statement_no: int, description: str, truth: bool, explanation: str):
    status = "TRUE" if truth else "FALSE"
    print(f"\nStatement {statement_no}: {status}")
    print(f"  - {description}")
    print(f"  - Explanation: {explanation}")

def stmt_1(df: pd.DataFrame):
    """1. All individuals in the table have a diagnosis of either migraine, hypertension, diabetes, asthma, or arthritis."""

    needed = ["diagnosis"]
    missing = set(needed) - set(df.columns)
    if missing:
        return False, f"Missing required columns: {missing}"

    local = df.dropna(subset=needed).copy()
    diagnosis_norm = local["diagnosis"].astype(str).str.strip().str.lower()
    condition = diagnosis_norm.isin(["migraine", "hypertension", "diabetes", "asthma", "arthritis"])

    truth = bool(condition.all())

    if truth:
        expl = f"No violations found. Checked {len(local)} rows."
    else:
        preview = local[~condition].to_dict(orient="records")
        expl = f"Found {len(local[~condition])} violating rows. Violating rows: {preview}."

    return truth, expl

def stmt_2(df: pd.DataFrame):
    """2. There exists at least one individual in the table who is a smoker."""

    needed = ["smoker"]
    missing = set(needed) - set(df.columns)
    if missing:
        return False, f"Missing required columns: {missing}"

    local = df.dropna(subset=needed).copy()
    smoker_yes = local["smoker"].astype(str).str.strip().str.lower().isin(["yes", "y", "true", "t", "1"])

    truth = bool(smoker_yes.any())

    if truth:
        expl = f"No violations found. Checked {len(local)} rows."
    else:
        preview = local[~smoker_yes].to_dict(orient="records")
        expl = f"Found {len(local[~smoker_yes])} violating rows. Violating rows: {preview}."

    return truth, expl

def stmt_3(df: pd.DataFrame):
    """3. For all individuals in the table, their age is either 24, 27, 32, 45, 48, 49, 55, 56, 63, or 72 years."""

    needed = ["age"]
    missing = set(needed) - set(df.columns)
    if missing:
        return False, f"Missing required columns: {missing}"

    local = df.dropna(subset=needed).copy()
    local["age"] = pd.to_numeric(local["age"], errors="coerce")
    local = local.dropna(subset=["age"])

    condition = local["age"].isin([24, 27, 32, 45, 48, 49, 55, 56, 63, 72])

    truth = bool(condition.all())

    if truth:
        expl = f"No violations found. Checked {len(local)} rows."
    else:
        preview = local[~condition].to_dict(orient="records")
        expl = f"Found {len(local[~condition])} violating rows. Violating rows: {preview}."

    return truth, expl

def stmt_4(df: pd.DataFrame):
    """4. Most individuals in the table have a systolic blood pressure greater than 120 mmHg."""

    needed = ["bp_systolic"]
    missing = set(needed) - set(df.columns)
    if missing:
        return False, f"Missing required columns: {missing}"

    local = df.dropna(subset=needed).copy()
    local["bp_systolic"] = pd.to_numeric(local["bp_systolic"], errors="coerce")
    local = local.dropna(subset=["bp_systolic"])

    condition = (local["bp_systolic"] > 120)

    truth = bool(condition.any())

    if truth:
        expl = f"No violations found. Checked {len(local)} rows."
    else:
        preview = local[~condition].to_dict(orient="records")
        expl = f"Found {len(local[~condition])} violating rows. Violating rows: {preview}."

    return truth, expl

def stmt_5(df: pd.DataFrame):
    """5. If an individual has hypertension, then their systolic blood pressure is greater than 140 mmHg."""

    needed = ["diagnosis", "bp_systolic"]
    missing = set(needed) - set(df.columns)
    if missing:
        return False, f"Missing required columns: {missing}"

    local = df.dropna(subset=needed).copy()
    diagnosis_norm = local["diagnosis"].astype(str).str.strip().str.lower()
    hypertension = diagnosis_norm.isin(["hypertension"])
    condition = (local["bp_systolic"] > 140)

    antecedent = hypertension
    consequent = condition

    viol = local[antecedent & ~(consequent)]

    truth = bool(viol.empty)

    if truth:
        expl = f"No violations found. Checked {len(local[antecedent])} applicable rows."
    else:
        preview = viol[["diagnosis", "bp_systolic"]].to_dict(orient="records")
        expl = f"Found {len(viol)} violating rows. Violating rows: {preview}."

    return truth, expl

def stmt_6(df: pd.DataFrame):
    """6. All individuals with a diagnosis of asthma do not smoke."""

    needed = ["diagnosis", "smoker"]
    missing = set(needed) - set(df.columns)
    if missing:
        return False, f"Missing required columns: {missing}"

    local = df.dropna(subset=needed).copy()
    diagnosis_norm = local["diagnosis"].astype(str).str.strip().str.lower()
    asthma = diagnosis_norm.isin(["asthma"])
    smoker_yes = local["smoker"].astype(str).str.strip().str.lower().isin(["yes", "y", "true", "t", "1"])

    condition = asthma & smoker_yes

    truth = bool(condition.empty)

    if truth:
        expl = f"No violations found. Checked {len(local)} rows."
    else:
        preview = local[condition].to_dict(orient="records")
        expl = f"Found {len(local[condition])} violating rows. Violating rows: {preview}."

    return truth, expl

def stmt_7(df: pd.DataFrame):
    """7. There exists at least one individual in the table who has a BMI greater than 30."""

    needed = ["bmi"]
    missing = set(needed) - set(df.columns)
    if missing:
        return False, f"Missing required columns: {missing}"

    local = df.dropna(subset=needed).copy()
    local["bmi"] = pd.to_numeric(local["bmi"], errors="coerce")
    local = local.dropna(subset=["bmi"])

    condition = (local["bmi"] > 30)

    truth = bool(condition.any())

    if truth:
        expl = f"No violations found. Checked {len(local)} rows."
    else:
        preview = local[~condition].to_dict(orient="records")
        expl = f"Found {len(local[~condition])} violating rows. Violating rows: {preview}."

    return truth, expl

def stmt_8(df: pd.DataFrame):
    """8. For all individuals with a BMI greater than 30, their systolic blood pressure is greater than 130 mmHg."""

    needed = ["bmi", "bp_systolic"]
    missing = set(needed) - set(df.columns)
    if missing:
        return False, f"Missing required columns: {missing}"

    local = df.dropna(subset=needed).copy()
    local["bmi"] = pd.to_numeric(local["bmi"], errors="coerce")
    local = local.dropna(subset=["bmi"])
    local["bp_systolic"] = pd.to_numeric(local["bp_systolic"], errors="coerce")
    local = local.dropna(subset=["bp_systolic"])

    condition = (local["bmi"] > 30)
    condition2 = (local["bp_systolic"] > 130)

    antecedent = condition
    consequent = condition2

    viol = local[antecedent & ~(consequent)]

    truth = bool(viol.empty)

    if truth:
        expl = f"No violations found. Checked {len(local[antecedent])} applicable rows."
    else:
        preview = viol[["bmi", "bp_systolic"]].to_dict(orient="records")
        expl = f"Found {len(viol)} violating rows. Violating rows: {preview}."

    return truth, expl

def stmt_9(df: pd.DataFrame):
    """9. If an individual has a BMI between 20 and 25, then their age is less than 40 years."""

    needed = ["bmi", "age"]
    missing = set(needed) - set(df.columns)
    if missing:
        return False, f"Missing required columns: {missing}"

    local = df.dropna(subset=needed).copy()
    local["bmi"] = pd.to_numeric(local["bmi"], errors="coerce")
    local = local.dropna(subset=["bmi"])
    local["age"] = pd.to_numeric(local["age"], errors="coerce")
    local = local.dropna(subset=["age"])

    condition = (local["bmi"] >= 20) & (local["bmi"] <= 25)
    condition2 = (local["age"] < 40)

    antecedent = condition
    consequent = condition2

    viol = local[antecedent & ~(consequent)]

    truth = bool(viol.empty)

    if truth:
        expl = f"No violations found. Checked {len(local[antecedent])} applicable rows."
    else:
        preview = viol[["bmi", "age"]].to_dict(orient="records")
        expl = f"Found {len(viol)} violating rows. Violating rows: {preview}."

    return truth, expl

def stmt_10(df: pd.DataFrame):
    """10. Most individuals in the table have a cholesterol level greater than 200 mg/dL."""

    needed = ["cholesterol_mg_dl"]
    missing = set(needed) - set(df.columns)
    if missing:
        return False, f"Missing required columns: {missing}"

    local = df.dropna(subset=needed).copy()
    local["cholesterol_mg_dl"] = pd.to_numeric(local["cholesterol_mg_dl"], errors="coerce")
    local = local.dropna(subset=["cholesterol_mg_dl"])

    condition = (local["cholesterol_mg_dl"] > 200)

    truth = bool(condition.any())

    if truth:
        expl = f"No violations found. Checked {len(local)} rows."
    else:
        preview = local[~condition].to_dict(orient="records")
        expl = f"Found {len(local[~condition])} violating rows. Violating rows: {preview}."

    return truth, expl

def stmt_11(df: pd.DataFrame):
    """11. If an individual has a diagnosis of diabetes, then their cholesterol level is greater than 200 mg/dL."""

    needed = ["diagnosis", "cholesterol_mg_dl"]
    missing = set(needed) - set(df.columns)
    if missing:
        return False, f"Missing required columns: {missing}"

    local = df.dropna(subset=needed).copy()
    diagnosis_norm = local["diagnosis"].astype(str).str.strip().str.lower()
    diabetes = diagnosis_norm.isin(["diabetes"])
    condition = (local["cholesterol_mg_dl"] > 200)

    antecedent = diabetes
    consequent = condition

    viol = local[antecedent & ~(consequent)]

    truth = bool(viol.empty)

    if truth:
        expl = f"No violations found. Checked {len(local[antecedent])} applicable rows."
    else:
        preview = viol[["diagnosis", "cholesterol_mg_dl"]].to_dict(orient="records")
        expl = f"Found {len(viol)} violating rows. Violating rows: {preview}."

    return truth, expl

def stmt_12(df: pd.DataFrame):
    """12. All individuals with a systolic blood pressure greater than 140 mmHg have a diagnosis of either hypertension or diabetes."""

    needed = ["bp_systolic", "diagnosis"]
    missing = set(needed) - set(df.columns)
    if missing:
        return False, f"Missing required columns: {missing}"

    local = df.dropna(subset=needed).copy()
    local["bp_systolic"] = pd.to_numeric(local["bp_systolic"], errors="coerce")
    local = local.dropna(subset=["bp_systolic"])
    diagnosis_norm = local["diagnosis"].astype(str).str.strip().str.lower()
    hypertension = diagnosis_norm.isin(["hypertension"])
    diabetes = diagnosis_norm.isin(["diabetes"])

    condition = (local["bp_systolic"] > 140)
    condition2 = (hypertension | diabetes)

    truth = bool(condition.all() & condition2.all())

    if truth:
        expl = f"No violations found. Checked {len(local)} rows."
    else:
        preview = local[(condition & ~condition2)].to_dict(orient="records")
        expl = f"Found {len(local[(condition & ~condition2)])} violating rows. Violating rows: {preview}."

    return truth, expl

def stmt_13(df: pd.DataFrame):
    """13. There exists at least one individual in the table who is not a smoker."""

    needed = ["smoker"]
    missing = set(needed) - set(df.columns)
    if missing:
        return False, f"Missing required columns: {missing}"

    local = df.dropna(subset=needed).copy()
    smoker_yes = local["smoker"].astype(str).str.strip().str.lower().isin(["yes", "y", "true", "t", "1"])

    truth = bool(~smoker_yes.any())

    if truth:
        expl = f"No violations found. Checked {len(local)} rows."
    else:
        preview = local[smoker_yes].to_dict(orient="records")
        expl = f"Found {len(local[smoker_yes])} violating rows. Violating rows: {preview}."

    return truth, expl

def stmt_14(df: pd.DataFrame):
    """14. For all individuals with a diagnosis of migraine, their systolic blood pressure is less than 140 mmHg."""

    needed = ["diagnosis", "bp_systolic"]
    missing = set(needed) - set(df.columns)
    if missing:
        return False, f"Missing required columns: {missing}"

    local = df.dropna(subset=needed).copy()
    local["bp_systolic"] = pd.to_numeric(local["bp_systolic"], errors="coerce")
    local = local.dropna(subset=["bp_systolic"])
    diagnosis_norm = local["diagnosis"].astype(str).str.strip().str.lower()
    migraine = diagnosis_norm.isin(["migraine"])

    condition = (local["bp_systolic"] < 140)

    truth = bool(condition.all())

    if truth:
        expl = f"No violations found. Checked {len(local[migraine])} applicable rows."
    else:
        preview = local[(migraine & ~condition)].to_dict(orient="records")
        expl = f"Found {len(local[(migraine & ~condition)])} violating rows. Violating rows: {preview}."

    return truth, expl

def stmt_15(df: pd.DataFrame):
    """15. If an individual has a BMI greater than 30, then their age is greater than 30 years."""

    needed = ["bmi", "age"]
    missing = set(needed) - set(df.columns)
    if missing:
        return False, f"Missing required columns: {missing}"

    local = df.dropna(subset=needed).copy()
    local["bmi"] = pd.to_numeric(local["bmi"], errors="coerce")
    local = local.dropna(subset=["bmi"])
    local["age"] = pd.to_numeric(local["age"], errors="coerce")
    local = local.dropna(subset=["age"])

    condition = (local["bmi"] > 30)
    condition2 = (local["age"] > 30)

    antecedent = condition
    consequent = condition2

    viol = local[antecedent & ~(consequent)]

    truth = bool(viol.empty)

    if truth:
        expl = f"No violations found. Checked {len(local[antecedent])} applicable rows."
    else:
        preview = viol[["bmi", "age"]].to_dict(orient="records")
        expl = f"Found {len(viol)} violating rows. Violating rows: {preview}."

    return truth, expl

def stmt_16(df: pd.DataFrame):
    """16. Most individuals in the table have a systolic blood pressure less than 150 mmHg."""

    needed = ["bp_systolic"]
    missing = set(needed) - set(df.columns)
    if missing:
        return False, f"Missing required columns: {missing}"

    local = df.dropna(subset=needed).copy()
    local["bp_systolic"] = pd.to_numeric(local["bp_systolic"], errors="coerce")
    local = local.dropna(subset=["bp_systolic"])

    condition = (local["bp_systolic"] < 150)

    truth = bool(condition.any())

    if truth:
        expl = f"No violations found. Checked {len(local)} rows."
    else:
        preview = local[~condition].to_dict(orient="records")
        expl = f"Found {len(local[~condition])} violating rows. Violating rows: {preview}."

    return truth, expl

def stmt_17(df: pd.DataFrame):
    """17. If an individual has a diagnosis of arthritis, then they do not smoke."""

    needed = ["diagnosis", "smoker"]
    missing = set(needed) - set(df.columns)
    if missing:
        return False, f"Missing required columns: {missing}"

    local = df.dropna(subset=needed).copy()
    diagnosis_norm = local["diagnosis"].astype(str).str.strip().str.lower()
    arthritis = diagnosis_norm.isin(["arthritis"])
    smoker_yes = local["smoker"].astype(str).str.strip().str.lower().isin(["yes", "y", "true", "t", "1"])

    antecedent = arthritis
    consequent = ~smoker_yes

    viol = local[antecedent & ~(consequent)]

    truth = bool(viol.empty)

    if truth:
        expl = f"No violations found. Checked {len(local[antecedent])} applicable rows."
    else:
        preview = viol[["diagnosis", "smoker"]].to_dict(orient="records")
        expl = f"Found {len(viol)} violating rows. Violating rows: {preview}."

    return truth, expl

def stmt_18(df: pd.DataFrame):
    """18. All individuals with a systolic blood pressure greater than 150 mmHg have a diagnosis of either hypertension or diabetes."""

    needed = ["bp_systolic", "diagnosis"]
    missing = set(needed) - set(df.columns)
    if missing:
        return False, f"Missing required columns: {missing}"

    local = df.dropna(subset=needed).copy()
    local["bp_systolic"] = pd.to_numeric(local["bp_systolic"], errors="coerce")
    local = local.dropna(subset=["bp_systolic"])
    diagnosis_norm = local["diagnosis"].astype(str).str.strip().str.lower()
    hypertension = diagnosis_norm.isin(["hypertension"])
    diabetes = diagnosis_norm.isin(["diabetes"])

    condition = (local["bp_systolic"] > 150)
    condition2 = (hypertension | diabetes)

    truth = bool(condition.all() & condition2.all())

    if truth:
        expl = f"No violations found. Checked {len(local)} rows."
    else:
        preview = local[(condition & ~condition2)].to_dict(orient="records")
        expl = f"Found {len(local[(condition & ~condition2)])} violating rows. Violating rows: {preview}."

    return truth, expl

def stmt_19(df: pd.DataFrame):
    """19. There exists at least one individual in the table who has a systolic blood pressure greater than 150 mmHg."""

    needed = ["bp_systolic"]
    missing = set(needed) - set(df.columns)
    if missing:
        return False, f"Missing required columns: {missing}"

    local = df.dropna(subset=needed).copy()
    local["bp_systolic"] = pd.to_numeric(local["bp_systolic"], errors="coerce")
    local = local.dropna(subset=["bp_systolic"])

    condition = (local["bp_systolic"] > 150)

    truth = bool(condition.any())

    if truth:
        expl = f"No violations found. Checked {len(local)} rows."
    else:
        preview = local[~condition].to_dict(orient="records")
        expl = f"Found {len(local[~condition])} violating rows. Violating rows: {preview}."

    return truth, expl

def stmt_20(df: pd.DataFrame):
    """20. For all individuals with a diagnosis of asthma, their systolic blood pressure is less than 140 mmHg."""

    needed = ["diagnosis", "bp_systolic"]
    missing = set(needed) - set(df.columns)
    if missing:
        return False, f"Missing required columns: {missing}"

    local = df.dropna(subset=needed).copy()
    local["bp_systolic"] = pd.to_numeric(local["bp_systolic"], errors="coerce")
    local = local.dropna(subset=["bp_systolic"])
    diagnosis_norm = local["diagnosis"].astype(str).str.strip().str.lower()
    asthma = diagnosis_norm.isin(["asthma"])

    condition = (local["bp_systolic"] < 140)

    truth = bool(condition.all())

    if truth:
        expl = f"No violations found. Checked {len(local[asthma])} applicable rows."
    else:
        preview = local[(asthma & ~condition)].to_dict(orient="records")
        expl = f"Found {len(local[(asthma & ~condition)])} violating rows. Violating rows: {preview}."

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
    main("/content/drive/MyDrive/RA2026/July_Final_Setup_Results/GPT-3-Tables/table_71.csv")