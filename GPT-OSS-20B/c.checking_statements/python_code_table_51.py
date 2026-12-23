import pandas as pd

def print_result(statement_no: int, description: str, truth: bool, explanation: str):
    status = "TRUE" if truth else "FALSE"
    print(f"\nStatement {statement_no}: {status}")
    print(f"  - {description}")
    print(f"  - Explanation: {explanation}")

def convert_smoker(series: pd.Series) -> pd.Series:
    """Convert various smoker representations to boolean."""
    # If numeric, treat >0 as smoker
    if pd.api.types.is_numeric_dtype(series):
        return series.astype(bool)
    # If string, map common values
    s = series.astype(str).str.strip().str.lower()
    return s.isin(['yes', 'y', '1', 'true', 't', 'smoker', 's'])

def stmt_1(df: pd.DataFrame):
    """1. All patients diagnosed with hypertension are aged 43 or older."""
    hy = df[df["diagnosis"] == "hypertension"]
    if hy.empty:
        return True, "No hypertension patients to evaluate."
    condition = hy["age"] >= 43
    truth = condition.all()
    if truth:
        expl = f"All {len(hy)} hypertension patients are aged 43 or older."
    else:
        viol = hy[~condition]
        expl = f"{len(viol)} hypertension patients violate the rule (ages: {', '.join(map(str, viol['age'].tolist()))})."
    return truth, expl

def stmt_2(df: pd.DataFrame):
    """2. All asthma patients have systolic blood pressure of at least 119 mmHg."""
    ast = df[df["diagnosis"] == "asthma"]
    if ast.empty:
        return True, "No asthma patients to evaluate."
    condition = ast["bp_systolic"] >= 119
    truth = condition.all()
    if truth:
        expl = f"All {len(ast)} asthma patients have systolic BP >= 119 mmHg."
    else:
        viol = ast[~condition]
        expl = f"{len(viol)} asthma patients violate the rule (systolic BP: {', '.join(map(str, viol['bp_systolic'].tolist()))})."
    return truth, expl

def stmt_3(df: pd.DataFrame):
    """3. All diabetes patients have cholesterol levels no higher than 244 mg/dL."""
    dia = df[df["diagnosis"] == "diabetes"]
    if dia.empty:
        return True, "No diabetes patients to evaluate."
    condition = dia["cholesterol_mg_dl"] <= 244
    truth = condition.all()
    if truth:
        expl = f"All {len(dia)} diabetes patients have cholesterol <= 244 mg/dL."
    else:
        viol = dia[~condition]
        expl = f"{len(viol)} diabetes patients violate the rule (cholesterol: {', '.join(map(str, viol['cholesterol_mg_dl'].tolist()))})."
    return truth, expl

def stmt_4(df: pd.DataFrame):
    """4. All smokers have BMI of 31.6 or less."""
    smk = df[df["smoker"]]
    if smk.empty:
        return True, "No smokers to evaluate."
    condition = smk["bmi"] <= 31.6
    truth = condition.all()
    if truth:
        expl = f"All {len(smk)} smokers have BMI <= 31.6."
    else:
        viol = smk[~condition]
        expl = f"{len(viol)} smokers violate the rule (BMI: {', '.join(map(str, viol['bmi'].tolist()))})."
    return truth, expl

def stmt_5(df: pd.DataFrame):
    """5. All patients with BMI over 30 have cholesterol levels above 200 mg/dL."""
    over30 = df[df["bmi"] > 30]
    if over30.empty:
        return True, "No patients with BMI > 30 to evaluate."
    condition = over30["cholesterol_mg_dl"] > 200
    truth = condition.all()
    if truth:
        expl = f"All {len(over30)} patients with BMI > 30 have cholesterol > 200 mg/dL."
    else:
        viol = over30[~condition]
        expl = f"{len(viol)} patients with BMI > 30 violate the rule (cholesterol: {', '.join(map(str, viol['cholesterol_mg_dl'].tolist()))})."
    return truth, expl

def stmt_6(df: pd.DataFrame):
    """6. All asthma patients are smokers."""
    ast = df[df["diagnosis"] == "asthma"]
    if ast.empty:
        return True, "No asthma patients to evaluate."
    condition = ast["smoker"]
    truth = condition.all()
    if truth:
        expl = f"All {len(ast)} asthma patients are smokers."
    else:
        viol = ast[~condition]
        expl = f"{len(viol)} asthma patients are not smokers."
    return truth, expl

def stmt_7(df: pd.DataFrame):
    """7. There exists a migraine patient younger than 40 years."""
    exists = df[(df["diagnosis"] == "migraine") & (df["age"] < 40)].any(axis=1).any()
    if exists:
        expl = "At least one migraine patient is younger than 40."
    else:
        expl = "No migraine patient younger than 40 found."
    return exists, expl

def stmt_8(df: pd.DataFrame):
    """8. There exists an asthma patient older than 70 years."""
    exists = df[(df["diagnosis"] == "asthma") & (df["age"] > 70)].any(axis=1).any()
    if exists:
        expl = "At least one asthma patient is older than 70."
    else:
        expl = "No asthma patient older than 70 found."
    return exists, expl

def stmt_9(df: pd.DataFrame):
    """9. More than half of the patients are smokers."""
    total = len(df)
    smokers = df["smoker"].sum()
    proportion = smokers / total if total else 0
    truth = proportion > 0.5
    if truth:
        expl = f"{proportion*100:.1f}% of patients are smokers."
    else:
        expl = f"{proportion*100:.1f}% of patients are smokers, which is not more than 50%."
    return truth, expl

