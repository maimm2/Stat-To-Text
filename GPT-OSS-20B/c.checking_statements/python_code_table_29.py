import pandas as pd

def print_result(statement_no: int, description: str, truth: bool, explanation: str):
    status = "TRUE" if truth else "FALSE"
    print(f"\nStatement {statement_no}: {status}")
    print(f"  - {description}")
    print(f"  - Explanation: {explanation}")

def stmt_1(df: pd.DataFrame):
    """1. All employees in the finance department earn between 8.6k and 9.4k monthly."""
    subset = df[df["department"] == "finance"]
    if subset.empty:
        return True, "No finance employees to check."
    condition = subset["monthly_salary_k"].between(8.6, 9.4, inclusive="both")
    truth = condition.all()
    if truth:
        return True, f"All {len(subset)} finance employees earn between 8.6k and 9.4k."
    else:
        viol = subset[~condition]
        ids = viol["employee_id"].tolist()
        return False, f"{len(viol)} finance employees violate the salary range (IDs: {ids})."

def stmt_2(df: pd.DataFrame):
    """2. All employees in the engineering department have less than nine years of experience."""
    subset = df[df["department"] == "engineering"]
    if subset.empty:
        return True, "No engineering employees to check."
    condition = subset["years_experience"] < 9
    truth = condition.all()
    if truth:
        return True, f"All {len(subset)} engineering employees have <9 years experience."
    else:
        viol = subset[~condition]
        ids = viol["employee_id"].tolist()
        return False, f"{len(viol)} engineering employees violate the experience rule (IDs: {ids})."

def stmt_3(df: pd.DataFrame):
    """3. All employees who work more than ten remote days per month have a performance rating of at least 3.8."""
    subset = df[df["remote_days_month"] > 10]
    if subset.empty:
        return True, "No employees work >10 remote days to check."
    condition = subset["performance_rating"] >= 3.8
    truth = condition.all()
    if truth:
        return True, f"All {len(subset)} employees with >10 remote days have rating ≥3.8."
    else:
        viol = subset[~condition]
        ids = viol["employee_id"].tolist()
        return False, f"{len(viol)} employees with >10 remote days violate rating rule (IDs: {ids})."

def stmt_4(df: pd.DataFrame):
    """4. Most employees are involved in fewer than five projects."""
    total = len(df)
    count = (df["projects_active"] < 5).sum()
    percent = 100 * count / total if total else 0
    truth = percent > 50
    if truth:
        return True, f"{percent:.1f}% of employees have <5 projects."
    else:
        return False, f"Only {percent:.1f}% of employees have <5 projects."

def stmt_5(df: pd.DataFrame):
    """5. There exists at least one employee earning more than 10k monthly."""
    subset = df[df["monthly_salary_k"] > 10]
    truth = not subset.empty
    if truth:
        return True, f"Found {len(subset)} employees earning >10k."
    else:
        return False, "No employees earn >10k."

def stmt_6(df: pd.DataFrame):
    """6. All marketing employees earn less than 10.5k monthly."""
    subset = df[df["department"] == "marketing"]
    if subset.empty:
        return True, "No marketing employees to check."
    condition = subset["monthly_salary_k"] < 10.5
    truth = condition.all()
    if truth:
        return True, f"All {len(subset)} marketing employees earn <10.5k."
    else:
        viol = subset[~condition]
        ids = viol["employee_id"].tolist()
        return False, f"{len(viol)} marketing employees violate salary rule (IDs: {ids})."

def stmt_7(df: pd.DataFrame):
    """7. All employees with a performance rating above 4.5 work more than nine remote days per month."""
    subset = df[df["performance_rating"] > 4.5]
    if subset.empty:
        return True, "No employees with rating >4.5 to check."
    condition = subset["remote_days_month"] > 9
    truth = condition.all()
    if truth:
        return True, f"All {len(subset)} employees with rating >4.5 work >9 remote days."
    else:
        viol = subset[~condition]
        ids = viol["employee_id"].tolist()
        return False, f"{len(viol)} employees with rating >4.5 violate remote days rule (IDs: {ids})."

