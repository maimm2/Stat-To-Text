import pandas as pd

def print_result(statement_no: int, description: str, truth: bool, explanation: str):
    status = "TRUE" if truth else "FALSE"
    print(f"\nStatement {statement_no}: {status}")
    print(f"  - {description}")
    print(f"  - Explanation: {explanation}")

def stmt_1(df: pd.DataFrame):
    """1. All students in the table are between 9 and 12 grade levels."""
    needed = ["grade_level"]
    missing = set(needed) - set(df.columns)
    if missing:
        return False, f"Missing required columns: {missing}"

    local = df.dropna(subset=needed).copy()
    local["grade_level"] = pd.to_numeric(local["grade_level"], errors="coerce")
    local = local.dropna(subset=["grade_level"])

    truth = bool(local["grade_level"].between(9, 12, inclusive="both").all())

    if truth:
        expl = f"All students are between 9 and 12 grade levels."
    else:
        viol = local[~local["grade_level"].between(9, 12, inclusive="both")]
        preview = viol[["grade_level"]].to_dict(orient="records")
        expl = f"Found {len(viol)} students not between 9 and 12 grade levels. Violating rows: {preview}."

    return truth, expl

def stmt_2(df: pd.DataFrame):
    """2. There exists at least one student in the table who is a club member."""
    needed = ["club_member"]
    missing = set(needed) - set(df.columns)
    if missing:
        return False, f"Missing required columns: {missing}"

    local = df.dropna(subset=needed).copy()
    club_member_yes = local["club_member"].astype(str).str.strip().str.lower().isin(["yes", "y", "true", "t", "1"])

    truth = bool(club_member_yes.any())

    if truth:
        expl = f"There exists at least one student who is a club member."
    else:
        expl = f"No students are club members."

    return truth, expl

def stmt_3(df: pd.DataFrame):
    """3. For all students in the table, if they are in 10th grade, then their study hours per week are less than 7.5."""
    needed = ["grade_level", "study_hours_week"]
    missing = set(needed) - set(df.columns)
    if missing:
        return False, f"Missing required columns: {missing}"

    local = df.dropna(subset=needed).copy()
    local["grade_level"] = pd.to_numeric(local["grade_level"], errors="coerce")
    local["study_hours_week"] = pd.to_numeric(local["study_hours_week"], errors="coerce")
    local = local.dropna(subset=["grade_level", "study_hours_week"])

    antecedent = local["grade_level"].eq(10)
    consequent = local["study_hours_week"] < 7.5

    viol = local[antecedent & ~(consequent)]

    truth = bool(viol.empty)

    if truth:
        expl = f"No violations found. Checked {len(local[antecedent])} applicable rows."
    else:
        preview = viol[["grade_level", "study_hours_week"]].to_dict(orient="records")
        expl = f"Found {len(viol)} violating rows. Violating rows: {preview}."

    return truth, expl

def stmt_4(df: pd.DataFrame):
    """4. Most students in the table have a test score greater than 70."""
    needed = ["test_score"]
    missing = set(needed) - set(df.columns)
    if missing:
        return False, f"Missing required columns: {missing}"

    local = df.dropna(subset=needed).copy()
    local["test_score"] = pd.to_numeric(local["test_score"], errors="coerce")
    local = local.dropna(subset=["test_score"])

    truth = bool(local["test_score"] > 70).all()

    if truth:
        expl = f"Most students have a test score greater than 70."
    else:
        viol = local[~(local["test_score"] > 70)]
        preview = viol[["test_score"]].to_dict(orient="records")
        expl = f"Found {len(viol)} students with test score 70 or less. Violating rows: {preview}."

    return truth, expl

def stmt_5(df: pd.DataFrame):
    """5. No students in the table have a test score of 100."""
    needed = ["test_score"]
    missing = set(needed) - set(df.columns)
    if missing:
        return False, f"Missing required columns: {missing}"

    local = df.dropna(subset=needed).copy()
    local["test_score"] = pd.to_numeric(local["test_score"], errors="coerce")
    local = local.dropna(subset=["test_score"])

    truth = bool(local["test_score"].ne(100).all())

    if truth:
        expl = f"No students have a test score of 100."
    else:
        viol = local[local["test_score"] == 100]
        preview = viol[["test_score"]].to_dict(orient="records")
        expl = f"Found {len(viol)} students with test score 100. Violating rows: {preview}."

    return truth, expl

