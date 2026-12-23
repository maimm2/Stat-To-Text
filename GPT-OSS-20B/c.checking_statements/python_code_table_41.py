import pandas as pd

def print_result(statement_no: int, description: str, truth: bool, explanation: str):
    status = "TRUE" if truth else "FALSE"
    print(f"\nStatement {statement_no}: {status}")
    print(f"  - {description}")
    print(f"  - Explanation: {explanation}")

def stmt_1(df: pd.DataFrame):
    """1. All arthritis patients are older than 50 years."""
    arth = df[df["diagnosis"] == "arthritis"]
    condition = arth["age"] > 50
    truth = condition.all()
    if truth:
        expl = f"All {len(arth)} arthritis patients are older than 50."
    else:
        viol = arth[~condition]
        ages = viol["age"].tolist()
        expl = f"{len(viol)} arthritis patients violate the rule (ages: {', '.join(map(str, ages))})."
    return truth, expl

def stmt_2(df: pd.DataFrame):
    """2. All hypertension patients have systolic blood pressure greater than 110 mmHg."""
    hy = df[df["diagnosis"] == "hypertension"]
    condition = hy["bp_systolic"] > 110
    truth = condition.all()
    if truth:
        expl = f"All {len(hy)} hypertension patients have systolic BP > 110."
    else:
        viol = hy[~condition]
        sbps = viol["bp_systolic"].tolist()
        expl = f"{len(viol)} hypertension patients violate the rule (systolic BP: {', '.join(map(str, sbps))})."
    return truth, expl

def stmt_3(df: pd.DataFrame):
    """3. All diabetes patients have cholesterol levels above 200 mg/dL."""
    dia = df[df["diagnosis"] == "diabetes"]
    condition = dia["cholesterol_mg_dl"] > 200
    truth = condition.all()
    if truth:
        expl = f"All {len(dia)} diabetes patients have cholesterol > 200 mg/dL."
    else:
        viol = dia[~condition]
        chols = viol["cholesterol_mg_dl"].tolist()
        expl = f"{len(viol)} diabetes patients violate the rule (cholesterol: {', '.join(map(str, chols))})."
    return truth, expl

def stmt_4(df: pd.DataFrame):
    """4. All asthma patients have diastolic blood pressure of 74 mmHg or less."""
    ast = df[df["diagnosis"] == "asthma"]
    condition = ast["bp_diastolic"] <= 74
    truth = condition.all()
    if truth:
        expl = f"All {len(ast)} asthma patients have diastolic BP <= 74."
    else:
        viol = ast[~condition]
        dbps = viol["bp_diastolic"].tolist()
        expl = f"{len(viol)} asthma patients violate the rule (diastolic BP: {', '.join(map(str, dbps))})."
    return truth, expl

def stmt_5(df: pd.DataFrame):
    """5. All migraine patients have cholesterol levels of 200 mg/dL or less."""
    mig = df[df["diagnosis"] == "migraine"]
    condition = mig["cholesterol_mg_dl"] <= 200
    truth = condition.all()
    if truth:
        expl = f"All {len(mig)} migraine patients have cholesterol <= 200 mg/dL."
    else:
        viol = mig[~condition]
        chols = viol["cholesterol_mg_dl"].tolist()
        expl = f"{len(viol)} migraine patients violate the rule (cholesterol: {', '.join(map(str, chols))})."
    return truth, expl

def stmt_6(df: pd.DataFrame):
    """6. All arthritis patients have BMI values of 32.9 or less."""
    arth = df[df["diagnosis"] == "arthritis"]
    condition = arth["bmi"] <= 32.9
    truth = condition.all()
    if truth:
        expl = f"All {len(arth)} arthritis patients have BMI <= 32.9."
    else:
        viol = arth[~condition]
        bmis = viol["bmi"].tolist()
        expl = f"{len(viol)} arthritis patients violate the rule (BMI: {', '.join(map(str, bmis))})."
    return truth, expl

def stmt_7(df: pd.DataFrame):
    """7. Most patients in the table are non-smokers."""
    smokers = df[df["smoker"]]
    non_smokers = df[~df["smoker"]]
    truth = len(non_smokers) > len(smokers)
    if truth:
        expl = f"{len(non_smokers)} non-smokers vs {len(smokers)} smokers."
    else:
        expl = f"{len(non_smokers)} non-smokers vs {len(smokers)} smokers."
    return truth, expl

