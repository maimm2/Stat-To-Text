import pandas as pd

def print_result(statement_no: int, description: str, truth: bool, explanation: str):
    status = "TRUE" if truth else "FALSE"
    print(f"\nStatement {statement_no}: {status}")
    print(f"  - {description}")
    print(f"  - Explanation: {explanation}")

def stmt_1(df: pd.DataFrame):
    """1. All patients with diagnosis diabetes have a cholesterol level above 200 mg/dL."""
    diag = df[df["diagnosis"] == "diabetes"]
    if diag.empty:
        return True, "No diabetes patients to evaluate."
    condition = diag["cholesterol_mg_dl"] > 200
    truth = condition.all()
    if truth:
        expl = f"All {len(diag)} diabetes patients have cholesterol > 200 mg/dL."
    else:
        viol = diag[~condition]
        expl = f"{len(viol)} diabetes patients violate the rule (cholesterol: {', '.join(map(str, viol['cholesterol_mg_dl'].tolist()))})."
    return truth, expl

def stmt_2(df: pd.DataFrame):
    """2. There exists at least one patient with diagnosis asthma who is a non-smoker."""
    exists = not df[(df["diagnosis"] == "asthma") & (~df["smoker"])].empty
    if exists:
        expl = "At least one asthma patient is a non-smoker."
    else:
        expl = "No asthma patient is a non-smoker."
    return exists, expl

def stmt_3(df: pd.DataFrame):
    """3. Most patients have a systolic blood pressure below 150 mmHg."""
    total = len(df)
    below = df["bp_systolic"] < 150
    truth = below.sum() > total / 2
    if truth:
        expl = f"{below.sum()} out of {total} patients have systolic BP < 150 mmHg."
    else:
        expl = f"Only {below.sum()} out of {total} patients have systolic BP < 150 mmHg."
    return truth, expl

def stmt_4(df: pd.DataFrame):
    """4. No patient with diagnosis hypertension has a diastolic blood pressure below 70 mmHg."""
    hy = df[df["diagnosis"] == "hypertension"]
    if hy.empty:
        return True, "No hypertension patients to evaluate."
    condition = hy["bp_diastolic"] >= 70
    truth = condition.all()
    if truth:
        expl = f"All {len(hy)} hypertension patients have diastolic BP >= 70 mmHg."
    else:
        viol = hy[~condition]
        expl = f"{len(viol)} hypertension patients violate the rule (diastolic: {', '.join(map(str, viol['bp_diastolic'].tolist()))})."
    return truth, expl

def stmt_5(df: pd.DataFrame):
    """5. If a patient is a smoker, then their BMI is greater than 25."""
    smokers = df[df["smoker"]]
    if smokers.empty:
        return True, "No smokers to evaluate."
    condition = smokers["bmi"] > 25
    truth = condition.all()
    if truth:
        expl = f"All {len(smokers)} smokers have BMI > 25."
    else:
        viol = smokers[~condition]
        expl = f"{len(viol)} smokers violate the rule (BMI: {', '.join(map(str, viol['bmi'].tolist()))})."
    return truth, expl

def stmt_6(df: pd.DataFrame):
    """6. All patients aged 70 or older have a BMI less than 35."""
    old = df[df["age"] >= 70]
    if old.empty:
        return True, "No patients aged 70 or older to evaluate."
    condition = old["bmi"] < 35
    truth = condition.all()
    if truth:
        expl = f"All {len(old)} patients aged 70+ have BMI < 35."
    else:
        viol = old[~condition]
        expl = f"{len(viol)} patients aged 70+ violate the rule (BMI: {', '.join(map(str, viol['bmi'].tolist()))})."
    return truth, expl

def stmt_7(df: pd.DataFrame):
    """7. All patients have a BMI between 20 and 35."""
    condition = df["bmi"].between(20, 35, inclusive="both")
    truth = condition.all()
    if truth:
        expl = "All patients have BMI between 20 and 35."
    else:
        viol = df[~condition]
        expl = f"{len(viol)} patients violate the rule (BMI: {', '.join(map(str, viol['bmi'].tolist()))})."
    return truth, expl

