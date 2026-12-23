import pandas as pd

def print_result(statement_no: int, description: str, truth: bool, explanation: str):
    status = "TRUE" if truth else "FALSE"
    print(f"\nStatement {statement_no}: {status}")
    print(f"  - {description}")
    print(f"  - Explanation: {explanation}")

def stmt_1(df: pd.DataFrame):
    """1. All patients with hypertension have a systolic blood pressure greater than 140 mmHg."""

    needed = ["diagnosis", "bp_systolic"]
    missing = set(needed) - set(df.columns)
    if missing:
        return False, f"Missing required columns: {missing}"

    local = df.dropna(subset=needed).copy()
    local["bp_systolic"] = pd.to_numeric(local["bp_systolic"], errors="coerce")
    local = local.dropna(subset=["bp_systolic"])

    hypertension_norm = local["diagnosis"].astype(str).str.strip().str.lower()
    hypertension_yes = hypertension_norm.isin(["hypertension", "yes", "y", "true", "t", "1"])

    truth = bool(local[hypertension_yes]["bp_systolic"] > 140)

    if truth:
        expl = f"No violations found. Checked {len(local[hypertension_yes])} rows with hypertension."
    else:
        preview = local[hypertension_yes][["diagnosis", "bp_systolic"]].to_dict(orient="records")
        expl = f"Found {len(local[hypertension_yes][local[hypertension_yes]['bp_systolic'] <= 140])} violating rows. Violating rows: {preview}."

    return truth, expl

def stmt_2(df: pd.DataFrame):
    """2. There exists at least one patient with arthritis who is a smoker."""

    needed = ["diagnosis", "smoker"]
    missing = set(needed) - set(df.columns)
    if missing:
        return False, f"Missing required columns: {missing}"

    local = df.dropna(subset=needed).copy()
    local["smoker"] = pd.to_numeric(local["smoker"], errors="coerce")
    local = local.dropna(subset=["smoker"])

    arthritis_norm = local["diagnosis"].astype(str).str.strip().str.lower()
    arthritis_yes = arthritis_norm.isin(["arthritis", "yes", "y", "true", "t", "1"])

    smoker_yes = local["smoker"].astype(str).str.strip().str.lower().isin(["yes", "y", "true", "t", "1"])

    viol = local[arthritis_yes & smoker_yes]

    truth = bool(not viol.empty)

    if truth:
        expl = f"No violating rows found. Checked {len(local[arthritis_yes])} rows with arthritis."
    else:
        preview = viol[["diagnosis", "smoker"]].to_dict(orient="records")
        expl = f"Found {len(viol)} violating rows. Violating rows: {preview}."

    return truth, expl

def stmt_3(df: pd.DataFrame):
    """3. For all patients with a BMI greater than 30, their cholesterol level is greater than 200 mg/dl."""

    needed = ["bmi", "cholesterol_mg_dl"]
    missing = set(needed) - set(df.columns)
    if missing:
        return False, f"Missing required columns: {missing}"

    local = df.dropna(subset=needed).copy()
    local["bmi"] = pd.to_numeric(local["bmi"], errors="coerce")
    local["cholesterol_mg_dl"] = pd.to_numeric(local["cholesterol_mg_dl"], errors="coerce")
    local = local.dropna(subset=["bmi", "cholesterol_mg_dl"])

    antecedent = local["bmi"] > 30
    consequent = local["cholesterol_mg_dl"] > 200

    viol = local[antecedent & ~(consequent)]

    truth = bool(viol.empty)

    if truth:
        expl = f"No violations found. Checked {len(local[antecedent])} rows with BMI > 30."
    else:
        preview = viol[["bmi", "cholesterol_mg_dl"]].to_dict(orient="records")
        expl = f"Found {len(viol)} violating rows. Violating rows: {preview}."

    return truth, expl

def stmt_4(df: pd.DataFrame):
    """4. If a patient has diabetes, then their age is greater than 50 years."""

    needed = ["diagnosis", "age"]
    missing = set(needed) - set(df.columns)
    if missing:
        return False, f"Missing required columns: {missing}"

    local = df.dropna(subset=needed).copy()
    local["age"] = pd.to_numeric(local["age"], errors="coerce")
    local = local.dropna(subset=["age"])

    diabetes_norm = local["diagnosis"].astype(str).str.strip().str.lower()
    diabetes_yes = diabetes_norm.isin(["diabetes", "yes", "y", "true", "t", "1"])

    antecedent = diabetes_yes
    consequent = local["age"] > 50

    viol = local[antecedent & ~(consequent)]

    truth = bool(viol.empty)

    if truth:
        expl = f"No violations found. Checked {len(local[diabetes_yes])} rows with diabetes."
    else:
        preview = viol[["diagnosis", "age"]].to_dict(orient="records")
        expl = f"Found {len(viol)} violating rows. Violating rows: {preview}."

    return truth, expl

