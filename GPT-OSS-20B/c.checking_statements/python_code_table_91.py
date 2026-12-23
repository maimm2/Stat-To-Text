import pandas as pd

def print_result(statement_no: int, description: str, truth: bool, explanation: str):
    status = "TRUE" if truth else "FALSE"
    print(f"\nStatement {statement_no}: {status}")
    print(f"  - {description}")
    print(f"  - Explanation: {explanation}")

def stmt_1(df: pd.DataFrame):
    """1. All arthritis patients are older than 30."""
    arth = df[df["diagnosis"] == "arthritis"]
    if arth.empty:
        return True, "No arthritis patients in the dataset."
    condition = arth["age"] > 30
    truth = condition.all()
    if truth:
        expl = f"All {len(arth)} arthritis patients are older than 30."
    else:
        viol = arth[~condition]
        expl = f"{len(viol)} arthritis patients violate the rule."
    return truth, expl

def stmt_2(df: pd.DataFrame):
    """2. All asthma patients are aged 45 to 53."""
    ast = df[df["diagnosis"] == "asthma"]
    if ast.empty:
        return True, "No asthma patients in the dataset."
    condition = ast["age"].between(45, 53, inclusive="both")
    truth = condition.all()
    if truth:
        expl = f"All {len(ast)} asthma patients are aged 45-53."
    else:
        viol = ast[~condition]
        expl = f"{len(viol)} asthma patients violate the rule."
    return truth, expl

def stmt_3(df: pd.DataFrame):
    """3. All hypertension patients have systolic blood pressure above 140."""
    hy = df[df["diagnosis"] == "hypertension"]
    if hy.empty:
        return True, "No hypertension patients in the dataset."
    condition = hy["bp_systolic"] > 140
    truth = condition.all()
    if truth:
        expl = f"All {len(hy)} hypertension patients have systolic BP > 140."
    else:
        viol = hy[~condition]
        expl = f"{len(viol)} hypertension patients violate the rule."
    return truth, expl

def stmt_4(df: pd.DataFrame):
    """4. All diabetes patients have cholesterol above 200 mg/dL."""
    dia = df[df["diagnosis"] == "diabetes"]
    if dia.empty:
        return True, "No diabetes patients in the dataset."
    condition = dia["cholesterol_mg_dl"] > 200
    truth = condition.all()
    if truth:
        expl = f"All {len(dia)} diabetes patients have cholesterol > 200 mg/dL."
    else:
        viol = dia[~condition]
        expl = f"{len(viol)} diabetes patients violate the rule."
    return truth, expl

def stmt_5(df: pd.DataFrame):
    """5. All migraine patients have cholesterol between 188 and 240 mg/dL."""
    mig = df[df["diagnosis"] == "migraine"]
    if mig.empty:
        return True, "No migraine patients in the dataset."
    condition = mig["cholesterol_mg_dl"].between(188, 240, inclusive="both")
    truth = condition.all()
    if truth:
        expl = f"All {len(mig)} migraine patients have cholesterol 188-240 mg/dL."
    else:
        viol = mig[~condition]
        expl = f"{len(viol)} migraine patients violate the rule."
    return truth, expl

def stmt_6(df: pd.DataFrame):
    """6. All arthritis patients have BMI between 24 and 34."""
    arth = df[df["diagnosis"] == "arthritis"]
    if arth.empty:
        return True, "No arthritis patients in the dataset."
    condition = arth["bmi"].between(24, 34, inclusive="both")
    truth = condition.all()
    if truth:
        expl = f"All {len(arth)} arthritis patients have BMI 24-34."
    else:
        viol = arth[~condition]
        expl = f"{len(viol)} arthritis patients violate the rule."
    return truth, expl

def stmt_7(df: pd.DataFrame):
    """7. All asthma patients have BMI between 21 and 31."""
    ast = df[df["diagnosis"] == "asthma"]
    if ast.empty:
        return True, "No asthma patients in the dataset."
    condition = ast["bmi"].between(21, 31, inclusive="both")
    truth = condition.all()
    if truth:
        expl = f"All {len(ast)} asthma patients have BMI 21-31."
    else:
        viol = ast[~condition]
        expl = f"{len(viol)} asthma patients violate the rule."
    return truth, expl

