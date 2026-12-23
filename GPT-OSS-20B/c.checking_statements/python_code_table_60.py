import pandas as pd

def print_result(statement_no: int, description: str, truth: bool, explanation: str):
    status = "TRUE" if truth else "FALSE"
    print(f"\nStatement {statement_no}: {status}")
    print(f"  - {description}")
    print(f"  - Explanation: {explanation}")

def stmt_1(df: pd.DataFrame):
    """1. All club members study more than 2.7 hours per week."""
    club = df[df["club_member"]]
    condition = club["study_hours_week"] > 2.7
    truth = condition.all()
    if truth:
        expl = f"All {len(club)} club members study more than 2.7 hours."
    else:
        viol = club[~condition]
        expl = f"{len(viol)} club members violate the rule (study hours: {', '.join(map(str, viol['study_hours_week'].tolist()))})."
    return truth, expl

def stmt_2(df: pd.DataFrame):
    """2. There exists at least one student who scored 97 on the test."""
    truth = (df["test_score"] == 97).any()
    if truth:
        expl = "At least one student scored 97."
    else:
        expl = "No student scored 97."
    return truth, expl

def stmt_3(df: pd.DataFrame):
    """3. Most students have an attendance rate higher than 85%."""
    count_above = (df["attendance_rate"] > 85).sum()
    truth = count_above > len(df) / 2
    if truth:
        expl = f"{count_above} out of {len(df)} students have attendance >85%."
    else:
        expl = f"Only {count_above} out of {len(df)} students have attendance >85%."
    return truth, expl

def stmt_4(df: pd.DataFrame):
    """4. No student studies less than 2.5 hours per week."""
    condition = df["study_hours_week"] >= 2.5
    truth = condition.all()
    if truth:
        expl = "All students study at least 2.5 hours."
    else:
        viol = df[~condition]
        expl = f"{len(viol)} students study less than 2.5 hours (hours: {', '.join(map(str, viol['study_hours_week'].tolist()))})."
    return truth, expl

def stmt_5(df: pd.DataFrame):
    """5. All grade 12 students scored 94 or less on the test."""
    grade12 = df[df["grade_level"] == 12]
    condition = grade12["test_score"] <= 94
    truth = condition.all()
    if truth:
        expl = f"All {len(grade12)} grade 12 students scored ≤94."
    else:
        viol = grade12[~condition]
        expl = f"{len(viol)} grade 12 students scored >94 (scores: {', '.join(map(str, viol['test_score'].tolist()))})."
    return truth, expl

def stmt_6(df: pd.DataFrame):
    """6. All students who study more than 10 hours per week scored at least 90."""
    high_study = df[df["study_hours_week"] > 10]
    condition = high_study["test_score"] >= 90
    truth = condition.all()
    if truth:
        expl = f"All {len(high_study)} students studying >10h scored ≥90."
    else:
        viol = high_study[~condition]
        expl = f"{len(viol)} students studying >10h scored <90 (scores: {', '.join(map(str, viol['test_score'].tolist()))})."
    return truth, expl

def stmt_7(df: pd.DataFrame):
    """7. There exists at least one student whose attendance rate is exactly 85%."""
    truth = (df["attendance_rate"] == 85).any()
    if truth:
        expl = "At least one student has attendance rate exactly 85%."
    else:
        expl = "No student has attendance rate exactly 85%."
    return truth, expl

def stmt_8(df: pd.DataFrame):
    """8. All grade 9 students scored above 80."""
    grade9 = df[df["grade_level"] == 9]
    condition = grade9["test_score"] > 80
    truth = condition.all()
    if truth:
        expl = f"All {len(grade9)} grade 9 students scored >80."
    else:
        viol = grade9[~condition]
        expl = f"{len(viol)} grade 9 students scored ≤80 (scores: {', '.join(map(str, viol['test_score'].tolist()))})."
    return truth, expl

def stmt_9(df: pd.DataFrame):
    """9. There exists a grade 10 student who studies less than 3 hours per week."""
    truth = ((df["grade_level"] == 10) & (df["study_hours_week"] < 3)).any()
    if truth:
        expl = "At least one grade 10 student studies <3 hours."
    else:
        expl = "No grade 10 student studies <3 hours."
    return truth, expl

def stmt_10(df: pd.DataFrame):
    """10. All club members have an attendance rate of at least 85%."""
    club = df[df["club_member"]]
    condition = club["attendance_rate"] >= 85
    truth = condition.all()
    if truth:
        expl = f"All {len(club)} club members have attendance ≥85%."
    else:
        viol = club[~condition]
        expl = f"{len(viol)} club members have attendance <85% (rates: {', '.join(map(str, viol['attendance_rate'].tolist()))})."
    return truth, expl

def stmt_11(df: pd.DataFrame):
    """11. The student who studies the most hours per week is S060006, with 11.9 hours."""
    max_hours = df["study_hours_week"].max()
    row = df[df["study_hours_week"] == max_hours].iloc[0]
    truth = (row["student_id"] == "S060006") and abs(row["study_hours_week"] - 11.9) < 1e-6
    if truth:
        expl = f"Student {row['student_id']} studies the most hours: {row['study_hours_week']}."
    else:
        expl = f"Student {row['student_id']} studies the most hours: {row['study_hours_week']}, not S060006 with 11.9."
    return truth, expl

