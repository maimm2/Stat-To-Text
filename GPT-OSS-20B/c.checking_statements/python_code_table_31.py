import pandas as pd

def print_result(statement_no: int, description: str, truth: bool, explanation: str):
    status = "TRUE" if truth else "FALSE"
    print(f"\nStatement {statement_no}: {status}")
    print(f"  - {description}")
    print(f"  - Explanation: {explanation}")

def stmt_1(df: pd.DataFrame):
    """1. All patients with diagnosis asthma have BMI between 20 and 31."""
    asthma = df[df["diagnosis"] == "asthma"]
    condition = asthma["bmi"].between(20, 31, inclusive="both")
    truth = condition.all()
    if truth:
        expl = f"All {len(asthma)} asthma patients have BMI in [20,31]."
    else:
        viol = asthma[~condition]
        expl = f"{len(viol)} asthma patients violate the rule (BMI: {', '.join(map(str, viol['bmi'].tolist()))})."
    return truth, expl

def stmt_2(df: pd.DataFrame):
    """2. All patients with diagnosis arthritis have cholesterol greater than 200."""
    arth = df[df["diagnosis"] == "arthritis"]
    condition = arth["cholesterol_mg_dl"] > 200
    truth = condition.all()
    if truth:
        expl = f"All {len(arth)} arthritis patients have cholesterol > 200."
    else:
        viol = arth[~condition]
        expl = f"{len(viol)} arthritis patients violate the rule (cholesterol: {', '.join(map(str, viol['cholesterol_mg_dl'].tolist()))})."
    return truth, expl

def stmt_3(df: pd.DataFrame):
    """3. All patients with diagnosis diabetes have age less than 40."""
    diab = df[df["diagnosis"] == "diabetes"]
    condition = diab["age"] < 40
    truth = condition.all()
    if truth:
        expl = f"All {len(diab)} diabetes patients are younger than 40."
    else:
        viol = diab[~condition]
        expl = f"{len(viol)} diabetes patients violate the rule (age: {', '.join(map(str, viol['age'].tolist()))})."
    return truth, expl

def stmt_4(df: pd.DataFrame):
    """4. All patients with diagnosis hypertension have systolic blood pressure greater than 140."""
    hyp = df[df["diagnosis"] == "hypertension"]
    condition = hyp["bp_systolic"] > 140
    truth = condition.all()
    if truth:
        expl = f"All {len(hyp)} hypertension patients have systolic BP > 140."
    else:
        viol = hyp[~condition]
        expl = f"{len(viol)} hypertension patients violate the rule (systolic BP: {', '.join(map(str, viol['bp_systolic'].tolist()))})."
    return truth, expl

def stmt_5(df: pd.DataFrame):
    """5. All patients with diagnosis migraine have diastolic blood pressure greater than 70."""
    mig = df[df["diagnosis"] == "migraine"]
    condition = mig["bp_diastolic"] > 70
    truth = condition.all()
    if truth:
        expl = f"All {len(mig)} migraine patients have diastolic BP > 70."
    else:
        viol = mig[~condition]
        expl = f"{len(viol)} migraine patients violate the rule (diastolic BP: {', '.join(map(str, viol['bp_diastolic'].tolist()))})."
    return truth, expl

def stmt_6(df: pd.DataFrame):
    """6. All smokers have BMI greater than 20."""
    smokers = df[df["smoker"] == True]
    condition = smokers["bmi"] > 20
    truth = condition.all()
    if truth:
        expl = f"All {len(smokers)} smokers have BMI > 20."
    else:
        viol = smokers[~condition]
        expl = f"{len(viol)} smokers violate the rule (BMI: {', '.join(map(str, viol['bmi'].tolist()))})."
    return truth, expl

