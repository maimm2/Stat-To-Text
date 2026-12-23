import pandas as pd

def print_result(statement_no: int, description: str, truth: bool, explanation: str):
    status = "TRUE" if truth else "FALSE"
    print(f"\nStatement {statement_no}: {status}")
    print(f"  - {description}")
    print(f"  - Explanation: {explanation}")

def stmt_1(df: pd.DataFrame):
    """1. All finance department employees have at least two active projects."""
    finance = df[df["department"].str.lower() == "finance"]
    condition = finance["projects_active"] >= 2
    truth = condition.all()
    if truth:
        expl = f"All {len(finance)} finance employees have ≥2 active projects."
    else:
        viol = finance[~condition]
        expl = f"{len(viol)} finance employees have <2 active projects (ids: {', '.join(map(str, viol['employee_id']))})."
    return truth, expl

def stmt_2(df: pd.DataFrame):
    """2. There is at least one employee with a performance rating of 4.9."""
    mask = df["performance_rating"] == 4.9
    truth = mask.any()
    if truth:
        expl = f"Found {mask.sum()} employee(s) with rating 4.9."
    else:
        expl = "No employee has a rating of 4.9."
    return truth, expl

def stmt_3(df: pd.DataFrame):
    """3. Most employees have a performance rating of at least 4.0."""
    total = len(df)
    good = (df["performance_rating"] >= 4.0).sum()
    truth = good / total > 0.5
    expl = f"{good}/{total} ({good/total:.1%}) have rating ≥4.0."
    return truth, expl

def stmt_4(df: pd.DataFrame):
    """4. No marketing employee earns a monthly salary less than 9.0k."""
    marketing = df[df["department"].str.lower() == "marketing"]
    condition = marketing["monthly_salary_k"] >= 9.0
    truth = condition.all()
    if truth:
        expl = f"All {len(marketing)} marketing employees earn ≥9.0k."
    else:
        viol = marketing[~condition]
        expl = f"{len(viol)} marketing employees earn <9.0k (ids: {', '.join(map(str, viol['employee_id']))})."
    return truth, expl

def stmt_5(df: pd.DataFrame):
    """5. All engineering employees work remotely at least four days each month."""
    eng = df[df["department"].str.lower() == "engineering"]
    condition = eng["remote_days_month"] >= 4
    truth = condition.all()
    if truth:
        expl = f"All {len(eng)} engineering employees have ≥4 remote days."
    else:
        viol = eng[~condition]
        expl = f"{len(viol)} engineering employees have <4 remote days (ids: {', '.join(map(str, viol['employee_id']))})."
    return truth, expl

def stmt_6(df: pd.DataFrame):
    """6. If an employee's performance rating is 4.9, then they have exactly two active projects."""
    subset = df[df["performance_rating"] == 4.9]
    condition = subset["projects_active"] == 2
    truth = condition.all()
    if truth:
        expl = f"All {len(subset)} employees with rating 4.9 have exactly 2 active projects."
    else:
        viol = subset[~condition]
        expl = f"{len(viol)} such employee(s) do not have 2 projects (ids: {', '.join(map(str, viol['employee_id']))})."
    return truth, expl

def stmt_7(df: pd.DataFrame):
    """7. All employees with more than 10 years of experience have a performance rating of at least 4.1."""
    senior = df[df["years_experience"] > 10]
    condition = senior["performance_rating"] >= 4.1
    truth = condition.all()
    if truth:
        expl = f"All {len(senior)} employees with >10 years have rating ≥4.1."
    else:
        viol = senior[~condition]
        expl = f"{len(viol)} senior employee(s) have rating <4.1 (ids: {', '.join(map(str, viol['employee_id']))})."
    return truth, expl

def stmt_8(df: pd.DataFrame):
    """8. There is at least one HR employee with exactly five remote days per month."""
    hr = df[df["department"].str.lower() == "hr"]
    mask = hr["remote_days_month"] == 5
    truth = mask.any()
    if truth:
        expl = f"Found {mask.sum()} HR employee(s) with exactly 5 remote days."
    else:
        expl = "No HR employee has exactly 5 remote days."
    return truth, expl

def stmt_9(df: pd.DataFrame):
    """9. Most employees have five or more remote days per month."""
    total = len(df)
    good = (df["remote_days_month"] >= 5).sum()
    truth = good / total > 0.5
    expl = f"{good}/{total} ({good/total:.1%}) have ≥5 remote days."
    return truth, expl

def stmt_10(df: pd.DataFrame):
    """10. If an employee's monthly salary exceeds 10k, then they work in marketing or operations."""
    high_paid = df[df["monthly_salary_k"] > 10.0]
    condition = high_paid["department"].str.lower().isin(["marketing", "operations"])
    truth = condition.all()
    if truth:
        expl = f"All {len(high_paid)} employees earning >10k work in marketing or operations."
    else:
        viol = high_paid[~condition]
        expl = f"{len(viol)} high‑salary employee(s) are in other departments (ids: {', '.join(map(str, viol['employee_id']))})."
    return truth, expl