def stmt_5(df: pd.DataFrame):
    """5. Most patients with a systolic blood pressure greater than 140 mmHg have a diagnosis of hypertension."""

    needed = ["bp_systolic", "diagnosis"]
    missing = set(needed) - set(df.columns)
    if missing:
        return False, f"Missing required columns: {missing}"

    local = df.dropna(subset=needed).copy()
    local["bp_systolic"] = pd.to_numeric(local["bp_systolic"], errors="coerce")
    local = local.dropna(subset=["bp_systolic"])

    hypertension_norm = local["diagnosis"].astype(str).str.strip().str.lower()
    hypertension_yes = hypertension_norm.isin(["hypertension", "yes", "y", "true", "t", "1"])

    truth = bool(local[hypertension_yes]["bp_systolic"].gt(140).sum() > local[~hypertension_yes]["bp_systolic"].gt(140).sum())

    if truth:
        expl = f"No violations found. Checked {len(local)} rows."
    else:
        preview = local[["bp_systolic", "diagnosis"]].to_dict(orient="records")
        expl = f"Found {len(local[~hypertension_yes][local[~hypertension_yes]['bp_systolic'] > 140])} violating rows. Violating rows: {preview}."

    return truth, expl

def stmt_6(df: pd.DataFrame):
    """6. No patients with a BMI less than 25 have a diagnosis of arthritis."""

    needed = ["bmi", "diagnosis"]
    missing = set(needed) - set(df.columns)
    if missing:
        return False, f"Missing required columns: {missing}"

    local = df.dropna(subset=needed).copy()
    local["bmi"] = pd.to_numeric(local["bmi"], errors="coerce")
    local = local.dropna(subset=["bmi"])

    arthritis_norm = local["diagnosis"].astype(str).str.strip().str.lower()
    arthritis_yes = arthritis_norm.isin(["arthritis", "yes", "y", "true", "t", "1"])

    viol = local[(local["bmi"] < 25) & arthritis_yes]

    truth = bool(viol.empty)

    if truth:
        expl = f"No violating rows found. Checked {len(local[local['bmi'] < 25])} rows with BMI < 25."
    else:
        preview = viol[["bmi", "diagnosis"]].to_dict(orient="records")
        expl = f"Found {len(viol)} violating rows. Violating rows: {preview}."

    return truth, expl

def stmt_7(df: pd.DataFrame):
    """7. If a patient is a smoker, then their systolic blood pressure is greater than 120 mmHg."""

    needed = ["smoker", "bp_systolic"]
    missing = set(needed) - set(df.columns)
    if missing:
        return False, f"Missing required columns: {missing}"

    local = df.dropna(subset=needed).copy()
    local["bp_systolic"] = pd.to_numeric(local["bp_systolic"], errors="coerce")
    local = local.dropna(subset=["bp_systolic"])

    smoker_yes = local["smoker"].astype(str).str.strip().str.lower().isin(["yes", "y", "true", "t", "1"])

    antecedent = smoker_yes
    consequent = local["bp_systolic"] > 120

    viol = local[antecedent & ~(consequent)]

    truth = bool(viol.empty)

    if truth:
        expl = f"No violations found. Checked {len(local[smoker_yes])} rows with smoker."
    else:
        preview = viol[["smoker", "bp_systolic"]].to_dict(orient="records")
        expl = f"Found {len(viol)} violating rows. Violating rows: {preview}."

    return truth, expl

def stmt_8(df: pd.DataFrame):
    """8. All patients with a diagnosis of asthma have a BMI less than 35."""

    needed = ["diagnosis", "bmi"]
    missing = set(needed) - set(df.columns)
    if missing:
        return False, f"Missing required columns: {missing}"

    local = df.dropna(subset=needed).copy()
    local["bmi"] = pd.to_numeric(local["bmi"], errors="coerce")
    local = local.dropna(subset=["bmi"])

    asthma_norm = local["diagnosis"].astype(str).str.strip().str.lower()
    asthma_yes = asthma_norm.isin(["asthma", "yes", "y", "true", "t", "1"])

    truth = bool(local[asthma_yes]["bmi"].lt(35).all())

    if truth:
        expl = f"No violations found. Checked {len(local[asthma_yes])} rows with asthma."
    else:
        preview = local[asthma_yes][["diagnosis", "bmi"]].to_dict(orient="records")
        expl = f"Found {len(local[asthma_yes][local[asthma_yes]['bmi'] >= 35])} violating rows. Violating rows: {preview}."

    return truth, expl

