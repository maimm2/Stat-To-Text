import pandas as pd

def print_result(statement_no: int, description: str, truth: bool, explanation: str):
    status = "TRUE" if truth else "FALSE"
    print(f"\nStatement {statement_no}: {status}")
    print(f"  - {description}")
    print(f"  - Explanation: {explanation}")

def parse_diagnosis(df: pd.DataFrame):
    # Create a list of diagnoses for each patient
    df["diagnosis_list"] = df["diagnosis"].astype(str).str.lower().str.replace(r"\s+", "", regex=True)
    df["diagnosis_list"] = df["diagnosis_list"].str.split(r"[;,]")

def convert_smoker(df: pd.DataFrame):
    # Convert smoker column to boolean
    df["smoker"] = df["smoker"].astype(str).str.lower().isin(["yes", "y", "true", "1"])

def stmt_1(df: pd.DataFrame):
    """1. All migraine patients have cholesterol at least 172 mg/dl."""
    mig = df[df["diagnosis_list"].apply(lambda lst: "migraine" in lst)]
    condition = mig["cholesterol_mg_dl"] >= 172
    truth = condition.all()
    if truth:
        expl = f"All {len(mig)} migraine patients have cholesterol >= 172 mg/dl."
    else:
        viol = mig[~condition]
        expl = f"{len(viol)} migraine patients violate the rule (cholesterol: {', '.join(map(str, viol['cholesterol_mg_dl'].tolist()))})."
    return truth, expl

def stmt_2(df: pd.DataFrame):
    """2. There exists at least one asthma patient who does not smoke."""
    asthma = df[df["diagnosis_list"].apply(lambda lst: "asthma" in lst)]
    exists = (asthma["smoker"] == False).any()
    if exists:
        expl = "At least one non-smoking asthma patient exists."
    else:
        expl = "No non-smoking asthma patient found."
    return exists, expl

def stmt_3(df: pd.DataFrame):
    """3. All patients have BMI above 22."""
    condition = df["bmi"] > 22
    truth = condition.all()
    if truth:
        expl = f"All {len(df)} patients have BMI > 22."
    else:
        viol = df[~condition]
        expl = f"{len(viol)} patients have BMI <= 22 (values: {', '.join(map(str, viol['bmi'].tolist()))})."
    return truth, expl

def stmt_4(df: pd.DataFrame):
    """4. No patient has systolic blood pressure below 113."""
    condition = df["bp_systolic"] >= 113
    truth = condition.all()
    if truth:
        expl = f"All patients have systolic BP >= 113."
    else:
        viol = df[~condition]
        expl = f"{len(viol)} patients have systolic BP < 113 (values: {', '.join(map(str, viol['bp_systolic'].tolist()))})."
    return truth, expl

def stmt_5(df: pd.DataFrame):
    """5. All smokers have systolic BP at least 113."""
    smokers = df[df["smoker"]]
    condition = smokers["bp_systolic"] >= 113
    truth = condition.all()
    if truth:
        expl = f"All {len(smokers)} smokers have systolic BP >= 113."
    else:
        viol = smokers[~condition]
        expl = f"{len(viol)} smokers have systolic BP < 113 (values: {', '.join(map(str, viol['bp_systolic'].tolist()))})."
    return truth, expl

def stmt_6(df: pd.DataFrame):
    """6. Most patients have diastolic blood pressure 94 or lower."""
    count_le_94 = (df["bp_diastolic"] <= 94).sum()
    truth = count_le_94 > len(df) - count_le_94
    if truth:
        expl = f"{count_le_94} out of {len(df)} patients have diastolic BP <= 94."
    else:
        expl = f"Only {count_le_94} out of {len(df)} patients have diastolic BP <= 94."
    return truth, expl

def stmt_7(df: pd.DataFrame):
    """7. There exists a hypertension patient with diastolic BP of 96."""
    hy = df[df["diagnosis_list"].apply(lambda lst: "hypertension" in lst)]
    exists = (hy["bp_diastolic"] == 96).any()
    if exists:
        expl = "At least one hypertension patient has diastolic BP of 96."
    else:
        expl = "No hypertension patient with diastolic BP of 96 found."
    return exists, expl

def stmt_8(df: pd.DataFrame):
    """8. All patients with BMI over 30 have cholesterol greater than 170 mg/dl."""
    over30 = df[df["bmi"] > 30]
    condition = over30["cholesterol_mg_dl"] > 170
    truth = condition.all()
    if truth:
        expl = f"All {len(over30)} patients with BMI > 30 have cholesterol > 170 mg/dl."
    else:
        viol = over30[~condition]
        expl = f"{len(viol)} patients with BMI > 30 violate the rule (cholesterol: {', '.join(map(str, viol['cholesterol_mg_dl'].tolist()))})."
    return truth, expl

def stmt_9(df: pd.DataFrame):
    """9. There exists a diabetic patient who smokes."""
    diab = df[df["diagnosis_list"].apply(lambda lst: "diabetic" in lst)]
    exists = (diab["smoker"] == True).any()
    if exists:
        expl = "At least one diabetic patient is a smoker."
    else:
        expl = "No diabetic patient who smokes found."
    return exists, expl

def stmt_10(df: pd.DataFrame):
    """10. All arthritis patients have BMI 30 or higher."""
    arth = df[df["diagnosis_list"].apply(lambda lst: "arthritis" in lst)]
    condition = arth["bmi"] >= 30
    truth = condition.all()
    if truth:
        expl = f"All {len(arth)} arthritis patients have BMI >= 30."
    else:
        viol = arth[~condition]
        expl = f"{len(viol)} arthritis patients have BMI < 30 (values: {', '.join(map(str, viol['bmi'].tolist()))})."
    return truth, expl

