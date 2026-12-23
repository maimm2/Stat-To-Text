import pandas as pd

def print_result(statement_no: int, description: str, truth: bool, explanation: str):
    status = "TRUE" if truth else "FALSE"
    print(f"\nStatement {statement_no}: {status}")
    print(f"  - {description}")
    print(f"  - Explanation: {explanation}")

def stmt_1(df: pd.DataFrame):
    """1. All students who are club members have an attendance_rate of at least 88%."""
    members = df[df["club_member"].str.lower() == "yes"]
    condition = members["attendance_rate"] >= 88
    truth = condition.all()
    if truth:
        expl = f"All {len(members)} club members have attendance_rate >= 88%."
    else:
        viol = members[~condition]
        expl = f"{len(viol)} club members violate the rule (attendance_rate: {', '.join(map(str, viol['attendance_rate'].tolist()))})."
    return truth, expl

def stmt_2(df: pd.DataFrame):
    """2. All students with study_hours_week greater than 10 have a test_score of at least 70."""
    high_hours = df[df["study_hours_week"] > 10]
    condition = high_hours["test_score"] >= 70
    truth = condition.all()
    if truth:
        expl = f"All {len(high_hours)} students with study_hours_week > 10 have test_score >= 70."
    else:
        viol = high_hours[~condition]
        expl = f"{len(viol)} students violate the rule (test_score: {', '.join(map(str, viol['test_score'].tolist()))})."
    return truth, expl

def stmt_3(df: pd.DataFrame):
    """3. All students with attendance_rate above 95% have a test_score below 80."""
    high_att = df[df["attendance_rate"] > 95]
    condition = high_att["test_score"] < 80
    truth = condition.all()
    if truth:
        expl = f"All {len(high_att)} students with attendance_rate > 95% have test_score < 80."
    else:
        viol = high_att[~condition]
        expl = f"{len(viol)} students violate the rule (test_score: {', '.join(map(str, viol['test_score'].tolist()))})."
    return truth, expl

def stmt_4(df: pd.DataFrame):
    """4. All students in grade 12 have an attendance_rate of at least 93.5%."""
    grade12 = df[df["grade_level"] == 12]
    condition = grade12["attendance_rate"] >= 93.5
    truth = condition.all()
    if truth:
        expl = f"All {len(grade12)} grade 12 students have attendance_rate >= 93.5%."
    else:
        viol = grade12[~condition]
        expl = f"{len(viol)} grade 12 students violate the rule (attendance_rate: {', '.join(map(str, viol['attendance_rate'].tolist()))})."
    return truth, expl

def stmt_5(df: pd.DataFrame):
    """5. All students in grade 9 have study_hours_week of at least 6.4."""
    grade9 = df[df["grade_level"] == 9]
    condition = grade9["study_hours_week"] >= 6.4
    truth = condition.all()
    if truth:
        expl = f"All {len(grade9)} grade 9 students have study_hours_week >= 6.4."
    else:
        viol = grade9[~condition]
        expl = f"{len(viol)} grade 9 students violate the rule (study_hours_week: {', '.join(map(str, viol['study_hours_week'].tolist()))})."
    return truth, expl

def stmt_6(df: pd.DataFrame):
    """6. All students in grade 10 have an attendance_rate of at least 88.3%."""
    grade10 = df[df["grade_level"] == 10]
    condition = grade10["attendance_rate"] >= 88.3
    truth = condition.all()
    if truth:
        expl = f"All {len(grade10)} grade 10 students have attendance_rate >= 88.3%."
    else:
        viol = grade10[~condition]
        expl = f"{len(viol)} grade 10 students violate the rule (attendance_rate: {', '.join(map(str, viol['attendance_rate'].tolist()))})."
    return truth, expl

def stmt_7(df: pd.DataFrame):
    """7. All students with club_member no have study_hours_week of at least 4.4."""
    non_members = df[df["club_member"].str.lower() == "no"]
    condition = non_members["study_hours_week"] >= 4.4
    truth = condition.all()
    if truth:
        expl = f"All {len(non_members)} non‑members have study_hours_week >= 4.4."
    else:
        viol = non_members[~condition]
        expl = f"{len(viol)} non‑members violate the rule (study_hours_week: {', '.join(map(str, viol['study_hours_week'].tolist()))})."
    return truth, expl

