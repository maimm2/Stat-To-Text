import pandas as pd

def print_result(statement_no: int, description: str, truth: bool, explanation: str):
    status = "TRUE" if truth else "FALSE"
    print(f"\nStatement {statement_no}: {status}")
    print(f"  - {description}")
    print(f"  - Explanation: {explanation}")

def stmt_1(df: pd.DataFrame):
    """1. All employees in engineering have at least 4 projects active."""
    eng = df[df["department"] == "engineering"]
    condition = eng["projects_active"] >= 4
    truth = condition.all()
    if truth:
        expl = f"All {len(eng)} engineering employees have at least 4 projects active."
    else:
        viol = eng[~condition]
        expl = f"{len(viol)} engineering employees violate the rule (projects_active: {', '.join(map(str, viol['projects_active'].tolist()))})."
    return truth, expl

def stmt_2(df: pd.DataFrame):
    """2. All employees in hr have performance rating of 4.2 or higher."""
    hr = df[df["department"] == "hr"]
    condition = hr["performance_rating"] >= 4.2
    truth = condition.all()
    if truth:
        expl = f"All {len(hr)} HR employees have performance rating >= 4.2."
    else:
        viol = hr[~condition]
        expl = f"{len(viol)} HR employees violate the rule (ratings: {', '.join(map(str, viol['performance_rating'].tolist()))})."
    return truth, expl

def stmt_3(df: pd.DataFrame):
    """3. There exists at least one employee with more than 10 years of experience."""
    truth = (df["years_experience"] > 10).any()
    if truth:
        expl = "At least one employee has more than 10 years of experience."
    else:
        expl = "No employee has more than 10 years of experience."
    return truth, expl

def stmt_4(df: pd.DataFrame):
    """4. Most employees have remote days per month of 8 or fewer."""
    total = len(df)
    count = (df["remote_days_month"] <= 8).sum()
    truth = count > total / 2
    if truth:
        expl = f"{count} out of {total} employees have remote days <= 8, which is more than half."
    else:
        expl = f"{count} out of {total} employees have remote days <= 8, which is not more than half."
    return truth, expl

def stmt_5(df: pd.DataFrame):
    """5. No employee has a monthly salary of less than 5.0k."""
    truth = (df["monthly_salary_k"] >= 5.0).all()
    if truth:
        expl = "All employees have a monthly salary of at least 5.0k."
    else:
        viol = df[df["monthly_salary_k"] < 5.0]
        expl = f"{len(viol)} employees have salary less than 5.0k (values: {', '.join(map(str, viol['monthly_salary_k'].tolist()))})."
    return truth, expl

def stmt_6(df: pd.DataFrame):
    """6. All employees with performance rating of 4.7 have at least 2 projects active."""
    pr = df[df["performance_rating"] == 4.7]
    condition = pr["projects_active"] >= 2
    truth = condition.all()
    if truth:
        expl = f"All {len(pr)} employees with rating 4.7 have at least 2 projects active."
    else:
        viol = pr[~condition]
        expl = f"{len(viol)} employees with rating 4.7 violate the rule (projects_active: {', '.join(map(str, viol['projects_active'].tolist()))})."
    return truth, expl

def stmt_7(df: pd.DataFrame):
    """7. There exists at least one employee in finance with remote days greater than 10."""
    truth = ((df["department"] == "finance") & (df["remote_days_month"] > 10)).any()
    if truth:
        expl = "At least one finance employee has remote days greater than 10."
    else:
        expl = "No finance employee has remote days greater than 10."
    return truth, expl

def stmt_8(df: pd.DataFrame):
    """8. If an employee works in operations, then their years of experience is less than 7."""
    ops = df[df["department"] == "operations"]
    condition = ops["years_experience"] < 7
    truth = condition.all()
    if truth:
        expl = f"All {len(ops)} operations employees have years of experience less than 7."
    else:
        viol = ops[~condition]
        expl = f"{len(viol)} operations employees violate the rule (years_experience: {', '.join(map(str, viol['years_experience'].tolist()))})."
    return truth, expl

def stmt_9(df: pd.DataFrame):
    """9. All employees in marketing have monthly salary between 5.0k and 8.7k."""
    mkt = df[df["department"] == "marketing"]
    condition = mkt["monthly_salary_k"].between(5.0, 8.7, inclusive="both")
    truth = condition.all()
    if truth:
        expl = f"All {len(mkt)} marketing employees have salary between 5.0k and 8.7k."
    else:
        viol = mkt[~condition]
        expl = f"{len(viol)} marketing employees violate the rule (salaries: {', '.join(map(str, viol['monthly_salary_k'].tolist()))})."
    return truth, expl

def stmt_10(df: pd.DataFrame):
    """10. There exists at least one employee with remote days of 14 and salary above 7.0k."""
    truth = ((df["remote_days_month"] == 14) & (df["monthly_salary_k"] > 7.0)).any()
    if truth:
        expl = "At least one employee has remote days of 14 and salary above 7.0k."
    else:
        expl = "No employee has remote days of 14 and salary above 7.0k."
    return truth, expl

def stmt_11(df: pd.DataFrame):
    """11. All employees with monthly salary above 10k are in hr."""
    high_salary = df[df["monthly_salary_k"] > 10]
    condition = high_salary["department"] == "hr"
    truth = condition.all()
    if truth:
        expl = f"All {len(high_salary)} employees with salary >10k are in HR."
    else:
        viol = high_salary[~condition]
        expl = f"{len(viol)} employees with salary >10k are not in HR (departments: {', '.join(viol['department'].unique())})."
    return truth, expl

