import pandas as pd

def print_result(statement_no: int, description: str, truth: bool, explanation: str):
    status = "TRUE" if truth else "FALSE"
    print(f"\nStatement {statement_no}: {status}")
    print(f"  - {description}")
    print(f"  - Explanation: {explanation}")

def stmt_1(df: pd.DataFrame):
    """1. All employees in the hr department have a performance rating of at least 3.7."""
    hr = df[df["department"] == "hr"]
    condition = hr["performance_rating"] >= 3.7
    truth = condition.all()
    if truth:
        expl = f"All {len(hr)} HR employees have rating >= 3.7."
    else:
        viol = hr[~condition]
        expl = f"{len(viol)} HR employees violate the rule (ratings: {', '.join(map(str, viol['performance_rating'].tolist()))})."
    return truth, expl

def stmt_2(df: pd.DataFrame):
    """2. There exists at least one employee with more than 10 remote days per month."""
    condition = df["remote_days_month"] > 10
    truth = condition.any()
    if truth:
        count = condition.sum()
        expl = f"{count} employee(s) have >10 remote days."
    else:
        expl = "No employee has more than 10 remote days."
    return truth, expl

def stmt_3(df: pd.DataFrame):
    """3. All employees have a monthly salary between 5.6k and 10.8k."""
    condition = df["monthly_salary_k"].between(5.6, 10.8, inclusive="both")
    truth = condition.all()
    if truth:
        expl = "All employees have salary between 5.6k and 10.8k."
    else:
        viol = df[~condition]
        expl = f"{len(viol)} employee(s) violate the rule (salaries: {', '.join(map(str, viol['monthly_salary_k'].tolist()))})."
    return truth, expl

def stmt_4(df: pd.DataFrame):
    """4. No employee has a performance rating below 3.7."""
    condition = df["performance_rating"] >= 3.7
    truth = condition.all()
    if truth:
        expl = "No employee has rating below 3.7."
    else:
        viol = df[~condition]
        expl = f"{len(viol)} employee(s) have rating below 3.7 (ratings: {', '.join(map(str, viol['performance_rating'].tolist()))})."
    return truth, expl

def stmt_5(df: pd.DataFrame):
    """5. If an employee has more than 5 years of experience, then they have at least 2 projects active."""
    exp = df[df["years_experience"] > 5]
    condition = exp["projects_active"] >= 2
    truth = condition.all()
    if truth:
        expl = f"All {len(exp)} employees with >5 years have >=2 projects."
    else:
        viol = exp[~condition]
        expl = f"{len(viol)} employee(s) with >5 years have <2 projects (projects: {', '.join(map(str, viol['projects_active'].tolist()))})."
    return truth, expl

def stmt_6(df: pd.DataFrame):
    """6. All employees in the engineering department have a performance rating of 4.5 or lower."""
    eng = df[df["department"] == "engineering"]
    condition = eng["performance_rating"] <= 4.5
    truth = condition.all()
    if truth:
        expl = f"All {len(eng)} engineering employees have rating <= 4.5."
    else:
        viol = eng[~condition]
        expl = f"{len(viol)} engineering employee(s) have rating > 4.5 (ratings: {', '.join(map(str, viol['performance_rating'].tolist()))})."
    return truth, expl

def stmt_7(df: pd.DataFrame):
    """7. There exists at least one employee in the operations department with exactly 6 projects active."""
    condition = (df["department"] == "operations") & (df["projects_active"] == 6)
    truth = condition.any()
    if truth:
        count = condition.sum()
        expl = f"{count} employee(s) in operations have exactly 6 projects."
    else:
        expl = "No employee in operations has exactly 6 projects."
    return truth, expl

def stmt_8(df: pd.DataFrame):
    """8. All employees have remote days between 4 and 14."""
    condition = df["remote_days_month"].between(4, 14, inclusive="both")
    truth = condition.all()
    if truth:
        expl = "All employees have remote days between 4 and 14."
    else:
        viol = df[~condition]
        expl = f"{len(viol)} employee(s) violate the rule (remote days: {', '.join(map(str, viol['remote_days_month'].tolist()))})."
    return truth, expl

def stmt_9(df: pd.DataFrame):
    """9. No employee has more than 10 projects active."""
    condition = df["projects_active"] <= 10
    truth = condition.all()
    if truth:
        expl = "No employee has >10 projects."
    else:
        viol = df[~condition]
        expl = f"{len(viol)} employee(s) have >10 projects (projects: {', '.join(map(str, viol['projects_active'].tolist()))})."
    return truth, expl

def stmt_10(df: pd.DataFrame):
    """10. If an employee works in finance, then their monthly salary is less than 9k."""
    fin = df[df["department"] == "finance"]
    condition = fin["monthly_salary_k"] < 9
    truth = condition.all()
    if truth:
        expl = f"All {len(fin)} finance employees have salary < 9k."
    else:
        viol = fin[~condition]
        expl = f"{len(viol)} finance employee(s) have salary >= 9k (salaries: {', '.join(map(str, viol['monthly_salary_k'].tolist()))})."
    return truth, expl

def stmt_11(df: pd.DataFrame):
    """11. All employees with more than 8 years of experience have at least 2 projects active."""
    exp = df[df["years_experience"] > 8]
    condition = exp["projects_active"] >= 2
    truth = condition.all()
    if truth:
        expl = f"All {len(exp)} employees with >8 years have >=2 projects."
    else:
        viol = exp[~condition]
        expl = f"{len(viol)} employee(s) with >8 years have <2 projects (projects: {', '.join(map(str, viol['projects_active'].tolist()))})."
    return truth, expl

