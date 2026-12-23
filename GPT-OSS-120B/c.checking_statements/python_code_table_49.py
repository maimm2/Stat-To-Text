import pandas as pd

def print_result(statement_no: int, description: str, truth: bool, explanation: str):
    status = "TRUE" if truth else "FALSE"
    print(f"\nStatement {statement_no}: {status}")
    print(f"  - {description}")
    print(f"  - Explanation: {explanation}")

def stmt_1(df: pd.DataFrame):
    """1. All HR employees work at least 4 remote days per month."""
    hr = df[df["department"].str.lower() == "hr"]
    condition = hr["remote_days_month"] >= 4
    truth = condition.all()
    if truth:
        expl = f"All {len(hr)} HR employees have ≥4 remote days."
    else:
        viol = hr[~condition]
        expl = f"{len(viol)} HR employees have <4 remote days (values: {viol['remote_days_month'].tolist()})."
    return truth, expl

def stmt_2(df: pd.DataFrame):
    """2. All employees with a performance rating of 4.7 earn at least 7.6 k per month."""
    subset = df[df["performance_rating"] == 4.7]
    condition = subset["monthly_salary_k"] >= 7.6
    truth = condition.all()
    if truth:
        expl = f"All {len(subset)} employees with rating 4.7 earn ≥7.6k."
    else:
        viol = subset[~condition]
        expl = f"{len(viol)} such employees earn <7.6k (salaries: {viol['monthly_salary_k'].tolist()})."
    return truth, expl

def stmt_3(df: pd.DataFrame):
    """3. Every employee handling more than five active projects has a performance rating of 4.2 or lower."""
    subset = df[df["projects_active"] > 5]
    condition = subset["performance_rating"] <= 4.2
    truth = condition.all()
    if truth:
        expl = f"All {len(subset)} employees with >5 projects have rating ≤4.2."
    else:
        viol = subset[~condition]
        expl = f"{len(viol)} violate (ratings: {viol['performance_rating'].tolist()})."
    return truth, expl

def stmt_4(df: pd.DataFrame):
    """4. There exists at least one engineering employee whose monthly salary exceeds 10 k."""
    subset = df[df["department"].str.lower() == "engineering"]
    condition = subset["monthly_salary_k"] > 10
    truth = condition.any()
    if truth:
        expl = f"Found {condition.sum()} engineering employee(s) with salary >10k."
    else:
        expl = "No engineering employee earns >10k."
    return truth, expl

def stmt_5(df: pd.DataFrame):
    """5. There exists at least one finance employee with twelve or more remote work days per month."""
    subset = df[df["department"].str.lower() == "finance"]
    condition = subset["remote_days_month"] >= 12
    truth = condition.any()
    if truth:
        expl = f"Found {condition.sum()} finance employee(s) with ≥12 remote days."
    else:
        expl = "No finance employee has ≥12 remote days."
    return truth, expl

def stmt_6(df: pd.DataFrame):
    """6. Most employees (12 out of 15) have a performance rating of 4.0 or higher."""
    total = len(df)
    count = (df["performance_rating"] >= 4.0).sum()
    truth = total == 15 and count >= 12
    expl = f"{count} out of {total} employees have rating ≥4.0."
    return truth, expl

def stmt_7(df: pd.DataFrame):
    """7. Most employees (11 out of 15) have at least five years of experience."""
    total = len(df)
    count = (df["years_experience"] >= 5).sum()
    truth = total == 15 and count >= 11
    expl = f"{count} out of {total} employees have ≥5 years experience."
    return truth, expl

def stmt_8(df: pd.DataFrame):
    """8. If an employee works in marketing, then they are handling exactly two active projects."""
    subset = df[df["department"].str.lower() == "marketing"]
    condition = subset["projects_active"] == 2
    truth = condition.all()
    if truth:
        expl = f"All {len(subset)} marketing employees have exactly 2 active projects."
    else:
        viol = subset[~condition]
        expl = f"{len(viol)} marketing employees violate (projects: {viol['projects_active'].tolist()})."
    return truth, expl

def stmt_9(df: pd.DataFrame):
    """9. If an employee has twelve or more remote days in a month, then they belong to either the HR or finance department."""
    subset = df[df["remote_days_month"] >= 12]
    condition = subset["department"].str.lower().isin(["hr", "finance"])
    truth = condition.all()
    if truth:
        expl = f"All {len(subset)} employees with ≥12 remote days are in HR or Finance."
    else:
        viol = subset[~condition]
        expl = f"{len(viol)} violate (departments: {viol['department'].tolist()})."
    return truth, expl

def stmt_10(df: pd.DataFrame):
    """10. All HR employees have a performance rating of at least 3.7."""
    hr = df[df["department"].str.lower() == "hr"]
    condition = hr["performance_rating"] >= 3.7
    truth = condition.all()
    if truth:
        expl = f"All {len(hr)} HR employees have rating ≥3.7."
    else:
        viol = hr[~condition]
        expl = f"{len(viol)} HR employees have rating <3.7 (ratings: {viol['performance_rating'].tolist()})."
    return truth, expl