def stmt_12(df: pd.DataFrame):
    """12. All employees with performance rating of 4.2 have remote days of 6 or more."""
    pr = df[df["performance_rating"] == 4.2]
    condition = pr["remote_days_month"] >= 6
    truth = condition.all()
    if truth:
        expl = f"All {len(pr)} employees with rating 4.2 have remote days >= 6."
    else:
        viol = pr[~condition]
        expl = f"{len(viol)} employees with rating 4.2 violate the rule (remote_days: {', '.join(map(str, viol['remote_days_month'].tolist()))})."
    return truth, expl

def stmt_13(df: pd.DataFrame):
    """13. There exists at least one employee with performance rating of 3.8."""
    truth = (df["performance_rating"] == 3.8).any()
    if truth:
        expl = "At least one employee has performance rating 3.8."
    else:
        expl = "No employee has performance rating 3.8."
    return truth, expl

def stmt_14(df: pd.DataFrame):
    """14. All employees with more than 5 projects active have salary less than 8k."""
    many_proj = df[df["projects_active"] > 5]
    condition = many_proj["monthly_salary_k"] < 8.0
    truth = condition.all()
    if truth:
        expl = f"All {len(many_proj)} employees with >5 projects have salary <8k."
    else:
        viol = many_proj[~condition]
        expl = f"{len(viol)} employees with >5 projects have salary >=8k (salaries: {', '.join(map(str, viol['monthly_salary_k'].tolist()))})."
    return truth, expl

def stmt_15(df: pd.DataFrame):
    """15. All employees in finance have salary between 7.2k and 8.7k."""
    fin = df[df["department"] == "finance"]
    condition = fin["monthly_salary_k"].between(7.2, 8.7, inclusive="both")
    truth = condition.all()
    if truth:
        expl = f"All {len(fin)} finance employees have salary between 7.2k and 8.7k."
    else:
        viol = fin[~condition]
        expl = f"{len(viol)} finance employees violate the rule (salaries: {', '.join(map(str, viol['monthly_salary_k'].tolist()))})."
    return truth, expl

def stmt_16(df: pd.DataFrame):
    """16. All employees with remote days of 5 have salary of 8.6k."""
    rd5 = df[df["remote_days_month"] == 5]
    condition = rd5["monthly_salary_k"] == 8.6
    truth = condition.all()
    if truth:
        expl = f"All {len(rd5)} employees with remote days 5 have salary 8.6k."
    else:
        viol = rd5[~condition]
        expl = f"{len(viol)} employees with remote days 5 have salary {', '.join(map(str, viol['monthly_salary_k'].tolist()))}."
    return truth, expl

def stmt_17(df: pd.DataFrame):
    """17. There exists at least one employee with performance rating of 4.9."""
    truth = (df["performance_rating"] == 4.9).any()
    if truth:
        expl = "At least one employee has performance rating 4.9."
    else:
        expl = "No employee has performance rating 4.9."
    return truth, expl

def stmt_18(df: pd.DataFrame):
    """18. All employees with years of experience less than 2 have remote days of 5 or fewer."""
    young = df[df["years_experience"] < 2]
    condition = young["remote_days_month"] <= 5
    truth = condition.all()
    if truth:
        expl = f"All {len(young)} employees with <2 years experience have remote days <=5."
    else:
        viol = young[~condition]
        expl = f"{len(viol)} employees with <2 years experience violate the rule (remote_days: {', '.join(map(str, viol['remote_days_month'].tolist()))})."
    return truth, expl

def stmt_19(df: pd.DataFrame):
    """19. All employees with performance rating of 4.8 have remote days of 4 or fewer."""
    pr = df[df["performance_rating"] == 4.8]
    condition = pr["remote_days_month"] <= 4
    truth = condition.all()
    if truth:
        expl = f"All {len(pr)} employees with rating 4.8 have remote days <=4."
    else:
        viol = pr[~condition]
        expl = f"{len(viol)} employees with rating 4.8 violate the rule (remote_days: {', '.join(map(str, viol['remote_days_month'].tolist()))})."
    return truth, expl

def stmt_20(df: pd.DataFrame):
    """20. All employees with salary between 6.0k and 7.0k have remote days of 4 or more."""
    sal_range = df[df["monthly_salary_k"].between(6.0, 7.0, inclusive="both")]
    condition = sal_range["remote_days_month"] >= 4
    truth = condition.all()
    if truth:
        expl = f"All {len(sal_range)} employees with salary between 6.0k and 7.0k have remote days >=4."
    else:
        viol = sal_range[~condition]
        expl = f"{len(viol)} employees with salary between 6.0k and 7.0k violate the rule (remote_days: {', '.join(map(str, viol['remote_days_month'].tolist()))})."
    return truth, expl

def main():
    df = pd.read_csv("/content/drive/MyDrive/PhD2020/Year6/Spring2026/RA2026/July_Final_Setup_Results/GPT-3-Tables/table_9.csv")

    # Convert numeric columns
    numeric_cols = ["years_experience", "monthly_salary_k", "projects_active", "performance_rating", "remote_days_month"]
    for col in numeric_cols:
        df[col] = pd.to_numeric(df[col], errors="coerce")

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