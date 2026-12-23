import pandas as pd

def print_result(statement_no: int, description: str, truth: bool, explanation: str):
    status = "TRUE" if truth else "FALSE"
    print(f"\nStatement {statement_no}: {status}")
    print(f"  - {description}")
    print(f"  - Explanation: {explanation}")

def normalize_bool(series: pd.Series) -> pd.Series:
    """Convert various string representations to boolean."""
    return series.astype(str).str.strip().str.lower().isin(['true', '1', 'yes', 'y', 't'])

def stmt_1(df: pd.DataFrame):
    """1. All students with a test score of 95 or higher have an attendance rate of at least 84.8%."""
    subset = df[df["test_score"] >= 95]
    condition = subset["attendance_rate"] >= 84.8
    truth = condition.all()
    if truth:
        expl = f"All {len(subset)} students with score ≥95 meet the attendance threshold."
    else:
        viol = subset[~condition]
        expl = f"{len(viol)} students violate (attendance rates: {', '.join(map(str, viol['attendance_rate'].tolist()))})."
    return truth, expl

def stmt_2(df: pd.DataFrame):
    """2. There exists at least one student who studies more than 10 hours per week and is not a club member."""
    condition = (df["study_hours_week"] > 10) & (~df["club_member"])
    truth = condition.any()
    if truth:
        expl = "At least one qualifying student exists."
    else:
        expl = "No student studies >10h/week while not being a club member."
    return truth, expl

def stmt_3(df: pd.DataFrame):
    """3. Most students have an attendance rate above 90%."""
    total = len(df)
    count = (df["attendance_rate"] > 90).sum()
    truth = count / total > 0.5
    expl = f"{count}/{total} ({count/total:.1%}) have attendance >90%."
    return truth, expl

def stmt_4(df: pd.DataFrame):
    """4. No student in grade 9 studies fewer than 4.0 hours per week."""
    subset = df[df["grade_level"] == 9]
    condition = subset["study_hours_week"] >= 4.0
    truth = condition.all()
    if truth:
        expl = f"All {len(subset)} grade‑9 students study ≥4h/week."
    else:
        viol = subset[~condition]
        expl = f"{len(viol)} grade‑9 students study less (hours: {', '.join(map(str, viol['study_hours_week'].tolist()))})."
    return truth, expl

def stmt_5(df: pd.DataFrame):
    """5. If a student is a club member, then their test score is at least 67."""
    members = df[df["club_member"]]
    condition = members["test_score"] >= 67
    truth = condition.all()
    if truth:
        expl = f"All {len(members)} club members have scores ≥67."
    else:
        viol = members[~condition]
        expl = f"{len(viol)} club members have lower scores (scores: {', '.join(map(str, viol['test_score'].tolist()))})."
    return truth, expl

def stmt_6(df: pd.DataFrame):
    """6. All students with attendance rate above 95% have a test score of at least 80."""
    subset = df[df["attendance_rate"] > 95]
    condition = subset["test_score"] >= 80
    truth = condition.all()
    if truth:
        expl = f"All {len(subset)} high‑attendance students meet the score threshold."
    else:
        viol = subset[~condition]
        expl = f"{len(viol)} violate (scores: {', '.join(map(str, viol['test_score'].tolist()))})."
    return truth, expl

def stmt_7(df: pd.DataFrame):
    """7. There exists at least one student in grade 12 who studies exactly 5.0 hours per week."""
    condition = (df["grade_level"] == 12) & (df["study_hours_week"] == 5.0)
    truth = condition.any()
    expl = "At least one such student exists." if truth else "No grade‑12 student studies exactly 5.0h/week."
    return truth, expl

def stmt_8(df: pd.DataFrame):
    """8. Most club members have attendance rates below 90%."""
    members = df[df["club_member"]]
    total = len(members)
    count = (members["attendance_rate"] < 90).sum()
    truth = total > 0 and (count / total > 0.5)
    expl = f"{count}/{total} ({count/total:.1%}) of club members have attendance <90%."
    return truth, expl

def stmt_9(df: pd.DataFrame):
    """9. No student with a test score below 70 studies more than 8 hours per week."""
    subset = df[df["test_score"] < 70]
    condition = subset["study_hours_week"] <= 8
    truth = condition.all()
    if truth:
        expl = f"All {len(subset)} low‑scoring students study ≤8h/week."
    else:
        viol = subset[~condition]
        expl = f"{len(viol)} violate (study hours: {', '.join(map(str, viol['study_hours_week'].tolist()))})."
    return truth, expl

def stmt_10(df: pd.DataFrame):
    """10. If a student is in grade 10, then their attendance rate is at least 86.8%."""
    subset = df[df["grade_level"] == 10]
    condition = subset["attendance_rate"] >= 86.8
    truth = condition.all()
    if truth:
        expl = f"All {len(subset)} grade‑10 students meet the attendance threshold."
    else:
        viol = subset[~condition]
        expl = f"{len(viol)} violate (attendance: {', '.join(map(str, viol['attendance_rate'].tolist()))})."
    return truth, expl