def stmt_7(df: pd.DataFrame):
    """7. All non-smokers have cholesterol less than 210."""
    nonsmokers = df[df["smoker"] == False]
    condition = nonsmokers["cholesterol_mg_dl"] < 210
    truth = condition.all()
    if truth:
        expl = f"All {len(nonsmokers)} non-smokers have cholesterol < 210."
    else:
        viol = nonsmokers[~condition]
        expl = f"{len(viol)} non-smokers violate the rule (cholesterol: {', '.join(map(str, viol['cholesterol_mg_dl'].tolist()))})."
    return truth, expl

def stmt_8(df: pd.DataFrame):
    """8. Most patients have BMI between 20 and 30."""
    condition = df["bmi"].between(20, 30, inclusive="both")
    proportion = condition.mean()
    truth = proportion > 0.5
    if truth:
        expl = f"{proportion*100:.1f}% of patients have BMI in [20,30]."
    else:
        expl = f"Only {proportion*100:.1f}% of patients have BMI in [20,30], which is not a majority."
    return truth, expl

def stmt_9(df: pd.DataFrame):
    """9. There exists at least one patient with diagnosis asthma who is a non-smoker."""
    asthma_non = df[(df["diagnosis"] == "asthma") & (df["smoker"] == False)]
    truth = not asthma_non.empty
    if truth:
        expl = f"Found {len(asthma_non)} asthma non-smoker(s)."
    else:
        expl = "No asthma patient is a non-smoker."
    return truth, expl

def stmt_10(df: pd.DataFrame):
    """10. There exists at least one patient with diagnosis hypertension who has cholesterol less than 200."""
    hyp_low_chol = df[(df["diagnosis"] == "hypertension") & (df["cholesterol_mg_dl"] < 200)]
    truth = not hyp_low_chol.empty
    if truth:
        expl = f"Found {len(hyp_low_chol)} hypertension patient(s) with cholesterol < 200."
    else:
        expl = "No hypertension patient has cholesterol < 200."
    return truth, expl

def stmt_11(df: pd.DataFrame):
    """11. No patient with diagnosis arthritis has BMI greater than 27."""
    arth = df[df["diagnosis"] == "arthritis"]
    condition = arth["bmi"] <= 27
    truth = condition.all()
    if truth:
        expl = f"All {len(arth)} arthritis patients have BMI <= 27."
    else:
        viol = arth[~condition]
        expl = f"{len(viol)} arthritis patients violate the rule (BMI: {', '.join(map(str, viol['bmi'].tolist()))})."
    return truth, expl

def stmt_12(df: pd.DataFrame):
    """12. If a patient has diagnosis diabetes, then their cholesterol is greater than 190."""
    diab = df[df["diagnosis"] == "diabetes"]
    condition = diab["cholesterol_mg_dl"] > 190
    truth = condition.all()
    if truth:
        expl = f"All {len(diab)} diabetes patients have cholesterol > 190."
    else:
        viol = diab[~condition]
        expl = f"{len(viol)} diabetes patients violate the rule (cholesterol: {', '.join(map(str, viol['cholesterol_mg_dl'].tolist()))})."
    return truth, expl

def stmt_13(df: pd.DataFrame):
    """13. If a patient is older than 60, then their cholesterol is greater than 170."""
    older = df[df["age"] > 60]
    condition = older["cholesterol_mg_dl"] > 170
    truth = condition.all()
    if truth:
        expl = f"All {len(older)} patients older than 60 have cholesterol > 170."
    else:
        viol = older[~condition]
        expl = f"{len(viol)} older patients violate the rule (cholesterol: {', '.join(map(str, viol['cholesterol_mg_dl'].tolist()))})."
    return truth, expl

def stmt_14(df: pd.DataFrame):
    """14. If a patient is a smoker, then their systolic blood pressure is at least 115."""
    smokers = df[df["smoker"] == True]
    condition = smokers["bp_systolic"] >= 115
    truth = condition.all()
    if truth:
        expl = f"All {len(smokers)} smokers have systolic BP >= 115."
    else:
        viol = smokers[~condition]
        expl = f"{len(viol)} smokers violate the rule (systolic BP: {', '.join(map(str, viol['bp_systolic'].tolist()))})."
    return truth, expl

