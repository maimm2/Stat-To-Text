import pandas as pd

def print_result(statement_no: int, description: str, truth: bool, explanation: str):
    status = "TRUE" if truth else "FALSE"
    print(f"\nStatement {statement_no}: {status}")
    print(f"  - {description}")
    print(f"  - Explanation: {explanation}")

def stmt_1(df: pd.DataFrame):
    """1. All individuals in the table have a diagnosis of either hypertension, diabetes, asthma, arthritis, or migraine."""

    needed = ["diagnosis"]
    missing = set(needed) - set(df.columns)
    if missing:
        return False, f"Missing required columns: {missing}"

    local = df.copy()
    diagnosis_norm = local["diagnosis"].astype(str).str.strip().str.lower()
    conditions = ["hypertension", "diabetes", "asthma", "arthritis", "migraine"]
    conditions = diagnosis_norm.isin(conditions)
    truth = bool(conditions.all())

    if truth:
        expl = f"No violations found. Checked {len(local)} rows."
    else:
        preview = local[~conditions].to_dict(orient="records")
        expl = f"Found {len(local[~conditions])} violating rows. Violating rows: {preview}."

    return truth, expl

def stmt_2(df: pd.DataFrame):
    """2. There exists at least one individual in the table who is a smoker."""

    needed = ["smoker"]
    missing = set(needed) - set(df.columns)
    if missing:
        return False, f"Missing required columns: {missing}"

    local = df.copy()
    smoker_norm = local["smoker"].astype(str).str.strip().str.lower()
    smoker_yes = smoker_norm.isin(["yes", "y", "true", "t", "1"])
    truth = bool(smoker_yes.any())

    if truth:
        expl = f"No violations found. Checked {len(local)} rows."
    else:
        preview = local[~smoker_yes].to_dict(orient="records")
        expl = f"Found {len(local[~smoker_yes])} violating rows. Violating rows: {preview}."

    return truth, expl

def stmt_3(df: pd.DataFrame):
    """3. For all individuals with a diagnosis of asthma, their age is less than 80."""

    needed = ["diagnosis", "age"]
    missing = set(needed) - set(df.columns)
    if missing:
        return False, f"Missing required columns: {missing}"

    local = df.dropna(subset=needed).copy()
    local["age"] = pd.to_numeric(local["age"], errors="coerce")
    local = local.dropna(subset=["age"])
    local["age"] = local["age"].astype(int)

    diagnosis_norm = local["diagnosis"].astype(str).str.strip().str.lower()
    asthma = diagnosis_norm.eq("asthma")
    truth = bool((local["age"] < 80).all())

    if truth:
        expl = f"No violations found. Checked {len(local[asthma])} rows."
    else:
        preview = local[asthma & (local["age"] >= 80)].to_dict(orient="records")
        expl = f"Found {len(local[asthma & (local['age'] >= 80)])} violating rows. Violating rows: {preview}."

    return truth, expl

def stmt_4(df: pd.DataFrame):
    """4. Most individuals in the table have a systolic blood pressure greater than 120 mmHg."""

    needed = ["bp_systolic"]
    missing = set(needed) - set(df.columns)
    if missing:
        return False, f"Missing required columns: {missing}"

    local = df.copy()
    local["bp_systolic"] = pd.to_numeric(local["bp_systolic"], errors="coerce")
    local = local.dropna(subset=["bp_systolic"])

    truth = bool((local["bp_systolic"] > 120).any())

    if truth:
        expl = f"No violations found. Checked {len(local)} rows."
    else:
        preview = local[(local["bp_systolic"] <= 120)].to_dict(orient="records")
        expl = f"Found {len(local[(local['bp_systolic'] <= 120)])} violating rows. Violating rows: {preview}."

    return truth, expl