def stmt_12(df: pd.DataFrame):
    """12. The student with the lowest attendance rate is S060013, at 84.2%."""
    min_att = df["attendance_rate"].min()
    row = df[df["attendance_rate"] == min_att].iloc[0]
    truth = (row["student_id"] == "S060013") and abs(row["attendance_rate"] - 84.2) < 1e-6
    if truth:
        expl = f"Student {row['student_id']} has the lowest attendance: {row['attendance_rate']}%."
    else:
        expl = f"Student {row['student_id']} has the lowest attendance: {row['attendance_rate']}%, not S060013 with 84.2%."
    return truth, expl

def stmt_13(df: pd.DataFrame):
    """13. There are more grade 12 students than grade 9 students."""
    count12 = len(df[df["grade_level"] == 12])
    count9 = len(df[df["grade_level"] == 9])
    truth = count12 > count9
    if truth:
        expl = f"Grade 12: {count12}, Grade 9: {count9}."
    else:
        expl = f"Grade 12: {count12}, Grade 9: {count9}."
    return truth, expl

def stmt_14(df: pd.DataFrame):
    """14. The average test score of non‑club members is higher than that of club members."""
    mean_club = df[df["club_member"]]["test_score"].mean()
    mean_non = df[~df["club_member"]]["test_score"].mean()
    truth = mean_non > mean_club
    if truth:
        expl = f"Non‑club mean {mean_non:.2f} > club mean {mean_club:.2f}."
    else:
        expl = f"Non‑club mean {mean_non:.2f} ≤ club mean {mean_club:.2f}."
    return truth, expl

def stmt_15(df: pd.DataFrame):
    """15. The student with the highest attendance rate is S060005, at 98.2%."""
    max_att = df["attendance_rate"].max()
    row = df[df["attendance_rate"] == max_att].iloc[0]
    truth = (row["student_id"] == "S060005") and abs(row["attendance_rate"] - 98.2) < 1e-6
    if truth:
        expl = f"Student {row['student_id']} has the highest attendance: {row['attendance_rate']}%."
    else:
        expl = f"Student {row['student_id']} has the highest attendance: {row['attendance_rate']}%, not S060005 with 98.2%."
    return truth, expl

def stmt_16(df: pd.DataFrame):
    """16. The student who studies the least hours per week is S060013, with 2.7 hours."""
    min_hours = df["study_hours_week"].min()
    row = df[df["study_hours_week"] == min_hours].iloc[0]
    truth = (row["student_id"] == "S060013") and abs(row["study_hours_week"] - 2.7) < 1e-6
    if truth:
        expl = f"Student {row['student_id']} studies the least hours: {row['study_hours_week']}."
    else:
        expl = f"Student {row['student_id']} studies the least hours: {row['study_hours_week']}, not S060013 with 2.7."
    return truth, expl

def stmt_17(df: pd.DataFrame):
    """17. There exists a student who studies less than 5 hours per week and scored above 90."""
    truth = ((df["study_hours_week"] < 5) & (df["test_score"] > 90)).any()
    if truth:
        expl = "At least one student studies <5h and scored >90."
    else:
        expl = "No student studies <5h and scored >90."
    return truth, expl

def stmt_18(df: pd.DataFrame):
    """18. All grade 11 students have an attendance rate of at least 87%."""
    grade11 = df[df["grade_level"] == 11]
    condition = grade11["attendance_rate"] >= 87
    truth = condition.all()
    if truth:
        expl = f"All {len(grade11)} grade 11 students have attendance ≥87%."
    else:
        viol = grade11[~condition]
        expl = f"{len(viol)} grade 11 students have attendance <87% (rates: {', '.join(map(str, viol['attendance_rate'].tolist()))})."
    return truth, expl

def stmt_19(df: pd.DataFrame):
    """19. The lowest test score in the dataset is 75, achieved by students S060002, S060004, and S060010."""
    min_score = df["test_score"].min()
    rows = df[df["test_score"] == min_score]
    ids = set(rows["student_id"])
    truth = (min_score == 75) and ids == {"S060002", "S060004", "S060010"}
    if truth:
        expl = f"Lowest score {min_score} achieved by {', '.join(sorted(ids))}."
    else:
        expl = f"Lowest score {min_score} achieved by {', '.join(sorted(ids))}, not matching expected."
    return truth, expl

def stmt_20(df: pd.DataFrame):
    """20. The highest test score is 97, earned by student S060007."""
    max_score = df["test_score"].max()
    rows = df[df["test_score"] == max_score]
    truth = (max_score == 97) and len(rows) == 1 and rows.iloc[0]["student_id"] == "S060007"
    if truth:
        expl = f"Highest score {max_score} earned by {rows.iloc[0]['student_id']}."
    else:
        expl = f"Highest score {max_score} earned by {rows.iloc[0]['student_id'] if not rows.empty else 'none'}, not S060007 with 97."
    return truth, expl

def main():
    df = pd.read_csv("/content/drive/MyDrive/PhD2020/Year6/Spring2026/RA2026/July_Final_Setup_Results/GPT-3-Tables/table_60.csv")

    # Convert numeric columns safely
    for col in ["grade_level", "study_hours_week", "attendance_rate", "test_score"]:
        df[col] = pd.to_numeric(df[col], errors="coerce")

    # Convert club_member to boolean
    df["club_member"] = df["club_member"].astype(str).str.strip().str.lower().isin(["true", "1", "yes", "y", "t"])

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