def stmt_8(df: pd.DataFrame):
    """8. No patient has cholesterol greater than 250 mg/dL."""
    condition = df["cholesterol_mg_dl"] <= 250
    truth = condition.all()
    if truth:
        expl = "All patients have cholesterol <= 250 mg/dL."
    else:
        viol = df[~condition]
        chols = viol["cholesterol_mg_dl"].tolist()
        expl = f"{len(viol)} patients violate the rule (cholesterol: {', '.join(map(str, chols))})."
    return truth, expl

def stmt_9(df: pd.DataFrame):
    """9. If a patient smokes, then they are 60 years old or older."""
    smokers = df[df["smoker"]]
    condition = smokers["age"] >= 60
    truth = condition.all()
    if truth:
        expl = f"All {len(smokers)} smokers are 60 or older."
    else:
        viol = smokers[~condition]
        ages = viol["age"].tolist()
        expl = f"{len(viol)} smokers violate the rule (ages: {', '.join(map(str, ages))})."
    return truth, expl

def stmt_10(df: pd.DataFrame):
    """10. If a patient has BMI less than 25, then their diagnosis is either arthritis or migraine."""
    low_bmi = df[df["bmi"] < 25]
    condition = low_bmi["diagnosis"].isin(["arthritis", "migraine"])
    truth = condition.all()
    if truth:
        expl = f"All {len(low_bmi)} patients with BMI < 25 have diagnosis arthritis or migraine."
    else:
        viol = low_bmi[~condition]
        diag = viol["diagnosis"].tolist()
        expl = f"{len(viol)} patients violate the rule (diagnoses: {', '.join(map(str, diag))})."
    return truth, expl

def stmt_11(df: pd.DataFrame):
    """11. If a patient has diagnosis arthritis, then their age is greater than 50."""
    arth = df[df["diagnosis"] == "arthritis"]
    condition = arth["age"] > 50
    truth = condition.all()
    if truth:
        expl = f"All {len(arth)} arthritis patients are older than 50."
    else:
        viol = arth[~condition]
        ages = viol["age"].tolist()
        expl = f"{len(viol)} arthritis patients violate the rule (ages: {', '.join(map(str, ages))})."
    return truth, expl

def stmt_12(df: pd.DataFrame):
    """12. If a patient has diagnosis hypertension, then their diastolic blood pressure is either 76 or 89 mmHg."""
    hy = df[df["diagnosis"] == "hypertension"]
    condition = hy["bp_diastolic"].isin([76, 89])
    truth = condition.all()
    if truth:
        expl = f"All {len(hy)} hypertension patients have diastolic BP 76 or 89."
    else:
        viol = hy[~condition]
        dbps = viol["bp_diastolic"].tolist()
        expl = f"{len(viol)} hypertension patients violate the rule (diastolic BP: {', '.join(map(str, dbps))})."
    return truth, expl

def stmt_13(df: pd.DataFrame):
    """13. If a patient has diagnosis diabetes, then their age is between 53 and 69 years inclusive."""
    dia = df[df["diagnosis"] == "diabetes"]
    condition = dia["age"].between(53, 69, inclusive="both")
    truth = condition.all()
    if truth:
        expl = f"All {len(dia)} diabetes patients have age between 53 and 69."
    else:
        viol = dia[~condition]
        ages = viol["age"].tolist()
        expl = f"{len(viol)} diabetes patients violate the rule (ages: {', '.join(map(str, ages))})."
    return truth, expl

def stmt_14(df: pd.DataFrame):
    """14. If a patient has diagnosis arthritis, then their cholesterol is between 218 and 239 mg/dL inclusive."""
    arth = df[df["diagnosis"] == "arthritis"]
    condition = arth["cholesterol_mg_dl"].between(218, 239, inclusive="both")
    truth = condition.all()
    if truth:
        expl = f"All {len(arth)} arthritis patients have cholesterol between 218 and 239 mg/dL."
    else:
        viol = arth[~condition]
        chols = viol["cholesterol_mg_dl"].tolist()
        expl = f"{len(viol)} arthritis patients violate the rule (cholesterol: {', '.join(map(str, chols))})."
    return truth, expl

