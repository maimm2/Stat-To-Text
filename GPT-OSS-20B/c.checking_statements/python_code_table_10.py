import pandas as pd

def print_result(statement_no: int, description: str, truth: bool, explanation: str):
    status = "TRUE" if truth else "FALSE"
    print(f"\nStatement {statement_no}: {status}")
    print(f"  - {description}")
    print(f"  - Explanation: {explanation}")

def stmt_1(df: pd.DataFrame):
    """1. All students who are club members have a test score of at least 70."""
    club = df[df["club_member"].str.lower() == "yes"]
    condition = club["test_score"] >= 70
    truth = condition.all()
    if truth:
        expl = f"All {len(club)} club members have test scores >= 70."
    else:
        viol = club[~condition]
        expl = f"{len(viol)} club members violate the rule (scores: {', '.join(map(str, viol['test_score'].tolist()))})."
    return truth, expl

def stmt_2(df: pd.DataFrame):
    """2. There exists at least one student who studies more than 10 hours per week."""
    exists = (df["study_hours_week"] > 10).any()
    if exists:
        count = df[df["study_hours_week"] > 10].shape[0]
        expl = f"{count} student(s) study more than 10 hours per week."
    else:
        expl = "No student studies more than 10 hours per week."
    return exists, expl

def stmt_3(df: pd.DataFrame):
    """3. Most students have an attendance rate above 90%."""
    total = len(df)
    above = (df["attendance_rate"] > 90).sum()
    truth = above > total / 2
    if truth:
        expl = f"{above} out of {total} students have attendance > 90%."
    else:
        expl = f"Only {above} out of {total} students have attendance > 90%."
    return truth, expl

def stmt_4(df: pd.DataFrame):
    """4. No student has a test score below 60."""
    below = (df["test_score"] < 60).sum()
    truth = below == 0
    if truth:
        expl = "No student has a test score below 60."
    else:
        expl = f"{below} student(s) have test scores below 60."
    return truth, expl

def stmt_5(df: pd.DataFrame):
    """5. If a student is in grade 12, then they study at least 4.6 hours per week."""
    grade12 = df[df["grade_level"] == 12]
    condition = grade12["study_hours_week"] >= 4.6
    truth = condition.all()
    if truth:
        expl = f"All {len(grade12)} grade 12 students study >= 4.6 hours."
    else:
        viol = grade12[~condition]
        expl = f"{len(viol)} grade 12 students study less than 4.6 hours."
    return truth, expl

def stmt_6(df: pd.DataFrame):
    """6. All students who study less than 3 hours per week score between 80 and 88."""
    less3 = df[df["study_hours_week"] < 3]
    condition = less3["test_score"].between(80, 88, inclusive="both")
    truth = condition.all()
    if truth:
        expl = f"All {len(less3)} students studying < 3 hours score between 80 and 88."
    else:
        viol = less3[~condition]
        expl = f"{len(viol)} students studying < 3 hours violate the score range."
    return truth, expl

def stmt_7(df: pd.DataFrame):
    """7. Most students study less than 8 hours per week."""
    total = len(df)
    less8 = (df["study_hours_week"] < 8).sum()
    truth = less8 > total / 2
    if truth:
        expl = f"{less8} out of {total} students study < 8 hours."
    else:
        expl = f"Only {less8} out of {total} students study < 8 hours."
    return truth, expl

def stmt_8(df: pd.DataFrame):
    """8. No student has an attendance rate below 80."""
    below80 = (df["attendance_rate"] < 80).sum()
    truth = below80 == 0
    if truth:
        expl = "No student has attendance rate below 80%."
    else:
        expl = f"{below80} student(s) have attendance rate below 80%."
    return truth, expl

def stmt_9(df: pd.DataFrame):
    """9. If a student is a club member, then their attendance rate is at most 94.5%."""
    club = df[df["club_member"].str.lower() == "yes"]
    condition = club["attendance_rate"] <= 94.5
    truth = condition.all()
    if truth:
        expl = f"All {len(club)} club members have attendance <= 94.5%."
    else:
        viol = club[~condition]
        expl = f"{len(viol)} club members violate the attendance limit."
    return truth, expl

def stmt_10(df: pd.DataFrame):
    """10. There exists at least one student with a test score of exactly 91."""
    exists = (df["test_score"] == 91).any()
    if exists:
        count = df[df["test_score"] == 91].shape[0]
        expl = f"{count} student(s) have a test score of exactly 91."
    else:
        expl = "No student has a test score of exactly 91."
    return exists, expl