def stmt_5(df: pd.DataFrame):
    """5. If an individual has a diagnosis of diabetes, then their cholesterol level is greater than 190 mg/dL."""

    needed = ["diagnosis", "cholesterol_mg_dl"]
    missing = set(needed) - set(df.columns)
    if missing:
        return False, f"Missing required columns: {missing}"

    local = df.dropna(subset=needed).copy()
    local["cholesterol_mg_dl"] = pd.to_numeric(local["cholesterol_mg_dl"], errors="coerce")
    local = local.dropna(subset=["cholesterol_mg_dl"])
    local["cholesterol_mg_dl"] = local["cholesterol_mg_dl"].astype(int)

    diagnosis_norm = local["diagnosis"].astype(str).str.strip().str.lower()
    diabetes = diagnosis_norm.eq("diabetes")
    consequent = local["cholesterol_mg_dl"] > 190
    viol = local[diabetes & ~(consequent)]

    truth = bool(viol.empty)

    if truth:
        expl = f"No violations found. Checked {len(local[diabetes])} rows."
    else:
        preview = viol[["diagnosis", "cholesterol_mg_dl"]].to_dict(orient="records")
        expl = f"Found {len(viol)} violating rows. Violating rows: {preview}."

    return truth, expl

def stmt_6(df: pd.DataFrame):
    """6. All individuals with a BMI greater than 25 have a systolic blood pressure greater than 120 mmHg."""

    needed = ["bmi", "bp_systolic"]
    missing = set(needed) - set(df.columns)
    if missing:
        return False, f"Missing required columns: {missing}"

    local = df.dropna(subset=needed).copy()
    local["bmi"] = pd.to_numeric(local["bmi"], errors="coerce")
    local = local.dropna(subset=["bmi"])
    local["bmi"] = local["bmi"].astype(float)
    local["bp_systolic"] = pd.to_numeric(local["bp_systolic"], errors="coerce")
    local = local.dropna(subset=["bp_systolic"])

    bmi_gt_25 = local["bmi"] > 25
    consequent = local["bp_systolic"] > 120
    viol = local[bmi_gt_25 & ~(consequent)]

    truth = bool(viol.empty)

    if truth:
        expl = f"No violations found. Checked {len(local[bmi_gt_25])} rows."
    else:
        preview = viol[["bmi", "bp_systolic"]].to_dict(orient="records")
        expl = f"Found {len(viol)} violating rows. Violating rows: {preview}."

    return truth, expl

def stmt_7(df: pd.DataFrame):
    """7. There exists at least one individual in the table who is not a smoker."""

    needed = ["smoker"]
    missing = set(needed) - set(df.columns)
    if missing:
        return False, f"Missing required columns: {missing}"

    local = df.copy()
    smoker_norm = local["smoker"].astype(str).str.strip().str.lower()
    smoker_yes = smoker_norm.isin(["yes", "y", "true", "t", "1"])
    truth = bool(~smoker_yes.any())

    if truth:
        expl = f"No violations found. Checked {len(local)} rows."
    else:
        preview = local[~smoker_yes].to_dict(orient="records")
        expl = f"Found {len(local[~smoker_yes])} violating rows. Violating rows: {preview}."

    return truth, expl

def stmt_8(df: pd.DataFrame):
    """8. For all individuals with a diagnosis of hypertension, their age is greater than 40."""

    needed = ["diagnosis", "age"]
    missing = set(needed) - set(df.columns)
    if missing:
        return False, f"Missing required columns: {missing}"

    local = df.dropna(subset=needed).copy()
    local["age"] = pd.to_numeric(local["age"], errors="coerce")
    local = local.dropna(subset=["age"])
    local["age"] = local["age"].astype(int)

    diagnosis_norm = local["diagnosis"].astype(str).str.strip().str.lower()
    hypertension = diagnosis_norm.eq("hypertension")
    truth = bool((local["age"] > 40).all())

    if truth:
        expl = f"No violations found. Checked {len(local[hypertension])} rows."
    else:
        preview = local[hypertension & (local["age"] <= 40)].to_dict(orient="records")
        expl = f"Found {len(local[hypertension & (local['age'] <= 40)])} violating rows. Violating rows: {preview}."

    return truth, expl