def stmt_15(df: pd.DataFrame):
    """15. If a patient has diagnosis asthma, then their cholesterol is between 172 and 217 mg/dL inclusive."""
    ast = df[df["diagnosis"] == "asthma"]
    condition = ast["cholesterol_mg_dl"].between(172, 217, inclusive="both")
    truth = condition.all()
    if truth:
        expl = f"All {len(ast)} asthma patients have cholesterol between 172 and 217 mg/dL."
    else:
        viol = ast[~condition]
        chols = viol["cholesterol_mg_dl"].tolist()
        expl = f"{len(viol)} asthma patients violate the rule (cholesterol: {', '.join(map(str, chols))})."
    return truth, expl

def stmt_16(df: pd.DataFrame):
    """16. If a patient has diagnosis migraine, then their systolic blood pressure is between 112 and 156 mmHg inclusive."""
    mig = df[df["diagnosis"] == "migraine"]
    condition = mig["bp_systolic"].between(112, 156, inclusive="both")
    truth = condition.all()
    if truth:
        expl = f"All {len(mig)} migraine patients have systolic BP between 112 and 156 mmHg."
    else:
        viol = mig[~condition]
        sbps = viol["bp_systolic"].tolist()
        expl = f"{len(viol)} migraine patients violate the rule (systolic BP: {', '.join(map(str, sbps))})."
    return truth, expl

def stmt_17(df: pd.DataFrame):
    """17. If a patient has diagnosis hypertension, then their age is between 45 and 63 years inclusive."""
    hy = df[df["diagnosis"] == "hypertension"]
    condition = hy["age"].between(45, 63, inclusive="both")
    truth = condition.all()
    if truth:
        expl = f"All {len(hy)} hypertension patients have age between 45 and 63."
    else:
        viol = hy[~condition]
        ages = viol["age"].tolist()
        expl = f"{len(viol)} hypertension patients violate the rule (ages: {', '.join(map(str, ages))})."
    return truth, expl

def stmt_18(df: pd.DataFrame):
    """18. If a patient has diagnosis diabetes, then their BMI is between 30.4 and 33.4 inclusive."""
    dia = df[df["diagnosis"] == "diabetes"]
    condition = dia["bmi"].between(30.4, 33.4, inclusive="both")
    truth = condition.all()
    if truth:
        expl = f"All {len(dia)} diabetes patients have BMI between 30.4 and 33.4."
    else:
        viol = dia[~condition]
        bmis = viol["bmi"].tolist()
        expl = f"{len(viol)} diabetes patients violate the rule (BMI: {', '.join(map(str, bmis))})."
    return truth, expl

def stmt_19(df: pd.DataFrame):
    """19. If a patient has diagnosis arthritis, then their BMI is between 22.9 and 32.6 inclusive."""
    arth = df[df["diagnosis"] == "arthritis"]
    condition = arth["bmi"].between(22.9, 32.6, inclusive="both")
    truth = condition.all()
    if truth:
        expl = f"All {len(arth)} arthritis patients have BMI between 22.9 and 32.6."
    else:
        viol = arth[~condition]
        bmis = viol["bmi"].tolist()
        expl = f"{len(viol)} arthritis patients violate the rule (BMI: {', '.join(map(str, bmis))})."
    return truth, expl

def stmt_20(df: pd.DataFrame):
    """20. If a patient has diagnosis hypertension, then their BMI is between 31.0 and 32.9 inclusive."""
    hy = df[df["diagnosis"] == "hypertension"]
    condition = hy["bmi"].between(31.0, 32.9, inclusive="both")
    truth = condition.all()
    if truth:
        expl = f"All {len(hy)} hypertension patients have BMI between 31.0 and 32.9."
    else:
        viol = hy[~condition]
        bmis = viol["bmi"].tolist()
        expl = f"{len(viol)} hypertension patients violate the rule (BMI: {', '.join(map(str, bmis))})."
    return truth, expl

def main():
    df = pd.read_csv("/content/drive/MyDrive/PhD2020/Year6/Spring2026/RA2026/July_Final_Setup_Results/GPT-3-Tables/table_41.csv")

    # Convert numeric columns
    numeric_cols = ["age", "bp_systolic", "bp_diastolic", "cholesterol_mg_dl", "bmi"]
    for col in numeric_cols:
        df[col] = pd.to_numeric(df[col], errors="coerce")

    # Convert smoker to boolean
    df["smoker"] = df["smoker"].astype(str).str.lower().isin(["yes", "y", "true", "1"])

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
        print_result(num, func.__doc__.strip(), truth, explanation)

if __name__ == "__main__":
    main()