def stmt_9(df: pd.DataFrame):
    """9. There exists at least one patient with a systolic blood pressure greater than 160 mmHg who is not a smoker."""

    needed = ["bp_systolic", "smoker"]
    missing = set(needed) - set(df.columns)
    if missing:
        return False, f"Missing required columns: {missing}"

    local = df.dropna(subset=needed).copy()
    local["bp_systolic"] = pd.to_numeric(local["bp_systolic"], errors="coerce")
    local = local.dropna(subset=["bp_systolic"])

    smoker_yes = local["smoker"].astype(str).str.strip().str.lower().isin(["yes", "y", "true", "t", "1"])

    viol = local[(local["bp_systolic"] > 160) & ~smoker_yes]

    truth = bool(not viol.empty)

    if truth:
        expl = f"No violating rows found. Checked {len(local[local['bp_systolic'] > 160])} rows with BP > 160."
    else:
        preview = viol[["bp_systolic", "smoker"]].to_dict(orient="records")
        expl = f"Found {len(viol)} violating rows. Violating rows: {preview}."

    return truth, expl

def stmt_10(df: pd.DataFrame):
    """10. For all patients with a cholesterol level greater than 240 mg/dl, their BMI is greater than 30."""

    needed = ["cholesterol_mg_dl", "bmi"]
    missing = set(needed) - set(df.columns)
    if missing:
        return False, f"Missing required columns: {missing}"

    local = df.dropna(subset=needed).copy()
    local["bmi"] = pd.to_numeric(local["bmi"], errors="coerce")
    local["cholesterol_mg_dl"] = pd.to_numeric(local["cholesterol_mg_dl"], errors="coerce")
    local = local.dropna(subset=["bmi", "cholesterol_mg_dl"])

    antecedent = local["cholesterol_mg_dl"] > 240
    consequent = local["bmi"] > 30

    viol = local[antecedent & ~(consequent)]

    truth = bool(viol.empty)

    if truth:
        expl = f"No violations found. Checked {len(local[antecedent])} rows with cholesterol > 240."
    else:
        preview = viol[["cholesterol_mg_dl", "bmi"]].to_dict(orient="records")
        expl = f"Found {len(viol)} violating rows. Violating rows: {preview}."

    return truth, expl

def stmt_11(df: pd.DataFrame):
    """11. If a patient has a diagnosis of migraine, then their age is less than 70 years."""

    needed = ["diagnosis", "age"]
    missing = set(needed) - set(df.columns)
    if missing:
        return False, f"Missing required columns: {missing}"

    local = df.dropna(subset=needed).copy()
    local["age"] = pd.to_numeric(local["age"], errors="coerce")
    local = local.dropna(subset=["age"])

    migraine_norm = local["diagnosis"].astype(str).str.strip().str.lower()
    migraine_yes = migraine_norm.isin(["migraine", "yes", "y", "true", "t", "1"])

    antecedent = migraine_yes
    consequent = local["age"] < 70

    viol = local[antecedent & ~(consequent)]

    truth = bool(viol.empty)

    if truth:
        expl = f"No violations found. Checked {len(local[migraine_yes])} rows with migraine."
    else:
        preview = viol[["diagnosis", "age"]].to_dict(orient="records")
        expl = f"Found {len(viol)} violating rows. Violating rows: {preview}."

    return truth, expl

def stmt_12(df: pd.DataFrame):
    """12. Every patient with a systolic blood pressure greater than 150 mmHg has a diagnosis of hypertension or migraine."""

    needed = ["bp_systolic", "diagnosis"]
    missing = set(needed) - set(df.columns)
    if missing:
        return False, f"Missing required columns: {missing}"

    local = df.dropna(subset=needed).copy()
    local["bp_systolic"] = pd.to_numeric(local["bp_systolic"], errors="coerce")
    local = local.dropna(subset=["bp_systolic"])

    hypertension_norm = local["diagnosis"].astype(str).str.strip().str.lower()
    hypertension_yes = hypertension_norm.isin(["hypertension", "yes", "y", "true", "t", "1"])

    migraine_norm = local["diagnosis"].astype(str).str.strip().str.lower()
    migraine_yes = migraine_norm.isin(["migraine", "yes", "y", "true", "t", "1"])

    antecedent = local["bp_systolic"] > 150
    consequent = hypertension_yes | migraine_yes

    viol = local[antecedent & ~(consequent)]

    truth = bool(viol.empty)

    if truth:
        expl = f"No violations found. Checked {len(local[local['bp_systolic'] > 150])} rows with BP > 150."
    else:
        preview = viol[["bp_systolic", "diagnosis"]].to_dict(orient="records")
        expl = f"Found {len(viol)} violating rows. Violating rows: {preview}."

    return truth, expl

