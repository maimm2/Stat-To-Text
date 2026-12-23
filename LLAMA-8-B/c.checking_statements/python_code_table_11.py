import pandas as pd

def print_result(statement_no: int, description: str, truth: bool, explanation: str):
    status = "TRUE" if truth else "FALSE"
    print(f"\nStatement {statement_no}: {status}")
    print(f"  - {description}")
    print(f"  - Explanation: {explanation}")

def stmt_1(df: pd.DataFrame):
    """1. All patients with hypertension have a systolic blood pressure greater than 115 mmHg."""

    needed = ["diagnosis", "bp_systolic"]
    missing = set(needed) - set(df.columns)
    if missing:
        return False, f"Missing required columns: {missing}"

    local = df.dropna(subset=needed).copy()
    local["bp_systolic"] = pd.to_numeric(local["bp_systolic"], errors="coerce")
    local = local.dropna(subset=["bp_systolic"])

    hypertension = local["diagnosis"].astype(str).str.strip().str.lower().isin(["hypertension", "yes", "y", "true", "t", "1"])
    truth = bool(local[hypertension & (local["bp_systolic"] > 115)].empty)

    if truth:
        expl = f"No violations found. Checked {len(local[hypertension])} patients with hypertension."
    else:
        preview = local[hypertension & (local["bp_systolic"] <= 115)][["diagnosis", "bp_systolic"]].to_dict(orient="records")
        expl = f"Found {len(local[hypertension & (local['bp_systolic'] <= 115)])} violating patients. Violating patients: {preview}."

    return truth, expl

def stmt_2(df: pd.DataFrame):
    """2. There exists at least one patient with diabetes who is a smoker."""

    needed = ["diagnosis", "smoker"]
    missing = set(needed) - set(df.columns)
    if missing:
        return False, f"Missing required columns: {missing}"

    local = df.dropna(subset=needed).copy()
    local["smoker"] = local["smoker"].astype(str).str.strip().str.lower().isin(["yes", "y", "true", "t", "1"])
    local["diagnosis"] = local["diagnosis"].astype(str).str.strip().str.lower().isin(["diabetes", "yes", "y", "true", "t", "1"])

    truth = bool(local[local["smoker"] & local["diagnosis"]].empty)

    if truth:
        expl = f"No violating patients found. Checked {len(local)} patients."
    else:
        preview = local[local["smoker"] & local["diagnosis"]][["diagnosis", "smoker"]].to_dict(orient="records")
        expl = f"Found violating patients. Violating patients: {preview}."

    return truth, expl

def stmt_3(df: pd.DataFrame):
    """3. For all patients with a BMI greater than 30, their cholesterol level is greater than 190 mg/dl."""

    needed = ["bmi", "cholesterol_mg_dl"]
    missing = set(needed) - set(df.columns)
    if missing:
        return False, f"Missing required columns: {missing}"

    local = df.dropna(subset=needed).copy()
    local["bmi"] = pd.to_numeric(local["bmi"], errors="coerce")
    local["cholesterol_mg_dl"] = pd.to_numeric(local["cholesterol_mg_dl"], errors="coerce")
    local = local.dropna(subset=["bmi", "cholesterol_mg_dl"])

    antecedent = local["bmi"] > 30
    consequent = local["cholesterol_mg_dl"] > 190

    viol = local[antecedent & ~(consequent)]

    truth = bool(viol.empty)

    if truth:
        expl = f"No violations found. Checked {len(local[antecedent])} patients with BMI > 30."
    else:
        preview = viol[["bmi", "cholesterol_mg_dl"]].to_dict(orient="records")
        expl = f"Found {len(viol)} violating patients. Violating patients: {preview}."

    return truth, expl

def stmt_4(df: pd.DataFrame):
    """4. If a patient has arthritis, then their BMI is less than 32.5."""

    needed = ["diagnosis", "bmi"]
    missing = set(needed) - set(df.columns)
    if missing:
        return False, f"Missing required columns: {missing}"

    local = df.dropna(subset=needed).copy()
    local["diagnosis"] = local["diagnosis"].astype(str).str.strip().str.lower().isin(["arthritis", "yes", "y", "true", "t", "1"])
    local["bmi"] = pd.to_numeric(local["bmi"], errors="coerce")
    local = local.dropna(subset=["bmi"])

    antecedent = local["diagnosis"]
    consequent = local["bmi"] < 32.5

    viol = local[antecedent & ~(consequent)]

    truth = bool(viol.empty)

    if truth:
        expl = f"No violations found. Checked {len(local[antecedent])} patients with arthritis."
    else:
        preview = viol[["diagnosis", "bmi"]].to_dict(orient="records")
        expl = f"Found {len(viol)} violating patients. Violating patients: {preview}."

    return truth, expl