def stmt_9(df: pd.DataFrame):
    """9. If an individual has a BMI between 20 and 25, then their age is less than 40."""

    needed = ["bmi", "age"]
    missing = set(needed) - set(df.columns)
    if missing:
        return False, f"Missing required columns: {missing}"

    local = df.dropna(subset=needed).copy()
    local["bmi"] = pd.to_numeric(local["bmi"], errors="coerce")
    local = local.dropna(subset=["bmi"])
    local["bmi"] = local["bmi"].astype(float)
    local["age"] = pd.to_numeric(local["age"], errors="coerce")
    local = local.dropna(subset=["age"])
    local["age"] = local["age"].astype(int)

    antecedent = local["bmi"].between(20, 25, inclusive="both")
    consequent = local["age"] < 40
    viol = local[antecedent & ~(consequent)]

    truth = bool(viol.empty)

    if truth:
        expl = f"No violations found. Checked {len(local[antecedent])} rows."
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

    local = df.copy()
    local["cholesterol_mg_dl"] = pd.to_numeric(local["cholesterol_mg_dl"], errors="coerce")
    local = local.dropna(subset=["cholesterol_mg_dl"])

    truth = bool((local["cholesterol_mg_dl"] > 200).any())

    if truth:
        expl = f"No violations found. Checked {len(local)} rows."
    else:
        preview = local[(local["cholesterol_mg_dl"] <= 200)].to_dict(orient="records")
        expl = f"Found {len(local[(local['cholesterol_mg_dl'] <= 200)])} violating rows. Violating rows: {preview}."

    return truth, expl

def stmt_11(df: pd.DataFrame):
    """11. All individuals with a diagnosis of asthma are smokers."""

    needed = ["diagnosis", "smoker"]
    missing = set(needed) - set(df.columns)
    if missing:
        return False, f"Missing required columns: {missing}"

    local = df.dropna(subset=needed).copy()
    local["smoker"] = pd.to_numeric(local["smoker"], errors="coerce")
    local = local.dropna(subset=["smoker"])
    local["smoker"] = local["smoker"].astype(int)
    local["smoker"] = local["smoker"].apply(lambda x: 1 if x > 0 else 0)

    diagnosis_norm = local["diagnosis"].astype(str).str.strip().str.lower()
    asthma = diagnosis_norm.eq("asthma")
    truth = bool((local["smoker"] == 1).all())

    if truth:
        expl = f"No violations found. Checked {len(local[asthma])} rows."
    else:
        preview = local[asthma & (local["smoker"] != 1)].to_dict(orient="records")
        expl = f"Found {len(local[asthma & (local['smoker'] != 1)])} violating rows. Violating rows: {preview}."

    return truth, expl

def stmt_12(df: pd.DataFrame):
    """12. There exists at least one individual in the table who has a systolic blood pressure greater than 150 mmHg."""

    needed = ["bp_systolic"]
    missing = set(needed) - set(df.columns)
    if missing:
        return False, f"Missing required columns: {missing}"

    local = df.copy()
    local["bp_systolic"] = pd.to_numeric(local["bp_systolic"], errors="coerce")
    local = local.dropna(subset=["bp_systolic"])

    truth = bool((local["bp_systolic"] > 150).any())

    if truth:
        expl = f"No violations found. Checked {len(local)} rows."
    else:
        preview = local[(local["bp_systolic"] <= 150)].to_dict(orient="records")
        expl = f"Found {len(local[(local['bp_systolic'] <= 150)])} violating rows. Violating rows: {preview}."

    return truth, expl