def stmt_13(df: pd.DataFrame):
    """13. For all patients with a BMI between 25 and 35, their systolic blood pressure is greater than 110 mmHg."""

    needed = ["bmi", "bp_systolic"]
    missing = set(needed) - set(df.columns)
    if missing:
        return False, f"Missing required columns: {missing}"

    local = df.dropna(subset=needed).copy()
    local["bp_systolic"] = pd.to_numeric(local["bp_systolic"], errors="coerce")
    local = local.dropna(subset=["bp_systolic"])

    antecedent = (local["bmi"] >= 25) & (local["bmi"] <= 35)
    consequent = local["bp_systolic"] > 110

    viol = local[antecedent & ~(consequent)]

    truth = bool(viol.empty)

    if truth:
        expl = f"No violations found. Checked {len(local[antecedent])} rows with BMI between 25 and 35."
    else:
        preview = viol[["bmi", "bp_systolic"]].to_dict(orient="records")
        expl = f"Found {len(viol)} violating rows. Violating rows: {preview}."

    return truth, expl

def stmt_14(df: pd.DataFrame):
    """14. No patients with a systolic blood pressure less than 110 mmHg have a diagnosis of diabetes."""

    needed = ["bp_systolic", "diagnosis"]
    missing = set(needed) - set(df.columns)
    if missing:
        return False, f"Missing required columns: {missing}"

    local = df.dropna(subset=needed).copy()
    local["bp_systolic"] = pd.to_numeric(local["bp_systolic"], errors="coerce")
    local = local.dropna(subset=["bp_systolic"])

    diabetes_norm = local["diagnosis"].astype(str).str.strip().str.lower()
    diabetes_yes = diabetes_norm.isin(["diabetes", "yes", "y", "true", "t", "1"])

    viol = local[(local["bp_systolic"] < 110) & diabetes_yes]

    truth = bool(viol.empty)

    if truth:
        expl = f"No violating rows found. Checked {len(local[local['bp_systolic'] < 110])} rows with BP < 110."
    else:
        preview = viol[["bp_systolic", "diagnosis"]].to_dict(orient="records")
        expl = f"Found {len(viol)} violating rows. Violating rows: {preview}."

    return truth, expl

def stmt_15(df: pd.DataFrame):
    """15. If a patient has a diagnosis of arthritis, then their age is greater than 60 years."""

    needed = ["diagnosis", "age"]
    missing = set(needed) - set(df.columns)
    if missing:
        return False, f"Missing required columns: {missing}"

    local = df.dropna(subset=needed).copy()
    local["age"] = pd.to_numeric(local["age"], errors="coerce")
    local = local.dropna(subset=["age"])

    arthritis_norm = local["diagnosis"].astype(str).str.strip().str.lower()
    arthritis_yes = arthritis_norm.isin(["arthritis", "yes", "y", "true", "t", "1"])

    antecedent = arthritis_yes
    consequent = local["age"] > 60

    viol = local[antecedent & ~(consequent)]

    truth = bool(viol.empty)

    if truth:
        expl = f"No violations found. Checked {len(local[arthritis_yes])} rows with arthritis."
    else:
        preview = viol[["diagnosis", "age"]].to_dict(orient="records")
        expl = f"Found {len(viol)} violating rows. Violating rows: {preview}."

    return truth, expl

def stmt_16(df: pd.DataFrame):
    """16. Most patients with a diagnosis of hypertension have a systolic blood pressure greater than 150 mmHg."""

    needed = ["diagnosis", "bp_systolic"]
    missing = set(needed) - set(df.columns)
    if missing:
        return False, f"Missing required columns: {missing}"

    local = df.dropna(subset=needed).copy()
    local["bp_systolic"] = pd.to_numeric(local["bp_systolic"], errors="coerce")
    local = local.dropna(subset=["bp_systolic"])

    hypertension_norm = local["diagnosis"].astype(str).str.strip().str.lower()
    hypertension_yes = hypertension_norm.isin(["hypertension", "yes", "y", "true", "t", "1"])

    truth = bool(local[hypertension_yes]["bp_systolic"].gt(150).sum() > local[~hypertension_yes]["bp_systolic"].gt(150).sum())

    if truth:
        expl = f"No violations found. Checked {len(local)} rows."
    else:
        preview = local[["diagnosis", "bp_systolic"]].to_dict(orient="records")
        expl = f"Found {len(local[~hypertension_yes][local[~hypertension_yes]['bp_systolic'] > 150])} violating rows. Violating rows: {preview}."

    return truth, expl