def stmt_11(df: pd.DataFrame):
    """11. All students who study less than 4 hours per week have test scores of at least 62."""
    subset = df[df["study_hours_week"] < 4]
    condition = subset["test_score"] >= 62
    truth = condition.all()
    if truth:
        expl = f"All {len(subset)} low‑study students have scores ≥62."
    else:
        viol = subset[~condition]
        expl = f"{len(viol)} violate (scores: {', '.join(map(str, viol['test_score'].tolist()))})."
    return truth, expl

def stmt_12(df: pd.DataFrame):
    """12. There exists at least one student with a test score of 97 and who is not a club member."""
    condition = (df["test_score"] == 97) & (~df["club_member"])
    truth = condition.any()
    expl = "At least one such student exists." if truth else "No non‑member has a score of 97."
    return truth, expl

def stmt_13(df: pd.DataFrame):
    """13. Most students in grade 11 have attendance rates above 84%."""
    subset = df[df["grade_level"] == 11]
    total = len(subset)
    count = (subset["attendance_rate"] > 84).sum()
    truth = total > 0 and (count / total > 0.5)
    expl = f"{count}/{total} ({count/total:.1%}) of grade‑11 students have attendance >84%."
    return truth, expl

def stmt_14(df: pd.DataFrame):
    """14. There exists at least one club member who studies fewer than 4 hours per week."""
    condition = df["club_member"] & (df["study_hours_week"] < 4)
    truth = condition.any()
    expl = "At least one such club member exists." if truth else "No club member studies <4h/week."
    return truth, expl

def stmt_15(df: pd.DataFrame):
    """15. All students with a test score of 90 or higher have attendance rates of at least 84.5%."""
    subset = df[df["test_score"] >= 90]
    condition = subset["attendance_rate"] >= 84.5
    truth = condition.all()
    if truth:
        expl = f"All {len(subset)} high‑scoring students meet the attendance threshold."
    else:
        viol = subset[~condition]
        expl = f"{len(viol)} violate (attendance: {', '.join(map(str, viol['attendance_rate'].tolist()))})."
    return truth, expl

def stmt_16(df: pd.DataFrame):
    """16. If a student studies more than 9 hours per week, then they are in grade 10 or 12."""
    subset = df[df["study_hours_week"] > 9]
    condition = subset["grade_level"].isin([10, 12])
    truth = condition.all()
    if truth:
        expl = f"All {len(subset)} students studying >9h/week are in grade 10 or 12."
    else:
        viol = subset[~condition]
        expl = f"{len(viol)} violate (grades: {', '.join(map(str, viol['grade_level'].tolist()))})."
    return truth, expl

def stmt_17(df: pd.DataFrame):
    """17. No student in grade 12 has a test score below 67."""
    subset = df[df["grade_level"] == 12]
    condition = subset["test_score"] >= 67
    truth = condition.all()
    if truth:
        expl = f"All {len(subset)} grade‑12 students have scores ≥67."
    else:
        viol = subset[~condition]
        expl = f"{len(viol)} violate (scores: {', '.join(map(str, viol['test_score'].tolist()))})."
    return truth, expl

def stmt_18(df: pd.DataFrame):
    """18. Most students who are not club members have attendance rates above 90%."""
    non_members = df[~df["club_member"]]
    total = len(non_members)
    count = (non_members["attendance_rate"] > 90).sum()
    truth = total > 0 and (count / total > 0.5)
    expl = f"{count}/{total} ({count/total:.1%}) of non‑members have attendance >90%."
    return truth, expl

def stmt_19(df: pd.DataFrame):
    """19. If a student’s attendance rate is above 96%, then their test score is at least 86."""
    subset = df[df["attendance_rate"] > 96]
    condition = subset["test_score"] >= 86
    truth = condition.all()
    if truth:
        expl = f"All {len(subset)} high‑attendance students meet the score threshold."
    else:
        viol = subset[~condition]
        expl = f"{len(viol)} violate (scores: {', '.join(map(str, viol['test_score'].tolist()))})."
    return truth, expl

def stmt_20(df: pd.DataFrame):
    """20. There exists at least one student in grade 9 whose test score is exactly 96."""
    condition = (df["grade_level"] == 9) & (df["test_score"] == 96)
    truth = condition.any()
    expl = "At least one such student exists." if truth else "No grade‑9 student has a score of 96."
    return truth, expl

def main():
    df = pd.read_csv("./GPT-3-Tables/table_50.csv")

    # Convert numeric columns where possible
    for col in df.columns:
        df[col] = pd.to_numeric(df[col], errors='ignore')

    # Ensure boolean interpretation for club_member
    if df["club_member"].dtype == object:
        df["club_member"] = normalize_bool(df["club_member"])
    else:
        # If already numeric, treat non‑zero as True
        df["club_member"] = df["club_member"].astype(bool)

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