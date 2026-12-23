import pandas as pd

def print_result(statement_no: int, description: str, truth: bool, explanation: str):
    status = "TRUE" if truth else "FALSE"
    print(f"\nStatement {statement_no}: {status}")
    print(f"  - {description}")
    print(f"  - Explanation: {explanation}")

def stmt_1(df: pd.DataFrame):
    """1. All club members have attendance rate of at least 84.5%."""
    members = df[df["club_member"] == True]
    condition = members["attendance_rate"] >= 84.5
    truth = condition.all()
    if truth:
        expl = f"All {len(members)} club members meet the attendance threshold."
    else:
        viol = members[~condition]
        expl = f"{len(viol)} club members violate the rule (attendance rates: {', '.join(map(str, viol['attendance_rate'].tolist()))})."
    return truth, expl

def stmt_2(df: pd.DataFrame):
    """2. All grade 12 students have attendance rate of at least 84.5%."""
    grade12 = df[df["grade_level"] == 12]
    condition = grade12["attendance_rate"] >= 84.5
    truth = condition.all()
    if truth:
        expl = f"All {len(grade12)} grade 12 students meet the attendance threshold."
    else:
        viol = grade12[~condition]
        expl = f"{len(viol)} grade 12 students violate the rule (attendance rates: {', '.join(map(str, viol['attendance_rate'].tolist()))})."
    return truth, expl

def stmt_3(df: pd.DataFrame):
    """3. All grade 12 students study at most 9 hours per week."""
    grade12 = df[df["grade_level"] == 12]
    condition = grade12["study_hours_week"] <= 9
    truth = condition.all()
    if truth:
        expl = f"All {len(grade12)} grade 12 students study at most 9 hours."
    else:
        viol = grade12[~condition]
        expl = f"{len(viol)} grade 12 students study more than 9 hours (study hours: {', '.join(map(str, viol['study_hours_week'].tolist()))})."
    return truth, expl

def stmt_4(df: pd.DataFrame):
    """4. All grade 12 students score at least 67."""
    grade12 = df[df["grade_level"] == 12]
    condition = grade12["test_score"] >= 67
    truth = condition.all()
    if truth:
        expl = f"All {len(grade12)} grade 12 students score at least 67."
    else:
        viol = grade12[~condition]
        expl = f"{len(viol)} grade 12 students score below 67 (scores: {', '.join(map(str, viol['test_score'].tolist()))})."
    return truth, expl

def stmt_5(df: pd.DataFrame):
    """5. All grade 9 students score at least 93."""
    grade9 = df[df["grade_level"] == 9]
    condition = grade9["test_score"] >= 93
    truth = condition.all()
    if truth:
        expl = f"All {len(grade9)} grade 9 students score at least 93."
    else:
        viol = grade9[~condition]
        expl = f"{len(viol)} grade 9 students score below 93 (scores: {', '.join(map(str, viol['test_score'].tolist()))})."
    return truth, expl

def stmt_6(df: pd.DataFrame):
    """6. All grade 11 students score at least 79."""
    grade11 = df[df["grade_level"] == 11]
    condition = grade11["test_score"] >= 79
    truth = condition.all()
    if truth:
        expl = f"All {len(grade11)} grade 11 students score at least 79."
    else:
        viol = grade11[~condition]
        expl = f"{len(viol)} grade 11 students score below 79 (scores: {', '.join(map(str, viol['test_score'].tolist()))})."
    return truth, expl

def stmt_7(df: pd.DataFrame):
    """7. All students with test score of 70 or less are not club members."""
    low_score = df[df["test_score"] <= 70]
    condition = low_score["club_member"] == False
    truth = condition.all()
    if truth:
        expl = f"All {len(low_score)} students with score ≤70 are not club members."
    else:
        viol = low_score[~condition]
        expl = f"{len(viol)} students with score ≤70 are club members (IDs: {', '.join(map(str, viol['student_id'].tolist()))})."
    return truth, expl

