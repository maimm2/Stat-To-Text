import pandas as pd

def print_result(statement_no: int, description: str, truth: bool, explanation: str):
    status = "TRUE" if truth else "FALSE"
    print(f"\nStatement {statement_no}: {status}")
    print(f"  - {description}")
    print(f"  - Explanation: {explanation}")

def stmt_1(df: pd.DataFrame):
    """1. All patients with diagnosis arthritis have age between 39 and 62."""
    arth = df[df["diagnosis"] == "arthritis"]
    if arth.empty:
        return True, "No arthritis patients to check."
    cond = arth["age"].between(39, 62, inclusive="both")
    truth = cond.all()
    if truth:
        expl = f"All {len(arth)} arthritis patients are aged 39-62."
    else:
        viol = arth[~cond]
        expl = f"{len(viol)} arthritis patients violate the age range."
    return truth, expl

def stmt_2(df: pd.DataFrame):
    """2. There exists at least one patient with diagnosis asthma who is a smoker."""
    asthma_smoker = df[(df["diagnosis"] == "asthma") & (df["smoker_bool"])]
    truth = not asthma_smoker.empty
    if truth:
        expl = f"Found {len(asthma_smoker)} asthma smoker(s)."
    else:
        expl = "No asthma smoker found."
    return truth, expl

def stmt_3(df: pd.DataFrame):
    """3. Most patients have BMI less than 30."""
    bmi_lt_30 = df["bmi"] < 30
    truth = bmi_lt_30.mean() > 0.5
    if truth:
        expl = f"{bmi_lt_30.mean()*100:.1f}% of patients have BMI < 30."
    else:
        expl = f"Only {bmi_lt_30.mean()*100:.1f}% of patients have BMI < 30."
    return truth, expl

def stmt_4(df: pd.DataFrame):
    """4. No patient has cholesterol greater than 250 mg/dl."""
    over_250 = df["cholesterol_mg_dl"] > 250
    truth = not over_250.any()
    if truth:
        expl = "No cholesterol > 250 mg/dl."
    else:
        expl = f"{over_250.sum()} patient(s) have cholesterol > 250 mg/dl."
    return truth, expl

def stmt_5(df: pd.DataFrame):
    """5. All patients with diagnosis hypertension have systolic blood pressure greater than 140."""
    hypo = df[df["diagnosis"] == "hypertension"]
    if hypo.empty:
        return True, "No hypertension patients to check."
    cond = hypo["bp_systolic"] > 140
    truth = cond.all()
    if truth:
        expl = f"All {len(hypo)} hypertension patients have systolic BP > 140."
    else:
        viol = hypo[~cond]
        expl = f"{len(viol)} hypertension patient(s) have systolic BP <= 140."
    return truth, expl

def stmt_6(df: pd.DataFrame):
    """6. There exists at least one patient with BMI over 32.5."""
    over_32_5 = df["bmi"] > 32.5
    truth = over_32_5.any()
    if truth:
        expl = f"{over_32_5.sum()} patient(s) have BMI > 32.5."
    else:
        expl = "No patient has BMI > 32.5."
    return truth, expl

def stmt_7(df: pd.DataFrame):
    """7. If a patient is a smoker, then their BMI is greater than 21.5."""
    smokers = df[df["smoker_bool"]]
    if smokers.empty:
        return True, "No smokers to check."
    cond = smokers["bmi"] > 21.5
    truth = cond.all()
    if truth:
        expl = f"All {len(smokers)} smokers have BMI > 21.5."
    else:
        viol = smokers[~cond]
        expl = f"{len(viol)} smoker(s) have BMI <= 21.5."
    return truth, expl

def stmt_8(df: pd.DataFrame):
    """8. All patients with diagnosis migraine have diastolic blood pressure less than 90."""
    mig = df[df["diagnosis"] == "migraine"]
    if mig.empty:
        return True, "No migraine patients to check."
    cond = mig["bp_diastolic"] < 90
    truth = cond.all()
    if truth:
        expl = f"All {len(mig)} migraine patients have diastolic BP < 90."
    else:
        viol = mig[~cond]
        expl = f"{len(viol)} migraine patient(s) have diastolic BP >= 90."
    return truth, expl

def stmt_9(df: pd.DataFrame):
    """9. Most patients have diastolic blood pressure less than 90."""
    diast_lt_90 = df["bp_diastolic"] < 90
    truth = diast_lt_90.mean() > 0.5
    if truth:
        expl = f"{diast_lt_90.mean()*100:.1f}% of patients have diastolic BP < 90."
    else:
        expl = f"Only {diast_lt_90.mean()*100:.1f}% of patients have diastolic BP < 90."
    return truth, expl

def stmt_10(df: pd.DataFrame):
    """10. No patient has systolic blood pressure less than 110."""
    under_110 = df["bp_systolic"] < 110
    truth = not under_110.any()
    if truth:
        expl = "No systolic BP < 110."
    else:
        expl = f"{under_110.sum()} patient(s) have systolic BP < 110."
    return truth, expl

def stmt_11(df: pd.DataFrame):
    """11. All patients with diagnosis diabetes have age greater than 70."""
    diab = df[df["diagnosis"] == "diabetes"]
    if diab.empty:
        return True, "No diabetes patients to check."
    cond = diab["age"] > 70
    truth = cond.all()
    if truth:
        expl = f"All {len(diab)} diabetes patients are older than 70."
    else:
        viol = diab[~cond]
        expl = f"{len(viol)} diabetes patient(s) are 70 or younger."
    return truth, expl

