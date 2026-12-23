import pandas as pd

def print_result(statement_no: int, description: str, truth: bool, explanation: str):
    status = "TRUE" if truth else "FALSE"
    print(f"\nStatement {statement_no}: {status}")
    print(f"  - {description}")
    print(f"  - Explanation: {explanation}")

def stmt_1(df: pd.DataFrame):
    """1. All patients with hypertension have a systolic blood pressure greater than 130 mmHg."""

    needed = ["diagnosis", "bp_systolic"]
    missing = set(needed) - set(df.columns)
    if missing:
        return False, f"Missing required columns: {missing}"

    local = df.dropna(subset=needed).copy()
    local["bp_systolic"] = pd.to_numeric(local["bp_systolic"], errors="coerce")
    local = local.dropna(subset=["bp_systolic"])

    hypertension_norm = local["diagnosis"].astype(str).str.strip().str.lower()
    hypertension_yes = hypertension_norm.isin(["hypertension", "yes", "y", "true", "t", "1"])

    viol = local[hypertension_yes & ~(local["bp_systolic"] > 130)]

    truth = bool(viol.empty)

    if truth:
        expl = f"No violations found. Checked {len(local[hypertension_yes])} hypertension rows."
    else:
        preview = viol[["diagnosis", "bp_systolic"]].to_dict(orient="records")
        expl = f"Found {len(viol)} violating rows. Violating rows: {preview}."

    return truth, expl

def stmt_2(df: pd.DataFrame):
    """2. There exists at least one patient with asthma who is a smoker."""

    needed = ["diagnosis", "smoker"]
    missing = set(needed) - set(df.columns)
    if missing:
        return False, f"Missing required columns: {missing}"

    local = df.dropna(subset=needed).copy()
    local["smoker"] = pd.to_numeric(local["smoker"], errors="coerce")
    local = local.dropna(subset=["smoker"])

    asthma_norm = local["diagnosis"].astype(str).str.strip().str.lower()
    asthma_yes = asthma_norm.isin(["asthma", "yes", "y", "true", "t", "1"])

    viol = local[asthma_yes & (local["smoker"] == 1)]

    truth = bool(not viol.empty)

    if truth:
        expl = f"Found {len(viol)} violating rows. Violating rows: {viol[["diagnosis", "smoker"]].to_dict(orient='records')}."
    else:
        expl = f"No violating rows found."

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

    viol = local[(local["bmi"] > 30) & ~(local["cholesterol_mg_dl"] > 200)]

    truth = bool(viol.empty)

    if truth:
        expl = f"No violations found. Checked {len(local[local['bmi'] > 30])} BMI > 30 rows."
    else:
        preview = viol[["bmi", "cholesterol_mg_dl"]].to_dict(orient="records")
        expl = f"Found {len(viol)} violating rows. Violating rows: {preview}."

    return truth, expl

def stmt_4(df: pd.DataFrame):
    """4. If a patient has diabetes, then their age is less than 50 years."""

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
    consequent = local["age"] < 50

    viol = local[antecedent & ~(consequent)]

    truth = bool(viol.empty)

    if truth:
        expl = f"No violations found. Checked {len(local[diabetes_yes])} diabetes rows."
    else:
        preview = viol[["diagnosis", "age"]].to_dict(orient="records")
        expl = f"Found {len(viol)} violating rows. Violating rows: {preview}."

    return truth, expl

def stmt_5(df: pd.DataFrame):
    """5. Most patients with arthritis are not smokers."""

    needed = ["diagnosis", "smoker"]
    missing = set(needed) - set(df.columns)
    if missing:
        return False, f"Missing required columns: {missing}"

    local = df.dropna(subset=needed).copy()
    local["smoker"] = pd.to_numeric(local["smoker"], errors="coerce")
    local = local.dropna(subset=["smoker"])

    arthritis_norm = local["diagnosis"].astype(str).str.strip().str.lower()
    arthritis_yes = arthritis_norm.isin(["arthritis", "yes", "y", "true", "t", "1"])

    viol = local[arthritis_yes & (local["smoker"] == 1)]

    truth = bool(len(viol) < len(local[arthritis_yes]) / 2)

    if truth:
        expl = f"Most {len(local[arthritis_yes])} arthritis rows are not smokers."
    else:
        preview = viol[["diagnosis", "smoker"]].to_dict(orient="records")
        expl = f"Most {len(local[arthritis_yes])} arthritis rows are smokers. Violating rows: {preview}."

    return truth, expl

