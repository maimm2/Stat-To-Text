import pandas as pd

def print_result(statement_no: int, description: str, truth: bool, explanation: str):
    status = "TRUE" if truth else "FALSE"
    print(f"\nStatement {statement_no}: {status}")
    print(f"  - {description}")
    print(f"  - Explanation: {explanation}")

def stmt_1(df: pd.DataFrame):
    needed = ["bp_systolic"]
    missing = set(needed) - set(df.columns)
    if missing:
        return False, f"Missing required columns: {missing}"

    local = df.dropna(subset=needed).copy()
    local["bp_systolic"] = pd.to_numeric(local["bp_systolic"], errors="coerce")
    local = local.dropna(subset=["bp_systolic"])

    mask = (local["bp_systolic"] >= 112) & (local["bp_systolic"] <= 156)
    truth = bool(mask.all())

    if truth:
        expl = f"No violations found. Checked {len(local)} rows."
    else:
        preview = local[needed].to_dict(orient="records")
        expl = f"Found {len(local[~mask])} violating rows. Violating rows: {preview}."

    return truth, expl

def stmt_2(df: pd.DataFrame):
    needed = ["diagnosis", "smoker"]
    missing = set(needed) - set(df.columns)
    if missing:
        return False, f"Missing required columns: {missing}"

    local = df.dropna(subset=needed).copy()
    local["smoker"] = local["smoker"].astype(str).str.strip().str.lower()
    smoker_yes = local["smoker"].isin(["yes", "y", "true", "t", "1"])
    local["diagnosis"] = local["diagnosis"].astype(str).str.strip().str.lower()
    arthritis = local["diagnosis"].eq("arthritis")

    truth = bool((arthritis & smoker_yes).any())

    if truth:
        expl = f"Found at least one individual with arthritis who is a smoker."
    else:
        expl = f"No individuals with arthritis who are smokers found."

    return truth, expl

def stmt_3(df: pd.DataFrame):
    needed = ["diagnosis", "bp_systolic"]
    missing = set(needed) - set(df.columns)
    if missing:
        return False, f"Missing required columns: {missing}"

    local = df.dropna(subset=needed).copy()
    local["bp_systolic"] = pd.to_numeric(local["bp_systolic"], errors="coerce")
    local = local.dropna(subset=["bp_systolic"])
    local["diagnosis"] = local["diagnosis"].astype(str).str.strip().str.lower()
    hypertension = local["diagnosis"].eq("hypertension")

    applicable = local[hypertension]
    viol = local[hypertension & ~(local["bp_systolic"] > 150)]

    truth = bool(viol.empty)

    if truth:
        expl = f"No violations found. Checked {len(applicable)} applicable rows."
    else:
        preview = viol[needed].to_dict(orient="records")
        expl = f"Found {len(viol)} violating rows. Violating rows: {preview}."

    return truth, expl

def stmt_4(df: pd.DataFrame):
    needed = ["cholesterol_mg_dl"]
    missing = set(needed) - set(df.columns)
    if missing:
        return False, f"Missing required columns: {missing}"

    local = df.dropna(subset=needed).copy()
    local["cholesterol_mg_dl"] = pd.to_numeric(local["cholesterol_mg_dl"], errors="coerce")
    local = local.dropna(subset=["cholesterol_mg_dl"])

    mask = local["cholesterol_mg_dl"] > 200
    truth = bool(mask.mean() > 0.5)

    if truth:
        expl = f"Most individuals have a cholesterol level greater than 200 mg/dL."
    else:
        expl = f"Most individuals do not have a cholesterol level greater than 200 mg/dL."

    return truth, expl

def stmt_5(df: pd.DataFrame):
    needed = ["diagnosis", "bp_diastolic"]
    missing = set(needed) - set(df.columns)
    if missing:
        return False, f"Missing required columns: {missing}"

    local = df.dropna(subset=needed).copy()
    local["bp_diastolic"] = pd.to_numeric(local["bp_diastolic"], errors="coerce")
    local = local.dropna(subset=["bp_diastolic"])
    local["diagnosis"] = local["diagnosis"].astype(str).str.strip().str.lower()
    asthma = local["diagnosis"].eq("asthma")

    antecedent = asthma
    consequent = local["bp_diastolic"] < 80

    viol = local[antecedent & ~(consequent)]

    truth = bool(viol.empty)

    if truth:
        expl = f"No violations found. Checked {len(local[antecedent])} applicable rows."
    else:
        preview = viol[needed].to_dict(orient="records")
        expl = f"Found {len(viol)} violating rows. Violating rows: {preview}."

    return truth, expl