def stmt_17(df: pd.DataFrame):
    """17. All patients with a BMI greater than 35 have a systolic blood pressure greater than 130 mmHg."""

    needed = ["bmi", "bp_systolic"]
    missing = set(needed) - set(df.columns)
    if missing:
        return False, f"Missing required columns: {missing}"

    local = df.dropna(subset=needed).copy()
    local["bp_systolic"] = pd.to_numeric(local["bp_systolic"], errors="coerce")
    local = local.dropna(subset=["bp_systolic"])

    antecedent = local["bmi"] > 35
    consequent = local["bp_systolic"] > 130

    truth = bool(local[antecedent]["bp_systolic"].gt(130).all())

    if truth:
        expl = f"No violations found. Checked {len(local[antecedent])} rows with BMI > 35."
    else:
        preview = local[antecedent][["bmi", "bp_systolic"]].to_dict(orient="records")
        expl = f"Found {len(local[antecedent][local[antecedent]['bp_systolic'] <= 130])} violating rows. Violating rows: {preview}."

    return truth, expl

def stmt_18(df: pd.DataFrame):
    """18. There exists at least one patient with a systolic blood pressure less than 120 mmHg who is a smoker."""

    needed = ["bp_systolic", "smoker"]
    missing = set(needed) - set(df.columns)
    if missing:
        return False, f"Missing required columns: {missing}"

    local = df.dropna(subset=needed).copy()
    local["bp_systolic"] = pd.to_numeric(local["bp_systolic"], errors="coerce")
    local = local.dropna(subset=["bp_systolic"])

    smoker_yes = local["smoker"].astype(str).str.strip().str.lower().isin(["yes", "y", "true", "t", "1"])

    viol = local[(local["bp_systolic"] < 120) & smoker_yes]

    truth = bool(not viol.empty)

    if truth:
        expl = f"No violating rows found. Checked {len(local[local['bp_systolic'] < 120])} rows with BP < 120."
    else:
        preview = viol[["bp_systolic", "smoker"]].to_dict(orient="records")
        expl = f"Found {len(viol)} violating rows. Violating rows: {preview}."

    return truth, expl

def stmt_19(df: pd.DataFrame):
    """19. For all patients with a diagnosis of diabetes, their BMI is greater than 30."""

    needed = ["diagnosis", "bmi"]
    missing = set(needed) - set(df.columns)
    if missing:
        return False, f"Missing required columns: {missing}"

    local = df.dropna(subset=needed).copy()
    local["bmi"] = pd.to_numeric(local["bmi"], errors="coerce")
    local = local.dropna(subset=["bmi"])

    diabetes_norm = local["diagnosis"].astype(str).str.strip().str.lower()
    diabetes_yes = diabetes_norm.isin(["diabetes", "yes", "y", "true", "t", "1"])

    antecedent = diabetes_yes
    consequent = local["bmi"] > 30

    viol = local[antecedent & ~(consequent)]

    truth = bool(viol.empty)

    if truth:
        expl = f"No violations found. Checked {len(local[diabetes_yes])} rows with diabetes."
    else:
        preview = viol[["diagnosis", "bmi"]].to_dict(orient="records")
        expl = f"Found {len(viol)} violating rows. Violating rows: {preview}."

    return truth, expl

def stmt_20(df: pd.DataFrame):
    """20. If a patient has a systolic blood pressure greater than 160 mmHg, then their age is greater than 60 years."""

    needed = ["bp_systolic", "age"]
    missing = set(needed) - set(df.columns)
    if missing:
        return False, f"Missing required columns: {missing}"

    local = df.dropna(subset=needed).copy()
    local["age"] = pd.to_numeric(local["age"], errors="coerce")
    local = local.dropna(subset=["age"])

    antecedent = local["bp_systolic"] > 160
    consequent = local["age"] > 60

    viol = local[antecedent & ~(consequent)]

    truth = bool(viol.empty)

    if truth:
        expl = f"No violations found. Checked {len(local[local['bp_systolic'] > 160])} rows with BP > 160."
    else:
        preview = viol[["bp_systolic", "age"]].to_dict(orient="records")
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
    main("/content/drive/MyDrive/RA2026/July_Final_Setup_Results/GPT-3-Tables/table_41.csv")