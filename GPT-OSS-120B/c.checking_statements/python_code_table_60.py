import pandas as pd

def print_result(statement_no: int, description: str, truth: bool, explanation: str):
    status = "TRUE" if truth else "FALSE"
    print(f"\nStatement {statement_no}: {status}")
    print(f"  - {description}")
    print(f"  - Explanation: {explanation}")

def stmt_1(df: pd.DataFrame):
    """1. For all 12th graders, the test score is at most 89."""
    subset = df[df["grade_level"] == 12]
    condition = subset["test_score"] <= 89
    truth = condition.all()
    if truth:
        expl = f"All {len(subset)} 12th graders have test_score ≤ 89."
    else:
        viol = subset[~condition]
        expl = f"{len(viol)} 12th graders violate (scores: {', '.join(map(str, viol['test_score'].tolist()))})."
    return truth, expl

def stmt_2(df: pd.DataFrame):
    """2. There exists at least one student who studies more than 11 hours per week."""
    condition = df["study_hours_week"] > 11
    truth = condition.any()
    if truth:
        expl = f"{condition.sum()} student(s) study > 11 hours."
    else:
        expl = "No student studies > 11 hours."
    return truth, expl

def stmt_3(df: pd.DataFrame):
    """3. Most students have an attendance rate above 90%."""
    condition = df["attendance_rate"] > 90
    proportion = condition.mean()
    truth = proportion > 0.5
    expl = f"{condition.sum()} out of {len(df)} ({proportion:.1%}) have attendance > 90%."
    return truth, expl

def stmt_4(df: pd.DataFrame):
    """4. No 10th grader has a test score below 70."""
    subset = df[df["grade_level"] == 10]
    condition = subset["test_score"] >= 70
    truth = condition.all()
    if truth:
        expl = f"All {len(subset)} 10th graders have test_score ≥ 70."
    else:
        viol = subset[~condition]
        expl = f"{len(viol)} 10th graders violate (scores: {', '.join(map(str, viol['test_score'].tolist()))})."
    return truth, expl

def stmt_5(df: pd.DataFrame):
    """5. If a student is a club member, then their attendance rate is at least 85%."""
    subset = df[df["club_member"]]
    condition = subset["attendance_rate"] >= 85
    truth = condition.all()
    if truth:
        expl = f"All {len(subset)} club members have attendance ≥ 85%."
    else:
        viol = subset[~condition]
        expl = f"{len(viol)} club members violate (attendance: {', '.join(map(str, viol['attendance_rate'].tolist()))})."
    return truth, expl

def stmt_6(df: pd.DataFrame):
    """6. If a student studies less than 3 hours per week, then they are in grade 9 or 10 and have a test score of at least 84."""
    subset = df[df["study_hours_week"] < 3]
    condition = subset["grade_level"].isin([9, 10]) & (subset["test_score"] >= 84)
    truth = condition.all()
    if truth:
        expl = f"All {len(subset)} low‑study students satisfy grade 9/10 and test_score ≥ 84."
    else:
        viol = subset[~condition]
        expl = f"{len(viol)} low‑study students violate (grades: {', '.join(map(str, viol['grade_level'].tolist()))}, scores: {', '.join(map(str, viol['test_score'].tolist()))})."
    return truth, expl

def stmt_7(df: pd.DataFrame):
    """7. All students who study at least 10 hours per week have test scores of at least 84."""
    subset = df[df["study_hours_week"] >= 10]
    condition = subset["test_score"] >= 84
    truth = condition.all()
    if truth:
        expl = f"All {len(subset)} students studying ≥10h have test_score ≥84."
    else:
        viol = subset[~condition]
        expl = f"{len(viol)} students violate (scores: {', '.join(map(str, viol['test_score'].tolist()))})."
    return truth, expl

def stmt_8(df: pd.DataFrame):
    """8. There exists at least one 11th grader with an attendance rate above 95%."""
    condition = (df["grade_level"] == 11) & (df["attendance_rate"] > 95)
    truth = condition.any()
    if truth:
        expl = f"{condition.sum()} 11th grader(s) have attendance > 95%."
    else:
        expl = "No 11th grader has attendance > 95%."
    return truth, expl

def stmt_9(df: pd.DataFrame):
    """9. Most club members have an attendance rate above 90%."""
    club = df[df["club_member"]]
    if len(club) == 0:
        return False, "No club members in data."
    condition = club["attendance_rate"] > 90
    proportion = condition.mean()
    truth = proportion > 0.5
    expl = f"{condition.sum()} out of {len(club)} ({proportion:.1%}) club members have attendance > 90%."
    return truth, expl

def stmt_10(df: pd.DataFrame):
    """10. If a student is in grade 12, then their study hours are at most 8.4."""
    subset = df[df["grade_level"] == 12]
    condition = subset["study_hours_week"] <= 8.4
    truth = condition.all()
    if truth:
        expl = f"All {len(subset)} 12th graders study ≤ 8.4 hours."
    else:
        viol = subset[~condition]
        expl = f"{len(viol)} 12th graders violate (hours: {', '.join(map(str, viol['study_hours_week'].tolist()))})."
    return truth, expl