def stmt_6(df: pd.DataFrame):
    """6. No patients with a BMI less than 20 have hypertension."""

    needed = ["bmi", "diagnosis"]
    missing = set(needed) - set(df.columns)
    if missing:
        return False, f"Missing required columns: {missing}"

    local = df.dropna(subset=needed).copy()
    local["bmi"] = pd.to_numeric(local["bmi"], errors="coerce")
    local = local.dropna(subset=["bmi"])

    hypertension_norm = local["diagnosis"].astype(str).str.strip().str.lower()
    hypertension_yes = hypertension_norm.isin(["hypertension", "yes", "y", "true", "t", "1"])

    viol = local[(local["bmi"] < 20) & hypertension_yes]

    truth = bool(viol.empty)

    if truth:
        expl = f"No violations found. Checked {len(local[local['bmi'] < 20])} BMI < 20 rows."
    else:
        preview = viol[["bmi", "diagnosis"]].to_dict(orient="records")
        expl = f"Found {len(viol)} violating rows. Violating rows: {preview}."

    return truth, expl

def stmt_7(df: pd.DataFrame):
    """7. If a patient is a smoker, then their age is less than 40 years."""

    needed = ["smoker", "age"]
    missing = set(needed) - set(df.columns)
    if missing:
        return False, f"Missing required columns: {missing}"

    local = df.dropna(subset=needed).copy()
    local["age"] = pd.to_numeric(local["age"], errors="coerce")
    local = local.dropna(subset=["age"])

    smoker_norm = local["smoker"].astype(str).str.strip().str.lower()
    smoker_yes = smoker_norm.isin(["yes", "y", "true", "t", "1"])

    antecedent = smoker_yes
    consequent = local["age"] < 40

    viol = local[antecedent & ~(consequent)]

    truth = bool(viol.empty)

    if truth:
        expl = f"No violations found. Checked {len(local[smoker_yes])} smoker rows."
    else:
        preview = viol[["smoker", "age"]].to_dict(orient="records")
        expl = f"Found {len(viol)} violating rows. Violating rows: {preview}."

    return truth, expl

def stmt_8(df: pd.DataFrame):
    """8. All patients with a systolic blood pressure greater than 140 mmHg have a diagnosis of hypertension."""

    needed = ["bp_systolic", "diagnosis"]
    missing = set(needed) - set(df.columns)
    if missing:
        return False, f"Missing required columns: {missing}"

    local = df.dropna(subset=needed).copy()
    local["bp_systolic"] = pd.to_numeric(local["bp_systolic"], errors="coerce")
    local = local.dropna(subset=["bp_systolic"])

    hypertension_norm = local["diagnosis"].astype(str).str.strip().str.lower()
    hypertension_yes = hypertension_norm.isin(["hypertension", "yes", "y", "true", "t", "1"])

    viol = local[(local["bp_systolic"] > 140) & ~(hypertension_yes)]

    truth = bool(viol.empty)

    if truth:
        expl = f"No violations found. Checked {len(local[local['bp_systolic'] > 140])} BP > 140 rows."
    else:
        preview = viol[["bp_systolic", "diagnosis"]].to_dict(orient="records")
        expl = f"Found {len(viol)} violating rows. Violating rows: {preview}."

    return truth, expl