def stmt_5(df: pd.DataFrame):
    """5. Most patients with hypertension are not smokers."""

    needed = ["diagnosis", "smoker"]
    missing = set(needed) - set(df.columns)
    if missing:
        return False, f"Missing required columns: {missing}"

    local = df.dropna(subset=needed).copy()
    local["smoker"] = local["smoker"].astype(str).str.strip().str.lower().isin(["yes", "y", "true", "t", "1"])
    hypertension = local["diagnosis"].astype(str).str.strip().str.lower().isin(["hypertension", "yes", "y", "true", "t", "1"])

    truth = bool(local[hypertension & local["smoker"]].empty)

    if truth:
        expl = f"No violating patients found. Checked {len(local[hypertension])} patients with hypertension."
    else:
        preview = local[hypertension & local["smoker"]][["diagnosis", "smoker"]].to_dict(orient="records")
        expl = f"Found violating patients. Violating patients: {preview}."

    return truth, expl

def stmt_6(df: pd.DataFrame):
    """6. No patients with asthma have a BMI less than 22.4."""

    needed = ["diagnosis", "bmi"]
    missing = set(needed) - set(df.columns)
    if missing:
        return False, f"Missing required columns: {missing}"

    local = df.dropna(subset=needed).copy()
    local["diagnosis"] = local["diagnosis"].astype(str).str.strip().str.lower().isin(["asthma", "yes", "y", "true", "t", "1"])
    local["bmi"] = pd.to_numeric(local["bmi"], errors="coerce")
    local = local.dropna(subset=["bmi"])

    antecedent = local["diagnosis"]
    consequent = local["bmi"] >= 22.4

    viol = local[antecedent & ~(consequent)]

    truth = bool(viol.empty)

    if truth:
        expl = f"No violations found. Checked {len(local[antecedent])} patients with asthma."
    else:
        preview = viol[["diagnosis", "bmi"]].to_dict(orient="records")
        expl = f"Found {len(viol)} violating patients. Violating patients: {preview}."

    return truth, expl

def stmt_7(df: pd.DataFrame):
    """7. If a patient is a smoker, then their age is less than 44."""

    needed = ["smoker", "age"]
    missing = set(needed) - set(df.columns)
    if missing:
        return False, f"Missing required columns: {missing}"

    local = df.dropna(subset=needed).copy()
    local["smoker"] = local["smoker"].astype(str).str.strip().str.lower().isin(["yes", "y", "true", "t", "1"])
    local["age"] = pd.to_numeric(local["age"], errors="coerce")
    local = local.dropna(subset=["age"])

    antecedent = local["smoker"]
    consequent = local["age"] < 44

    viol = local[antecedent & ~(consequent)]

    truth = bool(viol.empty)

    if truth:
        expl = f"No violations found. Checked {len(local[antecedent])} smokers."
    else:
        preview = viol[["smoker", "age"]].to_dict(orient="records")
        expl = f"Found {len(viol)} violating smokers. Violating smokers: {preview}."

    return truth, expl

def stmt_8(df: pd.DataFrame):
    """8. All patients with a cholesterol level greater than 220 mg/dl have a BMI greater than 29.2."""

    needed = ["cholesterol_mg_dl", "bmi"]
    missing = set(needed) - set(df.columns)
    if missing:
        return False, f"Missing required columns: {missing}"

    local = df.dropna(subset=needed).copy()
    local["cholesterol_mg_dl"] = pd.to_numeric(local["cholesterol_mg_dl"], errors="coerce")
    local["bmi"] = pd.to_numeric(local["bmi"], errors="coerce")
    local = local.dropna(subset=["cholesterol_mg_dl", "bmi"])

    antecedent = local["cholesterol_mg_dl"] > 220
    consequent = local["bmi"] > 29.2

    viol = local[antecedent & ~(consequent)]

    truth = bool(viol.empty)

    if truth:
        expl = f"No violations found. Checked {len(local[antecedent])} patients with cholesterol > 220 mg/dl."
    else:
        preview = viol[["cholesterol_mg_dl", "bmi"]].to_dict(orient="records")
        expl = f"Found {len(viol)} violating patients. Violating patients: {preview}."

    return truth, expl

