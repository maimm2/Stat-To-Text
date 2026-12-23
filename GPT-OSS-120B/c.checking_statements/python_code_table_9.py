import pandas as pd

def print_result(statement_no: int, description: str, truth: bool, explanation: str):
    status = "TRUE" if truth else "FALSE"
    print(f"\nStatement {statement_no}: {status}")
    print(f"  - {description}")
    print(f"  - Explanation: {explanation}")

def stmt_1(df: pd.DataFrame):
    """1. All engineering employees have between 4 and 14 remote days per month."""
    eng = df[df["department"].str.lower() == "engineering"]
    condition = eng["remote_days_month"].between(4, 14, inclusive="both")
    truth = condition.all()
    if truth:
        expl = f"All {len(eng)} engineering employees have remote days in [4,14]."
    else:
        viol = eng[~condition]
        expl = f"{len(viol)} engineering employees violate the range (values: {viol['remote_days_month'].tolist()})."
    return truth, expl

def stmt_2(df: pd.DataFrame):
    """2. All employees with a performance rating of 4.9 have remote days less than 10."""
    high = df[df["performance_rating"] == 4.9]
    condition = high["remote_days_month"] < 10
    truth = condition.all()
    if truth:
        expl = f"All {len(high)} employees with rating 4.9 have remote days <10."
    else:
        viol = high[~condition]
        expl = f"{len(viol)} employees with rating 4.9 have remote days >=10 (values: {viol['remote_days_month'].tolist()})."
    return truth, expl

def stmt_3(df: pd.DataFrame):
    """3. All employees with years_experience greater than 12 have performance rating at least 4.0."""
    senior = df[df["years_experience"] > 12]
    condition = senior["performance_rating"] >= 4.0
    truth = condition.all()
    if truth:
        expl = f"All {len(senior)} employees with >12 years experience have rating >=4.0."
    else:
        viol = senior[~condition]
        expl = f"{len(viol)} senior employees have rating <4.0 (ratings: {viol['performance_rating'].tolist()})."
    return truth, expl

def stmt_4(df: pd.DataFrame):
    """4. There exists at least one finance employee with monthly salary above 8.0k."""
    finance_high = df[(df["department"].str.lower() == "finance") & (df["monthly_salary_k"] > 8.0)]
    truth = not finance_high.empty
    if truth:
        expl = f"Found {len(finance_high)} finance employee(s) with salary >8.0k."
    else:
        expl = "No finance employee with salary >8.0k found."
    return truth, expl

def stmt_5(df: pd.DataFrame):
    """5. There exists at least one marketing employee with performance rating below 4."""
    marketing_low = df[(df["department"].str.lower() == "marketing") & (df["performance_rating"] < 4)]
    truth = not marketing_low.empty
    if truth:
        expl = f"Found {len(marketing_low)} marketing employee(s) with rating <4."
    else:
        expl = "No marketing employee with rating <4 found."
    return truth, expl

def stmt_6(df: pd.DataFrame):
    """6. Most employees have a performance rating of at least 4.2."""
    total = len(df)
    count = (df["performance_rating"] >= 4.2).sum()
    truth = count > total / 2
    expl = f"{count}/{total} employees ({count/total:.1%}) have rating >=4.2."
    return truth, expl

def stmt_7(df: pd.DataFrame):
    """7. Most employees have remote days of 8 or more."""
    total = len(df)
    count = (df["remote_days_month"] >= 8).sum()
    truth = count > total / 2
    expl = f"{count}/{total} employees ({count/total:.1%}) have remote days >=8."
    return truth, expl

def stmt_8(df: pd.DataFrame):
    """8. No employee in operations has a monthly salary below 6.0k."""
    ops = df[df["department"].str.lower() == "operations"]
    condition = ops["monthly_salary_k"] >= 6.0
    truth = condition.all()
    if truth:
        expl = f"All {len(ops)} operations employees have salary >=6.0k."
    else:
        viol = ops[~condition]
        expl = f"{len(viol)} operations employees have salary <6.0k (values: {viol['monthly_salary_k'].tolist()})."
    return truth, expl

def stmt_9(df: pd.DataFrame):
    """9. If an employee has more than 5 projects active, then their performance rating is at least 4.2."""
    many_proj = df[df["projects_active"] > 5]
    condition = many_proj["performance_rating"] >= 4.2
    truth = condition.all()
    if truth:
        expl = f"All {len(many_proj)} employees with >5 projects have rating >=4.2."
    else:
        viol = many_proj[~condition]
        expl = f"{len(viol)} employees with >5 projects have rating <4.2 (ratings: {viol['performance_rating'].tolist()})."
    return truth, expl

def stmt_10(df: pd.DataFrame):
    """10. If an employee's years_experience is less than 2, then their performance rating is at least 4.9."""
    junior = df[df["years_experience"] < 2]
    condition = junior["performance_rating"] >= 4.9
    truth = condition.all()
    if truth:
        expl = f"All {len(junior)} employees with <2 years experience have rating >=4.9."
    else:
        viol = junior[~condition]
        expl = f"{len(viol)} junior employees have rating <4.9 (ratings: {viol['performance_rating'].tolist()})."
    return truth, expl

