import pandas as pd

def print_result(statement_no: int, description: str, truth: bool, explanation: str):
    status = "TRUE" if truth else "FALSE"
    print(f"\nStatement {statement_no}: {status}")
    print(f"  - {description}")
    print(f"  - Explanation: {explanation}")

def convert_club_member(col):
    if pd.api.types.is_bool_dtype(col):
        return col
    if pd.api.types.is_numeric_dtype(col):
        return col.astype(bool)
    # object dtype
    mapping = {
        "True": True, "true": True, "TRUE": True,
        "False": False, "false": False, "FALSE": False,
        "Y": True, "y": True, "N": False, "n": False,
        "1": True, "0": False
    }
    return col.map(mapping).fillna(False)

def stmt_1(df: pd.DataFrame):
    """1. All students with study_hours_week greater than 10 have test_score above 88."""
    cond = df["study_hours_week"] > 10
    if cond.any():
        truth = (df.loc[cond, "test_score"] > 88).all()
        if truth:
            expl = f"All {cond.sum()} students with study_hours_week > 10 have test_score > 88."
        else:
            viol = df.loc[cond & (df["test_score"] <= 88)]
            expl = f"{len(viol)} students with study_hours_week > 10 violate the rule."
    else:
        truth = True
        expl = "No students with study_hours_week > 10, vacuously true."
    return truth, expl

def stmt_2(df: pd.DataFrame):
    """2. There exists at least one student who is a club member and has attendance_rate below 90."""
    cond = df["club_member"] & (df["attendance_rate"] < 90)
    truth = cond.any()
    if truth:
        expl = f"Found {cond.sum()} club member(s) with attendance_rate < 90."
    else:
        expl = "No club member has attendance_rate below 90."
    return truth, expl

def stmt_3(df: pd.DataFrame):
    """3. Most students have attendance_rate above 85."""
    cond = df["attendance_rate"] > 85
    truth = cond.mean() > 0.5
    if truth:
        expl = f"{cond.sum()} out of {len(df)} students have attendance_rate > 85."
    else:
        expl = f"Only {cond.sum()} out of {len(df)} students have attendance_rate > 85."
    return truth, expl

def stmt_4(df: pd.DataFrame):
    """4. No student has study_hours_week less than 2.0."""
    cond = df["study_hours_week"] < 2.0
    truth = not cond.any()
    if truth:
        expl = "All students have study_hours_week >= 2.0."
    else:
        viol = df.loc[cond]
        expl = f"{len(viol)} student(s) have study_hours_week < 2.0."
    return truth, expl

def stmt_5(df: pd.DataFrame):
    """5. If a student is in grade 12, then their test_score is at least 72."""
    cond = df["grade_level"] == 12
    if cond.any():
        truth = (df.loc[cond, "test_score"] >= 72).all()
        if truth:
            expl = f"All {cond.sum()} grade 12 students have test_score >= 72."
        else:
            viol = df.loc[cond & (df["test_score"] < 72)]
            expl = f"{len(viol)} grade 12 student(s) have test_score < 72."
    else:
        truth = True
        expl = "No grade 12 students, vacuously true."
    return truth, expl

def stmt_6(df: pd.DataFrame):
    """6. There exists at least one club member with test_score below 85."""
    cond = df["club_member"] & (df["test_score"] < 85)
    truth = cond.any()
    if truth:
        expl = f"Found {cond.sum()} club member(s) with test_score < 85."
    else:
        expl = "No club member has test_score below 85."
    return truth, expl

def stmt_7(df: pd.DataFrame):
    """7. All students with study_hours_week less than 3 have attendance_rate above 90."""
    cond = df["study_hours_week"] < 3
    if cond.any():
        truth = (df.loc[cond, "attendance_rate"] > 90).all()
        if truth:
            expl = f"All {cond.sum()} students with study_hours_week < 3 have attendance_rate > 90."
        else:
            viol = df.loc[cond & (df["attendance_rate"] <= 90)]
            expl = f"{len(viol)} student(s) with study_hours_week < 3 violate the rule."
    else:
        truth = True
        expl = "No students with study_hours_week < 3, vacuously true."
    return truth, expl

def stmt_8(df: pd.DataFrame):
    """8. All students with attendance_rate above 95 have test_score 96 or higher."""
    cond = df["attendance_rate"] > 95
    if cond.any():
        truth = (df.loc[cond, "test_score"] >= 96).all()
        if truth:
            expl = f"All {cond.sum()} students with attendance_rate > 95 have test_score >= 96."
        else:
            viol = df.loc[cond & (df["test_score"] < 96)]
            expl = f"{len(viol)} student(s) with attendance_rate > 95 violate the rule."
    else:
        truth = True
        expl = "No students with attendance_rate > 95, vacuously true."
    return truth, expl

def stmt_9(df: pd.DataFrame):
    """9. There exists at least one student in grade 9 with test_score below 70."""
    cond = (df["grade_level"] == 9) & (df["test_score"] < 70)
    truth = cond.any()
    if truth:
        expl = f"Found {cond.sum()} grade 9 student(s) with test_score < 70."
    else:
        expl = "No grade 9 student has test_score below 70."
    return truth, expl

def stmt_10(df: pd.DataFrame):
    """10. Most students have study_hours_week between 5 and 11."""
    cond = df["study_hours_week"].between(5, 11, inclusive="both")
    truth = cond.mean() > 0.5
    if truth:
        expl = f"{cond.sum()} out of {len(df)} students have study_hours_week between 5 and 11."
    else:
        expl = f"Only {cond.sum()} out of {len(df)} students have study_hours_week between 5 and 11."
    return truth, expl