def stmt_6(df: pd.DataFrame):
    needed = ["bmi", "diagnosis"]
    missing = set(needed) - set(df.columns)
    if missing:
        return False, f"Missing required columns: {missing}"

    local = df.dropna(subset=needed).copy()
    local["bmi"] = pd.to_numeric(local["bmi"], errors="coerce")
    local = local.dropna(subset=["bmi"])
    local["diagnosis"] = local["diagnosis"].astype(str).str.strip().str.lower()
    arthritis = local["diagnosis"].eq("arthritis")
    hypertension = local["diagnosis"].eq("hypertension")
    diabetes = local["diagnosis"].eq("diabetes")

    antecedent = local["bmi"] > 30
    consequent = arthritis | hypertension | diabetes

    viol = local[antecedent & ~(consequent)]

    truth = bool(viol.empty)

    if truth:
        expl = f"No violations found. Checked {len(local[antecedent])} applicable rows."
    else:
        preview = viol[needed].to_dict(orient="records")
        expl = f"Found {len(viol)} violating rows. Violating rows: {preview}."

    return truth, expl

def stmt_7(df: pd.DataFrame):
    needed = ["diagnosis", "smoker"]
    missing = set(needed) - set(df.columns)
    if missing:
        return False, f"Missing required columns: {missing}"

    local = df.dropna(subset=needed).copy()
    local["smoker"] = local["smoker"].astype(str).str.strip().str.lower()
    smoker_yes = local["smoker"].isin(["yes", "y", "true", "t", "1"])
    local["diagnosis"] = local["diagnosis"].astype(str).str.strip().str.lower()
    migraine = local["diagnosis"].eq("migraine")

    truth = bool((migraine & smoker_yes).any())

    if truth:
        expl = f"Found at least one individual with migraine who is a smoker."
    else:
        expl = f"No individuals with migraine who are smokers found."

    return truth, expl

def stmt_8(df: pd.DataFrame):
    needed = ["diagnosis", "age"]
    missing = set(needed) - set(df.columns)
    if missing:
        return False, f"Missing required columns: {missing}"

    local = df.dropna(subset=needed).copy()
    local["age"] = pd.to_numeric(local["age"], errors="coerce")
    local = local.dropna(subset=["age"])
    local["diagnosis"] = local["diagnosis"].astype(str).str.strip().str.lower()
    diabetes = local["diagnosis"].eq("diabetes")

    applicable = local[diabetes]
    viol = local[diabetes & ~(local["age"] > 50)]

    truth = bool(viol.empty)

    if truth:
        expl = f"No violations found. Checked {len(applicable)} applicable rows."
    else:
        preview = viol[needed].to_dict(orient="records")
        expl = f"Found {len(viol)} violating rows. Violating rows: {preview}."

    return truth, expl

def stmt_9(df: pd.DataFrame):
    needed = ["bp_systolic"]
    missing = set(needed) - set(df.columns)
    if missing:
        return False, f"Missing required columns: {missing}"

    local = df.dropna(subset=needed).copy()
    local["bp_systolic"] = pd.to_numeric(local["bp_systolic"], errors="coerce")
    local = local.dropna(subset=["bp_systolic"])

    mask = local["bp_systolic"] <= 160
    truth = bool(mask.all())

    if truth:
        expl = f"No violations found. Checked {len(local)} rows."
    else:
        preview = local[needed].to_dict(orient="records")
        expl = f"Found {len(local[~mask])} violating rows. Violating rows: {preview}."

    return truth, expl

def stmt_10(df: pd.DataFrame):
    needed = ["bp_diastolic"]
    missing = set(needed) - set(df.columns)
    if missing:
        return False, f"Missing required columns: {missing}"

    local = df.dropna(subset=needed).copy()
    local["bp_diastolic"] = pd.to_numeric(local["bp_diastolic"], errors="coerce")
    local = local.dropna(subset=["bp_diastolic"])

    mask = (local["bp_diastolic"] >= 80) & (local["bp_diastolic"] <= 100)
    truth = bool(mask.mean() > 0.5)

    if truth:
        expl = f"Most individuals have a diastolic blood pressure between 80 and 100 mmHg."
    else:
        expl = f"Most individuals do not have a diastolic blood pressure between 80 and 100 mmHg."

    return truth, expl

