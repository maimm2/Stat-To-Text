import pandas as pd

def print_result(statement_no: int, description: str, truth: bool, explanation: str):
    status = "TRUE" if truth else "FALSE"
    print(f"\nStatement {statement_no}: {status}")
    print(f"  - {description}")
    print(f"  - Explanation: {explanation}")

def stmt_1(df: pd.DataFrame):
    """1. All HR employees have a monthly salary between 5.5k and 8.0k inclusive."""
    hr = df[df["department"] == "HR"]
    if hr.empty:
        return True, "No HR employees to check."
    condition = hr["monthly_salary_k"].between(5.5, 8.0, inclusive="both")
    truth = condition.all()
    if truth:
        expl = f"All {len(hr)} HR employees satisfy the salary range."
    else:
        viol = hr[~condition]
        expl = f"{len(viol)} HR employees violate the range (salaries: {', '.join(map(str, viol['monthly_salary_k']))})."
    return truth, expl

def stmt_2(df: pd.DataFrame):
    """2. No finance employee has a monthly salary less than 7.3k."""
    fin = df[df["department"] == "Finance"]
    if fin.empty:
        return True, "No finance employees to check."
    condition = fin["monthly_salary_k"] >= 7.3
    truth = condition.all()
    if truth:
        expl = f"All {len(fin)} finance employees earn >=7.3k."
    else:
        viol = fin[~condition]
        expl = f"{len(viol)} finance employees earn less (salaries: {', '.join(map(str, viol['monthly_salary_k']))})."
    return truth, expl

def stmt_3(df: pd.DataFrame):
    """3. Most employees have a performance rating of 4.0 or higher."""
    prop = (df["performance_rating"] >= 4.0).mean()
    truth = prop > 0.5
    expl = f"{prop:.1%} of employees have rating >=4.0."
    return truth, expl

def stmt_4(df: pd.DataFrame):
    """4. There exists at least one marketing employee with a monthly salary above 10k."""
    marketing = df[df["department"] == "Marketing"]
    condition = marketing["monthly_salary_k"] > 10
    truth = condition.any()
    if truth:
        expl = "At least one marketing employee earns >10k."
    else:
        expl = "No marketing employee earns >10k."
    return truth, expl

def stmt_5(df: pd.DataFrame):
    """5. All engineering employees work exactly 4 remote days per month."""
    eng = df[df["department"] == "Engineering"]
    if eng.empty:
        return True, "No engineering employees to check."
    condition = eng["remote_days_month"] == 4
    truth = condition.all()
    if truth:
        expl = f"All {len(eng)} engineering employees have 4 remote days."
    else:
        viol = eng[~condition]
        expl = f"{len(viol)} engineering employees differ (remote days: {', '.join(map(str, viol['remote_days_month']))})."
    return truth, expl

def stmt_6(df: pd.DataFrame):
    """6. If an employee has a performance rating of 4.9, then they are in HR and have at least 6 active projects."""
    subset = df[df["performance_rating"] == 4.9]
    if subset.empty:
        return True, "No employee with rating 4.9."
    condition = (subset["department"] == "HR") & (subset["projects_active"] >= 6)
    truth = condition.all()
    if truth:
        expl = f"All {len(subset)} employees with rating 4.9 are HR with >=6 projects."
    else:
        viol = subset[~condition]
        expl = f"{len(viol)} employees with rating 4.9 violate (dept/project: {list(zip(viol['department'], viol['projects_active']))})."
    return truth, expl

def stmt_7(df: pd.DataFrame):
    """7. Employees with more than 10 years of experience earn a monthly salary of at least 6.0k."""
    senior = df[df["years_experience"] > 10]
    if senior.empty:
        return True, "No employee with >10 years experience."
    condition = senior["monthly_salary_k"] >= 6.0
    truth = condition.all()
    if truth:
        expl = f"All {len(senior)} senior employees earn >=6.0k."
    else:
        viol = senior[~condition]
        expl = f"{len(viol)} senior employees earn less (salaries: {', '.join(map(str, viol['monthly_salary_k']))})."
    return truth, expl

def stmt_8(df: pd.DataFrame):
    """8. No operations employee has a performance rating below 3.9."""
    ops = df[df["department"] == "Operations"]
    if ops.empty:
        return True, "No operations employees to check."
    condition = ops["performance_rating"] >= 3.9
    truth = condition.all()
    if truth:
        expl = f"All {len(ops)} operations employees have rating >=3.9."
    else:
        viol = ops[~condition]
        expl = f"{len(viol)} operations employees have lower rating (ratings: {', '.join(map(str, viol['performance_rating']))})."
    return truth, expl

def stmt_9(df: pd.DataFrame):
    """9. Most departments have an average of at least 7 remote work days per month."""
    dept_means = df.groupby("department")["remote_days_month"].mean()
    prop = (dept_means >= 7).mean()
    truth = prop > 0.5
    expl = f"{prop:.1%} of departments have avg remote days >=7 (means: {dept_means.to_dict()})."
    return truth, expl

def stmt_10(df: pd.DataFrame):
    """10. There exists at least one employee with exactly 2 active projects and a monthly salary above 7k."""
    condition = (df["projects_active"] == 2) & (df["monthly_salary_k"] > 7)
    truth = condition.any()
    expl = "Found such an employee." if truth else "No employee matches both criteria."
    return truth, expl