def stmt_13(df: pd.DataFrame):
    """13. For all individuals with a diagnosis of diabetes, their age is less than 60."""

    needed = ["diagnosis", "age"]
    missing = set(needed) - set(df.columns)
    if missing:
        return False, f"Missing required columns: {missing}"

    local = df.dropna(subset=needed).copy()
    local["age"] = pd.to_numeric(local["age"], errors="coerce")
    local = local.dropna(subset=["age"])
    local["age"] = local["age"].astype(int)

    diagnosis_norm = local["diagnosis"].astype(str).str.strip().str.lower()
    diabetes = diagnosis_norm.eq("diabetes")
    truth = bool((local["age"] < 60).all())

    if truth:
        expl = f"No violations found. Checked {len(local[diabetes])} rows."
    else:
        preview = local[diabetes & (local["age"] >= 60)].to_dict(orient="records")
        expl = f"Found {len(local[diabetes & (local['age'] >= 60)])} violating rows. Violating rows: {preview}."

    return truth, expl

def stmt_14(df: pd.DataFrame):
    """14. If an individual has a BMI greater than 30, then their systolic blood pressure is greater than 130 mmHg."""

    needed = ["bmi", "bp_systolic"]
    missing = set(needed) - set(df.columns)
    if missing:
        return False, f"Missing required columns: {missing}"

    local = df.dropna(subset=needed).copy()
    local["bmi"] = pd.to_numeric(local["bmi"], errors="coerce")
    local = local.dropna(subset=["bmi"])
    local["bmi"] = local["bmi"].astype(float)
    local["bp_systolic"] = pd.to_numeric(local["bp_systolic"], errors="coerce")
    local = local.dropna(subset=["bp_systolic"])

    antecedent = local["bmi"] > 30
    consequent = local["bp_systolic"] > 130
    viol = local[antecedent & ~(consequent)]

    truth = bool(viol.empty)

    if truth:
        expl = f"No violations found. Checked {len(local[antecedent])} rows."
    else:
        preview = viol[["bmi", "bp_systolic"]].to_dict(orient="records")
        expl = f"Found {len(viol)} violating rows. Violating rows: {preview}."

    return truth, expl

def stmt_15(df: pd.DataFrame):
    """15. All individuals with a diagnosis of hypertension have a systolic blood pressure greater than 120 mmHg."""

    needed = ["diagnosis", "bp_systolic"]
    missing = set(needed) - set(df.columns)
    if missing:
        return False, f"Missing required columns: {missing}"

    local = df.dropna(subset=needed).copy()
    local["bp_systolic"] = pd.to_numeric(local["bp_systolic"], errors="coerce")
    local = local.dropna(subset=["bp_systolic"])
    local["bp_systolic"] = local["bp_systolic"].astype(int)

    diagnosis_norm = local["diagnosis"].astype(str).str.strip().str.lower()
    hypertension = diagnosis_norm.eq("hypertension")
    truth = bool((local["bp_systolic"] > 120).all())

    if truth:
        expl = f"No violations found. Checked {len(local[hypertension])} rows."
    else:
        preview = local[hypertension & (local["bp_systolic"] <= 120)].to_dict(orient="records")
        expl = f"Found {len(local[hypertension & (local['bp_systolic'] <= 120)])} violating rows. Violating rows: {preview}."

    return truth, expl

def stmt_16(df: pd.DataFrame):
    """16. There exists at least one individual in the table who has a cholesterol level greater than 240 mg/dL."""

    needed = ["cholesterol_mg_dl"]
    missing = set(needed) - set(df.columns)
    if missing:
        return False, f"Missing required columns: {missing}"

    local = df.copy()
    local["cholesterol_mg_dl"] = pd.to_numeric(local["cholesterol_mg_dl"], errors="coerce")
    local = local.dropna(subset=["cholesterol_mg_dl"])

    truth = bool((local["cholesterol_mg_dl"] > 240).any())

    if truth:
        expl = f"No violations found. Checked {len(local)} rows."
    else:
        preview = local[(local["cholesterol_mg_dl"] <= 240)].to_dict(orient="records")
        expl = f"Found {len(local[(local['cholesterol_mg_dl'] <= 240)])} violating rows. Violating rows: {preview}."

    return truth, expl