def stmt_11(df: pd.DataFrame):
    """11. All students with an attendance rate above 95% have a test score of at least 80."""
    high_att = df[df["attendance_rate"] > 95]
    condition = high_att["test_score"] >= 80
    truth = condition.all()
    if truth:
        expl = f"All {len(high_att)} students with attendance > 95% have test score >= 80."
    else:
        viol = high_att[~condition]
        expl = f"{len(viol)} students with attendance > 95% have test score < 80."
    return truth, expl

def stmt_12(df: pd.DataFrame):
    """12. If a student is in grade 10, then their test score is at most 86."""
    grade10 = df[df["grade_level"] == 10]
    condition = grade10["test_score"] <= 86
    truth = condition.all()
    if truth:
        expl = f"All {len(grade10)} grade 10 students have test score <= 86."
    else:
        viol = grade10[~condition]
        expl = f"{len(viol)} grade 10 students have test score > 86."
    return truth, expl

def stmt_13(df: pd.DataFrame):
    """13. All club members study at least 3.3 hours per week."""
    club = df[df["club_member"].str.lower() == "yes"]
    condition = club["study_hours_week"] >= 3.3
    truth = condition.all()
    if truth:
        expl = f"All {len(club)} club members study >= 3.3 hours."
    else:
        viol = club[~condition]
        expl = f"{len(viol)} club members study less than 3.3 hours."
    return truth, expl

def stmt_14(df: pd.DataFrame):
    """14. There exists at least one student with an attendance rate of exactly 94.6%."""
    exists = (df["attendance_rate"] == 94.6).any()
    if exists:
        count = df[df["attendance_rate"] == 94.6].shape[0]
        expl = f"{count} student(s) have attendance rate exactly 94.6%."
    else:
        expl = "No student has attendance rate exactly 94.6%."
    return exists, expl

def stmt_15(df: pd.DataFrame):
    """15. Most students have a test score above 80."""
    total = len(df)
    above80 = (df["test_score"] > 80).sum()
    truth = above80 > total / 2
    if truth:
        expl = f"{above80} out of {total} students have test score > 80."
    else:
        expl = f"Only {above80} out of {total} students have test score > 80."
    return truth, expl

def stmt_16(df: pd.DataFrame):
    """16. No student studies less than 1 hour per week."""
    less1 = (df["study_hours_week"] < 1).sum()
    truth = less1 == 0
    if truth:
        expl = "No student studies less than 1 hour per week."
    else:
        expl = f"{less1} student(s) study less than 1 hour per week."
    return truth, expl

def stmt_17(df: pd.DataFrame):
    """17. No student has a club membership status of 'no' and studies more than 12 hours per week."""
    viol = df[(df["club_member"].str.lower() == "no") & (df["study_hours_week"] > 12)]
    truth = viol.empty
    if truth:
        expl = "No 'no' club members study > 12 hours."
    else:
        expl = f"{len(viol)} 'no' club members study > 12 hours."
    return truth, expl

def stmt_18(df: pd.DataFrame):
    """18. All students in grade 9 have a study time of at most 11.1 hours per week."""
    grade9 = df[df["grade_level"] == 9]
    condition = grade9["study_hours_week"] <= 11.1
    truth = condition.all()
    if truth:
        expl = f"All {len(grade9)} grade 9 students study <= 11.1 hours."
    else:
        viol = grade9[~condition]
        expl = f"{len(viol)} grade 9 students study > 11.1 hours."
    return truth, expl

def stmt_19(df: pd.DataFrame):
    """19. There exists at least one student who is a club member and studies more than 9 hours per week."""
    exists = ((df["club_member"].str.lower() == "yes") & (df["study_hours_week"] > 9)).any()
    if exists:
        count = df[(df["club_member"].str.lower() == "yes") & (df["study_hours_week"] > 9)].shape[0]
        expl = f"{count} club member(s) study > 9 hours."
    else:
        expl = "No club member studies > 9 hours."
    return exists, expl

def stmt_20(df: pd.DataFrame):
    """20. All students who study 11.1 hours per week have an attendance rate below 90."""
    exact = df[df["study_hours_week"] == 11.1]
    condition = exact["attendance_rate"] < 90
    truth = condition.all()
    if truth:
        expl = f"All {len(exact)} students studying 11.1 hours have attendance < 90."
    else:
        viol = exact[~condition]
        expl = f"{len(viol)} students studying 11.1 hours have attendance >= 90."
    return truth, expl

def main():
    df = pd.read_csv("/content/drive/MyDrive/PhD2020/Year6/Spring2026/RA2026/July_Final_Setup_Results/GPT-3-Tables/table_10.csv")

    # Convert numeric columns safely
    for col in ["grade_level", "study_hours_week", "attendance_rate", "test_score"]:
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