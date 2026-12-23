import pandas as pd

def print_result(statement_no: int, description: str, truth: bool, explanation: str):
    status = "TRUE" if truth else "FALSE"
    print(f"\nStatement {statement_no}: {status}")
    print(f"  - {description}")
    print(f"  - Explanation: {explanation}")

def stmt_1(df: pd.DataFrame):
    """1. All students who study more than 11 hours per week have a test score of at least 78."""
    subset = df[df["study_hours_week"] > 11]
    if subset.empty:
        return True, "No students study more than 11 hours, so the statement holds vacuously."
    truth = (subset["test_score"] >= 78).all()
    if truth:
        expl = f"All {len(subset)} students with >11 study hours have test scores ≥78."
    else:
        viol = subset[subset["test_score"] < 78]
        expl = f"{len(viol)} students violate the rule (study hours: {', '.join(map(str, viol['study_hours_week'].tolist()))}, test scores: {', '.join(map(str, viol['test_score'].tolist()))})."
    return truth, expl

def stmt_2(df: pd.DataFrame):
    """2. There exists at least one student with a study hour of exactly 2.8."""
    exists = (df["study_hours_week"] == 2.8).any()
    if exists:
        expl = "At least one student has exactly 2.8 study hours."
    else:
        expl = "No student has exactly 2.8 study hours."
    return exists, expl

def stmt_3(df: pd.DataFrame):
    """3. Most students have a club membership of yes."""
    total = len(df)
    yes_count = (df["club_member"] == "yes").sum()
    truth = yes_count > total / 2
    if truth:
        expl = f"{yes_count} out of {total} students (>{yes_count/total:.2%}) are club members."
    else:
        expl = f"Only {yes_count} out of {total} students (>{yes_count/total:.2%}) are club members."
    return truth, expl

def stmt_4(df: pd.DataFrame):
    """4. No student studies less than 2 hours per week."""
    truth = (df["study_hours_week"] >= 2).all()
    if truth:
        expl = "All students study at least 2 hours per week."
    else:
        viol = df[df["study_hours_week"] < 2]
        expl = f"{len(viol)} students study less than 2 hours (hours: {', '.join(map(str, viol['study_hours_week'].tolist()))})."
    return truth, expl

def stmt_5(df: pd.DataFrame):
    """5. If a student is in grade 12, then their attendance rate is at least 85.3."""
    subset = df[df["grade_level"] == 12]
    if subset.empty:
        return True, "No grade 12 students, so the statement holds vacuously."
    truth = (subset["attendance_rate"] >= 85.3).all()
    if truth:
        expl = f"All {len(subset)} grade 12 students have attendance ≥85.3."
    else:
        viol = subset[subset["attendance_rate"] < 85.3]
        expl = f"{len(viol)} grade 12 students violate the rule (attendance: {', '.join(map(str, viol['attendance_rate'].tolist()))})."
    return truth, expl

def stmt_6(df: pd.DataFrame):
    """6. All students with an attendance rate above 95 have a club membership of yes."""
    subset = df[df["attendance_rate"] > 95]
    if subset.empty:
        return True, "No students have attendance >95, so the statement holds vacuously."
    truth = (subset["club_member"] == "yes").all()
    if truth:
        expl = f"All {len(subset)} students with attendance >95 are club members."
    else:
        viol = subset[subset["club_member"] != "yes"]
        expl = f"{len(viol)} students with attendance >95 are not club members."
    return truth, expl

def stmt_7(df: pd.DataFrame):
    """7. There exists at least one student whose test score is 98."""
    exists = (df["test_score"] == 98).any()
    if exists:
        expl = "At least one student has a test score of 98."
    else:
        expl = "No student has a test score of 98."
    return exists, expl

def stmt_8(df: pd.DataFrame):
    """8. Most students study between 5 and 12 hours per week."""
    total = len(df)
    between = df["study_hours_week"].between(5, 12, inclusive="both")
    count = between.sum()
    truth = count > total / 2
    if truth:
        expl = f"{count} out of {total} students (>{count/total:.2%}) study between 5 and 12 hours."
    else:
        expl = f"Only {count} out of {total} students (>{count/total:.2%}) study between 5 and 12 hours."
    return truth, expl

def stmt_9(df: pd.DataFrame):
    """9. No student has a test score below 60."""
    truth = (df["test_score"] >= 60).all()
    if truth:
        expl = "All students have test scores ≥60."
    else:
        viol = df[df["test_score"] < 60]
        expl = f"{len(viol)} students have test scores below 60 (scores: {', '.join(map(str, viol['test_score'].tolist()))})."
    return truth, expl

def stmt_10(df: pd.DataFrame):
    """10. If a student is a club member, then their attendance rate is at least 84.2."""
    subset = df[df["club_member"] == "yes"]
    if subset.empty:
        return True, "No club members, so the statement holds vacuously."
    truth = (subset["attendance_rate"] >= 84.2).all()
    if truth:
        expl = f"All {len(subset)} club members have attendance ≥84.2."
    else:
        viol = subset[subset["attendance_rate"] < 84.2]
        expl = f"{len(viol)} club members have attendance <84.2."
    return truth, expl