def stmt_8(df: pd.DataFrame):
    """8. No patient has a systolic blood pressure below 110 mmHg."""
    condition = df["bp_systolic"] >= 110
    truth = condition.all()
    if truth:
        expl = "No patient has systolic BP < 110 mmHg."
    else:
        viol = df[~condition]
        expl = f"{len(viol)} patients have systolic BP < 110 mmHg (values: {', '.join(map(str, viol['bp_systolic'].tolist()))})."
    return truth, expl

def stmt_9(df: pd.DataFrame):
    """9. If a patient has a diagnosis of hypertension, then their systolic blood pressure is at least 148 mmHg."""
    hy = df[df["diagnosis"] == "hypertension"]
    if hy.empty:
        return True, "No hypertension patients to evaluate."
    condition = hy["bp_systolic"] >= 148
    truth = condition.all()
    if truth:
        expl = f"All {len(hy)} hypertension patients have systolic BP >= 148 mmHg."
    else:
        viol = hy[~condition]
        expl = f"{len(viol)} hypertension patients violate the rule (systolic: {', '.join(map(str, viol['bp_systolic'].tolist()))})."
    return truth, expl

def stmt_10(df: pd.DataFrame):
    """10. There exists at least one patient with a BMI below 25."""
    exists = not df[df["bmi"] < 25].empty
    if exists:
        expl = "At least one patient has BMI < 25."
    else:
        expl = "No patient has BMI < 25."
    return exists, expl

def stmt_11(df: pd.DataFrame):
    """11. All smokers have a BMI greater than 25."""
    return stmt_5(df)

def stmt_12(df: pd.DataFrame):
    """12. All non-smokers have a BMI less than 35."""
    nonsmokers = df[~df["smoker"]]
    if nonsmokers.empty:
        return True, "No non-smokers to evaluate."
    condition = nonsmokers["bmi"] < 35
    truth = condition.all()
    if truth:
        expl = f"All {len(nonsmokers)} non-smokers have BMI < 35."
    else:
        viol = nonsmokers[~condition]
        expl = f"{len(viol)} non-smokers violate the rule (BMI: {', '.join(map(str, viol['bmi'].tolist()))})."
    return truth, expl

def stmt_13(df: pd.DataFrame):
    """13. There exists at least one patient with a diagnosis of hypertension who is a non-smoker."""
    exists = not df[(df["diagnosis"] == "hypertension") & (~df["smoker"])].empty
    if exists:
        expl = "At least one hypertension patient is a non-smoker."
    else:
        expl = "No hypertension patient is a non-smoker."
    return exists, expl

def stmt_14(df: pd.DataFrame):
    """14. All patients with a diagnosis of asthma have a systolic blood pressure below 150 mmHg."""
    ast = df[df["diagnosis"] == "asthma"]
    if ast.empty:
        return True, "No asthma patients to evaluate."
    condition = ast["bp_systolic"] < 150
    truth = condition.all()
    if truth:
        expl = f"All {len(ast)} asthma patients have systolic BP < 150 mmHg."
    else:
        viol = ast[~condition]
        expl = f"{len(viol)} asthma patients violate the rule (systolic: {', '.join(map(str, viol['bp_systolic'].tolist()))})."
    return truth, expl

def stmt_15(df: pd.DataFrame):
    """15. No patient with a diagnosis of arthritis has a systolic blood pressure above 140 mmHg."""
    arth = df[df["diagnosis"] == "arthritis"]
    if arth.empty:
        return True, "No arthritis patients to evaluate."
    condition = arth["bp_systolic"] <= 140
    truth = condition.all()
    if truth:
        expl = f"All {len(arth)} arthritis patients have systolic BP <= 140 mmHg."
    else:
        viol = arth[~condition]
        expl = f"{len(viol)} arthritis patients violate the rule (systolic: {', '.join(map(str, viol['bp_systolic'].tolist()))})."
    return truth, expl

def stmt_16(df: pd.DataFrame):
    """16. There exists at least one patient with a diagnosis of diabetes who is a non-smoker."""
    exists = not df[(df["diagnosis"] == "diabetes") & (~df["smoker"])].empty
    if exists:
        expl = "At least one diabetes patient is a non-smoker."
    else:
        expl = "No diabetes patient is a non-smoker."
    return exists, expl