def stmt_10(df: pd.DataFrame):
    """10. Almost all patients have cholesterol levels above 200 mg/dL."""
    total = len(df)
    above200 = df["cholesterol_mg_dl"] > 200
    proportion = above200.sum() / total if total else 0
    truth = proportion >= 0.95
    if truth:
        expl = f"{proportion*100:.1f}% of patients have cholesterol > 200 mg/dL."
    else:
        expl = f"{proportion*100:.1f}% of patients have cholesterol > 200 mg/dL, which is less than 95%."
    return truth, expl

def stmt_11(df: pd.DataFrame):
    """11. There exists a hypertension patient who smokes."""
    exists = df[(df["diagnosis"] == "hypertension") & (df["smoker"])].any(axis=1).any()
    if exists:
        expl = "At least one hypertension patient is a smoker."
    else:
        expl = "No hypertension patient who smokes found."
    return exists, expl

def stmt_12(df: pd.DataFrame):
    """12. There exists a diabetes patient who smokes."""
    exists = df[(df["diagnosis"] == "diabetes") & (df["smoker"])].any(axis=1).any()
    if exists:
        expl = "At least one diabetes patient is a smoker."
    else:
        expl = "No diabetes patient who smokes found."
    return exists, expl

def stmt_13(df: pd.DataFrame):
    """13. There exists a hypertension patient older than 60 years."""
    exists = df[(df["diagnosis"] == "hypertension") & (df["age"] > 60)].any(axis=1).any()
    if exists:
        expl = "At least one hypertension patient is older than 60."
    else:
        expl = "No hypertension patient older than 60 found."
    return exists, expl

def stmt_14(df: pd.DataFrame):
    """14. There exists an asthma patient younger than 35 years."""
    exists = df[(df["diagnosis"] == "asthma") & (df["age"] < 35)].any(axis=1).any()
    if exists:
        expl = "At least one asthma patient is younger than 35."
    else:
        expl = "No asthma patient younger than 35 found."
    return exists, expl

def stmt_15(df: pd.DataFrame):
    """15. There exists an asthma patient with BMI below 25."""
    exists = df[(df["diagnosis"] == "asthma") & (df["bmi"] < 25)].any(axis=1).any()
    if exists:
        expl = "At least one asthma patient has BMI below 25."
    else:
        expl = "No asthma patient with BMI below 25 found."
    return exists, expl

def stmt_16(df: pd.DataFrame):
    """16. There exists a hypertension patient with BMI over 28."""
    exists = df[(df["diagnosis"] == "hypertension") & (df["bmi"] > 28)].any(axis=1).any()
    if exists:
        expl = "At least one hypertension patient has BMI over 28."
    else:
        expl = "No hypertension patient with BMI over 28 found."
    return exists, expl

def stmt_17(df: pd.DataFrame):
    """17. There exists a diabetes patient with cholesterol above 240 mg/dL."""
    exists = df[(df["diagnosis"] == "diabetes") & (df["cholesterol_mg_dl"] > 240)].any(axis=1).any()
    if exists:
        expl = "At least one diabetes patient has cholesterol above 240 mg/dL."
    else:
        expl = "No diabetes patient with cholesterol above 240 mg/dL found."
    return exists, expl

def stmt_18(df: pd.DataFrame):
    """18. There exists an asthma patient with cholesterol below 180 mg/dL."""
    exists = df[(df["diagnosis"] == "asthma") & (df["cholesterol_mg_dl"] < 180)].any(axis=1).any()
    if exists:
        expl = "At least one asthma patient has cholesterol below 180 mg/dL."
    else:
        expl = "No asthma patient with cholesterol below 180 mg/dL found."
    return exists, expl

def stmt_19(df: pd.DataFrame):
    """19. There exists a hypertension patient with systolic blood pressure over 150 mmHg."""
    exists = df[(df["diagnosis"] == "hypertension") & (df["bp_systolic"] > 150)].any(axis=1).any()
    if exists:
        expl = "At least one hypertension patient has systolic BP over 150 mmHg."
    else:
        expl = "No hypertension patient with systolic BP over 150 mmHg found."
    return exists, expl

def stmt_20(df: pd.DataFrame):
    """20. There exists a migraine patient with BMI over 30."""
    exists = df[(df["diagnosis"] == "migraine") & (df["bmi"] > 30)].any(axis=1).any()
    if exists:
        expl = "At least one migraine patient has BMI over 30."
    else:
        expl = "No migraine patient with BMI over 30 found."
    return exists, expl

def main():
    df = pd.read_csv("/content/drive/MyDrive/PhD2020/Year6/Spring2026/RA2026/July_Final_Setup_Results/GPT-3-Tables/table_51.csv")

    # Convert numeric columns safely
    numeric_cols = ["patient_id", "age", "bp_systolic", "bp_diastolic",
                    "cholesterol_mg_dl", "bmi"]
    for col in numeric_cols:
        if col in df.columns:
            df[col] = pd.to_numeric(df[col], errors='coerce')

    # Convert smoker column to boolean
    if "smoker" in df.columns:
        df["smoker"] = convert_smoker(df["smoker"])

    checks = [
        (1, stmt_1), (2, stmt_2), (3, stmt_3), (4, stmt_4), (5, stmt_5),
        (6, stmt_6), (7, stmt_7), (8, stmt_8), (9, stmt_9), (10, stmt_10),
        (11, stmt_11), (12, stmt_12), (13, stmt_13), (14, stmt_14),
        (15, stmt_15), (16, stmt_16), (17, stmt_17), (18, stmt_18),
        (19, stmt_19), (20, stmt_20)
    ]

    for num, func in checks:
        truth, explanation = func(df)
        print_result(num, func.__doc__.strip(), truth, explanation)

if __name__ == "__main__":
    main()