def stmt_6(df: pd.DataFrame):
    """6. If a student is in 11th grade, then their attendance rate is greater than 90."""
    needed = ["grade_level", "attendance_rate"]
    missing = set(needed) - set(df.columns)
    if missing:
        return False, f"Missing required columns: {missing}"

    local = df.dropna(subset=needed).copy()
    local["grade_level"] = pd.to_numeric(local["grade_level"], errors="coerce")
    local["attendance_rate"] = pd.to_numeric(local["attendance_rate"], errors="coerce")
    local = local.dropna(subset=["grade_level", "attendance_rate"])

    antecedent = local["grade_level"].eq(11)
    consequent = local["attendance_rate"] > 90

    viol = local[antecedent & ~(consequent)]

    truth = bool(viol.empty)

    if truth:
        expl = f"No violations found. Checked {len(local[antecedent])} applicable rows."
    else:
        preview = viol[["grade_level", "attendance_rate"]].to_dict(orient="records")
        expl = f"Found {len(viol)} violating rows. Violating rows: {preview}."

    return truth, expl

def stmt_7(df: pd.DataFrame):
    """7. All students in the table who are club members have a test score greater than 70."""
    needed = ["club_member", "test_score"]
    missing = set(needed) - set(df.columns)
    if missing:
        return False, f"Missing required columns: {missing}"

    local = df.dropna(subset=needed).copy()
    local["club_member"] = local["club_member"].astype(str).str.strip().str.lower()
    local["club_member"] = local["club_member"].isin(["yes", "y", "true", "t", "1"])
    local["test_score"] = pd.to_numeric(local["test_score"], errors="coerce")
    local = local.dropna(subset=["test_score"])

    club_member_yes = local["club_member"]
    truth = bool((club_member_yes & (local["test_score"] > 70)).all())

    if truth:
        expl = f"All club members have a test score greater than 70."
    else:
        viol = local[(club_member_yes & ~(local["test_score"] > 70))]
        preview = viol[["club_member", "test_score"]].to_dict(orient="records")
        expl = f"Found {len(viol)} club members with test score 70 or less. Violating rows: {preview}."

    return truth, expl

def stmt_8(df: pd.DataFrame):
    """8. There exists at least one student in the table who is not a club member."""
    needed = ["club_member"]
    missing = set(needed) - set(df.columns)
    if missing:
        return False, f"Missing required columns: {missing}"

    local = df.dropna(subset=needed).copy()
    club_member_yes = local["club_member"].astype(str).str.strip().str.lower().isin(["yes", "y", "true", "t", "1"])

    truth = bool(~club_member_yes.any())

    if truth:
        expl = f"There exists at least one student who is not a club member."
    else:
        expl = f"All students are club members."

    return truth, expl

def stmt_9(df: pd.DataFrame):
    """9. For all students in the table, if they are in 12th grade, then their study hours per week are greater than 5.5."""
    needed = ["grade_level", "study_hours_week"]
    missing = set(needed) - set(df.columns)
    if missing:
        return False, f"Missing required columns: {missing}"

    local = df.dropna(subset=needed).copy()
    local["grade_level"] = pd.to_numeric(local["grade_level"], errors="coerce")
    local["study_hours_week"] = pd.to_numeric(local["study_hours_week"], errors="coerce")
    local = local.dropna(subset=["grade_level", "study_hours_week"])

    antecedent = local["grade_level"].eq(12)
    consequent = local["study_hours_week"] > 5.5

    viol = local[antecedent & ~(consequent)]

    truth = bool(viol.empty)

    if truth:
        expl = f"No violations found. Checked {len(local[antecedent])} applicable rows."
    else:
        preview = viol[["grade_level", "study_hours_week"]].to_dict(orient="records")
        expl = f"Found {len(viol)} violating rows. Violating rows: {preview}."

    return truth, expl

def stmt_10(df: pd.DataFrame):
    """10. Most students in the table have a study hours per week greater than 4."""
    needed = ["study_hours_week"]
    missing = set(needed) - set(df.columns)
    if missing:
        return False, f"Missing required columns: {missing}"

    local = df.dropna(subset=needed).copy()
    local["study_hours_week"] = pd.to_numeric(local["study_hours_week"], errors="coerce")
    local = local.dropna(subset=["study_hours_week"])

    truth = bool(local["study_hours_week"] > 4).all()

    if truth:
        expl = f"Most students have a study hours per week greater than 4."
    else:
        viol = local[~(local["study_hours_week"] > 4)]
        preview = viol[["study_hours_week"]].to_dict(orient="records")
        expl = f"Found {len(viol)} students with study hours per week 4 or less. Violating rows: {preview}."

    return truth, expl

