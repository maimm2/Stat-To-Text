import pandas as pd

def print_result(statement_no: int, description: str, truth: bool, explanation: str):
    status = "TRUE" if truth else "FALSE"
    print(f"\nStatement {statement_no}: {status}")
    print(f"  - {description}")
    print(f"  - Explanation: {explanation}")

def stmt_1(df: pd.DataFrame):
    """1. All patients with diagnosis asthma have age between 28 and 46."""
    asthma = df[df["diagnosis"].str.lower() == "asthma"]
    condition = asthma["age"].between(28, 46, inclusive="both")
    truth = condition.all()
    if truth:
        expl = f"All {len(asthma)} asthma patients are aged 28-46."
    else:
        viol = asthma[~condition]
        expl = f"{len(viol)} asthma patients violate the rule (ages: {', '.join(map(str, viol['age'].tolist()))})."
    return truth, expl

def stmt_2(df: pd.DataFrame):
    """2. There exists at least one patient with diagnosis hypertension whose systolic blood pressure is below 120."""
    hy = df[(df["diagnosis"].str.lower() == "hypertension") & (df["bp_systolic"] < 120)]
    truth = not hy.empty
    if truth:
        expl = f"Found {len(hy)} hypertension patients with systolic BP < 120."
    else:
        expl = "No hypertension patient has systolic BP < 120."
    return truth, expl

def stmt_3(df: pd.DataFrame):
    """3. Most patients with diagnosis arthritis have BMI greater than 30."""
    arth = df[df["diagnosis"].str.lower() == "arthritis"]
    if arth.empty:
        truth = True
        expl = "No arthritis patients to evaluate; vacuously true."
    else:
        prop = (arth["bmi"] > 30).mean()
        truth = prop > 0.5
        expl = f"{prop*100:.1f}% of arthritis patients have BMI > 30."
    return truth, expl

def stmt_4(df: pd.DataFrame):
    """4. No patient with diagnosis migraine has cholesterol less than 200 mg/dl."""
    mig = df[df["diagnosis"].str.lower() == "migraine"]
    if mig.empty:
        truth = True
        expl = "No migraine patients to evaluate; vacuously true."
    else:
        viol = mig[mig["cholesterol_mg_dl"] < 200]
        truth = viol.empty
        if truth:
            expl = "No migraine patient has cholesterol < 200."
        else:
            expl = f"{len(viol)} migraine patients have cholesterol < 200."
    return truth, expl

def stmt_5(df: pd.DataFrame):
    """5. If a patient is a smoker, then their BMI is less than 34."""
    smokers = df[df["smoker"].str.lower() == "yes"]
    if smokers.empty:
        truth = True
        expl = "No smokers to evaluate; vacuously true."
    else:
        condition = smokers["bmi"] < 34
        truth = condition.all()
        if truth:
            expl = f"All {len(smokers)} smokers have BMI < 34."
        else:
            viol = smokers[~condition]
            expl = f"{len(viol)} smokers violate the rule (BMI: {', '.join(map(str, viol['bmi'].tolist()))})."
    return truth, expl

def stmt_6(df: pd.DataFrame):
    """6. All patients with age over 70 have systolic BP less than 140."""
    over70 = df[df["age"] > 70]
    if over70.empty:
        truth = True
        expl = "No patients over 70; vacuously true."
    else:
        condition = over70["bp_systolic"] < 140
        truth = condition.all()
        if truth:
            expl = f"All {len(over70)} patients over 70 have systolic BP < 140."
        else:
            viol = over70[~condition]
            expl = f"{len(viol)} patients over 70 violate the rule (systolic BP: {', '.join(map(str, viol['bp_systolic'].tolist()))})."
    return truth, expl

def stmt_7(df: pd.DataFrame):
    """7. There exists at least one patient with BMI less than 25."""
    bmi_lt25 = df[df["bmi"] < 25]
    truth = not bmi_lt25.empty
    if truth:
        expl = f"Found {len(bmi_lt25)} patients with BMI < 25."
    else:
        expl = "No patient has BMI < 25."
    return truth, expl