def stmt_9(df: pd.DataFrame):
    """9. There exists at least one patient with a BMI between 20 and 25 who has a diagnosis of arthritis."""

    needed = ["bmi", "diagnosis"]
    missing = set(needed) - set(df.columns)
    if missing:
        return False, f"Missing required columns: {missing}"

    local = df.dropna(subset=needed).copy()
    local["bmi"] = pd.to_numeric(local["bmi"], errors="coerce")
    local = local.dropna(subset=["bmi"])

    arthritis_norm = local["diagnosis"].astype(str).str.strip().str.lower()
    arthritis_yes = arthritis_norm.isin(["arthritis", "yes", "y", "true", "t", "1"])

    viol = local[(local["bmi"] >= 20) & (local["bmi"] <= 25) & arthritis_yes]

    truth = bool(not viol.empty)

    if truth:
        preview = viol[["bmi", "diagnosis"]].to_dict(orient="records")
        expl = f"Found {len(viol)} violating rows. Violating rows: {preview}."
    else:
        expl = f"No violating rows found."

    return truth, expl

def stmt_10(df: pd.DataFrame):
    """10. For all patients with a cholesterol level greater than 220 mg/dl, their age is greater than 40 years."""

    needed = ["cholesterol_mg_dl", "age"]
    missing = set(needed) - set(df.columns)
    if missing:
        return False, f"Missing required columns: {missing}"

    local = df.dropna(subset=needed).copy()
    local["age"] = pd.to_numeric(local["age"], errors="coerce")
    local = local.dropna(subset=["age"])

    viol = local[(local["cholesterol_mg_dl"] > 220) & ~(local["age"] > 40)]

    truth = bool(viol.empty)

    if truth:
        expl = f"No violations found. Checked {len(local[local['cholesterol_mg_dl'] > 220])} cholesterol > 220 rows."
    else:
        preview = viol[["cholesterol_mg_dl", "age"]].to_dict(orient="records")
        expl = f"Found {len(viol)} violating rows. Violating rows: {preview}."

    return truth, expl

def stmt_11(df: pd.DataFrame):
    """11. If a patient has a diagnosis of asthma, then their BMI is less than 25."""

    needed = ["diagnosis", "bmi"]
    missing = set(needed) - set(df.columns)
    if missing:
        return False, f"Missing required columns: {missing}"

    local = df.dropna(subset=needed).copy()
    local["bmi"] = pd.to_numeric(local["bmi"], errors="coerce")
    local = local.dropna(subset=["bmi"])

    asthma_norm = local["diagnosis"].astype(str).str.strip().str.lower()
    asthma_yes = asthma_norm.isin(["asthma", "yes", "y", "true", "t", "1"])

    antecedent = asthma_yes
    consequent = local["bmi"] < 25

    viol = local[antecedent & ~(consequent)]

    truth = bool(viol.empty)

    if truth:
        expl = f"No violations found. Checked {len(local[asthma_yes])} asthma rows."
    else:
        preview = viol[["diagnosis", "bmi"]].to_dict(orient="records")
        expl = f"Found {len(viol)} violating rows. Violating rows: {preview}."

    return truth, expl

def stmt_12(df: pd.DataFrame):
    """12. Most patients with a systolic blood pressure greater than 140 mmHg are not smokers."""

    needed = ["bp_systolic", "smoker"]
    missing = set(needed) - set(df.columns)
    if missing:
        return False, f"Missing required columns: {missing}"

    local = df.dropna(subset=needed).copy()
    local["smoker"] = pd.to_numeric(local["smoker"], errors="coerce")
    local = local.dropna(subset=["smoker"])

    viol = local[(local["bp_systolic"] > 140) & (local["smoker"] == 1)]

    truth = bool(len(viol) < len(local[local["bp_systolic"] > 140]) / 2)

    if truth:
        expl = f"Most {len(local[local['bp_systolic'] > 140])} BP > 140 rows are not smokers."
    else:
        preview = viol[["bp_systolic", "smoker"]].to_dict(orient="records")
        expl = f"Most {len(local[local['bp_systolic'] > 140])} BP > 140 rows are smokers. Violating rows: {preview}."

    return truth, expl