def stmt_15(df: pd.DataFrame):
    """15. If a patient has BMI greater than 30, then their age is less than 70."""
    high_bmi = df[df["bmi"] > 30]
    condition = high_bmi["age"] < 70
    truth = condition.all()
    if truth:
        expl = f"All {len(high_bmi)} patients with BMI > 30 are younger than 70."
    else:
        viol = high_bmi[~condition]
        expl = f"{len(viol)} patients with BMI > 30 violate the rule (age: {', '.join(map(str, viol['age'].tolist()))})."
    return truth, expl

def stmt_16(df: pd.DataFrame):
    """16. There exists at least one patient with diagnosis migraine who has a systolic blood pressure of 149."""
    mig_149 = df[(df["diagnosis"] == "migraine") & (df["bp_systolic"] == 149)]
    truth = not mig_149.empty
    if truth:
        expl = f"Found {len(mig_149)} migraine patient(s) with systolic BP 149."
    else:
        expl = "No migraine patient has systolic BP of 149."
    return truth, expl

def stmt_17(df: pd.DataFrame):
    """17. No patient with diagnosis asthma has diastolic blood pressure less than 80."""
    asthma = df[df["diagnosis"] == "asthma"]
    condition = asthma["bp_diastolic"] >= 80
    truth = condition.all()
    if truth:
        expl = f"All {len(asthma)} asthma patients have diastolic BP >= 80."
    else:
        viol = asthma[~condition]
        expl = f"{len(viol)} asthma patients violate the rule (diastolic BP: {', '.join(map(str, viol['bp_diastolic'].tolist()))})."
    return truth, expl

def stmt_18(df: pd.DataFrame):
    """18. All patients with diagnosis hypertension have BMI less than 26."""
    hyp = df[df["diagnosis"] == "hypertension"]
    condition = hyp["bmi"] < 26
    truth = condition.all()
    if truth:
        expl = f"All {len(hyp)} hypertension patients have BMI < 26."
    else:
        viol = hyp[~condition]
        expl = f"{len(viol)} hypertension patients violate the rule (BMI: {', '.join(map(str, viol['bmi'].tolist()))})."
    return truth, expl

def stmt_19(df: pd.DataFrame):
    """19. All patients with diagnosis arthritis have BMI less than 27."""
    arth = df[df["diagnosis"] == "arthritis"]
    condition = arth["bmi"] < 27
    truth = condition.all()
    if truth:
        expl = f"All {len(arth)} arthritis patients have BMI < 27."
    else:
        viol = arth[~condition]
        expl = f"{len(viol)} arthritis patients violate the rule (BMI: {', '.join(map(str, viol['bmi'].tolist()))})."
    return truth, expl

def stmt_20(df: pd.DataFrame):
    """20. All patients with diagnosis migraine have age between 40 and 55."""
    mig = df[df["diagnosis"] == "migraine"]
    condition = mig["age"].between(40, 55, inclusive="both")
    truth = condition.all()
    if truth:
        expl = f"All {len(mig)} migraine patients have age in [40,55]."
    else:
        viol = mig[~condition]
        expl = f"{len(viol)} migraine patients violate the rule (age: {', '.join(map(str, viol['age'].tolist()))})."
    return truth, expl

def main():
    df = pd.read_csv("/content/drive/MyDrive/PhD2020/Year6/Spring2026/RA2026/July_Final_Setup_Results/GPT-3-Tables/table_31.csv")

    # Convert numeric columns
    numeric_cols = ["age", "bp_systolic", "bp_diastolic", "cholesterol_mg_dl", "bmi"]
    for col in numeric_cols:
        df[col] = pd.to_numeric(df[col], errors="coerce")

    # Convert smoker to boolean
    df["smoker"] = df["smoker"].astype(str).str.lower().isin(["yes", "y", "true", "1"])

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