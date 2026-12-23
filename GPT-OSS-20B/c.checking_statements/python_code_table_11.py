import pandas as pd

def print_result(statement_no: int, description: str, truth: bool, explanation: str):
    status = "TRUE" if truth else "FALSE"
    print(f"\nStatement {statement_no}: {status}")
    print(f"  - {description}")
    print(f"  - Explanation: {explanation}")

def stmt_1(df: pd.DataFrame):
    """1. All hypertension patients have systolic blood pressure below 143."""
    hy = df[df["diagnosis"] == "hypertension"]
    if hy.empty:
        return True, "No hypertension patients to evaluate."
    cond = hy["bp_systolic"] < 143
    truth = cond.all()
    if truth:
        expl = f"All {len(hy)} hypertension patients have systolic BP < 143."
    else:
        viol = hy[~cond]
        expl = f"{len(viol)} hypertension patients violate the rule (systolic BP: {', '.join(map(str, viol['bp_systolic'].tolist()))})."
    return truth, expl

def stmt_2(df: pd.DataFrame):
    """2. All asthma patients have diastolic blood pressure above 80."""
    ast = df[df["diagnosis"] == "asthma"]
    if ast.empty:
        return True, "No asthma patients to evaluate."
    cond = ast["bp_diastolic"] > 80
    truth = cond.all()
    if truth:
        expl = f"All {len(ast)} asthma patients have diastolic BP > 80."
    else:
        viol = ast[~cond]
        expl = f"{len(viol)} asthma patients violate the rule (diastolic BP: {', '.join(map(str, viol['bp_diastolic'].tolist()))})."
    return truth, expl

def stmt_3(df: pd.DataFrame):
    """3. All arthritis patients have cholesterol above 200."""
    ar = df[df["diagnosis"] == "arthritis"]
    if ar.empty:
        return True, "No arthritis patients to evaluate."
    cond = ar["cholesterol_mg_dl"] > 200
    truth = cond.all()
    if truth:
        expl = f"All {len(ar)} arthritis patients have cholesterol > 200."
    else:
        viol = ar[~cond]
        expl = f"{len(viol)} arthritis patients violate the rule (cholesterol: {', '.join(map(str, viol['cholesterol_mg_dl'].tolist()))})."
    return truth, expl

def stmt_4(df: pd.DataFrame):
    """4. All migraine patients are younger than 65."""
    mg = df[df["diagnosis"] == "migraine"]
    if mg.empty:
        return True, "No migraine patients to evaluate."
    cond = mg["age"] < 65
    truth = cond.all()
    if truth:
        expl = f"All {len(mg)} migraine patients are younger than 65."
    else:
        viol = mg[~cond]
        expl = f"{len(viol)} migraine patients violate the rule (ages: {', '.join(map(str, viol['age'].tolist()))})."
    return truth, expl

def stmt_5(df: pd.DataFrame):
    """5. The sole diabetes patient is under 40 years old."""
    di = df[df["diagnosis"] == "diabetes"]
    count = len(di)
    if count == 0:
        return True, "No diabetes patient present."
    if count > 1:
        return False, f"More than one diabetes patient found ({count})."
    age = di.iloc[0]["age"]
    truth = age < 40
    if truth:
        expl = f"Diabetes patient is {age} years old, which is under 40."
    else:
        expl = f"Diabetes patient is {age} years old, which is not under 40."
    return truth, expl

def stmt_6(df: pd.DataFrame):
    """6. All patients with BMI over 33 have either hypertension or asthma."""
    high_bmi = df[df["bmi"] > 33]
    if high_bmi.empty:
        return True, "No patients with BMI > 33."
    cond = high_bmi["diagnosis"].isin(["hypertension", "asthma"])
    truth = cond.all()
    if truth:
        expl = f"All {len(high_bmi)} patients with BMI > 33 have diagnosis hypertension or asthma."
    else:
        viol = high_bmi[~cond]
        expl = f"{len(viol)} patients with BMI > 33 violate the rule (diagnoses: {', '.join(viol['diagnosis'].tolist())})."
    return truth, expl

def stmt_7(df: pd.DataFrame):
    """7. All patients older than 60 have BMI between 22 and 35."""
    old = df[df["age"] > 60]
    if old.empty:
        return True, "No patients older than 60."
    cond = old["bmi"].between(22, 35, inclusive="both")
    truth = cond.all()
    if truth:
        expl = f"All {len(old)} patients older than 60 have BMI between 22 and 35."
    else:
        viol = old[~cond]
        expl = f"{len(viol)} patients older than 60 violate the rule (BMI: {', '.join(map(str, viol['bmi'].tolist()))})."
    return truth, expl

