import pandas as pd

def print_result(statement_no: int, description: str, truth: bool, explanation: str):
    status = "TRUE" if truth else "FALSE"
    print(f"\nStatement {statement_no}: {status}")
    print(f"  - {description}")
    print(f"  - Explanation: {explanation}")

def stmt_1(df: pd.DataFrame):
    """1. All patients with a diagnosis of arthritis have a BMI greater than 21.0."""
    arthritis = df[df['diagnosis'].str.contains('arthritis', case=False, na=False)]
    if arthritis.empty:
        return True, "No arthritis patients to evaluate."
    condition = arthritis['bmi'] > 21.0
    truth = condition.all()
    if truth:
        expl = f"All {len(arthritis)} arthritis patients have BMI > 21.0."
    else:
        viol = arthritis[~condition]
        expl = f"{len(viol)} arthritis patients violate the rule (BMI: {', '.join(map(str, viol['bmi'].tolist()))})."
    return truth, expl

def stmt_2(df: pd.DataFrame):
    """2. There exists at least one patient whose systolic blood pressure exceeds 150 mmHg."""
    truth = (df['bp_systolic'] > 150).any()
    if truth:
        count = df[df['bp_systolic'] > 150].shape[0]
        expl = f"{count} patient(s) have systolic BP > 150 mmHg."
    else:
        expl = "No patient has systolic BP > 150 mmHg."
    return truth, expl

def stmt_3(df: pd.DataFrame):
    """3. All patients with a diagnosis of hypertension have a diastolic blood pressure above 80 mmHg."""
    hypo = df[df['diagnosis'].str.contains('hypertension', case=False, na=False)]
    if hypo.empty:
        return True, "No hypertension patients to evaluate."
    condition = hypo['bp_diastolic'] > 80
    truth = condition.all()
    if truth:
        expl = f"All {len(hypo)} hypertension patients have diastolic BP > 80 mmHg."
    else:
        viol = hypo[~condition]
        expl = f"{len(viol)} hypertension patients violate the rule (diastolic BP: {', '.join(map(str, viol['bp_diastolic'].tolist()))})."
    return truth, expl

def stmt_4(df: pd.DataFrame):
    """4. There exists at least one patient who is a smoker and has a cholesterol level below 200 mg/dL."""
    truth = ((df['smoker']) & (df['cholesterol_mg_dl'] < 200)).any()
    if truth:
        count = df[(df['smoker']) & (df['cholesterol_mg_dl'] < 200)].shape[0]
        expl = f"{count} smoker(s) have cholesterol < 200 mg/dL."
    else:
        expl = "No smoker has cholesterol < 200 mg/dL."
    return truth, expl

def stmt_5(df: pd.DataFrame):
    """5. Most patients in the table have a BMI less than 30."""
    if df.empty:
        return False, "No patients in the table."
    proportion = (df['bmi'] < 30).mean()
    truth = proportion > 0.5
    if truth:
        expl = f"{proportion*100:.1f}% of patients have BMI < 30."
    else:
        expl = f"Only {proportion*100:.1f}% of patients have BMI < 30."
    return truth, expl

def stmt_6(df: pd.DataFrame):
    """6. No patient with a diagnosis of diabetes has a BMI below 30."""
    diabetes = df[df['diagnosis'].str.contains('diabetes', case=False, na=False)]
    if diabetes.empty:
        return True, "No diabetes patients to evaluate."
    condition = diabetes['bmi'] >= 30
    truth = condition.all()
    if truth:
        expl = f"All {len(diabetes)} diabetes patients have BMI >= 30."
    else:
        viol = diabetes[~condition]
        expl = f"{len(viol)} diabetes patients violate the rule (BMI: {', '.join(map(str, viol['bmi'].tolist()))})."
    return truth, expl

def stmt_7(df: pd.DataFrame):
    """7. If a patient is a smoker, then their systolic blood pressure is at least 120 mmHg."""
    smokers = df[df['smoker']]
    if smokers.empty:
        return True, "No smokers to evaluate."
    condition = smokers['bp_systolic'] >= 120
    truth = condition.all()
    if truth:
        expl = f"All {len(smokers)} smokers have systolic BP >= 120 mmHg."
    else:
        viol = smokers[~condition]
        expl = f"{len(viol)} smoker(s) violate the rule (systolic BP: {', '.join(map(str, viol['bp_systolic'].tolist()))})."
    return truth, expl

