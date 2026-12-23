import pandas as pd

def print_result(statement_no: int, description: str, truth: bool, explanation: str):
    status = "TRUE" if truth else "FALSE"
    print(f"\nStatement {statement_no}: {status}")
    print(f"  - {description}")
    print(f"  - Explanation: {explanation}")

def stmt_1(df: pd.DataFrame):
    """1. All marketing employees earn more than 8k monthly."""
    marketing = df[df["department"] == "Marketing"]
    if marketing.empty:
        return True, "No marketing employees present; statement vacuously true."
    condition = marketing["monthly_salary_k"] > 8.0
    truth = condition.all()
    if truth:
        expl = f"All {len(marketing)} marketing employees earn >8k."
    else:
        viol = marketing[~condition]
        expl = f"{len(viol)} marketing employees violate the rule (salaries: {', '.join(map(str, viol['monthly_salary_k'].tolist()))})."
    return truth, expl

def stmt_2(df: pd.DataFrame):
    """2. There exists at least one employee with a performance rating of 4.8."""
    exists = (df["performance_rating"] == 4.8).any()
    if exists:
        expl = "At least one employee has rating 4.8."
    else:
        expl = "No employee has rating 4.8."
    return exists, expl

def stmt_3(df: pd.DataFrame):
    """3. Most employees work 10 or fewer remote days per month."""
    total = len(df)
    count = (df["remote_days_month"] <= 10).sum()
    truth = count > total / 2
    if truth:
        expl = f"{count} out of {total} employees (>{total/2}) work 10 or fewer remote days."
    else:
        viol = df[df["remote_days_month"] > 10]
        expl = f"{len(viol)} employees work more than 10 remote days (days: {', '.join(map(str, viol['remote_days_month'].tolist()))})."
    return truth, expl

def stmt_4(df: pd.DataFrame):
    """4. No employee has a performance rating lower than 3.8."""
    min_rating = df["performance_rating"].min()
    truth = min_rating >= 3.8
    if truth:
        expl = f"Minimum performance rating is {min_rating}, which is >=3.8."
    else:
        viol = df[df["performance_rating"] < 3.8]
        expl = f"{len(viol)} employees have rating below 3.8 (ratings: {', '.join(map(str, viol['performance_rating'].tolist()))})."
    return truth, expl

def stmt_5(df: pd.DataFrame):
    """5. All HR employees earn at most 7.7k monthly."""
    hr = df[df["department"] == "HR"]
    if hr.empty:
        return True, "No HR employees; statement vacuously true."
    condition = hr["monthly_salary_k"] <= 7.7
    truth = condition.all()
    if truth:
        expl = f"All {len(hr)} HR employees earn <=7.7k."
    else:
        viol = hr[~condition]
        expl = f"{len(viol)} HR employees earn >7.7k (salaries: {', '.join(map(str, viol['monthly_salary_k'].tolist()))})."
    return truth, expl

def stmt_6(df: pd.DataFrame):
    """6. All engineering employees have a performance rating of at least 3.8."""
    eng = df[df["department"] == "Engineering"]
    if eng.empty:
        return True, "No engineering employees; statement vacuously true."
    condition = eng["performance_rating"] >= 3.8
    truth = condition.all()
    if truth:
        expl = f"All {len(eng)} engineering employees have rating >=3.8."
    else:
        viol = eng[~condition]
        expl = f"{len(viol)} engineering employees have rating <3.8 (ratings: {', '.join(map(str, viol['performance_rating'].tolist()))})."
    return truth, expl

def stmt_7(df: pd.DataFrame):
    """7. All employees with a performance rating of 4.6 or higher work at least 13 remote days per month."""
    high = df[df["performance_rating"] >= 4.6]
    if high.empty:
        return True, "No employees with rating >=4.6; statement vacuously true."
    condition = high["remote_days_month"] >= 13
    truth = condition.all()
    if truth:
        expl = f"All {len(high)} employees with rating >=4.6 work >=13 remote days."
    else:
        viol = high[~condition]
        expl = f"{len(viol)} employees with rating >=4.6 work fewer than 13 remote days (days: {', '.join(map(str, viol['remote_days_month'].tolist()))})."
    return truth, expl