def stmt_11(df: pd.DataFrame):
    """11. All finance employees have a performance rating of at least 3.7."""
    finance = df[df["department"].str.lower() == "finance"]
    condition = finance["performance_rating"] >= 3.7
    truth = condition.all()
    if truth:
        expl = f"All {len(finance)} finance employees have rating ≥3.7."
    else:
        viol = finance[~condition]
        expl = f"{len(viol)} finance employee(s) have rating <3.7 (ids: {', '.join(map(str, viol['employee_id']))})."
    return truth, expl

def stmt_12(df: pd.DataFrame):
    """12. There is at least one engineering employee who works 14 remote days per month."""
    eng = df[df["department"].str.lower() == "engineering"]
    mask = eng["remote_days_month"] == 14
    truth = mask.any()
    if truth:
        expl = f"Found {mask.sum()} engineering employee(s) with 14 remote days."
    else:
        expl = "No engineering employee works 14 remote days."
    return truth, expl

def stmt_13(df: pd.DataFrame):
    """13. Most employees have a performance rating above 4.0."""
    total = len(df)
    good = (df["performance_rating"] > 4.0).sum()
    truth = good / total > 0.5
    expl = f"{good}/{total} ({good/total:.1%}) have rating >4.0."
    return truth, expl

def stmt_14(df: pd.DataFrame):
    """14. If an employee has less than three years of experience, then they work in marketing or HR."""
    junior = df[df["years_experience"] < 3]
    condition = junior["department"].str.lower().isin(["marketing", "hr"])
    truth = condition.all()
    if truth:
        expl = f"All {len(junior)} employees with <3 years work in marketing or HR."
    else:
        viol = junior[~condition]
        expl = f"{len(viol)} junior employee(s) are in other departments (ids: {', '.join(map(str, viol['employee_id']))})."
    return truth, expl

def stmt_15(df: pd.DataFrame):
    """15. No operations employee has a performance rating below 4.3."""
    ops = df[df["department"].str.lower() == "operations"]
    condition = ops["performance_rating"] >= 4.3
    truth = condition.all()
    if truth:
        expl = f"All {len(ops)} operations employees have rating ≥4.3."
    else:
        viol = ops[~condition]
        expl = f"{len(viol)} operations employee(s) have rating <4.3 (ids: {', '.join(map(str, viol['employee_id']))})."
    return truth, expl

def stmt_16(df: pd.DataFrame):
    """16. There exists at least one employee with six active projects and a performance rating of 4.5 or higher."""
    mask = (df["projects_active"] == 6) & (df["performance_rating"] >= 4.5)
    truth = mask.any()
    if truth:
        expl = f"Found {mask.sum()} employee(s) meeting both criteria."
    else:
        expl = "No employee has 6 active projects and rating ≥4.5."
    return truth, expl

def stmt_17(df: pd.DataFrame):
    """17. If an employee has at least ten years of experience, then their monthly salary is at least 5.5k."""
    senior = df[df["years_experience"] >= 10]
    condition = senior["monthly_salary_k"] >= 5.5
    truth = condition.all()
    if truth:
        expl = f"All {len(senior)} employees with ≥10 years earn ≥5.5k."
    else:
        viol = senior[~condition]
        expl = f"{len(viol)} senior employee(s) earn <5.5k (ids: {', '.join(map(str, viol['employee_id']))})."
    return truth, expl

def stmt_18(df: pd.DataFrame):
    """18. Most employees have either 14 or 6 remote days per month."""
    total = len(df)
    good = df["remote_days_month"].isin([14, 6]).sum()
    truth = good / total > 0.5
    expl = f"{good}/{total} ({good/total:.1%}) have 14 or 6 remote days."
    return truth, expl

def stmt_19(df: pd.DataFrame):
    """19. All employees with a performance rating of 4.7 work in finance or operations."""
    subset = df[df["performance_rating"] == 4.7]
    condition = subset["department"].str.lower().isin(["finance", "operations"])
    truth = condition.all()
    if truth:
        expl = f"All {len(subset)} employees rating 4.7 work in finance or operations."
    else:
        viol = subset[~condition]
        expl = f"{len(viol)} rating‑4.7 employee(s) are in other departments (ids: {', '.join(map(str, viol['employee_id']))})."
    return truth, expl

def stmt_20(df: pd.DataFrame):
    """20. There is at least one employee whose monthly salary is the highest in the company."""
    max_salary = df["monthly_salary_k"].max()
    mask = df["monthly_salary_k"] == max_salary
    truth = mask.any()
    if truth:
        expl = f"Salary {max_salary}k is held by {mask.sum()} employee(s) (ids: {', '.join(map(str, df[mask]['employee_id']))})."
    else:
        expl = "Dataset appears empty; no salary found."
    return truth, expl

def main():
    df = pd.read_csv("./GPT-3-Tables/table_39.csv")

    # Convert numeric columns safely.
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