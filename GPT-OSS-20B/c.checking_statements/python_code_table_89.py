import pandas as pd

def print_result(statement_no: int, description: str, truth: bool, explanation: str):
    status = "TRUE" if truth else "FALSE"
    print(f"\nStatement {statement_no}: {status}")
    print(f"  - {description}")
    print(f"  - Explanation: {explanation}")

def stmt_1(df: pd.DataFrame):
    """1. All marketing employees have a performance rating of at most 4.9."""
    marketing = df[df["department"] == "marketing"]
    condition = marketing["performance_rating"] <= 4.9
    truth = condition.all()
    if truth:
        expl = f"All {len(marketing)} marketing employees have rating <= 4.9."
    else:
        viol = marketing[~condition]
        expl = f"{len(viol)} marketing employees violate the rule."
    return truth, expl

def stmt_2(df: pd.DataFrame):
    """2. All finance employees work at least 10 remote days per month."""
    finance = df[df["department"] == "finance"]
    condition = finance["remote_days_month"] >= 10
    truth = condition.all()
    if truth:
        expl = f"All {len(finance)} finance employees work >= 10 remote days."
    else:
        viol = finance[~condition]
        expl = f"{len(viol)} finance employees work < 10 remote days."
    return truth, expl

def stmt_3(df: pd.DataFrame):
    """3. All HR employees have at most 8.5 years of experience."""
    hr = df[df["department"] == "hr"]
    condition = hr["years_experience"] <= 8.5
    truth = condition.all()
    if truth:
        expl = f"All {len(hr)} HR employees have <= 8.5 years experience."
    else:
        viol = hr[~condition]
        expl = f"{len(viol)} HR employees have > 8.5 years experience."
    return truth, expl

def stmt_4(df: pd.DataFrame):
    """4. All employees working on exactly two projects earn at least $6k per month."""
    two_proj = df[df["projects_active"] == 2]
    condition = two_proj["monthly_salary_k"] >= 6
    truth = condition.all()
    if truth:
        expl = f"All {len(two_proj)} employees with 2 projects earn >= $6k."
    else:
        viol = two_proj[~condition]
        expl = f"{len(viol)} employees with 2 projects earn < $6k."
    return truth, expl

def stmt_5(df: pd.DataFrame):
    """5. All employees with a performance rating of 4.0 are involved in exactly two projects."""
    r4 = df[df["performance_rating"] == 4.0]
    condition = r4["projects_active"] == 2
    truth = condition.all()
    if truth:
        expl = f"All {len(r4)} employees with rating 4.0 have 2 projects."
    else:
        viol = r4[~condition]
        expl = f"{len(viol)} employees with rating 4.0 do not have 2 projects."
    return truth, expl

def stmt_6(df: pd.DataFrame):
    """6. All employees with a performance rating of 4.6 work either 9 or 13 remote days per month."""
    r46 = df[df["performance_rating"] == 4.6]
    condition = r46["remote_days_month"].isin([9, 13])
    truth = condition.all()
    if truth:
        expl = f"All {len(r46)} employees with rating 4.6 work 9 or 13 remote days."
    else:
        viol = r46[~condition]
        expl = f"{len(viol)} employees with rating 4.6 work other than 9 or 13 remote days."
    return truth, expl

def stmt_7(df: pd.DataFrame):
    """7. All employees with a performance rating of 4.8 work exactly 10 remote days per month."""
    r48 = df[df["performance_rating"] == 4.8]
    condition = r48["remote_days_month"] == 10
    truth = condition.all()
    if truth:
        expl = f"All {len(r48)} employees with rating 4.8 work 10 remote days."
    else:
        viol = r48[~condition]
        expl = f"{len(viol)} employees with rating 4.8 work != 10 remote days."
    return truth, expl

def stmt_8(df: pd.DataFrame):
    """8. All employees with a performance rating of 4.9 work either 10 or 14 remote days per month."""
    r49 = df[df["performance_rating"] == 4.9]
    condition = r49["remote_days_month"].isin([10, 14])
    truth = condition.all()
    if truth:
        expl = f"All {len(r49)} employees with rating 4.9 work 10 or 14 remote days."
    else:
        viol = r49[~condition]
        expl = f"{len(viol)} employees with rating 4.9 work other than 10 or 14 remote days."
    return truth, expl

def stmt_9(df: pd.DataFrame):
    """9. All employees with a performance rating of 4.4 are involved in three projects."""
    r44 = df[df["performance_rating"] == 4.4]
    condition = r44["projects_active"] == 3
    truth = condition.all()
    if truth:
        expl = f"All {len(r44)} employees with rating 4.4 have 3 projects."
    else:
        viol = r44[~condition]
        expl = f"{len(viol)} employees with rating 4.4 do not have 3 projects."
    return truth, expl

def stmt_10(df: pd.DataFrame):
    """10. All employees with a performance rating of 4.3 are involved in three projects."""
    r43 = df[df["performance_rating"] == 4.3]
    condition = r43["projects_active"] == 3
    truth = condition.all()
    if truth:
        expl = f"All {len(r43)} employees with rating 4.3 have 3 projects."
    else:
        viol = r43[~condition]
        expl = f"{len(viol)} employees with rating 4.3 do not have 3 projects."
    return truth, expl