def stmt_8(df: pd.DataFrame):
    """8. Most students have an attendance_rate above 90% (13 out of 15)."""
    total = len(df)
    count = (df["attendance_rate"] > 90).sum()
    truth = (count == 13 and total == 15)
    if truth:
        expl = f"13 out of 15 students have attendance_rate > 90%."
    else:
        expl = f"{count} out of {total} students have attendance_rate > 90%."
    return truth, expl

def stmt_9(df: pd.DataFrame):
    """9. Most students have a test_score above 80% (9 out of 15)."""
    total = len(df)
    count = (df["test_score"] > 80).sum()
    truth = (count == 9 and total == 15)
    if truth:
        expl = f"9 out of 15 students have test_score > 80%."
    else:
        expl = f"{count} out of {total} students have test_score > 80%."
    return truth, expl

def stmt_10(df: pd.DataFrame):
    """10. Most students have study_hours_week below 10 (11 out of 15)."""
    total = len(df)
    count = (df["study_hours_week"] < 10).sum()
    truth = (count == 11 and total == 15)
    if truth:
        expl = f"11 out of 15 students have study_hours_week < 10."
    else:
        expl = f"{count} out of {total} students have study_hours_week < 10."
    return truth, expl

def stmt_11(df: pd.DataFrame):
    """11. Most students are in grade 10 or 11 (9 out of 15)."""
    total = len(df)
    count = df[df["grade_level"].isin([10, 11])].shape[0]
    truth = (count == 9 and total == 15)
    if truth:
        expl = f"9 out of 15 students are in grade 10 or 11."
    else:
        expl = f"{count} out of {total} students are in grade 10 or 11."
    return truth, expl

def stmt_12(df: pd.DataFrame):
    """12. The student with the highest test_score is S020006 with 96, a non‑member."""
    max_row = df.loc[df["test_score"].idxmax()]
    truth = (max_row["student_id"] == "S020006" and
             max_row["test_score"] == 96 and
             max_row["club_member"].str.lower() == "no")
    if truth:
        expl = f"Student {max_row['student_id']} has the highest test_score of 96 and is a non‑member."
    else:
        expl = f"Highest test_score is {max_row['test_score']} by {max_row['student_id']} ({max_row['club_member']})."
    return truth, expl

def stmt_13(df: pd.DataFrame):
    """13. The student with the lowest test_score is S020012 with 67, a non‑member."""
    min_row = df.loc[df["test_score"].idxmin()]
    truth = (min_row["student_id"] == "S020012" and
             min_row["test_score"] == 67 and
             min_row["club_member"].str.lower() == "no")
    if truth:
        expl = f"Student {min_row['student_id']} has the lowest test_score of 67 and is a non‑member."
    else:
        expl = f"Lowest test_score is {min_row['test_score']} by {min_row['student_id']} ({min_row['club_member']})."
    return truth, expl

def stmt_14(df: pd.DataFrame):
    """14. The student with the highest attendance_rate is S020002 with 98.7, a club member."""
    max_row = df.loc[df["attendance_rate"].idxmax()]
    truth = (max_row["student_id"] == "S020002" and
             max_row["attendance_rate"] == 98.7 and
             max_row["club_member"].str.lower() == "yes")
    if truth:
        expl = f"Student {max_row['student_id']} has the highest attendance_rate of 98.7 and is a club member."
    else:
        expl = f"Highest attendance_rate is {max_row['attendance_rate']} by {max_row['student_id']} ({max_row['club_member']})."
    return truth, expl

def stmt_15(df: pd.DataFrame):
    """15. The student with the lowest attendance_rate is S020008 with 88.3, a club member."""
    min_row = df.loc[df["attendance_rate"].idxmin()]
    truth = (min_row["student_id"] == "S020008" and
             min_row["attendance_rate"] == 88.3 and
             min_row["club_member"].str.lower() == "yes")
    if truth:
        expl = f"Student {min_row['student_id']} has the lowest attendance_rate of 88.3 and is a club member."
    else:
        expl = f"Lowest attendance_rate is {min_row['attendance_rate']} by {min_row['student_id']} ({min_row['club_member']})."
    return truth, expl