def stmt_8(df: pd.DataFrame):
    """8. All hypertension patients have diastolic blood pressure below 100."""
    hy = df[df["diagnosis"] == "hypertension"]
    if hy.empty:
        return True, "No hypertension patients to evaluate."
    cond = hy["bp_diastolic"] < 100
    truth = cond.all()
    if truth:
        expl = f"All {len(hy)} hypertension patients have diastolic BP < 100."
    else:
        viol = hy[~cond]
        expl = f"{len(viol)} hypertension patients violate the rule (diastolic BP: {', '.join(map(str, viol['bp_diastolic'].tolist()))})."
    return truth, expl

def stmt_9(df: pd.DataFrame):
    """9. All hypertension patients are aged between 27 and 65."""
    hy = df[df["diagnosis"] == "hypertension"]
    if hy.empty:
        return True, "No hypertension patients to evaluate."
    cond = hy["age"].between(27, 65, inclusive="both")
    truth = cond.all()
    if truth:
        expl = f"All {len(hy)} hypertension patients are aged 27-65."
    else:
        viol = hy[~cond]
        expl = f"{len(viol)} hypertension patients violate the rule (ages: {', '.join(map(str, viol['age'].tolist()))})."
    return truth, expl

def stmt_10(df: pd.DataFrame):
    """10. All asthma patients are aged between 27 and 63."""
    ast = df[df["diagnosis"] == "asthma"]
    if ast.empty:
        return True, "No asthma patients to evaluate."
    cond = ast["age"].between(27, 63, inclusive="both")
    truth = cond.all()
    if truth:
        expl = f"All {len(ast)} asthma patients are aged 27-63."
    else:
        viol = ast[~cond]
        expl = f"{len(viol)} asthma patients violate the rule (ages: {', '.join(map(str, viol['age'].tolist()))})."
    return truth, expl

def stmt_11(df: pd.DataFrame):
    """11. All asthma patients have cholesterol between 218 and 237."""
    ast = df[df["diagnosis"] == "asthma"]
    if ast.empty:
        return True, "No asthma patients to evaluate."
    cond = ast["cholesterol_mg_dl"].between(218, 237, inclusive="both")
    truth = cond.all()
    if truth:
        expl = f"All {len(ast)} asthma patients have cholesterol 218-237."
    else:
        viol = ast[~cond]
        expl = f"{len(viol)} asthma patients violate the rule (cholesterol: {', '.join(map(str, viol['cholesterol_mg_dl'].tolist()))})."
    return truth, expl

def stmt_12(df: pd.DataFrame):
    """12. All asthma patients have BMI between 23.4 and 33.1."""
    ast = df[df["diagnosis"] == "asthma"]
    if ast.empty:
        return True, "No asthma patients to evaluate."
    cond = ast["bmi"].between(23.4, 33.1, inclusive="both")
    truth = cond.all()
    if truth:
        expl = f"All {len(ast)} asthma patients have BMI 23.4-33.1."
    else:
        viol = ast[~cond]
        expl = f"{len(viol)} asthma patients violate the rule (BMI: {', '.join(map(str, viol['bmi'].tolist()))})."
    return truth, expl

def stmt_13(df: pd.DataFrame):
    """13. All arthritis patients are aged between 35 and 44."""
    ar = df[df["diagnosis"] == "arthritis"]
    if ar.empty:
        return True, "No arthritis patients to evaluate."
    cond = ar["age"].between(35, 44, inclusive="both")
    truth = cond.all()
    if truth:
        expl = f"All {len(ar)} arthritis patients are aged 35-44."
    else:
        viol = ar[~cond]
        expl = f"{len(viol)} arthritis patients violate the rule (ages: {', '.join(map(str, viol['age'].tolist()))})."
    return truth, expl

def stmt_14(df: pd.DataFrame):
    """14. All arthritis patients have cholesterol between 215 and 224."""
    ar = df[df["diagnosis"] == "arthritis"]
    if ar.empty:
        return True, "No arthritis patients to evaluate."
    cond = ar["cholesterol_mg_dl"].between(215, 224, inclusive="both")
    truth = cond.all()
    if truth:
        expl = f"All {len(ar)} arthritis patients have cholesterol 215-224."
    else:
        viol = ar[~cond]
        expl = f"{len(viol)} arthritis patients violate the rule (cholesterol: {', '.join(map(str, viol['cholesterol_mg_dl'].tolist()))})."
    return truth, expl