def stmt_12(df: pd.DataFrame):
    """12. There exists at least one employee with a performance rating of exactly 4.7."""
    condition = df["performance_rating"] == 4.7
    truth = condition.any()
    if truth:
        count = condition.sum()
        expl = f"{count} employee(s) have rating exactly 4.7."
    else:
        expl = "No employee has rating exactly 4.7."
    return truth, expl

def stmt_13(df: pd.DataFrame):
    """13. All employees in marketing have a monthly salary of at least 8.8k."""
    mkt = df[df["department"] == "marketing"]
    condition = mkt["monthly_salary_k"] >= 8.8
    truth = condition.all()
    if truth:
        expl = f"All {len(mkt)} marketing employees have salary >= 8.8k."
    else:
        viol = mkt[~condition]
        expl = f"{len(viol)} marketing employee(s) have salary < 8.8k (salaries: {', '.join(map(str, viol['monthly_salary_k'].tolist()))})."
    return truth, expl

def stmt_14(df: pd.DataFrame):
    """14. Most employees have a performance rating between 4.0 and 4.7."""
    condition = df["performance_rating"].between(4.0, 4.7, inclusive="both")
    proportion = condition.mean()
    truth = proportion > 0.5
    if truth:
        expl = f"{proportion*100:.1f}% of employees have rating between 4.0 and 4.7."
    else:
        expl = f"Only {proportion*100:.1f}% of employees have rating between 4.0 and 4.7."
    return truth, expl

def stmt_15(df: pd.DataFrame):
    """15. If an employee has exactly 6 projects active, then their performance rating is at most 4.6."""
    proj6 = df[df["projects_active"] == 6]
    condition = proj6["performance_rating"] <= 4.6
    truth = condition.all()
    if truth:
        expl = f"All {len(proj6)} employees with 6 projects have rating <= 4.6."
    else:
        viol = proj6[~condition]
        expl = f"{len(viol)} employee(s) with 6 projects have rating > 4.6 (ratings: {', '.join(map(str, viol['performance_rating'].tolist()))})."
    return truth, expl

def stmt_16(df: pd.DataFrame):
    """16. All employees with remote days of 14 have a performance rating of at least 3.7."""
    days14 = df[df["remote_days_month"] == 14]
    condition = days14["performance_rating"] >= 3.7
    truth = condition.all()
    if truth:
        expl = f"All {len(days14)} employees with 14 remote days have rating >= 3.7."
    else:
        viol = days14[~condition]
        expl = f"{len(viol)} employee(s) with 14 remote days have rating < 3.7 (ratings: {', '.join(map(str, viol['performance_rating'].tolist()))})."
    return truth, expl

def stmt_17(df: pd.DataFrame):
    """17. There exists at least one employee with more than 9 years of experience."""
    condition = df["years_experience"] > 9
    truth = condition.any()
    if truth:
        count = condition.sum()
        expl = f"{count} employee(s) have >9 years of experience."
    else:
        expl = "No employee has more than 9 years of experience."
    return truth, expl

def stmt_18(df: pd.DataFrame):
    """18. There exists at least one employee in finance with a performance rating above 4.5."""
    condition = (df["department"] == "finance") & (df["performance_rating"] > 4.5)
    truth = condition.any()
    if truth:
        count = condition.sum()
        expl = f"{count} finance employee(s) have rating > 4.5."
    else:
        expl = "No finance employee has rating > 4.5."
    return truth, expl

def stmt_19(df: pd.DataFrame):
    """19. If an employee has a monthly salary of 10.4k, then they work in engineering."""
    salary10_4 = df[df["monthly_salary_k"] == 10.4]
    condition = salary10_4["department"] == "engineering"
    truth = condition.all()
    if truth:
        expl = f"All {len(salary10_4)} employees with salary 10.4k work in engineering."
    else:
        viol = salary10_4[~condition]
        expl = f"{len(viol)} employee(s) with salary 10.4k do not work in engineering (departments: {', '.join(map(str, viol['department'].tolist()))})."
    return truth, expl

def stmt_20(df: pd.DataFrame):
    """20. All employees with a monthly salary of 10.8k work in the hr department."""
    salary10_8 = df[df["monthly_salary_k"] == 10.8]
    condition = salary10_8["department"] == "hr"
    truth = condition.all()
    if truth:
        expl = f"All {len(salary10_8)} employees with salary 10.8k work in HR."
    else:
        viol = salary10_8[~condition]
        expl = f"{len(viol)} employee(s) with salary 10.8k do not work in HR (departments: {', '.join(map(str, viol['department'].tolist()))})."
    return truth, expl

def main():
    df = pd.read_csv("/content/drive/MyDrive/PhD2020/Year6/Spring2026/RA2026/July_Final_Setup_Results/GPT-3-Tables/table_49.csv")

    # Convert department to lowercase for consistency
    df["department"] = df["department"].str.lower()

    # Convert numeric columns safely
    numeric_cols = ["years_experience", "monthly_salary_k", "projects_active", "performance_rating", "remote_days_month"]
    for col in numeric_cols:
        df[col] = pd.to_numeric(df[col], errors="coerce")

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