def stmt_13(df: pd.DataFrame):
    """13. No patients with a BMI greater than 30 have a diagnosis of asthma."""

    needed = ["bmi", "diagnosis"]
    missing = set(needed) - set(df.columns)
    if missing:
        return False, f"Missing required columns: {missing}"

    local = df.dropna(subset=needed).copy()
    local["bmi"] = pd.to_numeric(local["bmi"], errors="coerce")
    local = local.dropna(subset=["bmi"])

    asthma_norm = local["diagnosis"].astype(str).str.strip().str.lower()
    asthma_yes = asthma_norm.isin(["asthma", "yes", "y", "true", "t", "1"])

    viol = local[(local["bmi"] > 30) & asthma_yes]

    truth = bool(viol.empty)

    if truth:
        expl = f"No violations found. Checked {len(local[local['bmi'] > 30])} BMI > 30 rows."
    else:
        preview = viol[["bmi", "diagnosis"]].to_dict(orient="records")
        expl = f"Found {len(viol)} violating rows. Violating rows: {preview}."

    return truth, expl

def stmt_14(df: pd.DataFrame):
    """14. If a patient has a diagnosis of hypertension, then their systolic blood pressure is greater than 130 mmHg."""

    needed = ["diagnosis", "bp_systolic"]
    missing = set(needed) - set(df.columns)
    if missing:
        return False, f"Missing required columns: {missing}"

    local = df.dropna(subset=needed).copy()
    local["bp_systolic"] = pd.to_numeric(local["bp_systolic"], errors="coerce")
    local = local.dropna(subset=["bp_systolic"])

    hypertension_norm = local["diagnosis"].astype(str).str.strip().str.lower()
    hypertension_yes = hypertension_norm.isin(["hypertension", "yes", "y", "true", "t", "1"])

    antecedent = hypertension_yes
    consequent = local["bp_systolic"] > 130

    viol = local[antecedent & ~(consequent)]

    truth = bool(viol.empty)

    if truth:
        expl = f"No violations found. Checked {len(local[hypertension_yes])} hypertension rows."
    else:
        preview = viol[["diagnosis", "bp_systolic"]].to_dict(orient="records")
        expl = f"Found {len(viol)} violating rows. Violating rows: {preview}."

    return truth, expl

def stmt_15(df: pd.DataFrame):
    """15. All patients with a diagnosis of diabetes have a systolic blood pressure greater than 120 mmHg."""

    needed = ["diagnosis", "bp_systolic"]
    missing = set(needed) - set(df.columns)
    if missing:
        return False, f"Missing required columns: {missing}"

    local = df.dropna(subset=needed).copy()
    local["bp_systolic"] = pd.to_numeric(local["bp_systolic"], errors="coerce")
    local = local.dropna(subset=["bp_systolic"])

    diabetes_norm = local["diagnosis"].astype(str).str.strip().str.lower()
    diabetes_yes = diabetes_norm.isin(["diabetes", "yes", "y", "true", "t", "1"])

    viol = local[diabetes_yes & ~(local["bp_systolic"] > 120)]

    truth = bool(viol.empty)

    if truth:
        expl = f"No violations found. Checked {len(local[diabetes_yes])} diabetes rows."
    else:
        preview = viol[["diagnosis", "bp_systolic"]].to_dict(orient="records")
        expl = f"Found {len(viol)} violating rows. Violating rows: {preview}."

    return truth, expl

def stmt_16(df: pd.DataFrame):
    """16. There exists at least one patient with a BMI between 25 and 30 who has a diagnosis of hypertension."""

    needed = ["bmi", "diagnosis"]
    missing = set(needed) - set(df.columns)
    if missing:
        return False, f"Missing required columns: {missing}"

    local = df.dropna(subset=needed).copy()
    local["bmi"] = pd.to_numeric(local["bmi"], errors="coerce")
    local = local.dropna(subset=["bmi"])

    hypertension_norm = local["diagnosis"].astype(str).str.strip().str.lower()
    hypertension_yes = hypertension_norm.isin(["hypertension", "yes", "y", "true", "t", "1"])

    viol = local[(local["bmi"] >= 25) & (local["bmi"] <= 30) & hypertension_yes]

    truth = bool(not viol.empty)

    if truth:
        preview = viol[["bmi", "diagnosis"]].to_dict(orient="records")
        expl = f"Found {len(viol)} violating rows. Violating rows: {preview}."
    else:
        expl = f"No violating rows found."

    return truth, expl