def stmt_8(df: pd.DataFrame):
    """8. All hypertension patients have BMI between 24 and 32."""
    hy = df[df["diagnosis"] == "hypertension"]
    if hy.empty:
        return True, "No hypertension patients in the dataset."
    condition = hy["bmi"].between(24, 32, inclusive="both")
    truth = condition.all()
    if truth:
        expl = f"All {len(hy)} hypertension patients have BMI 24-32."
    else:
        viol = hy[~condition]
        expl = f"{len(viol)} hypertension patients violate the rule."
    return truth, expl

def stmt_9(df: pd.DataFrame):
    """9. All diabetes patients have BMI between 20 and 34."""
    dia = df[df["diagnosis"] == "diabetes"]
    if dia.empty:
        return True, "No diabetes patients in the dataset."
    condition = dia["bmi"].between(20, 34, inclusive="both")
    truth = condition.all()
    if truth:
        expl = f"All {len(dia)} diabetes patients have BMI 20-34."
    else:
        viol = dia[~condition]
        expl = f"{len(viol)} diabetes patients violate the rule."
    return truth, expl

def stmt_10(df: pd.DataFrame):
    """10. All migraine patients have BMI between 20 and 31."""
    mig = df[df["diagnosis"] == "migraine"]
    if mig.empty:
        return True, "No migraine patients in the dataset."
    condition = mig["bmi"].between(20, 31, inclusive="both")
    truth = condition.all()
    if truth:
        expl = f"All {len(mig)} migraine patients have BMI 20-31."
    else:
        viol = mig[~condition]
        expl = f"{len(viol)} migraine patients violate the rule."
    return truth, expl

def stmt_11(df: pd.DataFrame):
    """11. All patients with BMI over 30 are older than 30."""
    over30 = df[df["bmi"] > 30]
    if over30.empty:
        return True, "No patients with BMI over 30."
    condition = over30["age"] > 30
    truth = condition.all()
    if truth:
        expl = f"All {len(over30)} patients with BMI > 30 are older than 30."
    else:
        viol = over30[~condition]
        expl = f"{len(viol)} patients with BMI > 30 violate the rule."
    return truth, expl

def stmt_12(df: pd.DataFrame):
    """12. All patients with BMI over 30 have cholesterol above 180 mg/dL."""
    over30 = df[df["bmi"] > 30]
    if over30.empty:
        return True, "No patients with BMI over 30."
    condition = over30["cholesterol_mg_dl"] > 180
    truth = condition.all()
    if truth:
        expl = f"All {len(over30)} patients with BMI > 30 have cholesterol > 180 mg/dL."
    else:
        viol = over30[~condition]
        expl = f"{len(viol)} patients with BMI > 30 violate the rule."
    return truth, expl

def stmt_13(df: pd.DataFrame):
    """13. All patients with BMI between 25 and 30 are younger than 60."""
    between = df[df["bmi"].between(25, 30, inclusive="both")]
    if between.empty:
        return True, "No patients with BMI between 25 and 30."
    condition = between["age"] < 60
    truth = condition.all()
    if truth:
        expl = f"All {len(between)} patients with BMI 25-30 are younger than 60."
    else:
        viol = between[~condition]
        expl = f"{len(viol)} patients with BMI 25-30 violate the rule."
    return truth, expl

def stmt_14(df: pd.DataFrame):
    """14. All patients younger than 30 have diagnosis either migraine or hypertension."""
    young = df[df["age"] < 30]
    if young.empty:
        return True, "No patients younger than 30."
    condition = young["diagnosis"].isin(["migraine", "hypertension"])
    truth = condition.all()
    if truth:
        expl = f"All {len(young)} patients younger than 30 have diagnosis migraine or hypertension."
    else:
        viol = young[~condition]
        expl = f"{len(viol)} patients younger than 30 violate the rule."
    return truth, expl

def stmt_15(df: pd.DataFrame):
    """15. All hypertension patients have diastolic blood pressure between 75 and 90."""
    hy = df[df["diagnosis"] == "hypertension"]
    if hy.empty:
        return True, "No hypertension patients in the dataset."
    condition = hy["bp_diastolic"].between(75, 90, inclusive="both")
    truth = condition.all()
    if truth:
        expl = f"All {len(hy)} hypertension patients have diastolic BP 75-90."
    else:
        viol = hy[~condition]
        expl = f"{len(viol)} hypertension patients violate the rule."
    return truth, expl