def stmt_16(df: pd.DataFrame):
    """16. The maximum study_hours_week of 11.6 is achieved by both a club member (S020008) and a non‑member (S020006)."""
    max_val = df["study_hours_week"].max()
    rows = df[df["study_hours_week"] == max_val]
    truth = (max_val == 11.6 and
             rows.shape[0] == 2 and
             set(rows["student_id"].tolist()) == {"S020008", "S020006"} and
             set(rows["club_member"].str.lower().tolist()) == {"yes", "no"})
    if truth:
        expl = f"Both S020008 (club member) and S020006 (non‑member) have study_hours_week of 11.6."
    else:
        expl = f"Maximum study_hours_week is {max_val} by {rows['student_id'].tolist()}."
    return truth, expl

def stmt_17(df: pd.DataFrame):
    """17. The minimum study_hours_week of 2.3 is achieved by a club member (S020002)."""
    min_val = df["study_hours_week"].min()
    row = df[df["study_hours_week"] == min_val].iloc[0]
    truth = (min_val == 2.3 and
             row["student_id"] == "S020002" and
             row["club_member"].str.lower() == "yes")
    if truth:
        expl = f"Student S020002 (club member) has the minimum study_hours_week of 2.3."
    else:
        expl = f"Minimum study_hours_week is {min_val} by {row['student_id']} ({row['club_member']})."
    return truth, expl

def stmt_18(df: pd.DataFrame):
    """18. Club members study on average 6.9 hours per week, while non‑members study 8.7 hours per week."""
    members = df[df["club_member"].str.lower() == "yes"]
    non_members = df[df["club_member"].str.lower() == "no"]
    mean_members = members["study_hours_week"].mean()
    mean_non = non_members["study_hours_week"].mean()
    truth = (abs(mean_members - 6.9) < 0.1 and abs(mean_non - 8.7) < 0.1)
    if truth:
        expl = f"Club members average {mean_members:.2f} hrs/week; non‑members average {mean_non:.2f} hrs/week."
    else:
        expl = f"Club members average {mean_members:.2f} hrs/week; non‑members average {mean_non:.2f} hrs/week."
    return truth, expl

def stmt_19(df: pd.DataFrame):
    """19. Club members have an average attendance_rate of 93.7%, slightly lower than the 93.8% average for non‑members."""
    members = df[df["club_member"].str.lower() == "yes"]
    non_members = df[df["club_member"].str.lower() == "no"]
    mean_members = members["attendance_rate"].mean()
    mean_non = non_members["attendance_rate"].mean()
    truth = (abs(mean_members - 93.7) < 0.1 and abs(mean_non - 93.8) < 0.1)
    if truth:
        expl = f"Club members average {mean_members:.2f}%; non‑members average {mean_non:.2f}%."
    else:
        expl = f"Club members average {mean_members:.2f}%; non‑members average {mean_non:.2f}%."
    return truth, expl

def stmt_20(df: pd.DataFrame):
    """20. The average test_score for club members is 82.0, compared to 82.6 for non‑members."""
    members = df[df["club_member"].str.lower() == "yes"]
    non_members = df[df["club_member"].str.lower() == "no"]
    mean_members = members["test_score"].mean()
    mean_non = non_members["test_score"].mean()
    truth = (abs(mean_members - 82.0) < 0.1 and abs(mean_non - 82.6) < 0.1)
    if truth:
        expl = f"Club members average {mean_members:.2f}; non‑members average {mean_non:.2f}."
    else:
        expl = f"Club members average {mean_members:.2f}; non‑members average {mean_non:.2f}."
    return truth, expl

def main():
    df = pd.read_csv("/content/drive/MyDrive/PhD2020/Year6/Spring2026/RA2026/July_Final_Setup_Results/GPT-3-Tables/table_20.csv")

    # Convert numeric columns safely
    for col in df.columns:
        if col not in ["student_id", "club_member"]:
            df[col] = pd.to_numeric(df[col], errors="coerce")

    # Ensure club_member is string and lowercased for consistency
    df["club_member"] = df["club_member"].astype(str).str.lower()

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