def stmt_17(df: pd.DataFrame):
    """17. For all patients with a systolic blood pressure less than 120 mmHg, their age is less than 30 years."""

    needed = ["bp_systolic", "age"]
    missing = set(needed) - set(df.columns)
    if missing:
        return False, f"Missing required columns: {missing}"

    local = df.dropna(subset=needed).copy()
    local["age"] = pd.to_numeric(local["age"], errors="coerce")
    local = local.dropna(subset=["age"])

    viol = local[(local["bp_systolic"] < 120) & ~(local["age"] < 30)]

    truth = bool(viol.empty)

    if truth:
        expl = f"No violations found. Checked {len(local[local['bp_systolic'] < 120])} BP < 120 rows."
    else:
        preview = viol[["bp_systolic", "age"]].to_dict(orient="records")
        expl = f"Found {len(viol)} violating rows. Violating rows: {preview}."

    return truth, expl

def stmt_18(df: pd.DataFrame):
    """18. If a patient has a diagnosis of arthritis, then their age is greater than 40 years."""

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
    consequent = local["age"] > 40

    viol = local[antecedent & ~(consequent)]

    truth = bool(viol.empty)

    if truth:
        expl = f"No violations found. Checked {len(local[arthritis_yes])} arthritis rows."
    else:
        preview = viol[["diagnosis", "age"]].to_dict(orient="records")
        expl = f"Found {len(viol)} violating rows. Violating rows: {preview}."

    return truth, expl

def stmt_19(df: pd.DataFrame):
    """19. Most patients with a BMI greater than 30 have a systolic blood pressure greater than 140 mmHg."""

    needed = ["bmi", "bp_systolic"]
    missing = set(needed) - set(df.columns)
    if missing:
        return False, f"Missing required columns: {missing}"

    local = df.dropna(subset=needed).copy()
    local["bp_systolic"] = pd.to_numeric(local["bp_systolic"], errors="coerce")
    local = local.dropna(subset=["bp_systolic"])

    viol = local[(local["bmi"] > 30) & ~(local["bp_systolic"] > 140)]

    truth = bool(len(viol) < len(local[local["bmi"] > 30]) / 2)

    if truth:
        expl = f"Most {len(local[local['bmi'] > 30])} BMI > 30 rows have BP > 140."
    else:
        preview = viol[["bmi", "bp_systolic"]].to_dict(orient="records")
        expl = f"Most {len(local[local['bmi'] > 30])} BMI > 30 rows do not have BP > 140. Violating rows: {preview}."

    return truth, expl

def stmt_20(df: pd.DataFrame):
    """20. No patients with a diagnosis of asthma have a systolic blood pressure greater than 150 mmHg."""

    needed = ["diagnosis", "bp_systolic"]
    missing = set(needed) - set(df.columns)
    if missing:
        return False, f"Missing required columns: {missing}"

    local = df.dropna(subset=needed).copy()
    local["bp_systolic"] = pd.to_numeric(local["bp_systolic"], errors="coerce")
    local = local.dropna(subset=["bp_systolic"])

    asthma_norm = local["diagnosis"].astype(str).str.strip().str.lower()
    asthma_yes = asthma_norm.isin(["asthma", "yes", "y", "true", "t", "1"])

    viol = local[asthma_yes & (local["bp_systolic"] > 150)]

    truth = bool(viol.empty)

    if truth:
        expl = f"No violations found. Checked {len(local[asthma_yes])} asthma rows."
    else:
        preview = viol[["diagnosis", "bp_systolic"]].to_dict(orient="records")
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
    main("/content/drive/MyDrive/RA2026/July_Final_Setup_Results/GPT-3-Tables/table_91.csv")