def stmt_9(df: pd.DataFrame):
    """9. There exists at least one patient with a systolic blood pressure greater than 155 mmHg."""

    needed = ["bp_systolic"]
    missing = set(needed) - set(df.columns)
    if missing:
        return False, f"Missing required columns: {missing}"

    local = df.dropna(subset=needed).copy()
    local["bp_systolic"] = pd.to_numeric(local["bp_systolic"], errors="coerce")
    local = local.dropna(subset=["bp_systolic"])

    truth = bool(local[local["bp_systolic"] > 155].empty)

    if truth:
        expl = f"No violating patients found. Checked {len(local)} patients."
    else:
        preview = local[local["bp_systolic"] > 155][["bp_systolic"]].to_dict(orient="records")
        expl = f"Found violating patients. Violating patients: {preview}."

    return truth, expl

def stmt_10(df: pd.DataFrame):
    """10. For all patients with a BMI between 20 and 25, their age is less than 40."""

    needed = ["bmi", "age"]
    missing = set(needed) - set(df.columns)
    if missing:
        return False, f"Missing required columns: {missing}"

    local = df.dropna(subset=needed).copy()
    local["bmi"] = pd.to_numeric(local["bmi"], errors="coerce")
    local["age"] = pd.to_numeric(local["age"], errors="coerce")
    local = local.dropna(subset=["bmi", "age"])

    antecedent = local["bmi"].between(20, 25, inclusive="both")
    consequent = local["age"] < 40

    viol = local[antecedent & ~(consequent)]

    truth = bool(viol.empty)

    if truth:
        expl = f"No violations found. Checked {len(local[antecedent])} patients with BMI between 20 and 25."
    else:
        preview = viol[["bmi", "age"]].to_dict(orient="records")
        expl = f"Found {len(viol)} violating patients. Violating patients: {preview}."

    return truth, expl

def stmt_11(df: pd.DataFrame):
    """11. If a patient has a systolic blood pressure greater than 125 mmHg, then they have hypertension."""

    needed = ["bp_systolic", "diagnosis"]
    missing = set(needed) - set(df.columns)
    if missing:
        return False, f"Missing required columns: {missing}"

    local = df.dropna(subset=needed).copy()
    local["bp_systolic"] = pd.to_numeric(local["bp_systolic"], errors="coerce")
    local["diagnosis"] = local["diagnosis"].astype(str).str.strip().str.lower().isin(["hypertension", "yes", "y", "true", "t", "1"])
    local = local.dropna(subset=["bp_systolic", "diagnosis"])

    antecedent = local["bp_systolic"] > 125
    consequent = local["diagnosis"]

    viol = local[antecedent & ~(consequent)]

    truth = bool(viol.empty)

    if truth:
        expl = f"No violations found. Checked {len(local[antecedent])} patients with systolic blood pressure > 125 mmHg."
    else:
        preview = viol[["bp_systolic", "diagnosis"]].to_dict(orient="records")
        expl = f"Found {len(viol)} violating patients. Violating patients: {preview}."

    return truth, expl

def stmt_12(df: pd.DataFrame):
    """12. All patients with a BMI greater than 33 have a systolic blood pressure greater than 120 mmHg."""

    needed = ["bmi", "bp_systolic"]
    missing = set(needed) - set(df.columns)
    if missing:
        return False, f"Missing required columns: {missing}"

    local = df.dropna(subset=needed).copy()
    local["bmi"] = pd.to_numeric(local["bmi"], errors="coerce")
    local["bp_systolic"] = pd.to_numeric(local["bp_systolic"], errors="coerce")
    local = local.dropna(subset=["bmi", "bp_systolic"])

    antecedent = local["bmi"] > 33
    consequent = local["bp_systolic"] > 120

    viol = local[antecedent & ~(consequent)]

    truth = bool(viol.empty)

    if truth:
        expl = f"No violations found. Checked {len(local[antecedent])} patients with BMI > 33."
    else:
        preview = viol[["bmi", "bp_systolic"]].to_dict(orient="records")
        expl = f"Found {len(viol)} violating patients. Violating patients: {preview}."

    return truth, expl

