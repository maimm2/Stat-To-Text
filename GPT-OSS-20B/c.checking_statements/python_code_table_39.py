import pandas as pd

def print_result(statement_no: int, description: str, truth: bool, explanation: str):
    status = "TRUE" if truth else "FALSE"
    print(f"\nStatement {statement_no}: {status}")
    print(f"  - {description}")
    print(f"  - Explanation: {explanation}")

def stmt_1(df: pd.DataFrame):
    """1. All employees in finance have at most 10.6 years of experience."""
    finance = df[df["department"] == "Finance"]
    condition = finance["years_experience"] <= 10.6
    truth = condition.all()
    if truth:
        expl = f"All {len(finance)} finance employees have <=10.6 years."
    else:
        viol = finance[~condition]
        expl = f"{len(viol)} finance employees violate the rule (years: {', '.join(map(str, viol['years_experience'].tolist()))})."
    return truth, expl

def stmt_2(df: pd.DataFrame):
    """2. There exists at least one employee with more than 10 years of experience."""
    truth = (df["years_experience"] > 10).any()
    if truth:
        count = df[df["years_experience"] > 10].shape[0]
        expl = f"{count} employee(s) have >10 years of experience."
    else:
        expl = "No employee has >10 years of experience."
    return truth, expl

def stmt_3(df: pd.DataFrame):
    """3. Most employees have a performance rating above 4.0."""
    total = len(df)
    above = (df["performance_rating"] > 4.0).sum()
    truth = above > total / 2
    if truth:
        expl = f"{above} out of {total} employees have rating >4.0."
    else:
        expl = f"Only {above} out of {total} employees have rating >4.0."
    return truth, expl

def stmt_4(df: pd.DataFrame):
    """4. No employee in operations has a monthly salary below 7k."""
    ops = df[df["department"] == "Operations"]
    condition = ops["monthly_salary_k"] >= 7
    truth = condition.all()
    if truth:
        expl = f"All {len(ops)} operations employees have salary >=7k."
    else:
        viol = ops[~condition]
        expl = f"{len(viol)} operations employees violate the rule (salaries: {', '.join(map(str, viol['monthly_salary_k'].tolist()))})."
    return truth, expl

def stmt_5(df: pd.DataFrame):
    """5. All employees in marketing have a monthly salary between 9k and 10.5k."""
    marketing = df[df["department"] == "Marketing"]
    condition = marketing["monthly_salary_k"].between(9, 10.5, inclusive="both")
    truth = condition.all()
    if truth:
        expl = f"All {len(marketing)} marketing employees have salary between 9k and 10.5k."
    else:
        viol = marketing[~condition]
        expl = f"{len(viol)} marketing employees violate the rule (salaries: {', '.join(map(str, viol['monthly_salary_k'].tolist()))})."
    return truth, expl

def stmt_6(df: pd.DataFrame):
    """6. There exists at least one employee who works more than 13 remote days per month."""
    truth = (df["remote_days_month"] > 13).any()
    if truth:
        count = df[df["remote_days_month"] > 13].shape[0]
        expl = f"{count} employee(s) work >13 remote days per month."
    else:
        expl = "No employee works >13 remote days per month."
    return truth, expl

def stmt_7(df: pd.DataFrame):
    """7. If an employee works more than 5 projects, then their performance rating is at least 3.8."""
    condition = df["projects_active"] <= 5
    truth = (df.loc[~condition, "performance_rating"] >= 3.8).all()
    if truth:
        expl = "All employees with >5 projects have rating >=3.8."
    else:
        viol = df[(df["projects_active"] > 5) & (df["performance_rating"] < 3.8)]
        expl = f"{len(viol)} employees with >5 projects have rating <3.8 (ratings: {', '.join(map(str, viol['performance_rating'].tolist()))})."
    return truth, expl

def stmt_8(df: pd.DataFrame):
    """8. All employees with a salary above 10k have at least 4 projects."""
    condition = df["monthly_salary_k"] <= 10
    truth = (df.loc[~condition, "projects_active"] >= 4).all()
    if truth:
        expl = "All employees with salary >10k have >=4 projects."
    else:
        viol = df[(df["monthly_salary_k"] > 10) & (df["projects_active"] < 4)]
        expl = f"{len(viol)} employees with salary >10k have <4 projects (projects: {', '.join(map(str, viol['projects_active'].tolist()))})."
    return truth, expl

def stmt_9(df: pd.DataFrame):
    """9. The employee with the highest experience (11.9) works in marketing."""
    max_exp = df["years_experience"].max()
    truth = max_exp == 11.9 and all(df[df["years_experience"] == max_exp]["department"] == "Marketing")
    if truth:
        expl = f"Highest experience is 11.9 and employee(s) work in Marketing."
    else:
        viol = df[df["years_experience"] == max_exp]
        expl = f"Highest experience is {max_exp} but employee(s) work in {', '.join(viol['department'].unique())}."
    return truth, expl

def stmt_10(df: pd.DataFrame):
    """10. The employee with the lowest salary (4.9k) works in finance."""
    min_sal = df["monthly_salary_k"].min()
    truth = min_sal == 4.9 and all(df[df["monthly_salary_k"] == min_sal]["department"] == "Finance")
    if truth:
        expl = f"Lowest salary is 4.9k and employee(s) work in Finance."
    else:
        viol = df[df["monthly_salary_k"] == min_sal]
        expl = f"Lowest salary is {min_sal} but employee(s) work in {', '.join(viol['department'].unique())}."
    return truth, expl