def stmt_11(df: pd.DataFrame):
    """11. If a student has a test score greater than 90, then they are a club member."""
    needed = ["test_score", "club_member"]
    missing = set(needed) - set(df.columns)
    if missing:
        return False, f"Missing required columns: {missing}"

    local = df.dropna(subset=needed).copy()
    local["test_score"] = pd.to_numeric(local["test_score"], errors="coerce")
    local["club_member"] = local["club_member"].astype(str).str.strip().str.lower()
    local["club_member"] = local["club_member"].isin(["yes", "y", "true", "t", "1"])
    local = local.dropna(subset=["test_score"])

    antecedent = local["test_score"] > 90
    consequent = local["club_member"]

    viol = local[antecedent & ~(consequent)]

    truth = bool(viol.empty)

    if truth:
        expl = f"No violations found. Checked {len(local[antecedent])} applicable rows."
    else:
        preview = viol[["test_score", "club_member"]].to_dict(orient="records")
        expl = f"Found {len(viol)} violating rows. Violating rows: {preview}."

    return truth, expl

def stmt_12(df: pd.DataFrame):
    """12. Every student in the table who is in 10th grade has a test score less than 90."""
    needed = ["grade_level", "test_score"]
    missing = set(needed) - set(df.columns)
    if missing:
        return False, f"Missing required columns: {missing}"

    local = df.dropna(subset=needed).copy()
    local["grade_level"] = pd.to_numeric(local["grade_level"], errors="coerce")
    local["test_score"] = pd.to_numeric(local["test_score"], errors="coerce")
    local = local.dropna(subset=["grade_level", "test_score"])

    antecedent = local["grade_level"].eq(10)
    consequent = local["test_score"] < 90

    viol = local[antecedent & ~(consequent)]

    truth = bool(viol.empty)

    if truth:
        expl = f"No violations found. Checked {len(local[antecedent])} applicable rows."
    else:
        preview = viol[["grade_level", "test_score"]].to_dict(orient="records")
        expl = f"Found {len(viol)} violating rows. Violating rows: {preview}."

    return truth, expl

def stmt_13(df: pd.DataFrame):
    """13. For all students in the table, if they have a study hours per week greater than 7, then their test score is greater than 80."""
    needed = ["study_hours_week", "test_score"]
    missing = set(needed) - set(df.columns)
    if missing:
        return False, f"Missing required columns: {missing}"

    local = df.dropna(subset=needed).copy()
    local["study_hours_week"] = pd.to_numeric(local["study_hours_week"], errors="coerce")
    local["test_score"] = pd.to_numeric(local["test_score"], errors="coerce")
    local = local.dropna(subset=["study_hours_week", "test_score"])

    antecedent = local["study_hours_week"] > 7
    consequent = local["test_score"] > 80

    viol = local[antecedent & ~(consequent)]

    truth = bool(viol.empty)

    if truth:
        expl = f"No violations found. Checked {len(local[antecedent])} applicable rows."
    else:
        preview = viol[["study_hours_week", "test_score"]].to_dict(orient="records")
        expl = f"Found {len(viol)} violating rows. Violating rows: {preview}."

    return truth, expl

def stmt_14(df: pd.DataFrame):
    """14. There exists at least one student in the table who has a test score of 92."""
    needed = ["test_score"]
    missing = set(needed) - set(df.columns)
    if missing:
        return False, f"Missing required columns: {missing}"

    local = df.dropna(subset=needed).copy()
    local["test_score"] = pd.to_numeric(local["test_score"], errors="coerce")
    local = local.dropna(subset=["test_score"])

    truth = bool(local["test_score"].eq(92).any())

    if truth:
        expl = f"There exists at least one student with a test score of 92."
    else:
        expl = f"No students have a test score of 92."

    return truth, expl

def stmt_15(df: pd.DataFrame):
    """15. No students in the table have a study hours per week of 0."""
    needed = ["study_hours_week"]
    missing = set(needed) - set(df.columns)
    if missing:
        return False, f"Missing required columns: {missing}"

    local = df.dropna(subset=needed).copy()
    local["study_hours_week"] = pd.to_numeric(local["study_hours_week"], errors="coerce")
    local = local.dropna(subset=["study_hours_week"])

    truth = bool(local["study_hours_week"].ne(0).all())

    if truth:
        expl = f"No students have a study hours per week of 0."
    else:
        viol = local[local["study_hours_week"] == 0]
        preview = viol[["study_hours_week"]].to_dict(orient="records")
        expl = f"Found {len(viol)} students with study hours per week 0. Violating rows: {preview}."

    return truth, expl

def stmt_16(df: pd.DataFrame):
    """16. If a student is in 9th grade, then their attendance rate is less than 95."""
    needed = ["grade_level", "attendance_rate"]
    missing = set(needed) - set(df.columns)
    if missing:
        return False, f"Missing required columns: {missing}"

    local = df.dropna(subset=needed).copy()
    local["grade_level"] = pd.to_numeric(local["grade_level"], errors="coerce")
    local["attendance_rate"] = pd.to_numeric(local["attendance_rate"], errors="coerce")
    local = local.dropna(subset=["grade_level", "attendance_rate"])

    antecedent = local["grade_level"].eq(9)
    consequent = local["attendance_rate"] < 95

    viol = local[antecedent & ~(consequent)]

    truth = bool(viol.empty)

    if truth:
        expl = f"No violations found. Checked {len(local[antecedent])} applicable rows."
    else:
        preview = viol[["grade_level", "attendance_rate"]].to_dict(orient="records")
        expl = f"Found {len(viol)} violating rows. Violating rows: {preview}."

    return truth, expl