def stmt_11(df: pd.DataFrame):
    """11. All employees with a monthly salary above 10k belong to either finance or marketing."""
    high = df[df["monthly_salary_k"] > 10]
    if high.empty:
        return True, "No employee earns >10k."
    condition = high["department"].isin(["Finance", "Marketing"])
    truth = condition.all()
    if truth:
        expl = f"All {len(high)} high‑salary employees are in Finance or Marketing."
    else:
        viol = high[~condition]
        expl = f"{len(viol)} high‑salary employees are in other departments ({', '.join(viol['department'].unique())})."
    return truth, expl

def stmt_12(df: pd.DataFrame):
    """12. If an employee works in finance, they have at least 3 active projects."""
    fin = df[df["department"] == "Finance"]
    if fin.empty:
        return True, "No finance employees to check."
    condition = fin["projects_active"] >= 3
    truth = condition.all()
    if truth:
        expl = f"All {len(fin)} finance employees have >=3 projects."
    else:
        viol = fin[~condition]
        expl = f"{len(viol)} finance employees have fewer projects (counts: {', '.join(map(str, viol['projects_active']))})."
    return truth, expl

def stmt_13(df: pd.DataFrame):
    """13. Most employees have at least 6 remote work days per month."""
    prop = (df["remote_days_month"] >= 6).mean()
    truth = prop > 0.5
    expl = f"{prop:.1%} of employees have >=6 remote days."
    return truth, expl

def stmt_14(df: pd.DataFrame):
    """14. There exists at least one employee with 12 remote days and a performance rating of 4.0."""
    condition = (df["remote_days_month"] == 12) & (df["performance_rating"] == 4.0)
    truth = condition.any()
    expl = "Found such an employee." if truth else "No employee matches both criteria."
    return truth, expl

def stmt_15(df: pd.DataFrame):
    """15. All marketing employees have less than 5 years of experience."""
    marketing = df[df["department"] == "Marketing"]
    if marketing.empty:
        return True, "No marketing employees to check."
    condition = marketing["years_experience"] < 5
    truth = condition.all()
    if truth:
        expl = f"All {len(marketing)} marketing employees have <5 years experience."
    else:
        viol = marketing[~condition]
        expl = f"{len(viol)} marketing employees have >=5 years (years: {', '.join(map(str, viol['years_experience']))})."
    return truth, expl

def stmt_16(df: pd.DataFrame):
    """16. No engineering employee has a performance rating above 4.5."""
    eng = df[df["department"] == "Engineering"]
    if eng.empty:
        return True, "No engineering employees to check."
    condition = eng["performance_rating"] <= 4.5
    truth = condition.all()
    if truth:
        expl = f"All {len(eng)} engineering employees have rating <=4.5."
    else:
        viol = eng[~condition]
        expl = f"{len(viol)} engineering employees exceed 4.5 (ratings: {', '.join(map(str, viol['performance_rating']))})."
    return truth, expl

def stmt_17(df: pd.DataFrame):
    """17. Most employees with a performance rating of 4.5 or higher earn a monthly salary of at least 8k."""
    subset = df[df["performance_rating"] >= 4.5]
    if subset.empty:
        return True, "No employees with rating >=4.5."
    prop = (subset["monthly_salary_k"] >= 8.0).mean()
    truth = prop > 0.5
    expl = f"{prop:.1%} of high‑rating employees earn >=8k (count: {len(subset)})."
    return truth, expl

def stmt_18(df: pd.DataFrame):
    """18. If an employee has exactly 6 active projects, they are in HR, operations, or finance."""
    six = df[df["projects_active"] == 6]
    if six.empty:
        return True, "No employee with exactly 6 projects."
    condition = six["department"].isin(["HR", "Operations", "Finance"])
    truth = condition.all()
    if truth:
        expl = f"All {len(six)} employees with 6 projects are in allowed departments."
    else:
        viol = six[~condition]
        expl = f"{len(viol)} employees with 6 projects are in other departments ({', '.join(viol['department'].unique())})."
    return truth, expl

def stmt_19(df: pd.DataFrame):
    """19. All employees with less than 5 years of experience have a monthly salary of at most 10.5k."""
    junior = df[df["years_experience"] < 5]
    if junior.empty:
        return True, "No employee with <5 years experience."
    condition = junior["monthly_salary_k"] <= 10.5
    truth = condition.all()
    if truth:
        expl = f"All {len(junior)} junior employees earn <=10.5k."
    else:
        viol = junior[~condition]
        expl = f"{len(viol)} junior employees earn more (salaries: {', '.join(map(str, viol['monthly_salary_k']))})."
    return truth, expl

def stmt_20(df: pd.DataFrame):
    """20. No HR employee has a monthly salary above 8.0k."""
    hr = df[df["department"] == "HR"]
    if hr.empty:
        return True, "No HR employees to check."
    condition = hr["monthly_salary_k"] <= 8.0
    truth = condition.all()
    if truth:
        expl = f"All {len(hr)} HR employees earn <=8.0k."
    else:
        viol = hr[~condition]
        expl = f"{len(viol)} HR employees earn >8.0k (salaries: {', '.join(map(str, viol['monthly_salary_k']))})."
    return truth, expl

def main():
    df = pd.read_csv("./GPT-3-Tables/table_99.csv")
    # Convert numeric columns safely
    for col in ["years_experience", "monthly_salary_k", "projects_active", "performance_rating", "remote_days_month"]:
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