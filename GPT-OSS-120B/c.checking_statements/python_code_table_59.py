import pandas as pd

def print_result(statement_no: int, description: str, truth: bool, explanation: str):
    status = "TRUE" if truth else "FALSE"
    print(f"\nStatement {statement_no}: {status}")
    print(f"  - {description}")
    print(f"  - Explanation: {explanation}")

def stmt_1(df: pd.DataFrame):
    """1. All marketing employees have a performance rating of at least 3.8."""
    mask = df["department"].str.lower() == "marketing"
    subset = df[mask]
    condition = subset["performance_rating"] >= 3.8
    truth = condition.all()
    if truth:
        expl = f"All {len(subset)} marketing employees meet the rating threshold."
    else:
        viol = subset[~condition]
        expl = f"{len(viol)} marketing employees violate (ratings: {', '.join(map(str, viol['performance_rating'].tolist()))})."
    return truth, expl

def stmt_2(df: pd.DataFrame):
    """2. All HR employees have a performance rating of at least 3.9."""
    mask = df["department"].str.lower() == "hr"
    subset = df[mask]
    condition = subset["performance_rating"] >= 3.9
    truth = condition.all()
    if truth:
        expl = f"All {len(subset)} HR employees meet the rating threshold."
    else:
        viol = subset[~condition]
        expl = f"{len(viol)} HR employees violate (ratings: {', '.join(map(str, viol['performance_rating'].tolist()))})."
    return truth, expl

def stmt_3(df: pd.DataFrame):
    """3. All engineering employees have a performance rating of at least 3.8."""
    mask = df["department"].str.lower() == "engineering"
    subset = df[mask]
    condition = subset["performance_rating"] >= 3.8
    truth = condition.all()
    if truth:
        expl = f"All {len(subset)} engineering employees meet the rating threshold."
    else:
        viol = subset[~condition]
        expl = f"{len(viol)} engineering employees violate (ratings: {', '.join(map(str, viol['performance_rating'].tolist()))})."
    return truth, expl

def stmt_4(df: pd.DataFrame):
    """4. No finance employee works fewer than 5 remote days per month."""
    mask = df["department"].str.lower() == "finance"
    subset = df[mask]
    condition = subset["remote_days_month"] >= 5
    truth = condition.all()
    if truth:
        expl = f"All {len(subset)} finance employees have >=5 remote days."
    else:
        viol = subset[~condition]
        expl = f"{len(viol)} finance employees have fewer than 5 remote days (values: {', '.join(map(str, viol['remote_days_month'].tolist()))})."
    return truth, expl

def stmt_5(df: pd.DataFrame):
    """5. No marketing employee has a performance rating below 3.8."""
    mask = df["department"].str.lower() == "marketing"
    subset = df[mask]
    condition = subset["performance_rating"] >= 3.8
    truth = condition.all()
    if truth:
        expl = f"All {len(subset)} marketing employees have rating >=3.8."
    else:
        viol = subset[~condition]
        expl = f"{len(viol)} marketing employees have rating below 3.8 (ratings: {', '.join(map(str, viol['performance_rating'].tolist()))})."
    return truth, expl

def stmt_6(df: pd.DataFrame):
    """6. Most employees have a performance rating above 4.0."""
    condition = df["performance_rating"] > 4.0
    proportion = condition.mean()
    truth = proportion > 0.5
    expl = f"{condition.sum()} out of {len(df)} employees ({proportion:.2%}) have rating >4.0."
    return truth, expl

def stmt_7(df: pd.DataFrame):
    """7. Most employees have remote work days of at least 5 per month."""
    condition = df["remote_days_month"] >= 5
    proportion = condition.mean()
    truth = proportion > 0.5
    expl = f"{condition.sum()} out of {len(df)} employees ({proportion:.2%}) have >=5 remote days."
    return truth, expl

def stmt_8(df: pd.DataFrame):
    """8. Most employees have more than 2 years of experience."""
    condition = df["years_experience"] > 2
    proportion = condition.mean()
    truth = proportion > 0.5
    expl = f"{condition.sum()} out of {len(df)} employees ({proportion:.2%}) have >2 years experience."
    return truth, expl

def stmt_9(df: pd.DataFrame):
    """9. There exists at least one employee with more than 10 years of experience and a monthly salary above 8.0 k."""
    condition = (df["years_experience"] > 10) & (df["monthly_salary_k"] > 8.0)
    truth = condition.any()
    if truth:
        row = df[condition].iloc[0]
        expl = f"Employee ID {row['employee_id']} satisfies (>10 yrs, salary {row['monthly_salary_k']}k)."
    else:
        expl = "No employee meets both criteria."
    return truth, expl

def stmt_10(df: pd.DataFrame):
    """10. There exists at least one employee with 14 remote days and a performance rating above 4.0."""
    condition = (df["remote_days_month"] == 14) & (df["performance_rating"] > 4.0)
    truth = condition.any()
    if truth:
        row = df[condition].iloc[0]
        expl = f"Employee ID {row['employee_id']} has 14 remote days and rating {row['performance_rating']}."
    else:
        expl = "No employee meets both criteria."
    return truth, expl

def stmt_11(df: pd.DataFrame):
    """11. There exists at least one operations employee with exactly three active projects."""
    condition = (df["department"].str.lower() == "operations") & (df["projects_active"] == 3)
    truth = condition.any()
    if truth:
        row = df[condition].iloc[0]
        expl = f"Employee ID {row['employee_id']} is operations with 3 active projects."
    else:
        expl = "No operations employee has exactly three active projects."
    return truth, expl