def stmt_11(df: pd.DataFrame):
    """11. No operations employee has a performance rating above 4.6."""
    ops = df[df["department"].str.lower() == "operations"]
    condition = ops["performance_rating"] > 4.6
    truth = not condition.any()
    if truth:
        expl = "No operations employee exceeds rating 4.6."
    else:
        viol = ops[condition]
        expl = f"{len(viol)} operations employee(s) exceed 4.6 (ratings: {viol['performance_rating'].tolist()})."
    return truth, expl

def stmt_12(df: pd.DataFrame):
    """12. No employee with fewer than three active projects has a performance rating above 4.5."""
    subset = df[df["projects_active"] < 3]
    condition = subset["performance_rating"] > 4.5
    truth = not condition.any()
    if truth:
        expl = "No employee with <3 projects exceeds rating 4.5."
    else:
        viol = subset[condition]
        expl = f"{len(viol)} violate (ratings: {viol['performance_rating'].tolist()})."
    return truth, expl

def stmt_13(df: pd.DataFrame):
    """13. There exists at least one employee with exactly six active projects and a performance rating of 4.0 or higher."""
    subset = df[(df["projects_active"] == 6) & (df["performance_rating"] >= 4.0)]
    truth = not subset.empty
    if truth:
        expl = f"Found {len(subset)} employee(s) meeting the criteria."
    else:
        expl = "No employee matches the criteria."
    return truth, expl

def stmt_14(df: pd.DataFrame):
    """14. All employees with more than nine years of experience earn a monthly salary below 7.0 k."""
    subset = df[df["years_experience"] > 9]
    condition = subset["monthly_salary_k"] < 7.0
    truth = condition.all()
    if truth:
        expl = f"All {len(subset)} employees with >9 years earn <7.0k."
    else:
        viol = subset[~condition]
        expl = f"{len(viol)} violate (salaries: {viol['monthly_salary_k'].tolist()})."
    return truth, expl

def stmt_15(df: pd.DataFrame):
    """15. All employees whose monthly salary is under 6.0 k have a performance rating below 4.0."""
    subset = df[df["monthly_salary_k"] < 6.0]
    condition = subset["performance_rating"] < 4.0
    truth = condition.all()
    if truth:
        expl = f"All {len(subset)} low‑salary employees have rating <4.0."
    else:
        viol = subset[~condition]
        expl = f"{len(viol)} violate (ratings: {viol['performance_rating'].tolist()})."
    return truth, expl

def stmt_16(df: pd.DataFrame):
    """16. Every department represented in the table includes at least one employee with a performance rating of 4.0 or higher."""
    dept_groups = df.groupby(df["department"].str.lower())
    missing = []
    for dept, group in dept_groups:
        if not (group["performance_rating"] >= 4.0).any():
            missing.append(dept)
    truth = len(missing) == 0
    if truth:
        expl = "All departments have at least one employee with rating ≥4.0."
    else:
        expl = f"Departments lacking such employee: {missing}."
    return truth, expl

def stmt_17(df: pd.DataFrame):
    """17. If an employee has exactly five active projects, then their number of remote days does not exceed 12."""
    subset = df[df["projects_active"] == 5]
    condition = subset["remote_days_month"] <= 12
    truth = condition.all()
    if truth:
        expl = f"All {len(subset)} employees with 5 projects have ≤12 remote days."
    else:
        viol = subset[~condition]
        expl = f"{len(viol)} violate (remote days: {viol['remote_days_month'].tolist()})."
    return truth, expl

def stmt_18(df: pd.DataFrame):
    """18. No finance employee works fewer than five remote days per month."""
    finance = df[df["department"].str.lower() == "finance"]
    condition = finance["remote_days_month"] < 5
    truth = not condition.any()
    if truth:
        expl = "All finance employees have ≥5 remote days."
    else:
        viol = finance[condition]
        expl = f"{len(viol)} finance employee(s) have <5 remote days (values: {viol['remote_days_month'].tolist()})."
    return truth, expl

def stmt_19(df: pd.DataFrame):
    """19. There exists at least one employee with exactly 4.5 years of experience and a performance rating above 4.0."""
    subset = df[(df["years_experience"] == 4.5) & (df["performance_rating"] > 4.0)]
    truth = not subset.empty
    if truth:
        expl = f"Found {len(subset)} employee(s) with 4.5 years experience and rating >4.0."
    else:
        expl = "No employee matches the criteria."
    return truth, expl

def stmt_20(df: pd.DataFrame):
    """20. All employees with fourteen remote days per month belong to the HR department."""
    subset = df[df["remote_days_month"] == 14]
    condition = subset["department"].str.lower() == "hr"
    truth = condition.all()
    if truth:
        expl = f"All {len(subset)} employees with 14 remote days are in HR."
    else:
        viol = subset[~condition]
        expl = f"{len(viol)} violate (departments: {viol['department'].tolist()})."
    return truth, expl

def main():
    df = pd.read_csv("./GPT-3-Tables/table_49.csv")
    # Convert numeric columns safely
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