def stmt_11(df: pd.DataFrame):
    needed = ["diagnosis", "age"]
    missing = set(needed) - set(df.columns)
    if missing:
        return False, f"Missing required columns: {missing}"

    local = df.dropna(subset=needed).copy()
    local["age"] = pd.to_numeric(local["age"], errors="coerce")
    local = local.dropna(subset=["age"])
    local["diagnosis"] = local["diagnosis"].astype(str).str.strip().str.lower()
    arthritis = local["diagnosis"].eq("arthritis")

    antecedent = arthritis
    consequent = local["age"] > 50

    viol = local[antecedent & ~(consequent)]

    truth = bool(viol.empty)

    if truth:
        expl = f"No violations found. Checked {len(local[antecedent])} applicable rows."
    else:
        preview = viol[needed].to_dict(orient="records")
        expl = f"Found {len(viol)} violating rows. Violating rows: {preview}."

    return truth, expl

def stmt_12(df: pd.DataFrame):
    needed = ["cholesterol_mg_dl", "diagnosis"]
    missing = set(needed) - set(df.columns)
    if missing:
        return False, f"Missing required columns: {missing}"

    local = df.dropna(subset=needed).copy()
    local["cholesterol_mg_dl"] = pd.to_numeric(local["cholesterol_mg_dl"], errors="coerce")
    local = local.dropna(subset=["cholesterol_mg_dl"])
    local["diagnosis"] = local["diagnosis"].astype(str).str.strip().str.lower()
    arthritis = local["diagnosis"].eq("arthritis")

    antecedent = local["cholesterol_mg_dl"] > 240
    consequent = arthritis

    viol = local[antecedent & ~(consequent)]

    truth = bool(viol.empty)

    if truth:
        expl = f"No violations found. Checked {len(local[antecedent])} applicable rows."
    else:
        preview = viol[needed].to_dict(orient="records")
        expl = f"Found {len(viol)} violating rows. Violating rows: {preview}."

    return truth, expl

def stmt_13(df: pd.DataFrame):
    needed = ["diagnosis", "smoker"]
    missing = set(needed) - set(df.columns)
    if missing:
        return False, f"Missing required columns: {missing}"

    local = df.dropna(subset=needed).copy()
    local["smoker"] = local["smoker"].astype(str).str.strip().str.lower()
    smoker_yes = local["smoker"].isin(["yes", "y", "true", "t", "1"])
    local["diagnosis"] = local["diagnosis"].astype(str).str.strip().str.lower()
    hypertension = local["diagnosis"].eq("hypertension")

    truth = bool((hypertension & smoker_yes).any())

    if truth:
        expl = f"Found at least one individual with hypertension who is a smoker."
    else:
        expl = f"No individuals with hypertension who are smokers found."

    return truth, expl

def stmt_14(df: pd.DataFrame):
    needed = ["bmi", "diagnosis"]
    missing = set(needed) - set(df.columns)
    if missing:
        return False, f"Missing required columns: {missing}"

    local = df.dropna(subset=needed).copy()
    local["bmi"] = pd.to_numeric(local["bmi"], errors="coerce")
    local = local.dropna(subset=["bmi"])
    local["diagnosis"] = local["diagnosis"].astype(str).str.strip().str.lower()
    migraine = local["diagnosis"].eq("migraine")
    asthma = local["diagnosis"].eq("asthma")

    antecedent = local["bmi"] < 25
    consequent = migraine | asthma

    viol = local[antecedent & ~(consequent)]

    truth = bool(viol.empty)

    if truth:
        expl = f"No violations found. Checked {len(local[antecedent])} applicable rows."
    else:
        preview = viol[needed].to_dict(orient="records")
        expl = f"Found {len(viol)} violating rows. Violating rows: {preview}."

    return truth, expl

def stmt_15(df: pd.DataFrame):
    needed = ["bp_systolic"]
    missing = set(needed) - set(df.columns)
    if missing:
        return False, f"Missing required columns: {missing}"

    local = df.dropna(subset=needed).copy()
    local["bp_systolic"] = pd.to_numeric(local["bp_systolic"], errors="coerce")
    local = local.dropna(subset=["bp_systolic"])

    mask = local["bp_systolic"] > 120
    truth = bool(mask.mean() > 0.5)

    if truth:
        expl = f"Most individuals have a systolic blood pressure greater than 120 mmHg."
    else:
        expl = f"Most individuals do not have a systolic blood pressure greater than 120 mmHg."

    return truth, expl