def stmt_13(df: pd.DataFrame):
    """13. There exists at least one patient with a diastolic blood pressure greater than 95 mmHg."""

    needed = ["bp_diastolic"]
    missing = set(needed) - set(df.columns)
    if missing:
        return False, f"Missing required columns: {missing}"

    local = df.dropna(subset=needed).copy()
    local["bp_diastolic"] = pd.to_numeric(local["bp_diastolic"], errors="coerce")
    local = local.dropna(subset=["bp_diastolic"])

    truth = bool(local[local["bp_diastolic"] > 95].empty)

    if truth:
        expl = f"No violating patients found. Checked {len(local)} patients."
    else:
        preview = local[local["bp_diastolic"] > 95][["bp_diastolic"]].to_dict(orient="records")
        expl = f"Found violating patients. Violating patients: {preview}."

    return truth, expl

def stmt_14(df: pd.DataFrame):
    """14. For all patients with a cholesterol level greater than 200 mg/dl, their age is greater than 35."""

    needed = ["cholesterol_mg_dl", "age"]
    missing = set(needed) - set(df.columns)
    if missing:
        return False, f"Missing required columns: {missing}"

    local = df.dropna(subset=needed).copy()
    local["cholesterol_mg_dl"] = pd.to_numeric(local["cholesterol_mg_dl"], errors="coerce")
    local["age"] = pd.to_numeric(local["age"], errors="coerce")
    local = local.dropna(subset=["cholesterol_mg_dl", "age"])

    antecedent = local["cholesterol_mg_dl"] > 200
    consequent = local["age"] > 35

    viol = local[antecedent & ~(consequent)]

    truth = bool(viol.empty)

    if truth:
        expl = f"No violations found. Checked {len(local[antecedent])} patients with cholesterol > 200 mg/dl."
    else:
        preview = viol[["cholesterol_mg_dl", "age"]].to_dict(orient="records")
        expl = f"Found {len(viol)} violating patients. Violating patients: {preview}."

    return truth, expl

def stmt_15(df: pd.DataFrame):
    """15. If a patient has a BMI greater than 30, then their systolic blood pressure is greater than 115 mmHg."""

    needed = ["bmi", "bp_systolic"]
    missing = set(needed) - set(df.columns)
    if missing:
        return False, f"Missing required columns: {missing}"

    local = df.dropna(subset=needed).copy()
    local["bmi"] = pd.to_numeric(local["bmi"], errors="coerce")
    local["bp_systolic"] = pd.to_numeric(local["bp_systolic"], errors="coerce")
    local = local.dropna(subset=["bmi", "bp_systolic"])

    antecedent = local["bmi"] > 30
    consequent = local["bp_systolic"] > 115

    viol = local[antecedent & ~(consequent)]

    truth = bool(viol.empty)

    if truth:
        expl = f"No violations found. Checked {len(local[antecedent])} patients with BMI > 30."
    else:
        preview = viol[["bmi", "bp_systolic"]].to_dict(orient="records")
        expl = f"Found {len(viol)} violating patients. Violating patients: {preview}."

    return truth, expl

def stmt_16(df: pd.DataFrame):
    """16. Most patients with a BMI greater than 30 have a systolic blood pressure greater than 120 mmHg."""

    needed = ["bmi", "bp_systolic"]
    missing = set(needed) - set(df.columns)
    if missing:
        return False, f"Missing required columns: {missing}"

    local = df.dropna(subset=needed).copy()
    local["bmi"] = pd.to_numeric(local["bmi"], errors="coerce")
    local["bp_systolic"] = pd.to_numeric(local["bp_systolic"], errors="coerce")
    local = local.dropna(subset=["bmi", "bp_systolic"])

    antecedent = local["bmi"] > 30
    consequent = local["bp_systolic"] > 120

    truth = bool(local[antecedent & consequent].empty)

    if truth:
        expl = f"No violating patients found. Checked {len(local[antecedent])} patients with BMI > 30."
    else:
        preview = local[antecedent & consequent][["bmi", "bp_systolic"]].to_dict(orient="records")
        expl = f"Found violating patients. Violating patients: {preview}."

    return truth, expl