def stmt_17(df: pd.DataFrame):
    """17. All students in the table who have a test score of 88 are club members."""
    needed = ["test_score", "club_member"]
    missing = set(needed) - set(df.columns)
    if missing:
        return False, f"Missing required columns: {missing}"

    local = df.dropna(subset=needed).copy()
    local["test_score"] = pd.to_numeric(local["test_score"], errors="coerce")
    local["club_member"] = local["club_member"].astype(str).str.strip().str.lower()
    local["club_member"] = local["club_member"].isin(["yes", "y", "true", "t", "1"])
    local = local.dropna(subset=["test_score"])

    test_score_88 = local["test_score"].eq(88)
    truth = bool((test_score_88 & local["club_member"]).all())

    if truth:
        expl = f"All students with a test score of 88 are club members."
    else:
        viol = local[test_score_88 & ~(local["club_member"])]
        preview = viol[["test_score", "club_member"]].to_dict(orient="records")
        expl = f"Found {len(viol)} students with a test score of 88 who are not club members. Violating rows: {preview}."

    return truth, expl

def stmt_18(df: pd.DataFrame):
    """18. There exists at least one student in the table who has a test score of 96."""
    needed = ["test_score"]
    missing = set(needed) - set(df.columns)
    if missing:
        return False, f"Missing required columns: {missing}"

    local = df.dropna(subset=needed).copy()
    local["test_score"] = pd.to_numeric(local["test_score"], errors="coerce")
    local = local.dropna(subset=["test_score"])

    truth = bool(local["test_score"].eq(96).any())

    if truth:
        expl = f"There exists at least one student with a test score of 96."
    else:
        expl = f"No students have a test score of 96."

    return truth, expl

def stmt_19(df: pd.DataFrame):
    """19. For all students in the table, if they are not club members, then their test score is less than 92."""
    needed = ["club_member", "test_score"]
    missing = set(needed) - set(df.columns)
    if missing:
        return False, f"Missing required columns: {missing}"

    local = df.dropna(subset=needed).copy()
    local["club_member"] = local["club_member"].astype(str).str.strip().str.lower()
    local["club_member"] = local["club_member"].isin(["yes", "y", "true", "t", "1"])
    local["test_score"] = pd.to_numeric(local["test_score"], errors="coerce")
    local = local.dropna(subset=["test_score"])

    not_club_member = ~local["club_member"]
    consequent = local["test_score"] < 92

    viol = local[not_club_member & ~(consequent)]

    truth = bool(viol.empty)

    if truth:
        expl = f"No violations found. Checked {len(local[not_club_member])} applicable rows."
    else:
        preview = viol[["club_member", "test_score"]].to_dict(orient="records")
        expl = f"Found {len(viol)} violating rows. Violating rows: {preview}."

    return truth, expl

def stmt_20(df: pd.DataFrame):
    """20. Most students in the table have an attendance rate greater than 90."""
    needed = ["attendance_rate"]
    missing = set(needed) - set(df.columns)
    if missing:
        return False, f"Missing required columns: {missing}"

    local = df.dropna(subset=needed).copy()
    local["attendance_rate"] = pd.to_numeric(local["attendance_rate"], errors="coerce")
    local = local.dropna(subset=["attendance_rate"])

    truth = bool(local["attendance_rate"] > 90).all()

    if truth:
        expl = f"Most students have an attendance rate greater than 90."
    else:
        viol = local[~(local["attendance_rate"] > 90)]
        preview = viol[["attendance_rate"]].to_dict(orient="records")
        expl = f"Found {len(viol)} students with attendance rate 90 or less. Violating rows: {preview}."

    return truth, expl

def main(file_path: str):
    try:
        df = pd.read_csv(file_path)
    except Exception as e:
        print(f"Error reading file '{file_path}': {e}")
        return

    for col in df.columns:
        converted = pd.to_numeric(df[col], errors="coerce")
        if converted.notna().sum() > 0:
            df[col] = converted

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
        truth = bool(truth)
        description = func.__doc__.strip()
        print_result(num, description, truth, explanation)

if __name__ == "__main__":
    main("/content/drive/MyDrive/RA2026/July_Final_Setup_Results/GPT-3-Tables/table_20.csv")