def stmt_11(df: pd.DataFrame):
    """11. All employees with a performance rating of 4.1 are involved in four projects."""
    r41 = df[df["performance_rating"] == 4.1]
    condition = r41["projects_active"] == 4
    truth = condition.all()
    if truth:
        expl = f"All {len(r41)} employees with rating 4.1 have 4 projects."
    else:
        viol = r41[~condition]
        expl = f"{len(viol)} employees with rating 4.1 do not have 4 projects."
    return truth, expl

def stmt_12(df: pd.DataFrame):
    """12. All employees with a performance rating of 4.2 work either 12 or 14 remote days per month."""
    r42 = df[df["performance_rating"] == 4.2]
    condition = r42["remote_days_month"].isin([12, 14])
    truth = condition.all()
    if truth:
        expl = f"All {len(r42)} employees with rating 4.2 work 12 or 14 remote days."
    else:
        viol = r42[~condition]
        expl = f"{len(viol)} employees with rating 4.2 work other than 12 or 14 remote days."
    return truth, expl

def stmt_13(df: pd.DataFrame):
    """13. All employees with a performance rating of 3.7 work exactly 4 remote days per month."""
    r37 = df[df["performance_rating"] == 3.7]
    condition = r37["remote_days_month"] == 4
    truth = condition.all()
    if truth:
        expl = f"All {len(r37)} employees with rating 3.7 work 4 remote days."
    else:
        viol = r37[~condition]
        expl = f"{len(viol)} employees with rating 3.7 work != 4 remote days."
    return truth, expl

def stmt_14(df: pd.DataFrame):
    """14. All employees with a performance rating of 3.8 work exactly 9 remote days per month."""
    r38 = df[df["performance_rating"] == 3.8]
    condition = r38["remote_days_month"] == 9
    truth = condition.all()
    if truth:
        expl = f"All {len(r38)} employees with rating 3.8 work 9 remote days."
    else:
        viol = r38[~condition]
        expl = f"{len(viol)} employees with rating 3.8 work != 9 remote days."
    return truth, expl

def stmt_15(df: pd.DataFrame):
    """15. Most employees have a performance rating of at least 4.0."""
    total = len(df)
    at_least_4 = df[df["performance_rating"] >= 4.0]
    proportion = len(at_least_4) / total
    truth = proportion > 0.5
    if truth:
        expl = f"{len(at_least_4)} out of {total} employees ({proportion:.2%}) have rating >= 4.0."
    else:
        expl = f"Only {len(at_least_4)} out of {total} employees ({proportion:.2%}) have rating >= 4.0."
    return truth, expl

def stmt_16(df: pd.DataFrame):
    """16. There exists at least one employee in the finance department with a salary greater than $7k per month."""
    finance = df[df["department"] == "finance"]
    exists = (finance["monthly_salary_k"] > 7).any()
    if exists:
        count = finance[finance["monthly_salary_k"] > 7].shape[0]
        expl = f"{count} finance employee(s) earn > $7k."
    else:
        expl = "No finance employee earns > $7k."
    return exists, expl

def stmt_17(df: pd.DataFrame):
    """17. There exists at least one employee in the marketing department with more than 6 projects active."""
    marketing = df[df["department"] == "marketing"]
    exists = (marketing["projects_active"] > 6).any()
    if exists:
        count = marketing[marketing["projects_active"] > 6].shape[0]
        expl = f"{count} marketing employee(s) have > 6 projects."
    else:
        expl = "No marketing employee has > 6 projects."
    return exists, expl

def stmt_18(df: pd.DataFrame):
    """18. There exists at least one employee with more than 9 remote days per month."""
    exists = (df["remote_days_month"] > 9).any()
    if exists:
        count = df[df["remote_days_month"] > 9].shape[0]
        expl = f"{count} employee(s) have > 9 remote days."
    else:
        expl = "No employee has > 9 remote days."
    return exists, expl

def stmt_19(df: pd.DataFrame):
    """19. No employee earns less than $4.5k per month."""
    condition = df["monthly_salary_k"] >= 4.5
    truth = condition.all()
    if truth:
        expl = f"All {len(df)} employees earn >= $4.5k."
    else:
        viol = df[~condition]
        expl = f"{len(viol)} employee(s) earn < $4.5k."
    return truth, expl

def stmt_20(df: pd.DataFrame):
    """20. All employees with more than 8 years of experience earn at least $5.1k per month."""
    exp_gt8 = df[df["years_experience"] > 8]
    condition = exp_gt8["monthly_salary_k"] >= 5.1
    truth = condition.all()
    if truth:
        expl = f"All {len(exp_gt8)} employees with > 8 years experience earn >= $5.1k."
    else:
        viol = exp_gt8[~condition]
        expl = f"{len(viol)} employees with > 8 years experience earn < $5.1k."
    return truth, expl

def main():
    df = pd.read_csv("/content/drive/MyDrive/PhD2020/Year6/Spring2026/RA2026/July_Final_Setup_Results/GPT-3-Tables/table_89.csv")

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