def stmt_17(df: pd.DataFrame):
    """17. All patients with a diagnosis of migraine have a systolic blood pressure below 130 mmHg."""
    mig = df[df["diagnosis"] == "migraine"]
    if mig.empty:
        return True, "No migraine patients to evaluate."
    condition = mig["bp_systolic"] < 130
    truth = condition.all()
    if truth:
        expl = f"All {len(mig)} migraine patients have systolic BP < 130 mmHg."
    else:
        viol = mig[~condition]
        expl = f"{len(viol)} migraine patients violate the rule (systolic: {', '.join(map(str, viol['bp_systolic'].tolist()))})."
    return truth, expl

def stmt_18(df: pd.DataFrame):
    """18. All patients with a diagnosis of hypertension have a diastolic blood pressure below 80 mmHg."""
    hy = df[df["diagnosis"] == "hypertension"]
    if hy.empty:
        return True, "No hypertension patients to evaluate."
    condition = hy["bp_diastolic"] < 80
    truth = condition.all()
    if truth:
        expl = f"All {len(hy)} hypertension patients have diastolic BP < 80 mmHg."
    else:
        viol = hy[~condition]
        expl = f"{len(viol)} hypertension patients violate the rule (diastolic: {', '.join(map(str, viol['bp_diastolic'].tolist()))})."
    return truth, expl

def stmt_19(df: pd.DataFrame):
    """19. All patients with a diagnosis of diabetes have a systolic blood pressure below 160 mmHg."""
    diag = df[df["diagnosis"] == "diabetes"]
    if diag.empty:
        return True, "No diabetes patients to evaluate."
    condition = diag["bp_systolic"] < 160
    truth = condition.all()
    if truth:
        expl = f"All {len(diag)} diabetes patients have systolic BP < 160 mmHg."
    else:
        viol = diag[~condition]
        expl = f"{len(viol)} diabetes patients violate the rule (systolic: {', '.join(map(str, viol['bp_systolic'].tolist()))})."
    return truth, expl

def stmt_20(df: pd.DataFrame):
    """20. All patients with a diagnosis of asthma have a diastolic blood pressure below 95 mmHg."""
    ast = df[df["diagnosis"] == "asthma"]
    if ast.empty:
        return True, "No asthma patients to evaluate."
    condition = ast["bp_diastolic"] < 95
    truth = condition.all()
    if truth:
        expl = f"All {len(ast)} asthma patients have diastolic BP < 95 mmHg."
    else:
        viol = ast[~condition]
        expl = f"{len(viol)} asthma patients violate the rule (diastolic: {', '.join(map(str, viol['bp_diastolic'].tolist()))})."
    return truth, expl

def main():
    df = pd.read_csv("/content/drive/MyDrive/PhD2020/Year6/Spring2026/RA2026/July_Final_Setup_Results/GPT-3-Tables/table_21.csv")

    # Convert numeric columns safely
    for col in ["age", "bp_systolic", "bp_diastolic", "cholesterol_mg_dl", "bmi"]:
        if col in df.columns:
            df[col] = pd.to_numeric(df[col], errors="coerce")

    # Convert smoker to boolean
    if "smoker" in df.columns:
        df["smoker"] = df["smoker"].astype(str).str.strip().str.lower().isin(["yes", "y", "true", "1", "smoker"])

    # Normalize diagnosis to lowercase
    if "diagnosis" in df.columns:
        df["diagnosis"] = df["diagnosis"].astype(str).str.strip().str.lower()

    checks = [
        (1, stmt_1), (2, stmt_2), (3, stmt_3), (4, stmt_4), (5, stmt_5),
        (6, stmt_6), (7, stmt_7), (8, stmt_8), (9, stmt_9), (10, stmt_10),
        (11, stmt_11), (12, stmt_12), (13, stmt_13), (14, stmt_14), (15, stmt_15),
        (16, stmt_16), (17, stmt_17), (18, stmt_18), (19, stmt_19), (20, stmt_20)
    ]

    for num, func in checks:
        truth, explanation = func(df)
        print_result(num, func.__doc__.strip(), truth, explanation)

if __name__ == "__main__":
    main()