def stmt_8(df: pd.DataFrame):
    """8. Most patients with diagnosis diabetes have systolic BP greater than 140."""
    diab = df[df["diagnosis"].str.lower() == "diabetes"]
    if diab.empty:
        truth = True
        expl = "No diabetes patients to evaluate; vacuously true."
    else:
        prop = (diab["bp_systolic"] > 140).mean()
        truth = prop > 0.5
        expl = f"{prop*100:.1f}% of diabetes patients have systolic BP > 140."
    return truth, expl

def stmt_9(df: pd.DataFrame):
    """9. All patients with diagnosis arthritis have diastolic BP less than 95."""
    arth = df[df["diagnosis"].str.lower() == "arthritis"]
    if arth.empty:
        truth = True
        expl = "No arthritis patients to evaluate; vacuously true."
    else:
        condition = arth["bp_diastolic"] < 95
        truth = condition.all()
        if truth:
            expl = f"All {len(arth)} arthritis patients have diastolic BP < 95."
        else:
            viol = arth[~condition]
            expl = f"{len(viol)} arthritis patients violate the rule (diastolic BP: {', '.join(map(str, viol['bp_diastolic'].tolist()))})."
    return truth, expl

def stmt_10(df: pd.DataFrame):
    """10. If a patient has BMI over 33, then their age is less than 60."""
    high_bmi = df[df["bmi"] > 33]
    if high_bmi.empty:
        truth = True
        expl = "No patients with BMI > 33; vacuously true."
    else:
        condition = high_bmi["age"] < 60
        truth = condition.all()
        if truth:
            expl = f"All {len(high_bmi)} patients with BMI > 33 have age < 60."
        else:
            viol = high_bmi[~condition]
            expl = f"{len(viol)} patients with BMI > 33 violate the rule (age: {', '.join(map(str, viol['age'].tolist()))})."
    return truth, expl

def stmt_11(df: pd.DataFrame):
    """11. All patients with diagnosis migraine are older than 50."""
    mig = df[df["diagnosis"].str.lower() == "migraine"]
    if mig.empty:
        truth = True
        expl = "No migraine patients to evaluate; vacuously true."
    else:
        condition = mig["age"] > 50
        truth = condition.all()
        if truth:
            expl = f"All {len(mig)} migraine patients are older than 50."
        else:
            viol = mig[~condition]
            expl = f"{len(viol)} migraine patients violate the rule (age: {', '.join(map(str, viol['age'].tolist()))})."
    return truth, expl

def stmt_12(df: pd.DataFrame):
    """12. There exists at least one patient with systolic BP between 120 and 130."""
    between = df[(df["bp_systolic"] >= 120) & (df["bp_systolic"] <= 130)]
    truth = not between.empty
    if truth:
        expl = f"Found {len(between)} patients with systolic BP between 120 and 130."
    else:
        expl = "No patient has systolic BP between 120 and 130."
    return truth, expl

def stmt_13(df: pd.DataFrame):
    """13. No patient with cholesterol over 240 is a smoker."""
    high_chol = df[df["cholesterol_mg_dl"] > 240]
    if high_chol.empty:
        truth = True
        expl = "No patients with cholesterol > 240; vacuously true."
    else:
        viol = high_chol[high_chol["smoker"].str.lower() == "yes"]
        truth = viol.empty
        if truth:
            expl = "No patient with cholesterol > 240 is a smoker."
        else:
            expl = f"{len(viol)} patients with cholesterol > 240 are smokers."
    return truth, expl

def stmt_14(df: pd.DataFrame):
    """14. If a patient has age between 25 and 35, then their BMI is at least 26."""
    age_range = df[(df["age"] >= 25) & (df["age"] <= 35)]
    if age_range.empty:
        truth = True
        expl = "No patients with age 25-35; vacuously true."
    else:
        condition = age_range["bmi"] >= 26
        truth = condition.all()
        if truth:
            expl = f"All {len(age_range)} patients aged 25-35 have BMI >= 26."
        else:
            viol = age_range[~condition]
            expl = f"{len(viol)} patients aged 25-35 violate the rule (BMI: {', '.join(map(str, viol['bmi'].tolist()))})."
    return truth, expl