def stmt_11(df: pd.DataFrame):
    """11. All students with a study hour less than 3.5 are club members."""
    subset = df[df["study_hours_week"] < 3.5]
    if subset.empty:
        return True, "No students study less than 3.5 hours, so the statement holds vacuously."
    truth = (subset["club_member"] == "yes").all()
    if truth:
        expl = f"All {len(subset)} students with <3.5 study hours are club members."
    else:
        viol = subset[subset["club_member"] != "yes"]
        expl = f"{len(viol)} students with <3.5 study hours are not club members."
    return truth, expl

def stmt_12(df: pd.DataFrame):
    """12. There exists at least one student in grade 9 whose test score is 95."""
    exists = ((df["grade_level"] == 9) & (df["test_score"] == 95)).any()
    if exists:
        expl = "At least one grade 9 student has a test score of 95."
    else:
        expl = "No grade 9 student has a test score of 95."
    return exists, expl

def stmt_13(df: pd.DataFrame):
    """13. Most students in grade 11 have a test score above 70."""
    subset = df[df["grade_level"] == 11]
    total = len(subset)
    if total == 0:
        return True, "No grade 11 students, so the statement holds vacuously."
    above = subset["test_score"] > 70
    count = above.sum()
    truth = count > total / 2
    if truth:
        expl = f"{count} out of {total} grade 11 students (>{count/total:.2%}) have test scores >70."
    else:
        expl = f"Only {count} out of {total} grade 11 students (>{count/total:.2%}) have test scores >70."
    return truth, expl

def stmt_14(df: pd.DataFrame):
    """14. No student in grade 10 has a study hour greater than 10."""
    subset = df[df["grade_level"] == 10]
    truth = (subset["study_hours_week"] <= 10).all()
    if truth:
        expl = "All grade 10 students study ≤10 hours."
    else:
        viol = subset[subset["study_hours_week"] > 10]
        expl = f"{len(viol)} grade 10 students study >10 hours (hours: {', '.join(map(str, viol['study_hours_week'].tolist()))})."
    return truth, expl

def stmt_15(df: pd.DataFrame):
    """15. If a student studies more than 9 hours per week, then their attendance rate is at least 85.3."""
    subset = df[df["study_hours_week"] > 9]
    if subset.empty:
        return True, "No students study >9 hours, so the statement holds vacuously."
    truth = (subset["attendance_rate"] >= 85.3).all()
    if truth:
        expl = f"All {len(subset)} students with >9 study hours have attendance ≥85.3."
    else:
        viol = subset[subset["attendance_rate"] < 85.3]
        expl = f"{len(viol)} students with >9 study hours have attendance <85.3."
    return truth, expl

def stmt_16(df: pd.DataFrame):
    """16. There exists at least one student with attendance rate exactly 88.6."""
    exists = (df["attendance_rate"] == 88.6).any()
    if exists:
        expl = "At least one student has an attendance rate of 88.6."
    else:
        expl = "No student has an attendance rate of 88.6."
    return exists, expl

def stmt_17(df: pd.DataFrame):
    """17. There exists at least one student with a test score of 65 and club membership of yes."""
    exists = ((df["test_score"] == 65) & (df["club_member"] == "yes")).any()
    if exists:
        expl = "At least one student has a test score of 65 and is a club member."
    else:
        expl = "No student has a test score of 65 and is a club member."
    return exists, expl

def stmt_18(df: pd.DataFrame):
    """18. Most students have an attendance rate below 90."""
    total = len(df)
    below = df["attendance_rate"] < 90
    count = below.sum()
    truth = count > total / 2
    if truth:
        expl = f"{count} out of {total} students (>{count/total:.2%}) have attendance <90."
    else:
        expl = f"Only {count} out of {total} students (>{count/total:.2%}) have attendance <90."
    return truth, expl

def stmt_19(df: pd.DataFrame):
    """19. No student has a study hour greater than 12."""
    truth = (df["study_hours_week"] <= 12).all()
    if truth:
        expl = "All students study ≤12 hours."
    else:
        viol = df[df["study_hours_week"] > 12]
        expl = f"{len(viol)} students study >12 hours (hours: {', '.join(map(str, viol['study_hours_week'].tolist()))})."
    return truth, expl

def stmt_20(df: pd.DataFrame):
    """20. If a student is in grade 9, then their study hour is at most 11.5."""
    subset = df[df["grade_level"] == 9]
    truth = (subset["study_hours_week"] <= 11.5).all()
    if truth:
        expl = "All grade 9 students study ≤11.5 hours."
    else:
        viol = subset[subset["study_hours_week"] > 11.5]
        expl = f"{len(viol)} grade 9 students study >11.5 hours (hours: {', '.join(map(str, viol['study_hours_week'].tolist()))})."
    return truth, expl

def main():
    df = pd.read_csv("/content/drive/MyDrive/PhD2020/Year6/Spring2026/RA2026/July_Final_Setup_Results/GPT-3-Tables/table_30.csv")

    # Convert numeric columns safely
    numeric_cols = ["grade_level", "study_hours_week", "attendance_rate", "test_score"]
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