def stmt_11(df: pd.DataFrame):
    """11. All students with an attendance rate above 95% have test scores below 85."""
    subset = df[df["attendance_rate"] > 95]
    condition = subset["test_score"] < 85
    truth = condition.all()
    if truth:
        expl = f"All {len(subset)} high‑attendance students have test_score < 85."
    else:
        viol = subset[~condition]
        expl = f"{len(viol)} students violate (scores: {', '.join(map(str, viol['test_score'].tolist()))})."
    return truth, expl

def stmt_12(df: pd.DataFrame):
    """12. There exists at least one student with a test score of 75 who is a club member."""
    condition = (df["test_score"] == 75) & (df["club_member"])
    truth = condition.any()
    if truth:
        expl = f"{condition.sum()} student(s) have score 75 and are club members."
    else:
        expl = "No student with score 75 is a club member."
    return truth, expl

def stmt_13(df: pd.DataFrame):
    """13. Most students have study hours between 2.5 and 10 hours inclusive."""
    condition = df["study_hours_week"].between(2.5, 10, inclusive="both")
    proportion = condition.mean()
    truth = proportion > 0.5
    expl = f"{condition.sum()} out of {len(df)} ({proportion:.1%}) have study_hours in [2.5,10]."
    return truth, expl

def stmt_14(df: pd.DataFrame):
    """14. If a student’s test score is at least 90, then their attendance rate is at least 84%."""
    subset = df[df["test_score"] >= 90]
    condition = subset["attendance_rate"] >= 84
    truth = condition.all()
    if truth:
        expl = f"All {len(subset)} students with score ≥90 have attendance ≥84%."
    else:
        viol = subset[~condition]
        expl = f"{len(viol)} students violate (attendance: {', '.join(map(str, viol['attendance_rate'].tolist()))})."
    return truth, expl

def stmt_15(df: pd.DataFrame):
    """15. No student who studies less than 3 hours per week is a club member."""
    subset = df[df["study_hours_week"] < 3]
    condition = ~subset["club_member"]
    truth = condition.all()
    if truth:
        expl = f"All {len(subset)} low‑study students are non‑club members."
    else:
        viol = subset[subset["club_member"]]
        expl = f"{len(viol)} low‑study students are club members."
    return truth, expl

def stmt_16(df: pd.DataFrame):
    """16. All 9th graders have an attendance rate above 84%."""
    subset = df[df["grade_level"] == 9]
    condition = subset["attendance_rate"] > 84
    truth = condition.all()
    if truth:
        expl = f"All {len(subset)} 9th graders have attendance > 84%."
    else:
        viol = subset[~condition]
        expl = f"{len(viol)} 9th graders violate (attendance: {', '.join(map(str, viol['attendance_rate'].tolist()))})."
    return truth, expl

def stmt_17(df: pd.DataFrame):
    """17. There exists at least one 10th grader who is not a club member and has a test score above 85."""
    condition = (df["grade_level"] == 10) & (~df["club_member"]) & (df["test_score"] > 85)
    truth = condition.any()
    if truth:
        expl = f"{condition.sum()} matching 10th grader(s) found."
    else:
        expl = "No 10th grader meets all three criteria."
    return truth, expl

def stmt_18(df: pd.DataFrame):
    """18. Most students have test scores above 80."""
    condition = df["test_score"] > 80
    proportion = condition.mean()
    truth = proportion > 0.5
    expl = f"{condition.sum()} out of {len(df)} ({proportion:.1%}) have test_score > 80."
    return truth, expl

def stmt_19(df: pd.DataFrame):
    """19. If a student’s attendance rate is below 86%, then they are in grade 12."""
    subset = df[df["attendance_rate"] < 86]
    condition = subset["grade_level"] == 12
    truth = condition.all()
    if truth:
        expl = f"All {len(subset)} low‑attendance students are in grade 12."
    else:
        viol = subset[~condition]
        expl = f"{len(viol)} low‑attendance students are not in grade 12 (grades: {', '.join(map(str, viol['grade_level'].tolist()))})."
    return truth, expl

def stmt_20(df: pd.DataFrame):
    """20. All club members have study hours of at most 10.5."""
    subset = df[df["club_member"]]
    condition = subset["study_hours_week"] <= 10.5
    truth = condition.all()
    if truth:
        expl = f"All {len(subset)} club members study ≤ 10.5 hours."
    else:
        viol = subset[~condition]
        expl = f"{len(viol)} club members violate (hours: {', '.join(map(str, viol['study_hours_week'].tolist()))})."
    return truth, expl

def main():
    df = pd.read_csv("./GPT-3-Tables/table_60.csv")

    # Convert numeric columns
    for col in ["grade_level", "study_hours_week", "attendance_rate", "test_score"]:
        df[col] = pd.to_numeric(df[col], errors="coerce")

    # Normalize club_member to boolean
    if df["club_member"].dtype != bool:
        df["club_member"] = df["club_member"].astype(str).str.lower().map({
            "true": True,
            "yes": True,
            "1": True,
            "false": False,
            "no": False,
            "0": False
        }).fillna(False)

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