def stmt_17(df: pd.DataFrame):
    """17. For all individuals with a diagnosis of arthritis, their age is greater than 60."""

    needed = ["diagnosis", "age"]
    missing = set(needed) - set(df.columns)
    if missing:
        return False, f"Missing required columns: {missing}"

    local = df.dropna(subset=needed).copy()
    local["age"] = pd.to_numeric(local["age"], errors="coerce")
    local = local.dropna(subset=["age"])
    local["age"] = local["age"].astype(int)

    diagnosis_norm = local["diagnosis"].astype(str).str.strip().str.lower()
    arthritis = diagnosis_norm.eq("arthritis")
    truth = bool((local["age"] > 60).all())

    if truth:
        expl = f"No violations found. Checked {len(local[arthritis])} rows."
    else:
        preview = local[arthritis & (local["age"] <= 60)].to_dict(orient="records")
        expl = f"Found {len(local[arthritis & (local['age'] <= 60)])} violating rows. Violating rows: {preview}."

    return truth, expl

def stmt_18(df: pd.DataFrame):
    """18. If an individual has a diagnosis of asthma, then their BMI is greater than 25."""

    needed = ["diagnosis", "bmi"]
    missing = set(needed) - set(df.columns)
    if missing:
        return False, f"Missing required columns: {missing}"

    local = df.dropna(subset=needed).copy()
    local["bmi"] = pd.to_numeric(local["bmi"], errors="coerce")
    local = local.dropna(subset=["bmi"])
    local["bmi"] = local["bmi"].astype(float)

    diagnosis_norm = local["diagnosis"].astype(str).str.strip().str.lower()
    asthma = diagnosis_norm.eq("asthma")
    bmi_gt_25 = local["bmi"] > 25
    viol = local[asthma & ~(bmi_gt_25)]

    truth = bool(viol.empty)

    if truth:
        expl = f"No violations found. Checked {len(local[asthma])} rows."
    else:
        preview = viol[["diagnosis", "bmi"]].to_dict(orient="records")
        expl = f"Found {len(viol)} violating rows. Violating rows: {preview}."

    return truth, expl

def stmt_19(df: pd.DataFrame):
    """19. Most individuals in the table have a diagnosis of either asthma or hypertension."""

    needed = ["diagnosis"]
    missing = set(needed) - set(df.columns)
    if missing:
        return False, f"Missing required columns: {missing}"

    local = df.copy()
    diagnosis_norm = local["diagnosis"].astype(str).str.strip().str.lower()
    conditions = ["asthma", "hypertension"]
    conditions = diagnosis_norm.isin(conditions)
    truth = bool(conditions.any())

    if truth:
        expl = f"No violations found. Checked {len(local)} rows."
    else:
        preview = local[~conditions].to_dict(orient="records")
        expl = f"Found {len(local[~conditions])} violating rows. Violating rows: {preview}."

    return truth, expl

def stmt_20(df: pd.DataFrame):
    """20. All individuals with a systolic blood pressure greater than 150 mmHg have a BMI greater than 25."""

    needed = ["bp_systolic", "bmi"]
    missing = set(needed) - set(df.columns)
    if missing:
        return False, f"Missing required columns: {missing}"

    local = df.dropna(subset=needed).copy()
    local["bmi"] = pd.to_numeric(local["bmi"], errors="coerce")
    local = local.dropna(subset=["bmi"])
    local["bmi"] = local["bmi"].astype(float)
    local["bp_systolic"] = pd.to_numeric(local["bp_systolic"], errors="coerce")
    local = local.dropna(subset=["bp_systolic"])
    local["bp_systolic"] = local["bp_systolic"].astype(int)

    bp_gt_150 = local["bp_systolic"] > 150
    truth = bool((local["bmi"] > 25).all())

    if truth:
        expl = f"No violations found. Checked {len(local[bp_gt_150])} rows."
    else:
        preview = local[bp_gt_150 & (local["bmi"] <= 25)].to_dict(orient="records")
        expl = f"Found {len(local[bp_gt_150 & (local['bmi'] <= 25)])} violating rows. Violating rows: {preview}."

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
    main("/content/drive/MyDrive/RA2026/July_Final_Setup_Results/GPT-3-Tables/table_51.csv")