def stmt_8(df: pd.DataFrame):
    """8. All employees with a performance rating of 4.5 or higher work at least 13 remote days per month."""
    high = df[df["performance_rating"] >= 4.5]
    if high.empty:
        return True, "No employees with rating >=4.5; statement vacuously true."
    condition = high["remote_days_month"] >= 13
    truth = condition.all()
    if truth:
        expl = f"All {len(high)} employees with rating >=4.5 work >=13 remote days."
    else:
        viol = high[~condition]
        expl = f"{len(viol)} employees with rating >=4.5 work fewer than 13 remote days (days: {', '.join(map(str, viol['remote_days_month'].tolist()))})."
    return truth, expl

def stmt_9(df: pd.DataFrame):
    """9. All employees with a performance rating of 4.5 or higher are involved in at most six active projects."""
    high = df[df["performance_rating"] >= 4.5]
    if high.empty:
        return True, "No employees with rating >=4.5; statement vacuously true."
    condition = high["projects_active"] <= 6
    truth = condition.all()
    if truth:
        expl = f"All {len(high)} employees with rating >=4.5 have <=6 active projects."
    else:
        viol = high[~condition]
        expl = f"{len(viol)} employees with rating >=4.5 have >6 active projects (projects: {', '.join(map(str, viol['projects_active'].tolist()))})."
    return truth, expl

def stmt_10(df: pd.DataFrame):
    """10. All employees earning at least 8.5k monthly are involved in no more than six active projects."""
    high_salary = df[df["monthly_salary_k"] >= 8.5]
    if high_salary.empty:
        return True, "No employees earning >=8.5k; statement vacuously true."
    condition = high_salary["projects_active"] <= 6
    truth = condition.all()
    if truth:
        expl = f"All {len(high_salary)} employees earning >=8.5k have <=6 active projects."
    else:
        viol = high_salary[~condition]
        expl = f"{len(viol)} employees earning >=8.5k have >6 active projects (projects: {', '.join(map(str, viol['projects_active'].tolist()))})."
    return truth, expl

def stmt_11(df: pd.DataFrame):
    """11. All employees earning 6.7k or less monthly are involved in five or fewer active projects."""
    low_salary = df[df["monthly_salary_k"] <= 6.7]
    if low_salary.empty:
        return True, "No employees earning <=6.7k; statement vacuously true."
    condition = low_salary["projects_active"] <= 5
    truth = condition.all()
    if truth:
        expl = f"All {len(low_salary)} employees earning <=6.7k have <=5 active projects."
    else:
        viol = low_salary[~condition]
        expl = f"{len(viol)} employees earning <=6.7k have >5 active projects (projects: {', '.join(map(str, viol['projects_active'].tolist()))})."
    return truth, expl

def stmt_12(df: pd.DataFrame):
    """12. All employees who work 13 or more remote days per month are involved in at most six active projects."""
    remote_ge13 = df[df["remote_days_month"] >= 13]
    if remote_ge13.empty:
        return True, "No employees with >=13 remote days; statement vacuously true."
    condition = remote_ge13["projects_active"] <= 6
    truth = condition.all()
    if truth:
        expl = f"All {len(remote_ge13)} employees with >=13 remote days have <=6 active projects."
    else:
        viol = remote_ge13[~condition]
        expl = f"{len(viol)} employees with >=13 remote days have >6 active projects (projects: {', '.join(map(str, viol['projects_active'].tolist()))})."
    return truth, expl

def stmt_13(df: pd.DataFrame):
    """13. All employees who work 13 or more remote days per month have a performance rating of 4.8 or lower."""
    remote_ge13 = df[df["remote_days_month"] >= 13]
    if remote_ge13.empty:
        return True, "No employees with >=13 remote days; statement vacuously true."
    condition = remote_ge13["performance_rating"] <= 4.8
    truth = condition.all()
    if truth:
        expl = f"All {len(remote_ge13)} employees with >=13 remote days have rating <=4.8."
    else:
        viol = remote_ge13[~condition]
        expl = f"{len(viol)} employees with >=13 remote days have rating >4.8 (ratings: {', '.join(map(str, viol['performance_rating'].tolist()))})."
    return truth, expl

def stmt_14(df: pd.DataFrame):
    """14. All employees with a performance rating of 4.6 or higher earn at least 5.9k monthly."""
    high_rating = df[df["performance_rating"] >= 4.6]
    if high_rating.empty:
        return True, "No employees with rating >=4.6; statement vacuously true."
    condition = high_rating["monthly_salary_k"] >= 5.9
    truth = condition.all()
    if truth:
        expl = f"All {len(high_rating)} employees with rating >=4.6 earn >=5.9k."
    else:
        viol = high_rating[~condition]
        expl = f"{len(viol)} employees with rating >=4.6 earn <5.9k (salaries: {', '.join(map(str, viol['monthly_salary_k'].tolist()))})."
    return truth, expl