def stmt_8(df: pd.DataFrame):
    """8. All students with test score of 90 or higher study at most 8.2 hours per week."""
    high_score = df[df["test_score"] >= 90]
    condition = high_score["study_hours_week"] <= 8.2
    truth = condition.all()
    if truth:
        expl = f"All {len(high_score)} students with score ≥90 study at most 8.2 hours."
    else:
        viol = high_score[~condition]
        expl = f"{len(viol)} students with score ≥90 study more than 8.2 hours (study hours: {', '.join(map(str, viol['study_hours_week'].tolist()))})."
    return truth, expl

def stmt_9(df: pd.DataFrame):
    """9. All students who study at least 8.2 hours per week have attendance rate of at least 84.5%."""
    study = df[df["study_hours_week"] >= 8.2]
    condition = study["attendance_rate"] >= 84.5
    truth = condition.all()
    if truth:
        expl = f"All {len(study)} students studying ≥8.2 hours have attendance ≥84.5%."
    else:
        viol = study[~condition]
        expl = f"{len(viol)} students studying ≥8.2 hours have attendance <84.5% (attendance rates: {', '.join(map(str, viol['attendance_rate'].tolist()))})."
    return truth, expl

def stmt_10(df: pd.DataFrame):
    """10. All students who study at least 8.5 hours per week score at most 80."""
    study = df[df["study_hours_week"] >= 8.5]
    condition = study["test_score"] <= 80
    truth = condition.all()
    if truth:
        expl = f"All {len(study)} students studying ≥8.5 hours score ≤80."
    else:
        viol = study[~condition]
        expl = f"{len(viol)} students studying ≥8.5 hours score >80 (scores: {', '.join(map(str, viol['test_score'].tolist()))})."
    return truth, expl

def stmt_11(df: pd.DataFrame):
    """11. All students who study at least 9 hours per week score at most 93."""
    study = df[df["study_hours_week"] >= 9]
    condition = study["test_score"] <= 93
    truth = condition.all()
    if truth:
        expl = f"All {len(study)} students studying ≥9 hours score ≤93."
    else:
        viol = study[~condition]
        expl = f"{len(viol)} students studying ≥9 hours score >93 (scores: {', '.join(map(str, viol['test_score'].tolist()))})."
    return truth, expl

def stmt_12(df: pd.DataFrame):
    """12. All students who study at least 8 hours per week have attendance rate of at least 84.5%."""
    study = df[df["study_hours_week"] >= 8]
    condition = study["attendance_rate"] >= 84.5
    truth = condition.all()
    if truth:
        expl = f"All {len(study)} students studying ≥8 hours have attendance ≥84.5%."
    else:
        viol = study[~condition]
        expl = f"{len(viol)} students studying ≥8 hours have attendance <84.5% (attendance rates: {', '.join(map(str, viol['attendance_rate'].tolist()))})."
    return truth, expl

def stmt_13(df: pd.DataFrame):
    """13. All students with attendance rate of at least 95% score at least 80."""
    high_att = df[df["attendance_rate"] >= 95]
    condition = high_att["test_score"] >= 80
    truth = condition.all()
    if truth:
        expl = f"All {len(high_att)} students with attendance ≥95% score ≥80."
    else:
        viol = high_att[~condition]
        expl = f"{len(viol)} students with attendance ≥95% score <80 (scores: {', '.join(map(str, viol['test_score'].tolist()))})."
    return truth, expl

def stmt_14(df: pd.DataFrame):
    """14. All students with attendance rate of 90% or less score at most 97."""
    low_att = df[df["attendance_rate"] <= 90]
    condition = low_att["test_score"] <= 97
    truth = condition.all()
    if truth:
        expl = f"All {len(low_att)} students with attendance ≤90% score ≤97."
    else:
        viol = low_att[~condition]
        expl = f"{len(viol)} students with attendance ≤90% score >97 (scores: {', '.join(map(str, viol['test_score'].tolist()))})."
    return truth, expl