def stmt_11(df: pd.DataFrame):
    """11. All employees in engineering have a performance rating of 4.1 or lower."""
    eng = df[df["department"] == "Engineering"]
    condition = eng["performance_rating"] <= 4.1
    truth = condition.all()
    if truth:
        expl = f"All {len(eng)} engineering employees have rating <=4.1."
    else:
        viol = eng[~condition]
        expl = f"{len(viol)} engineering employees violate the rule (ratings: {', '.join(map(str, viol['performance_rating'].tolist()))})."
    return truth, expl

def stmt_12(df: pd.DataFrame):
    """12. Most employees have at least 6 remote days per month."""
    total = len(df)
    at_least = (df["remote_days_month"] >= 6).sum()
    truth = at_least > total / 2
    if truth:
        expl = f"{at_least} out of {total} employees have >=6 remote days."
    else:
        expl = f"Only {at_least} out of {total} employees have >=6 remote days."
    return truth, expl

def stmt_13(df: pd.DataFrame):
    """13. No employee in hr has a performance rating above 4.5."""
    hr = df[df["department"] == "HR"]
    condition = hr["performance_rating"] <= 4.5
    truth = condition.all()
    if truth:
        expl = f"All {len(hr)} HR employees have rating <=4.5."
    else:
        viol = hr[~condition]
        expl = f"{len(viol)} HR employees violate the rule (ratings: {', '.join(map(str, viol['performance_rating'].tolist()))})."
    return truth, expl

def stmt_14(df: pd.DataFrame):
    """14. The employee with the highest salary (10.5k) works in operations."""
    max_sal = df["monthly_salary_k"].max()
    truth = max_sal == 10.5 and all(df[df["monthly_salary_k"] == max_sal]["department"] == "Operations")
    if truth:
        expl = f"Highest salary is 10.5k and employee(s) work in Operations."
    else:
        viol = df[df["monthly_salary_k"] == max_sal]
        expl = f"Highest salary is {max_sal} but employee(s) work in {', '.join(viol['department'].unique())}."
    return truth, expl

def stmt_15(df: pd.DataFrame):
    """15. All employees with more than 10 years of experience have a performance rating of at least 4.1."""
    condition = df["years_experience"] <= 10
    truth = (df.loc[~condition, "performance_rating"] >= 4.1).all()
    if truth:
        expl = "All employees with >10 years have rating >=4.1."
    else:
        viol = df[(df["years_experience"] > 10) & (df["performance_rating"] < 4.1)]
        expl = f"{len(viol)} employees with >10 years have rating <4.1 (ratings: {', '.join(map(str, viol['performance_rating'].tolist()))})."
    return truth, expl

def stmt_16(df: pd.DataFrame):
    """16. There exists at least one employee who works in finance and has a remote days count of 13."""
    truth = ((df["department"] == "Finance") & (df["remote_days_month"] == 13)).any()
    if truth:
        count = df[(df["department"] == "Finance") & (df["remote_days_month"] == 13)].shape[0]
        expl = f"{count} finance employee(s) have 13 remote days."
    else:
        expl = "No finance employee has 13 remote days."
    return truth, expl

def stmt_17(df: pd.DataFrame):
    """17. If an employee works in marketing, then their monthly salary is at least 9k."""
    marketing = df[df["department"] == "Marketing"]
    condition = marketing["monthly_salary_k"] >= 9
    truth = condition.all()
    if truth:
        expl = f"All {len(marketing)} marketing employees have salary >=9k."
    else:
        viol = marketing[~condition]
        expl = f"{len(viol)} marketing employees violate the rule (salaries: {', '.join(map(str, viol['monthly_salary_k'].tolist()))})."
    return truth, expl

def stmt_18(df: pd.DataFrame):
    """18. All employees with a performance rating of 4.0 or lower have at most 6 projects."""
    low_rating = df[df["performance_rating"] <= 4.0]
    condition = low_rating["projects_active"] <= 6
    truth = condition.all()
    if truth:
        expl = f"All {len(low_rating)} low-rated employees have <=6 projects."
    else:
        viol = low_rating[~condition]
        expl = f"{len(viol)} low-rated employees violate the rule (projects: {', '.join(map(str, viol['projects_active'].tolist()))})."
    return truth, expl

def stmt_19(df: pd.DataFrame):
    """19. The employees with the most projects (6) work in marketing, engineering, finance, and hr."""
    max_proj = df["projects_active"].max()
    employees = df[df["projects_active"] == max_proj]
    allowed = {"Marketing", "Engineering", "Finance", "HR"}
    truth = employees["department"].isin(allowed).all()
    if truth:
        expl = f"All {len(employees)} employees with {max_proj} projects work in allowed departments."
    else:
        viol = employees[~employees["department"].isin(allowed)]
        expl = f"{len(viol)} employees with {max_proj} projects work in disallowed departments (departments: {', '.join(viol['department'].unique())})."
    return truth, expl

def stmt_20(df: pd.DataFrame):
    """20. No employee in finance has a monthly salary above 9k."""
    finance = df[df["department"] == "Finance"]
    condition = finance["monthly_salary_k"] <= 9
    truth = condition.all()
    if truth:
        expl = f"All {len(finance)} finance employees have salary <=9k."
    else:
        viol = finance[~condition]
        expl = f"{len(viol)} finance employees violate the rule (salaries: {', '.join(map(str, viol['monthly_salary_k'].tolist()))})."
    return truth, expl

def main():
    df = pd.read_csv("/content/drive/MyDrive/PhD2020/Year6/Spring2026/RA2026/July_Final_Setup_Results/GPT-3-Tables/table_39.csv")

    # Convert numeric columns safely
    for col in df.columns:
        try:
            df[col] = pd.to_numeric(df[col])
        except Exception:
            pass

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