def stmt_15(df: pd.DataFrame):
    """15. All employees with a performance rating of 4.5 or higher earn no more than 10.3k monthly."""
    high_rating = df[df["performance_rating"] >= 4.5]
    if high_rating.empty:
        return True, "No employees with rating >=4.5; statement vacuously true."
    condition = high_rating["monthly_salary_k"] <= 10.3
    truth = condition.all()
    if truth:
        expl = f"All {len(high_rating)} employees with rating >=4.5 earn <=10.3k."
    else:
        viol = high_rating[~condition]
        expl = f"{len(viol)} employees with rating >=4.5 earn >10.3k (salaries: {', '.join(map(str, viol['monthly_salary_k'].tolist()))})."
    return truth, expl

def stmt_16(df: pd.DataFrame):
    """16. There exists at least one employee with remote_days_month equal to 14 and performance_rating equal to 4.8."""
    exists = ((df["remote_days_month"] == 14) & (df["performance_rating"] == 4.8)).any()
    if exists:
        expl = "At least one employee satisfies the condition."
    else:
        expl = "No employee satisfies the condition."
    return exists, expl

def stmt_17(df: pd.DataFrame):
    """17. All employees with years_experience greater than 5 have performance_rating of at least 3.8."""
    exp = df[df["years_experience"] > 5]
    if exp.empty:
        return True, "No employees with >5 years experience; statement vacuously true."
    condition = exp["performance_rating"] >= 3.8
    truth = condition.all()
    if truth:
        expl = f"All {len(exp)} employees with >5 years experience have rating >=3.8."
    else:
        viol = exp[~condition]
        expl = f"{len(viol)} employees with >5 years experience have rating <3.8 (ratings: {', '.join(map(str, viol['performance_rating'].tolist()))})."
    return truth, expl

def stmt_18(df: pd.DataFrame):
    """18. All employees with projects_active equal to 6 have performance_rating of at least 3.8."""
    proj6 = df[df["projects_active"] == 6]
    if proj6.empty:
        return True, "No employees with 6 active projects; statement vacuously true."
    condition = proj6["performance_rating"] >= 3.8
    truth = condition.all()
    if truth:
        expl = f"All {len(proj6)} employees with 6 active projects have rating >=3.8."
    else:
        viol = proj6[~condition]
        expl = f"{len(viol)} employees with 6 active projects have rating <3.8 (ratings: {', '.join(map(str, viol['performance_rating'].tolist()))})."
    return truth, expl

def stmt_19(df: pd.DataFrame):
    """19. All employees with remote_days_month less than or equal to 5 have projects_active of at most 5."""
    remote_le5 = df[df["remote_days_month"] <= 5]
    if remote_le5.empty:
        return True, "No employees with <=5 remote days; statement vacuously true."
    condition = remote_le5["projects_active"] <= 5
    truth = condition.all()
    if truth:
        expl = f"All {len(remote_le5)} employees with <=5 remote days have <=5 active projects."
    else:
        viol = remote_le5[~condition]
        expl = f"{len(viol)} employees with <=5 remote days have >5 active projects (projects: {', '.join(map(str, viol['projects_active'].tolist()))})."
    return truth, expl

def stmt_20(df: pd.DataFrame):
    """20. All employees with performance_rating of 4.8 have remote_days_month of 14."""
    rating48 = df[df["performance_rating"] == 4.8]
    if rating48.empty:
        return True, "No employees with rating 4.8; statement vacuously true."
    condition = rating48["remote_days_month"] == 14
    truth = condition.all()
    if truth:
        expl = f"All {len(rating48)} employees with rating 4.8 have 14 remote days."
    else:
        viol = rating48[~condition]
        expl = f"{len(viol)} employees with rating 4.8 have remote days not equal to 14 (days: {', '.join(map(str, viol['remote_days_month'].tolist()))})."
    return truth, expl

def main():
    df = pd.read_csv("/content/drive/MyDrive/PhD2020/Year6/Spring2026/RA2026/July_Final_Setup_Results/GPT-3-Tables/table_59.csv")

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
        (5