def stmt_15(df: pd.DataFrame):
    """15. All students with attendance rate of 88.4% or less score at most 97."""
    low_att = df[df["attendance_rate"] <= 88.4]
    condition = low_att["test_score"] <= 97
    truth = condition.all()
    if truth:
        expl = f"All {len(low_att)} students with attendance ≤88.4% score ≤97."
    else:
        viol = low_att[~condition]
        expl = f"{len(viol)} students with attendance ≤88.4% score >97 (scores: {', '.join(map(str, viol['test_score'].tolist()))})."
    return truth, expl

def stmt_16(df: pd.DataFrame):
    """16. There exists at least one student with attendance rate of 95% or higher who is not a club member."""
    exists = df[(df["attendance_rate"] >= 95) & (df["club_member"] == False)]
    truth = not exists.empty
    if truth:
        expl = f"Found {len(exists)} student(s) with attendance ≥95% who are not club members."
    else:
        expl = "No student with attendance ≥95% who is not a club member."
    return truth, expl

def stmt_17(df: pd.DataFrame):
    """17. There exists at least one student who studies more than 8 hours per week and scores below 80."""
    exists = df[(df["study_hours_week"] > 8) & (df["test_score"] < 80)]
    truth = not exists.empty
    if truth:
        expl = f"Found {len(exists)} student(s) studying >8 hours and scoring <80."
    else:
        expl = "No student studies >8 hours and scores <80."
    return truth, expl

def stmt_18(df: pd.DataFrame):
    """18. There exists at least one club member who studies fewer than 4 hours per week."""
    exists = df[(df["club_member"] == True) & (df["study_hours_week"] < 4)]
    truth = not exists.empty
    if truth:
        expl = f"Found {len(exists)} club member(s) studying <4 hours."
    else:
        expl = "No club member studies <4 hours."
    return truth, expl

def stmt_19(df: pd.DataFrame):
    """19. There exists at least one grade 10 student with attendance below 88."""
    exists = df[(df["grade_level"] == 10) & (df["attendance_rate"] < 88)]
    truth = not exists.empty
    if truth:
        expl = f"Found {len(exists)} grade 10 student(s) with attendance <88%."
    else:
        expl = "No grade 10 student has attendance <88%."
    return truth, expl

def stmt_20(df: pd.DataFrame):
    """20. There exists at least one grade 10 student with test score below 70."""
    exists = df[(df["grade_level"] == 10) & (df["test_score"] < 70)]
    truth = not exists.empty
    if truth:
        expl = f"Found {len(exists)} grade 10 student(s) with test score <70."
    else:
        expl = "No grade 10 student has test score <70."
    return truth, expl

def main():
    df = pd.read_csv("/content/drive/MyDrive/PhD2020/Year6/Spring2026/RA2026/July_Final_Setup_Results/GPT-3-Tables/table_50.csv")

    # Convert numeric columns
    numeric_cols = ["grade_level", "study_hours_week", "attendance_rate", "test_score"]
    for col in numeric_cols:
        df[col] = pd.to_numeric(df[col], errors='coerce')

    # Convert club_member to boolean
    if df["club_member"].dtype == object or df["club_member"].dtype == str:
        df["club_member"] = df["club_member"].astype(str).map({
            "True": True,
            "False": False,
            "1": True,
            "0": False,
            "true": True,
            "false": False
        })
    # If still not boolean, try numeric conversion
    if df["club_member"].dtype != bool:
        df["club_member"] = pd.to_numeric(df["club_member"], errors='coerce').fillna(0).astype(bool)

    checks = [
        (1, stmt_1), (2, stmt_2), (3, stmt_3), (4, stmt_4), (5, stmt_5),
        (6, stmt_6), (7, stmt_7), (8, stmt_8), (9, stmt_9), (10, stmt_10),
        (11, stmt_11), (12, stmt_12), (13, stmt_13), (14, stmt_14), (15, stmt_15),
        (16, stmt_16), (17, stmt_17), (18, stmt_18), (19, stmt_19), (20, stmt_20)
    ]

    for num, func in checks:
        truth, explanation = func(df)
        print_result(num, func.__doc__.strip(), truth, explanation)

if __name__ == "__main__":
    main()