def stmt_12(df: pd.DataFrame):
    """12. There exists at least one employee with a monthly salary below 6 k and a performance rating of at least 4.0."""
    condition = (df["monthly_salary_k"] < 6.0) & (df["performance_rating"] >= 4.0)
    truth = condition.any()
    if truth:
        row = df[condition].iloc[0]
        expl = f"Employee ID {row['employee_id']} salary {row['monthly_salary_k']}k, rating {row['performance_rating']}."
    else:
        expl = "No employee satisfies both conditions."
    return truth, expl

def stmt_13(df: pd.DataFrame):
    """13. If an employee has 14 remote days, then their performance rating is at least 3.9."""
    subset = df[df["remote_days_month"] == 14]
    if subset.empty:
        truth = True
        expl = "No employee has exactly 14 remote days, condition vacuously true."
    else:
        condition = subset["performance_rating"] >= 3.9
        truth = condition.all()
        if truth:
            expl = f"All {len(subset)} employees with 14 remote days meet rating >=3.9."
        else:
            viol = subset[~condition]
            expl = f"{len(viol)} employees with 14 remote days violate (ratings: {', '.join(map(str, viol['performance_rating'].tolist()))})."
    return truth, expl

def stmt_14(df: pd.DataFrame):
    """14. If an employee works in HR, then their performance rating is at least 3.9."""
    subset = df[df["department"].str.lower() == "hr"]
    if subset.empty:
        truth = True
        expl = "No HR employees present, condition vacuously true."
    else:
        condition = subset["performance_rating"] >= 3.9
        truth = condition.all()
        if truth:
            expl = f"All {len(subset)} HR employees meet rating >=3.9."
        else:
            viol = subset[~condition]
            expl = f"{len(viol)} HR employees violate (ratings: {', '.join(map(str, viol['performance_rating'].tolist()))})."
    return truth, expl

def stmt_15(df: pd.DataFrame):
    """15. If an employee’s performance rating is 4.8, then they belong to the engineering department."""
    subset = df[df["performance_rating"] == 4.8]
    if subset.empty:
        truth = True
        expl = "No employee has rating 4.8, condition vacuously true."
    else:
        condition = subset["department"].str.lower() == "engineering"
        truth = condition.all()
        if truth:
            expl = f"All {len(subset)} employees with rating 4.8 are in engineering."
        else:
            viol = subset[~condition]
            expl = f"{len(viol)} employees with rating 4.8 are not engineering (departments: {', '.join(viol['department'].tolist())})."
    return truth, expl

def stmt_16(df: pd.DataFrame):
    """16. Employees with more than 10 years of experience all earn a monthly salary of at least 8.1 k."""
    subset = df[df["years_experience"] > 10]
    if subset.empty:
        truth = True
        expl = "No employee has >10 years experience, condition vacuously true."
    else:
        condition = subset["monthly_salary_k"] >= 8.1
        truth = condition.all()
        if truth:
            expl = f"All {len(subset)} experienced employees earn >=8.1k."
        else:
            viol = subset[~condition]
            expl = f"{len(viol)} experienced employees earn less (salaries: {', '.join(map(str, viol['monthly_salary_k'].tolist()))})."
    return truth, expl

def stmt_17(df: pd.DataFrame):
    """17. All operations employees have remote days no greater than 14."""
    mask = df["department"].str.lower() == "operations"
    subset = df[mask]
    condition = subset["remote_days_month"] <= 14
    truth = condition.all()
    if truth:
        expl = f"All {len(subset)} operations employees have <=14 remote days."
    else:
        viol = subset[~condition]
        expl = f"{len(viol)} operations employees exceed 14 remote days (values: {', '.join(map(str, viol['remote_days_month'].tolist()))})."
    return truth, expl

def stmt_18(df: pd.DataFrame):
    """18. No employee in the table has a performance rating below 3.8."""
    condition = df["performance_rating"] >= 3.8
    truth = condition.all()
    if truth:
        expl = "All employees have rating >=3.8."
    else:
        viol = df[~condition]
        expl = f"{len(viol)} employees have rating below 3.8 (ratings: {', '.join(map(str, viol['performance_rating'].tolist()))})."
    return truth, expl

def stmt_19(df: pd.DataFrame):
    """19. The average monthly salary of finance employees is 7.65 k."""
    subset = df[df["department"].str.lower() == "finance"]
    if subset.empty:
        truth = False
        expl = "No finance employees to compute average."
    else:
        avg_salary = subset["monthly_salary_k"].mean()
        truth = abs(avg_salary - 7.65) < 0.01
        expl = f"Finance average salary = {avg_salary:.2f}k."
    return truth, expl

def stmt_20(df: pd.DataFrame):
    """20. The average years of experience in the marketing department is 6.1 years."""
    subset = df[df["department"].str.lower() == "marketing"]
    if subset.empty:
        truth = False
        expl = "No marketing employees to compute average."
    else:
        avg_exp = subset["years_experience"].mean()
        truth = abs(avg_exp - 6.1) < 0.01
        expl = f"Marketing average experience = {avg_exp:.2f} years."
    return truth, expl

def main():
    df = pd.read_csv("./GPT-3-Tables/table_59.csv")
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