def stmt_8(df: pd.DataFrame):
    """8. All patients with a diagnosis of asthma have a diastolic blood pressure above 80 mmHg."""
    asthma = df[df['diagnosis'].str.contains('asthma', case=False, na=False)]
    if asthma.empty:
        return True, "No asthma patients to evaluate."
    condition = asthma['bp_diastolic'] > 80
    truth = condition.all()
    if truth:
        expl = f"All {len(asthma)} asthma patients have diastolic BP > 80 mmHg."
    else:
        viol = asthma[~condition]
        expl = f"{len(viol)} asthma patients violate the rule (diastolic BP: {', '.join(map(str, viol['bp_diastolic'].tolist()))})."
    return truth, expl

def stmt_9(df: pd.DataFrame):
    """9. There exists at least one patient whose age is between 60 and 70 and who is a smoker."""
    truth = ((df['age'] >= 60) & (df['age'] <= 70) & df['smoker']).any()
    if truth:
        count = df[(df['age'] >= 60) & (df['age'] <= 70) & df['smoker']].shape[0]
        expl = f"{count} patient(s) are smokers aged 60-70."
    else:
        expl = "No smoker aged 60-70 found."
    return truth, expl

def stmt_10(df: pd.DataFrame):
    """10. Most patients with a BMI between 25 and 30 have a diagnosis of hypertension or arthritis."""
    subset = df[(df['bmi'] >= 25) & (df['bmi'] <= 30)]
    if subset.empty:
        return False, "No patients with BMI between 25 and 30."
    condition = subset['diagnosis'].str.contains('hypertension|arthritis', case=False, na=False)
    proportion = condition.mean()
    truth = proportion > 0.5
    if truth:
        expl = f"{proportion*100:.1f}% of BMI 25-30 patients have hypertension or arthritis."
    else:
        expl = f"Only {proportion*100:.1f}% of BMI 25-30 patients have hypertension or arthritis."
    return truth, expl

def stmt_11(df: pd.DataFrame):
    """11. No patient with a diagnosis of migraine has a systolic blood pressure above 130 mmHg."""
    migraine = df[df['diagnosis'].str.contains('migraine', case=False, na=False)]
    if migraine.empty:
        return True, "No migraine patients to evaluate."
    condition = migraine['bp_systolic'] <= 130
    truth = condition.all()
    if truth:
        expl = f"All {len(migraine)} migraine patients have systolic BP <= 130 mmHg."
    else:
        viol = migraine[~condition]
        expl = f"{len(viol)} migraine patients violate the rule (systolic BP: {', '.join(map(str, viol['bp_systolic'].tolist()))})."
    return truth, expl

def stmt_12(df: pd.DataFrame):
    """12. If a patient has a cholesterol level above 240 mg/dL, then they are not a smoker."""
    high_chol = df[df['cholesterol_mg_dl'] > 240]
    if high_chol.empty:
        return True, "No patients with cholesterol > 240 mg/dL."
    truth = (~high_chol['smoker']).all()
    if truth:
        expl = f"All {len(high_chol)} high-cholesterol patients are non-smokers."
    else:
        viol = high_chol[high_chol['smoker']]
        expl = f"{len(viol)} high-cholesterol patient(s) are smokers."
    return truth, expl

def stmt_13(df: pd.DataFrame):
    """13. All patients with a BMI below 22 have a diagnosis of arthritis."""
    low_bmi = df[df['bmi'] < 22]
    if low_bmi.empty:
        return True, "No patients with BMI < 22."
    condition = low_bmi['diagnosis'].str.contains('arthritis', case=False, na=False)
    truth = condition.all()
    if truth:
        expl = f"All {len(low_bmi)} patients with BMI < 22 have arthritis."
    else:
        viol = low_bmi[~condition]
        expl = f"{len(viol)} low-BMI patient(s) do not have arthritis."
    return truth, expl

def stmt_14(df: pd.DataFrame):
    """14. There exists at least one patient whose diastolic blood pressure is exactly 89 mmHg."""
    truth = (df['bp_diastolic'] == 89).any()
    if truth:
        count = df[df['bp_diastolic'] == 89].shape[0]
        expl = f"{count} patient(s) have diastolic BP exactly 89 mmHg."
    else:
        expl = "No patient has diastolic BP exactly 89 mmHg."
    return truth, expl