def stmt_16(df: pd.DataFrame):
    needed = ["diagnosis", "bmi"]
    missing = set(needed) - set(df.columns)
    if missing:
        return False, f"Missing required columns: {missing}"

    local = df.dropna(subset=needed).copy()
    local["bmi"] = pd.to_numeric(local["bmi"], errors="coerce")
    local = local.dropna(subset=["bmi"])
    local["diagnosis"] = local["diagnosis"].astype(str).str.strip().str.lower()
    diabetes = local["diagnosis"].eq("diabetes")

    antecedent = diabetes
    consequent = local["bmi"] > 30

    viol = local[antecedent & ~(consequent)]

    truth = bool(viol.empty)

    if truth:
        expl = f"No violations found. Checked {len(local[antecedent])} applicable rows."
    else:
        preview = viol[needed].to_dict(orient="records")
        expl = f"Found {len(viol)} violating rows. Violating rows: {preview}."

    return truth, expl

def stmt_17(df: pd.DataFrame):
    needed = ["bp_diastolic", "diagnosis"]
    missing = set(needed) - set(df.columns)
    if missing:
        return False, f"Missing required columns: {missing}"

    local = df.dropna(subset=needed).copy()
    local["bp_diastolic"] = pd.to_numeric(local["bp_diastolic"], errors="coerce")
    local = local.dropna(subset=["bp_diastolic"])
    local["diagnosis"] = local["diagnosis"].astype(str).str.strip().str.lower()
    arthritis = local["diagnosis"].eq("arthritis")
    hypertension = local["diagnosis"].eq("hypertension")

    antecedent = local["bp_diastolic"] > 90
    consequent = arthritis | hypertension

    viol = local[antecedent & ~(consequent)]

    truth = bool(viol.empty)

    if truth:
        expl = f"No violations found. Checked {len(local[antecedent])} applicable rows."
    else:
        preview = viol[needed].to_dict(orient="records")
        expl = f"Found {len(viol)} violating rows. Violating rows: {preview}."

    return truth, expl

def stmt_18(df: pd.DataFrame):
    needed = ["diagnosis", "smoker"]
    missing = set(needed) - set(df.columns)
    if missing:
        return False, f"Missing required columns: {missing}"

    local = df.dropna(subset=needed).copy()
    local["smoker"] = local["smoker"].astype(str).str.strip().str.lower()
    smoker_no = ~local["smoker"].isin(["yes", "y", "true", "t", "1"])
    local["diagnosis"] = local["diagnosis"].astype(str).str.strip().str.lower()
    migraine = local["diagnosis"].eq("migraine")

    truth = bool((migraine & smoker_no).any())

    if truth:
        expl = f"Found at least one individual with migraine who is not a smoker."
    else:
        expl = f"No individuals with migraine who are not smokers found."

    return truth, expl

def stmt_19(df: pd.DataFrame):
    needed = ["cholesterol_mg_dl", "diagnosis"]
    missing = set(needed) - set(df.columns)
    if missing:
        return False, f"Missing required columns: {missing}"

    local = df.dropna(subset=needed).copy()
    local["cholesterol_mg_dl"] = pd.to_numeric(local["cholesterol_mg_dl"], errors="coerce")
    local = local.dropna(subset=["cholesterol_mg_dl"])
    local["diagnosis"] = local["diagnosis"].astype(str).str.strip().str.lower()
    migraine = local["diagnosis"].eq("migraine")
    asthma = local["diagnosis"].eq("asthma")

    antecedent = local["cholesterol_mg_dl"] < 200
    consequent = migraine | asthma

    viol = local[antecedent & ~(consequent)]

    truth = bool(viol.empty)

    if truth:
        expl = f"No violations found. Checked {len(local[antecedent])} applicable rows."
    else:
        preview = viol[needed].to_dict(orient="records")
        expl = f"Found {len(viol)} violating rows. Violating rows: {preview}."

    return truth, expl

def stmt_20(df: pd.DataFrame):
    needed = ["bmi"]
    missing = set(needed) - set(df.columns)
    if missing:
        return False, f"Missing required columns: {missing}"

    local = df.dropna(subset=needed).copy()
    local["bmi"] = pd.to_numeric(local["bmi"], errors="coerce")
    local = local.dropna(subset=["bmi"])

    mask = local["bmi"] >= 20
    truth = bool(mask.all())

    if truth:
        expl = f"No violations found. Checked {len(local)} rows."
    else:
        preview = local[needed].to_dict(orient="records")
        expl = f"Found {len(local[~mask])} violating rows. Violating rows: {preview}."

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
    main("./GPT-3-Tables/table_41.csv")