def stmt_11(df: pd.DataFrame):
    """11. If an employee works in marketing, then their monthly salary is at most 8.7k."""
    marketing = df[df["department"].str.lower() == "marketing"]
    condition = marketing["monthly_salary_k"] <= 8.7
    truth = condition.all()
    if truth:
        expl = f"All {len(marketing)} marketing employees have salary <=8.7k."
    else:
        viol = marketing[~condition]
        expl = f"{len(viol)} marketing employees have salary >8.7k (values: {viol['monthly_salary_k'].tolist()})."
    return truth, expl

def stmt_12(df: pd.DataFrame):
    """12. If an employee's monthly salary exceeds 9k, then they are in HR."""
    high_salary = df[df["monthly_salary_k"] > 9.0]
    condition = high_salary["department"].str.lower() == "hr"
    truth = condition.all()
    if truth:
        expl = f"All {len(high_salary)} employees with salary >9k are in HR."
    else:
        viol = high_salary[~condition]
        expl = f"{len(viol)} high‑salary employees are not in HR (departments: {viol['department'].tolist()})."
    return truth, expl

def stmt_13(df: pd.DataFrame):
    """13. There exists at least one employee with exactly 2 projects active and a performance rating of 4.2."""
    subset = df[(df["projects_active"] == 2) & (df["performance_rating"] == 4.2)]
    truth = not subset.empty
    if truth:
        expl = f"Found {len(subset)} employee(s) matching the criteria."
    else:
        expl = "No employee with 2 projects and rating 4.2 found."
    return truth, expl

def stmt_14(df: pd.DataFrame):
    """14. There exists at least one employee with remote days equal to 14 and a performance rating of 4.2."""
    subset = df[(df["remote_days_month"] == 14) & (df["performance_rating"] == 4.2)]
    truth = not subset.empty
    if truth:
        expl = f"Found {len(subset)} employee(s) matching the criteria."
    else:
        expl = "No employee with remote days 14 and rating 4.2 found."
    return truth, expl

def stmt_15(df: pd.DataFrame):
    """15. All employees with a performance rating of 4.7 have years_experience of at least 3.2."""
    rating_47 = df[df["performance_rating"] == 4.7]
    condition = rating_47["years_experience"] >= 3.2
    truth = condition.all()
    if truth:
        expl = f"All {len(rating_47)} employees with rating 4.7 have >=3.2 years experience."
    else:
        viol = rating_47[~condition]
        expl = f"{len(viol)} employees with rating 4.7 have <3.2 years (values: {viol['years_experience'].tolist()})."
    return truth, expl

def stmt_16(df: pd.DataFrame):
    """16. No HR employee has fewer than 2 projects active."""
    hr = df[df["department"].str.lower() == "hr"]
    condition = hr["projects_active"] >= 2
    truth = condition.all()
    if truth:
        expl = f"All {len(hr)} HR employees have >=2 projects."
    else:
        viol = hr[~condition]
        expl = f"{len(viol)} HR employees have <2 projects (values: {viol['projects_active'].tolist()})."
    return truth, expl

def stmt_17(df: pd.DataFrame):
    """17. All employees with remote days of 4 have a performance rating of at least 4.7."""
    rd4 = df[df["remote_days_month"] == 4]
    condition = rd4["performance_rating"] >= 4.7
    truth = condition.all()
    if truth:
        expl = f"All {len(rd4)} employees with 4 remote days have rating >=4.7."
    else:
        viol = rd4[~condition]
        expl = f"{len(viol)} employees with 4 remote days have rating <4.7 (ratings: {viol['performance_rating'].tolist()})."
    return truth, expl

def stmt_18(df: pd.DataFrame):
    """18. There exists at least one engineering employee with exactly 5 projects active."""
    subset = df[(df["department"].str.lower() == "engineering") & (df["projects_active"] == 5)]
    truth = not subset.empty
    if truth:
        expl = f"Found {len(subset)} engineering employee(s) with 5 projects."
    else:
        expl = "No engineering employee with exactly 5 projects found."
    return truth, expl

def stmt_19(df: pd.DataFrame):
    """19. Most employees have a monthly salary of 8k or less."""
    total = len(df)
    count = (df["monthly_salary_k"] <= 8.0).sum()
    truth = count > total / 2
    expl = f"{count}/{total} employees ({count/total:.1%}) have salary <=8.0k."
    return truth, expl

def stmt_20(df: pd.DataFrame):
    """20. If an employee has exactly 3 projects active, then their remote days are at most 8."""
    three_proj = df[df["projects_active"] == 3]
    condition = three_proj["remote_days_month"] <= 8
    truth = condition.all()
    if truth:
        expl = f"All {len(three_proj)} employees with 3 projects have remote days <=8."
    else:
        viol = three_proj[~condition]
        expl = f"{len(viol)} employees with 3 projects have remote days >8 (values: {viol['remote_days_month'].tolist()})."
    return truth, expl

def main():
    df = pd.read_csv("./GPT-3-Tables/table_9.csv")
    # Convert numeric columns
    numeric_cols = ["years_experience", "monthly_salary_k", "projects_active", "performance_rating", "remote_days_month"]
    for col in numeric_cols:
        df[col] = pd.to_numeric(df[col], errors="coerce")
    # Ensure department is string
    df["department"] = df["department"].astype(str).str.strip()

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