def stmt_15(df: pd.DataFrame):
    """15. All patients with a diagnosis of hypertension have a diastolic blood pressure of at least 85 mmHg."""
    hypo = df[df['diagnosis'].str.contains('hypertension', case=False, na=False)]
    if hypo.empty:
        return True, "No hypertension patients to evaluate."
    condition = hypo['bp_diastolic'] >= 85
    truth = condition.all()
    if truth:
        expl = f"All {len(hypo)} hypertension patients have diastolic BP >= 85 mmHg."
    else:
        viol = hypo[~condition]
        expl = f"{len(viol)} hypertension patients violate the rule (diastolic BP: {', '.join(map(str, viol['bp_diastolic'].tolist()))})."
    return truth, expl

def stmt_16(df: pd.DataFrame):
    """16. All patients with a diagnosis of arthritis have a BMI less than 35."""
    arthritis = df[df['diagnosis'].str.contains('arthritis', case=False, na=False)]
    if arthritis.empty:
        return True, "No arthritis patients to evaluate."
    condition = arthritis['bmi'] < 35
    truth = condition.all()
    if truth:
        expl = f"All {len(arthritis)} arthritis patients have BMI < 35."
    else:
        viol = arthritis[~condition]
        expl = f"{len(viol)} arthritis patient(s) violate the rule (BMI: {', '.join(map(str, viol['bmi'].tolist()))})."
    return truth, expl

def stmt_17(df: pd.DataFrame):
    """17. If a patient is a smoker and has a BMI over 30, then their cholesterol level is below 250 mg/dL."""
    subset = df[(df['smoker']) & (df['bmi'] > 30)]
    if subset.empty:
        return True, "No smoker with BMI > 30 to evaluate."
    truth = (subset['cholesterol_mg_dl'] < 250).all()
    if truth:
        expl = f"All {len(subset)} smoker(s) with BMI > 30 have cholesterol < 250 mg/dL."
    else:
        viol = subset[~(subset['cholesterol_mg_dl'] < 250)]
        expl = f"{len(viol)} smoker(s) with BMI > 30 violate the rule (cholesterol: {', '.join(map(str, viol['cholesterol_mg_dl'].tolist()))})."
    return truth, expl

def stmt_18(df: pd.DataFrame):
    """18. There exists at least one patient whose age is between 20 and 25 and who is a smoker."""
    truth = ((df['age'] >= 20) & (df['age'] <= 25) & df['smoker']).any()
    if truth:
        count = df[(df['age'] >= 20) & (df['age'] <= 25) & df['smoker']].shape[0]
        expl = f"{count} patient(s) are smokers aged 20-25."
    else:
        expl = "No smoker aged 20-25 found."
    return truth, expl

def stmt_19(df: pd.DataFrame):
    """19. All patients with a diagnosis of diabetes have a systolic blood pressure above 140 mmHg."""
    diabetes = df[df['diagnosis'].str.contains('diabetes', case=False, na=False)]
    if diabetes.empty:
        return True, "No diabetes patients to evaluate."
    condition = diabetes['bp_systolic'] > 140
    truth = condition.all()
    if truth:
        expl = f"All {len(diabetes)} diabetes patients have systolic BP > 140 mmHg."
    else:
        viol = diabetes[~condition]
        expl = f"{len(viol)} diabetes patient(s) violate the rule (systolic BP: {', '.join(map(str, viol['bp_systolic'].tolist()))})."
    return truth, expl

def stmt_20(df: pd.DataFrame):
    """20. Most patients with a BMI over 30 are non-smokers."""
    subset = df[df['bmi'] > 30]
    if subset.empty:
        return False, "No patients with BMI > 30."
    proportion = (~subset['smoker']).mean()
    truth = proportion > 0.5
    if truth:
        expl = f"{proportion*100:.1f}% of patients with BMI > 30 are non-smokers."
    else:
        expl = f"Only {proportion*100:.1f}% of patients with BMI > 30 are non-smokers."
    return truth, expl

def main():
    df = pd.read_csv("/content/drive/MyDrive/PhD2020/Year6/Spring2026/RA2026/July_Final_Setup_Results/GPT-3-Tables/table_61.csv")

    # Convert numeric columns safely
    numeric_cols = ['age', 'bp_systolic', 'bp_diastolic', 'cholesterol_mg_dl', 'bmi']
    for col in numeric_cols:
        df[col] = pd.to_numeric(df[col], errors='coerce')

    # Convert smoker to boolean
    df['smoker'] = df['smoker'].astype(str).str.lower().isin(['yes', 'y', 'true', '1', 't'])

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