def stmt_17(df: pd.DataFrame):
    """17. No patients with a BMI less than 20 have a systolic blood pressure greater than 120 mmHg."""

    needed = ["bmi", "bp_systolic"]
    missing = set(needed) - set(df.columns)
    if missing:
        return False, f"Missing required columns: {missing}"

    local = df.dropna(subset=needed).copy()
    local["bmi"] = pd.to_numeric(local["bmi"], errors="coerce")
    local["bp_systolic"] = pd.to_numeric(local["bp_systolic"], errors="coerce")
    local = local.dropna(subset=["bmi", "bp_systolic"])

    antecedent = local["bmi"] < 20
    consequent = local["bp_systolic"] > 120

    viol = local[antecedent & consequent]

    truth = bool(viol.empty)

    if truth:
        expl = f"No violations found. Checked {len(local[antecedent])} patients with BMI < 20."
    else:
        preview = viol[["bmi", "bp_systolic"]].to_dict(orient="records")
        expl = f"Found {len(viol)} violating patients. Violating patients: {preview}."

    return truth, expl

def stmt_18(df: pd.DataFrame):
    """18. If a patient has a systolic blood pressure greater than 140 mmHg, then they have hypertension."""

    needed = ["bp_systolic", "diagnosis"]
    missing = set(needed) - set(df.columns)
    if missing:
        return False, f"Missing required columns: {missing}"

    local = df.dropna(subset=needed).copy()
    local["bp_systolic"] = pd.to_numeric(local["bp_systolic"], errors="coerce")
    local["diagnosis"] = local["diagnosis"].astype(str).str.strip().str.lower().isin(["hypertension", "yes", "y", "true", "t", "1"])
    local = local.dropna(subset=["bp_systolic", "diagnosis"])

    antecedent = local["bp_systolic"] > 140
    consequent = local["diagnosis"]

    viol = local[antecedent & ~(consequent)]

    truth = bool(viol.empty)

    if truth:
        expl = f"No violations found. Checked {len(local[antecedent])} patients with systolic blood pressure > 140 mmHg."
    else:
        preview = viol[["bp_systolic", "diagnosis"]].to_dict(orient="records")
        expl = f"Found {len(viol)} violating patients. Violating patients: {preview}."

    return truth, expl

def stmt_19(df: pd.DataFrame):
    """19. All patients with a BMI between 25 and 30 have a systolic blood pressure less than 130 mmHg."""

    needed = ["bmi", "bp_systolic"]
    missing = set(needed) - set(df.columns)
    if missing:
        return False, f"Missing required columns: {missing}"

    local = df.dropna(subset=needed).copy()
    local["bmi"] = pd.to_numeric(local["bmi"], errors="coerce")
    local["bp_systolic"] = pd.to_numeric(local["bp_systolic"], errors="coerce")
    local = local.dropna(subset=["bmi", "bp_systolic"])

    antecedent = local["bmi"].between(25, 30, inclusive="both")
    consequent = local["bp_systolic"] < 130

    viol = local[antecedent & ~(consequent)]

    truth = bool(viol.empty)

    if truth:
        expl = f"No violations found. Checked {len(local[antecedent])} patients with BMI between 25 and 30."
    else:
        preview = viol[["bmi", "bp_systolic"]].to_dict(orient="records")
        expl = f"Found {len(viol)} violating patients. Violating patients: {preview}."

    return truth, expl

def stmt_20(df: pd.DataFrame):
    """20. There exists at least one patient with a diastolic blood pressure less than 70 mmHg."""

    needed = ["bp_diastolic"]
    missing = set(needed) - set(df.columns)
    if missing:
        return False, f"Missing required columns: {missing}"

    local = df.dropna(subset=needed).copy()
    local["bp_diastolic"] = pd.to_numeric(local["bp_diastolic"], errors="coerce")
    local = local.dropna(subset=["bp_diastolic"])

    truth = bool(local[local["bp_diastolic"] < 70].empty)

    if truth:
        expl = f"No violating patients found. Checked {len(local)} patients."
    else:
        preview = local[local["bp_diastolic"] < 70][["bp_diastolic"]].to_dict(orient="records")
        expl = f"Found violating patients. Violating patients: {preview}."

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
    main("/content/drive/MyDrive/PhD2020/Year6/Spring2026/RA2026/July_Final_Setup_Results/GPT-3-Tables/table_11.csv")