def stmt_8(df: pd.DataFrame):
    """8. There exists at least one employee involved in more than five projects."""
    subset = df[df["projects_active"] > 5]
    truth = not subset.empty
    if truth:
        return True, f"Found {len(subset)} employees with >5 projects."
    else:
        return False, "No employees with >5 projects."

def stmt_9(df: pd.DataFrame):
    """9. All employees with less than two years of experience earn less than 10k monthly."""
    subset = df[df["years_experience"] < 2]
    if subset.empty:
        return True, "No employees with <2 years experience to check."
    condition = subset["monthly_salary_k"] < 10
    truth = condition.all()
    if truth:
        return True, f"All {len(subset)} employees with <2 years earn <10k."
    else:
        viol = subset[~condition]
        ids = viol["employee_id"].tolist()
        return False, f"{len(viol)} employees with <2 years violate salary rule (IDs: {ids})."

def stmt_10(df: pd.DataFrame):
    """10. All employees earning more than 9k monthly have less than 13 years of experience."""
    subset = df[df["monthly_salary_k"] > 9]
    if subset.empty:
        return True, "No employees earning >9k to check."
    condition = subset["years_experience"] < 13
    truth = condition.all()
    if truth:
        return True, f"All {len(subset)} employees earning >9k have <13 years experience."
    else:
        viol = subset[~condition]
        ids = viol["employee_id"].tolist()
        return False, f"{len(viol)} employees earning >9k violate experience rule (IDs: {ids})."

def stmt_11(df: pd.DataFrame):
    """11. All employees in the operations department earn between 6.5k and 7k monthly."""
    subset = df[df["department"] == "operations"]
    if subset.empty:
        return True, "No operations employees to check."
    condition = subset["monthly_salary_k"].between(6.5, 7, inclusive="both")
    truth = condition.all()
    if truth:
        return True, f"All {len(subset)} operations employees earn between 6.5k and 7k."
    else:
        viol = subset[~condition]
        ids = viol["employee_id"].tolist()
        return False, f"{len(viol)} operations employees violate salary range (IDs: {ids})."

def stmt_12(df: pd.DataFrame):
    """12. All employees who work five remote days per month earn less than 9k monthly."""
    subset = df[df["remote_days_month"] == 5]
    if subset.empty:
        return True, "No employees with 5 remote days to check."
    condition = subset["monthly_salary_k"] < 9
    truth = condition.all()
    if truth:
        return True, f"All {len(subset)} employees with 5 remote days earn <9k."
    else:
        viol = subset[~condition]
        ids = viol["employee_id"].tolist()
        return False, f"{len(viol)} employees with 5 remote days violate salary rule (IDs: {ids})."

def stmt_13(df: pd.DataFrame):
    """13. All employees involved in two projects earn between 6.2k and 9.4k monthly."""
    subset = df[df["projects_active"] == 2]
    if subset.empty:
        return True, "No employees with 2 projects to check."
    condition = subset["monthly_salary_k"].between(6.2, 9.4, inclusive="both")
    truth = condition.all()
    if truth:
        return True, f"All {len(subset)} employees with 2 projects earn between 6.2k and 9.4k."
    else:
        viol = subset[~condition]
        ids = viol["employee_id"].tolist()
        return False, f"{len(viol)} employees with 2 projects violate salary range (IDs: {ids})."

def stmt_14(df: pd.DataFrame):
    """14. All employees with a performance rating of 4.2 work no more than ten remote days per month."""
    subset = df[df["performance_rating"] == 4.2]
    if subset.empty:
        return True, "No employees with rating 4.2 to check."
    condition = subset["remote_days_month"] <= 10
    truth = condition.all()
    if truth:
        return True, f"All {len(subset)} employees with rating 4.2 work ≤10 remote days."
    else:
        viol = subset[~condition]
        ids = viol["employee_id"].tolist()
        return False, f"{len(viol)} employees with rating 4.2 violate remote days rule (IDs: {ids})."