def stmt_15(df: pd.DataFrame):
    """15. All migraine patients are non-smokers."""
    mg = df[df["diagnosis"] == "migraine"]
    if mg.empty:
        return True, "No migraine patients to evaluate."
    cond = mg["smoker"] == False
    truth = cond.all()
    if truth:
        expl = f"All {len(mg)} migraine patients are non-smokers."
    else:
        viol = mg[~cond]
        expl = f"{len(viol)} migraine patients violate the rule (smoker status: {', '.join(map(str, viol['smoker'].tolist()))})."
    return truth, expl

def stmt_16(df: pd.DataFrame):
    """16. There exists at least one patient with diagnosis hypertension who is a smoker."""
    hy_smoker = df[(df["diagnosis"] == "hypertension") & (df["smoker"] == True)]
    truth = not hy_smoker.empty
    if truth:
        expl = f"Found {len(hy_smoker)} hypertension smoker(s)."
    else:
        expl = "No hypertension patient is a smoker."
    return truth, expl

def stmt_17(df: pd.DataFrame):
    """17. No patient with diagnosis arthritis has a systolic blood pressure above 155."""
    ar = df[df["diagnosis"] == "arthritis"]
    if ar.empty:
        return True, "No arthritis patients to evaluate."
    cond = ar["bp_systolic"] <= 155
    truth = cond.all()
    if truth:
        expl = f"All {len(ar)} arthritis patients have systolic BP <= 155."
    else:
        viol = ar[~cond]
        expl = f"{len(viol)} arthritis patients violate the rule (systolic BP: {', '.join(map(str, viol['bp_systolic'].tolist()))})."
    return truth, expl

def stmt_18(df: pd.DataFrame):
    """18. If a patient has a BMI greater than 30, then their cholesterol is at least 180."""
    high_bmi = df[df["bmi"] > 30]
    if high_bmi.empty:
        return True, "No patients with BMI > 30."
    cond = high_bmi["cholesterol_mg_dl"] >= 180
    truth = cond.all()
    if truth:
        expl = f"All {len(high_bmi)} patients with BMI > 30 have cholesterol >= 180."
    else:
        viol = high_bmi[~cond]
        expl = f"{len(viol)} patients with BMI > 30 violate the rule (cholesterol: {', '.join(map(str, viol['cholesterol_mg_dl'].tolist()))})."
    return truth, expl

def stmt_19(df: pd.DataFrame):
    """19. Most patients with diagnosis hypertension have a BMI above 26."""
    hy = df[df["diagnosis"] == "hypertension"]
    if hy.empty:
        return True, "No hypertension patients to evaluate."
    total = len(hy)
    above_26 = hy[hy["bmi"] > 26]
    count_above = len(above_26)
    truth = count_above > total / 2
    if truth:
        expl = f"{count_above}/{total} hypertension patients have BMI > 26 (majority)."
    else:
        expl = f"{count_above}/{total} hypertension patients have BMI > 26 (not a majority)."
    return truth, expl

def stmt_20(df: pd.DataFrame):
    """20. If a patient is a smoker, then their BMI is at least 20.7."""
    smokers = df[df["smoker"] == True]
    if smokers.empty:
        return True, "No smokers to evaluate."
    cond = smokers["bmi"] >= 20.7
    truth = cond.all()
    if truth:
        expl = f"All {len(smokers)} smokers have BMI >= 20.7."
    else:
        viol = smokers[~cond]
        expl = f"{len(viol)} smokers violate the rule (BMI: {', '.join(map(str, viol['bmi'].tolist()))})."
    return truth, expl

def main():
    df = pd.read_csv("/content/drive/MyDrive/PhD2020/Year6/Spring2026/RA2026/July_Final_Setup_Results/GPT-3-Tables/table_11.csv")

    # Convert numeric columns safely
    for col in df.columns:
        if col not in ["patient_id", "diagnosis", "smoker"]:
            df[col] = pd.to_numeric(df[col], errors="coerce")

    # Convert smoker to boolean
    if df["smoker"].dtype == object:
        df["smoker"] = df["smoker"].str.lower().isin(["yes", "y", "true", "1"])
    elif df["smoker"].dtype in [int, float]:
        df["smoker"] = df["smoker"].astype(bool)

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