def stmt_15(df: pd.DataFrame):
    """15. All patients with diagnosis diabetes have cholesterol less than 240."""
    diab = df[df["diagnosis"].str.lower() == "diabetes"]
    if diab.empty:
        truth = True
        expl = "No diabetes patients to evaluate; vacuously true."
    else:
        condition = diab["cholesterol_mg_dl"] < 240
        truth = condition.all()
        if truth:
            expl = f"All {len(diab)} diabetes patients have cholesterol < 240."
        else:
            viol = diab[~condition]
            expl = f"{len(viol)} diabetes patients violate the rule (cholesterol: {', '.join(map(str, viol['cholesterol_mg_dl'].tolist()))})."
    return truth, expl

def stmt_16(df: pd.DataFrame):
    """16. There exists at least one patient with diastolic BP above 90."""
    high_diast = df[df["bp_diastolic"] > 90]
    truth = not high_diast.empty
    if truth:
        expl = f"Found {len(high_diast)} patients with diastolic BP > 90."
    else:
        expl = "No patient has diastolic BP > 90."
    return truth, expl

def stmt_17(df: pd.DataFrame):
    """17. Most patients with diagnosis arthritis have a smoker status of no."""
    arth = df[df["diagnosis"].str.lower() == "arthritis"]
    if arth.empty:
        truth = True
        expl = "No arthritis patients to evaluate; vacuously true."
    else:
        prop_no = (arth["smoker"].str.lower() == "no").mean()
        truth = prop_no > 0.5
        expl = f"{prop_no*100:.1f}% of arthritis patients have smoker status 'no'."
    return truth, expl

def stmt_18(df: pd.DataFrame):
    """18. If a patient has diagnosis diabetes, then their age is less than 70."""
    diab = df[df["diagnosis"].str.lower() == "diabetes"]
    if diab.empty:
        truth = True
        expl = "No diabetes patients to evaluate; vacuously true."
    else:
        condition = diab["age"] < 70
        truth = condition.all()
        if truth:
            expl = f"All {len(diab)} diabetes patients have age < 70."
        else:
            viol = diab[~condition]
            expl = f"{len(viol)} diabetes patients violate the rule (age: {', '.join(map(str, viol['age'].tolist()))})."
    return truth, expl

def stmt_19(df: pd.DataFrame):
    """19. There exists at least one patient with BMI over 34."""
    bmi_gt34 = df[df["bmi"] > 34]
    truth = not bmi_gt34.empty
    if truth:
        expl = f"Found {len(bmi_gt34)} patients with BMI > 34."
    else:
        expl = "No patient has BMI > 34."
    return truth, expl

def stmt_20(df: pd.DataFrame):
    """20. All patients with diagnosis hypertension have cholesterol greater than 200."""
    hy = df[df["diagnosis"].str.lower() == "hypertension"]
    if hy.empty:
        truth = True
        expl = "No hypertension patients to evaluate; vacuously true."
    else:
        condition = hy["cholesterol_mg_dl"] > 200
        truth = condition.all()
        if truth:
            expl = f"All {len(hy)} hypertension patients have cholesterol > 200."
        else:
            viol = hy[~condition]
            expl = f"{len(viol)} hypertension patients violate the rule (cholesterol: {', '.join(map(str, viol['cholesterol_mg_dl'].tolist()))})."
    return truth, expl

def main():
    df = pd.read_csv("/content/drive/MyDrive/PhD2020/Year6/Spring2026/RA2026/July_Final_Setup_Results/GPT-3-Tables/table_1.csv")

    # Convert numeric columns safely
    for col in ["age", "bp_systolic", "bp_diastolic", "cholesterol_mg_dl", "bmi"]:
        df[col] = pd.to_numeric(df[col], errors="coerce")

    # Normalize smoker column to lowercase
    df["smoker"] = df["smoker"].astype(str).str.lower()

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