def stmt_11(df: pd.DataFrame):
    """11. All asthma patients have systolic blood pressure below 150."""
    ast = df[df["diagnosis_list"].apply(lambda lst: "asthma" in lst)]
    condition = ast["bp_systolic"] < 150
    truth = condition.all()
    if truth:
        expl = f"All {len(ast)} asthma patients have systolic BP < 150."
    else:
        viol = ast[~condition]
        expl = f"{len(viol)} asthma patients have systolic BP >= 150 (values: {', '.join(map(str, viol['bp_systolic'].tolist()))})."
    return truth, expl

def stmt_12(df: pd.DataFrame):
    """12. There exists a migraine patient who does not smoke."""
    mig = df[df["diagnosis_list"].apply(lambda lst: "migraine" in lst)]
    exists = (mig["smoker"] == False).any()
    if exists:
        expl = "At least one non-smoking migraine patient exists."
    else:
        expl = "No non-smoking migraine patient found."
    return exists, expl

def stmt_13(df: pd.DataFrame):
    """13. All patients have cholesterol between 169 and 245 mg/dl."""
    condition = df["cholesterol_mg_dl"].between(169, 245, inclusive="both")
    truth = condition.all()
    if truth:
        expl = f"All {len(df)} patients have cholesterol between 169 and 245 mg/dl."
    else:
        viol = df[~condition]
        expl = f"{len(viol)} patients have cholesterol outside the range (values: {', '.join(map(str, viol['cholesterol_mg_dl'].tolist()))})."
    return truth, expl

def stmt_14(df: pd.DataFrame):
    """14. No patient has BMI below 22.3."""
    condition = df["bmi"] >= 22.3
    truth = condition.all()
    if truth:
        expl = f"All patients have BMI >= 22.3."
    else:
        viol = df[~condition]
        expl = f"{len(viol)} patients have BMI < 22.3 (values: {', '.join(map(str, viol['bmi'].tolist()))})."
    return truth, expl

def stmt_15(df: pd.DataFrame):
    """15. All smokers over 60 have systolic BP 145 or higher."""
    smokers_over_60 = df[(df["smoker"]) & (df["age"] > 60)]
    condition = smokers_over_60["bp_systolic"] >= 145
    truth = condition.all()
    if truth:
        expl = f"All {len(smokers_over_60)} smokers over 60 have systolic BP >= 145."
    else:
        viol = smokers_over_60[~condition]
        expl = f"{len(viol)} smokers over 60 have systolic BP < 145 (values: {', '.join(map(str, viol['bp_systolic'].tolist()))})."
    return truth, expl

def stmt_16(df: pd.DataFrame):
    """16. There exists a hypertension patient with cholesterol below 200."""
    hy = df[df["diagnosis_list"].apply(lambda lst: "hypertension" in lst)]
    exists = (hy["cholesterol_mg_dl"] < 200).any()
    if exists:
        expl = "At least one hypertension patient has cholesterol < 200."
    else:
        expl = "No hypertension patient with cholesterol < 200 found."
    return exists, expl

def stmt_17(df: pd.DataFrame):
    """17. The diabetic patient has cholesterol between 200 and 210 mg/dl."""
    diab = df[df["diagnosis_list"].apply(lambda lst: "diabetic" in lst)]
    condition = diab["cholesterol_mg_dl"].between(200, 210, inclusive="both")
    truth = condition.all()
    if truth:
        expl = f"All {len(diab)} diabetic patients have cholesterol between 200 and 210 mg/dl."
    else:
        viol = diab[~condition]
        expl = f"{len(viol)} diabetic patients have cholesterol outside the range (values: {', '.join(map(str, viol['cholesterol_mg_dl'].tolist()))})."
    return truth, expl

def stmt_18(df: pd.DataFrame):
    """18. All patients are aged between 24 and 72."""
    condition = df["age"].between(24, 72, inclusive="both")
    truth = condition.all()
    if truth:
        expl = f"All {len(df)} patients have age between 24 and 72."
    else:
        viol = df[~condition]
        expl = f"{len(viol)} patients have age outside the range (values: {', '.join(map(str, viol['age'].tolist()))})."
    return truth, expl

def stmt_19(df: pd.DataFrame):
    """19. There exists an asthma patient with diastolic blood pressure of 70."""
    ast = df[df["diagnosis_list"].apply(lambda lst: "asthma" in lst)]
    exists = (ast["bp_diastolic"] == 70).any()
    if exists:
        expl = "At least one asthma patient has diastolic BP of 70."
    else:
        expl = "No asthma patient with diastolic BP of 70 found."
    return exists, expl

def stmt_20(df: pd.DataFrame):
    """20. All arthritis patients have diastolic BP 91 or higher."""
    arth = df[df["diagnosis_list"].apply(lambda lst: "arthritis" in lst)]
    condition = arth["bp_diastolic"] >= 91
    truth = condition.all()
    if truth:
        expl = f"All {len(arth)} arthritis patients have diastolic BP >= 91."
    else:
        viol = arth[~condition]
        expl = f"{len(viol)} arthritis patients have diastolic BP < 91 (values: {', '.join(map(str, viol['bp_diastolic'].tolist()))})."
    return truth, expl

def main():
    df = pd.read_csv("/content/drive/MyDrive/PhD2020/Year6/Spring2026/RA2026/July_Final_Setup_Results/GPT-3-Tables/table_71.csv")

    # Convert numeric columns safely
    numeric_cols = ["age", "bp_systolic", "bp_diastolic", "cholesterol_mg_dl", "bmi", "patient_id"]
    for col in numeric_cols:
        if col in df.columns:
            df[col] = pd.to_numeric(df[col], errors="coerce")

    # Parse diagnosis and smoker
    parse_diagnosis(df)
    convert_smoker(df)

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