def stmt_15(df: pd.DataFrame):
    """15. All employees earning between 8.6k and 9.4k monthly work between eleven and thirteen remote days per month."""
    subset = df[df["monthly_salary_k"].between(8.6, 9.4, inclusive="both")]
    if subset.empty:
        return True, "No employees with salary between 8.6k and 9.4k to check."
    condition = subset["remote_days_month"].between(11, 13, inclusive="both")
    truth = condition.all()
    if truth:
        return True, f"All {len(subset)} employees with salary 8.6k-9.4k work 11-13 remote days."
    else:
        viol = subset[~condition]
        ids = viol["employee_id"].tolist()
        return False, f"{len(viol)} employees with salary 8.6k-9.4k violate remote days rule (IDs: {ids})."

def stmt_16(df: pd.DataFrame):
    """16. All employees involved in three projects earn between 5.3k and 10.3k monthly."""
    subset = df[df["projects_active"] == 3]
    if subset.empty:
        return True, "No employees with 3 projects to check."
    condition = subset["monthly_salary_k"].between(5.3, 10.3, inclusive="both")
    truth = condition.all()
    if truth:
        return True, f"All {len(subset)} employees with 3 projects earn between 5.3k and 10.3k."
    else:
        viol = subset[~condition]
        ids = viol["employee_id"].tolist()
        return False, f"{len(viol)} employees with 3 projects violate salary range (IDs: {ids})."

def stmt_17(df: pd.DataFrame):
    """17. All employees with experience between 8.5 and 10 years are involved in at most five projects."""
    subset = df[df["years_experience"].between(8.5, 10, inclusive="both")]
    if subset.empty:
        return True, "No employees with 8.5-10 years experience to check."
    condition = subset["projects_active"] <= 5
    truth = condition.all()
    if truth:
        return True, f"All {len(subset)} employees with 8.5-10 years experience have ≤5 projects."
    else:
        viol = subset[~condition]
        ids = viol["employee_id"].tolist()
        return False, f"{len(viol)} employees with 8.5-10 years experience violate project rule (IDs: {ids})."

def stmt_18(df: pd.DataFrame):
    """18. All employees earning between 6.2k and 6.9k monthly are involved in at most five projects."""
    subset = df[df["monthly_salary_k"].between(6.2, 6.9, inclusive="both")]
    if subset.empty:
        return True, "No employees with salary 6.2k-6.9k to check."
    condition = subset["projects_active"] <= 5
    truth = condition.all()
    if truth:
        return True, f"All {len(subset)} employees with salary 6.2k-6.9k have ≤5 projects."
    else:
        viol = subset[~condition]
        ids = viol["employee_id"].tolist()
        return False, f"{len(viol)} employees with salary 6.2k-6.9k violate project rule (IDs: {ids})."

def stmt_19(df: pd.DataFrame):
    """19. All employees who work six remote days per month earn between 5.3k and 10.3k monthly."""
    subset = df[df["remote_days_month"] == 6]
    if subset.empty:
        return True, "No employees with 6 remote days to check."
    condition = subset["monthly_salary_k"].between(5.3, 10.3, inclusive="both")
    truth = condition.all()
    if truth:
        return True, f"All {len(subset)} employees with 6 remote days earn between 5.3k and 10.3k."
    else:
        viol = subset[~condition]
        ids = viol["employee_id"].tolist()
        return False, f"{len(viol)} employees with 6 remote days violate salary range (IDs: {ids})."

def stmt_20(df: pd.DataFrame):
    """20. All employees with a performance rating of 4.5 work either eleven or thirteen remote days per month."""
    subset = df[df["performance_rating"] == 4.5]
    if subset.empty:
        return True, "No employees with rating 4.5 to check."
    condition = subset["remote_days_month"].isin([11, 13])
    truth = condition.all()
    if truth:
        return True, f"All {len(subset)} employees with rating 4.5 work 11 or 13 remote days."
    else:
        viol = subset[~condition]
        ids = viol["employee_id"].tolist()
        return False, f"{len(viol)} employees with rating 4.5 violate remote days rule (IDs: {ids})."

def main():
    df = pd.read_csv("/content/drive/MyDrive/PhD2020/Year6/Spring2026/RA2026/July_Final_Setup_Results/GPT-3-Tables/table_29.csv")

    # Convert numeric columns safely
    for col in df.columns:
        if col != "employee_id":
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