def stmt_16(df: pd.DataFrame):
    """16. All asthma patients have diastolic blood pressure between 79 and 90."""
    ast = df[df["diagnosis"] == "asthma"]
    if ast.empty:
        return True, "No asthma patients in the dataset."
    condition = ast["bp_diastolic"].between(79, 90, inclusive="both")
    truth = condition.all()
    if truth:
        expl = f"All {len(ast)} asthma patients have diastolic BP 79-90."
    else:
        viol = ast[~condition]
        expl = f"{len(viol)} asthma patients violate the rule."
    return truth, expl

def stmt_17(df: pd.DataFrame):
    """17. All arthritis patients have diastolic blood pressure between 75 and 98."""
    arth = df[df["diagnosis"] == "arthritis"]
    if arth.empty:
        return True, "No arthritis patients in the dataset."
    condition = arth["bp_diastolic"].between(75, 98, inclusive="both")
    truth = condition.all()
    if truth:
        expl = f"All {len(arth)} arthritis patients have diastolic BP 75-98."
    else:
        viol = arth[~condition]
        expl = f"{len(viol)} arthritis patients violate the rule."
    return truth, expl

def stmt_18(df: pd.DataFrame):
    """18. All diabetes patients have diastolic blood pressure between 89 and 92."""
    dia = df[df["diagnosis"] == "diabetes"]
    if dia.empty:
        return True, "No diabetes patients in the dataset."
    condition = dia["bp_diastolic"].between(89, 92, inclusive="both")
    truth = condition.all()
    if truth:
        expl = f"All {len(dia)} diabetes patients have diastolic BP 89-92."
    else:
        viol = dia[~condition]
        expl = f"{len(viol)} diabetes patients violate the rule."
    return truth, expl

def stmt_19(df: pd.DataFrame):
    """19. All migraine patients have diastolic blood pressure between 72 and 81."""
    mig = df[df["diagnosis"] == "migraine"]
    if mig.empty:
        return True, "No migraine patients in the dataset."
    condition = mig["bp_diastolic"].between(72, 81, inclusive="both")
    truth = condition.all()
    if truth:
        expl = f"All {len(mig)} migraine patients have diastolic BP 72-81."
    else:
        viol = mig[~condition]
        expl = f"{len(viol)} migraine patients violate the rule."
    return truth, expl

def stmt_20(df: pd.DataFrame):
    """20. All patients with cholesterol greater than 240 mg/dL are smokers."""
    high_chol = df[df["cholesterol_mg_dl"] > 240]
    if high_chol.empty:
        return True, "No patients with cholesterol > 240 mg/dL."
    # Convert smoker to boolean if not already
    if high_chol["smoker_bool"].dtype != bool:
        return False, "smoker_bool column missing or not boolean."
    condition = high_chol["smoker_bool"]
    truth = condition.all()
    if truth:
        expl = f"All {len(high_chol)} patients with cholesterol > 240 mg/dL are smokers."
    else:
        viol = high_chol[~condition]
        expl = f"{len(viol)} patients with cholesterol > 240 mg/dL are not smokers."
    return truth, expl

def main():
    df = pd.read_csv("/content/drive/MyDrive/PhD2020/Year6/Spring2026/RA2026/July_Final_Setup_Results/GPT-3-Tables/table_91.csv")

    # Standardize column names
    df.columns = [c.strip() for c in df.columns]

    # Convert numeric columns
    numeric_cols = ["age", "bp_systolic", "bp_diastolic", "cholesterol_mg_dl", "bmi"]
    for col in numeric_cols:
        if col in df.columns:
            df[col] = pd.to_numeric(df[col], errors="coerce")

    # Standardize diagnosis to lowercase
    if "diagnosis" in df.columns:
        df["diagnosis"] = df["diagnosis"].astype(str).str.strip().str.lower()

    # Create boolean smoker column
    if "smoker" in df.columns:
        df["smoker_bool"] = df["smoker"].astype(str).str.strip().str.lower().isin(["yes", "y", "1", "true", "t"])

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