def stmt_11(df: pd.DataFrame):
    """11. No student has test_score above 100."""
    cond = df["test_score"] > 100
    truth = not cond.any()
    if truth:
        expl = "All students have test_score <= 100."
    else:
        viol = df.loc[cond]
        expl = f"{len(viol)} student(s) have test_score > 100."
    return truth, expl

def stmt_12(df: pd.DataFrame):
    """12. If a student is a club member, then their attendance_rate is at most 94.5."""
    cond = df["club_member"]
    if cond.any():
        truth = (df.loc[cond, "attendance_rate"] <= 94.5).all()
        if truth:
            expl = f"All club members have attendance_rate <= 94.5."
        else:
            viol = df.loc[cond & (df["attendance_rate"] > 94.5)]
            expl = f"{len(viol)} club member(s) have attendance_rate > 94.5."
    else:
        truth = True
        expl = "No club members, vacuously true."
    return truth, expl

def stmt_13(df: pd.DataFrame):
    """13. All students with grade_level 10 have study_hours_week at least 2.2."""
    cond = df["grade_level"] == 10
    if cond.any():
        truth = (df.loc[cond, "study_hours_week"] >= 2.2).all()
        if truth:
            expl = f"All {cond.sum()} grade 10 students have study_hours_week >= 2.2."
        else:
            viol = df.loc[cond & (df["study_hours_week"] < 2.2)]
            expl = f"{len(viol)} grade 10 student(s) have study_hours_week < 2.2."
    else:
        truth = True
        expl = "No grade 10 students, vacuously true."
    return truth, expl

def stmt_14(df: pd.DataFrame):
    """14. There exists at least one student with attendance_rate exactly 90.6."""
    cond = df["attendance_rate"] == 90.6
    truth = cond.any()
    if truth:
        expl = f"Found {cond.sum()} student(s) with attendance_rate exactly 90.6."
    else:
        expl = "No student has attendance_rate exactly 90.6."
    return truth, expl

def stmt_15(df: pd.DataFrame):
    """15. There exists at least one student with test_score above 97."""
    cond = df["test_score"] > 97
    truth = cond.any()
    if truth:
        expl = f"Found {cond.sum()} student(s) with test_score > 97."
    else:
        expl = "No student has test_score > 97."
    return truth, expl

def stmt_16(df: pd.DataFrame):
    """16. If a student has study_hours_week greater than 9, then their test_score is at least 89."""
    cond = df["study_hours_week"] > 9
    if cond.any():
        truth = (df.loc[cond, "test_score"] >= 89).all()
        if truth:
            expl = f"All {cond.sum()} students with study_hours_week > 9 have test_score >= 89."
        else:
            viol = df.loc[cond & (df["test_score"] < 89)]
            expl = f"{len(viol)} student(s) with study_hours_week > 9 violate the rule."
    else:
        truth = True
        expl = "No students with study_hours_week > 9, vacuously true."
    return truth, expl

def stmt_17(df: pd.DataFrame):
    """17. All students with club_member no have test_score at least 69."""
    cond = ~df["club_member"]
    if cond.any():
        truth = (df.loc[cond, "test_score"] >= 69).all()
        if truth:
            expl = f"All {cond.sum()} non-club members have test_score >= 69."
        else:
            viol = df.loc[cond & (df["test_score"] < 69)]
            expl = f"{len(viol)} non-club member(s) have test_score < 69."
    else:
        truth = True
        expl = "No non-club members, vacuously true."
    return truth, expl

def stmt_18(df: pd.DataFrame):
    """18. There exists at least one student in grade 11 with study_hours_week less than 8."""
    cond = (df["grade_level"] == 11) & (df["study_hours_week"] < 8)
    truth = cond.any()
    if truth:
        expl = f"Found {cond.sum()} grade 11 student(s) with study_hours_week < 8."
    else:
        expl = "No grade 11 student has study_hours_week < 8."
    return truth, expl

def stmt_19(df: pd.DataFrame):
    """19. All students with attendance_rate below 85 have test_score below 90."""
    cond = df["attendance_rate"] < 85
    if cond.any():
        truth = (df.loc[cond, "test_score"] < 90).all()
        if truth:
            expl = f"All {cond.sum()} students with attendance_rate < 85 have test_score < 90."
        else:
            viol = df.loc[cond & (df["test_score"] >= 90)]
            expl = f"{len(viol)} student(s) with attendance_rate < 85 violate the rule."
    else:
        truth = True
        expl = "No students with attendance_rate < 85, vacuously true."
    return truth, expl

def stmt_20(df: pd.DataFrame):
    """20. If a student is in grade 9, then their attendance_rate is at least 88."""
    cond = df["grade_level"] == 9
    if cond.any():
        truth = (df.loc[cond, "attendance_rate"] >= 88).all()
        if truth:
            expl = f"All {cond.sum()} grade 9 students have attendance_rate >= 88."
        else:
            viol = df.loc[cond & (df["attendance_rate"] < 88)]
            expl = f"{len(viol)} grade 9 student(s) have attendance_rate < 88."
    else:
        truth = True
        expl = "No grade 9 students, vacuously true."
    return truth, expl

def main():
    df = pd.read_csv("/content/drive/MyDrive/PhD2020/Year6/Spring2026/RA2026/July_Final_Setup_Results/GPT-3-Tables/table_80.csv")

    # Convert numeric columns
    for col in ["grade_level", "study_hours_week", "attendance_rate", "test_score"]:
        df[col] = pd.to_numeric(df[col], errors="coerce")

    # Convert club_member to boolean
    df["club_member"] = convert_club_member(df["club_member"])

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