def stmt_12(df: pd.DataFrame):
    """12. There exists at least one patient with cholesterol between 200 and 210 mg/dl."""
    between = df["cholesterol_mg_dl"].between(200, 210, inclusive="both")
    truth = between.any()
    if truth:
        expl = f"{between.sum()} patient(s) have cholesterol between 200-210 mg/dl."
    else:
        expl = "No patient has cholesterol between 200-210 mg/dl."
    return truth, expl

def stmt_13(df: pd.DataFrame):
    """13. No patient has BMI less than 20."""
    under_20 = df["bmi"] < 20
    truth = not under_20.any()
    if truth:
        expl = "No BMI < 20."
    else:
        expl = f"{under_20.sum()} patient(s) have BMI < 20."
    return truth, expl

def stmt_14(df: pd.DataFrame):
    """14. All patients with diagnosis arthritis have cholesterol less than 240 mg/dl."""
    arth = df[df["diagnosis"] == "arthritis"]
    if arth.empty:
        return True, "No arthritis patients to check."
    cond = arth["cholesterol_mg_dl"] < 240
    truth = cond.all()
    if truth:
        expl = f"All {len(arth)} arthritis patients have cholesterol < 240 mg/dl."
    else:
        viol = arth[~cond]
        expl = f"{len(viol)} arthritis patient(s) have cholesterol >= 240 mg/dl."
    return truth, expl

def stmt_15(df: pd.DataFrame):
    """15. All patients with diagnosis hypertension have cholesterol less than 210 mg/dl."""
    hypo = df[df["diagnosis"] == "hypertension"]
    if hypo.empty:
        return True, "No hypertension patients to check."
    cond = hypo["cholesterol_mg_dl"] < 210
    truth = cond.all()
    if truth:
        expl = f"All {len(hypo)} hypertension patients have cholesterol < 210 mg/dl."
    else:
        viol = hypo[~cond]
        expl = f"{len(viol)} hypertension patient(s) have cholesterol >= 210 mg/dl."
    return truth, expl

def stmt_16(df: pd.DataFrame):
    """16. All patients with diagnosis migraine have systolic blood pressure less than 155 mg/dl."""
    mig = df[df["diagnosis"] == "migraine"]
    if mig.empty:
        return True, "No migraine patients to check."
    cond = mig["bp_systolic"] < 155
    truth = cond.all()
    if truth:
        expl = f"All {len(mig)} migraine patients have systolic BP < 155."
    else:
        viol = mig[~cond]
        expl = f"{len(viol)} migraine patient(s) have systolic BP >= 155."
    return truth, expl

def stmt_17(df: pd.DataFrame):
    """17. All patients with diagnosis asthma have age greater than 39."""
    ast = df[df["diagnosis"] == "asthma"]
    if ast.empty:
        return True, "No asthma patients to check."
    cond = ast["age"] > 39
    truth = cond.all()
    if truth:
        expl = f"All {len(ast)} asthma patients are older than 39."
    else:
        viol = ast[~cond]
        expl = f"{len(viol)} asthma patient(s) are 39 or younger."
    return truth, expl

def stmt_18(df: pd.DataFrame):
    """18. All patients with diagnosis diabetes have BMI less than 32 mg/dl."""
    diab = df[df["diagnosis"] == "diabetes"]
    if diab.empty:
        return True, "No diabetes patients to check."
    cond = diab["bmi"] < 32
    truth = cond.all()
    if truth:
        expl = f"All {len(diab)} diabetes patients have BMI < 32."
    else:
        viol = diab[~cond]
        expl = f"{len(viol)} diabetes patient(s) have BMI >= 32."
    return truth, expl

def stmt_19(df: pd.DataFrame):
    """19. All patients with diagnosis hypertension have BMI less than 30."""
    hypo = df[df["diagnosis"] == "hypertension"]
    if hypo.empty:
        return True, "No hypertension patients to check."
    cond = hypo["bmi"] < 30
    truth = cond.all()
    if truth:
        expl = f"All {len(hypo)} hypertension patients have BMI < 30."
    else:
        viol = hypo[~cond]
        expl = f"{len(viol)} hypertension patient(s) have BMI >= 30."
    return truth, expl

def stmt_20(df: pd.DataFrame):
    """20. All patients with diagnosis migraine have cholesterol greater than 160 mg/dl."""
    mig = df[df["diagnosis"] == "migraine"]
    if mig.empty:
        return True, "No migraine patients to check."
    cond = mig["cholesterol_mg_dl"] > 160
    truth = cond.all()
    if truth:
        expl = f"All {len(mig)} migraine patients have cholesterol > 160 mg/dl."
    else:
        viol = mig[~cond]
        expl = f"{len(viol)} migraine patient(s) have cholesterol <= 160 mg/dl."
    return truth, expl

def main():
    path = "/content/drive/MyDrive/PhD2020/Year6/Spring2026/RA2026/July_Final_Setup_Results/GPT-3-Tables/table_81.csv"
    df = pd.read_csv(path)

    # Convert numeric columns
    numeric_cols = ["age", "bp_systolic", "bp_diastolic", "cholesterol_mg_dl", "bmi"]
    for col in numeric_cols:
        df[col] = pd.to_numeric(df[col], errors="coerce")

    # Normalize diagnosis to lowercase
    df["diagnosis"] = df["diagnosis"].astype(str).str.lower()

    # Convert smoker to boolean
    df["smoker_bool"] = df["smoker"].astype(str).str.lower().isin(["yes", "y", "true", "1"])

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