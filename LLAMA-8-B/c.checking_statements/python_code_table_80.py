import pandas as pd

def print_result(statement_no: int, description: str, truth: bool, explanation: str):
    status = "TRUE" if truth else "FALSE"
    print(f"\nStatement {statement_no}: {status}")
    print(f"  - {description}")
    print(f"  - Explanation: {explanation}")

def stmt_1(df: pd.DataFrame):
    """1. All students in the table have a grade level between 9 and 12."""
    needed = ["grade_level"]
    missing = set(needed) - set(df.columns)
    if missing:
        return False, f"Missing required columns: {missing}"

    local = df.copy()
    local["grade_level"] = pd.to_numeric(local["grade_level"], errors="coerce")
    local = local.dropna(subset=["grade_level"])

    truth = bool(local["grade_level"].between(9, 12, inclusive="both").all())

    if truth:
        expl = f"No violations found. Checked {len(local)} rows."
    else:
        preview = local[["grade_level"]].to_dict(orient="records")
        expl = f"Found {len(local[local['grade_level'] < 9 | local['grade_level'] > 12])} violating rows. Violating rows: {preview}."

    return truth, expl

def stmt_2(df: pd.DataFrame):
    """2. There exists at least one student in the table who is a club member."""
    needed = ["club_member"]
    missing = set(needed) - set(df.columns)
    if missing:
        return False, f"Missing required columns: {missing}"

    local = df.copy()
    local["club_member"] = local["club_member"].astype(str).str.strip().str.lower()
    club_member_yes = local["club_member"].isin(["yes", "y", "true", "t", "1"])

    truth = bool(club_member_yes.any())

    if truth:
        expl = f"No violations found. Checked {len(local)} rows."
    else:
        preview = local[["club_member"]].to_dict(orient="records")
        expl = f"Found {len(local[~club_member_yes])} violating rows. Violating rows: {preview}."

    return truth, expl

def stmt_3(df: pd.DataFrame):
    """3. For all students with a test score above 90, their attendance rate is above 88."""
    needed = ["test_score", "attendance_rate"]
    missing = set(needed) - set(df.columns)
    if missing:
        return False, f"Missing required columns: {missing}"

    local = df.copy()
    local["test_score"] = pd.to_numeric(local["test_score"], errors="coerce")
    local["attendance_rate"] = pd.to_numeric(local["attendance_rate"], errors="coerce")
    local = local.dropna(subset=needed)

    antecedent = local["test_score"] > 90
    consequent = local["attendance_rate"] > 88

    viol = local[antecedent & ~(consequent)]

    truth = bool(viol.empty)

    if truth:
        expl = f"No violations found. Checked {len(local[antecedent])} applicable rows."
    else:
        preview = viol[needed].to_dict(orient="records")
        expl = f"Found {len(viol)} violating rows. Violating rows: {preview}."

    return truth, expl

def stmt_4(df: pd.DataFrame):
    """4. Most students in the table have a study hours per week between 2 and 10."""
    needed = ["study_hours_week"]
    missing = set(needed) - set(df.columns)
    if missing:
        return False, f"Missing required columns: {missing}"

    local = df.copy()
    local["study_hours_week"] = pd.to_numeric(local["study_hours_week"], errors="coerce")
    local = local.dropna(subset=["study_hours_week"])

    truth = bool(local["study_hours_week"].between(2, 10, inclusive="both").mode().eq(1).all())

    if truth:
        expl = f"No violations found. Checked {len(local)} rows."
    else:
        preview = local[["study_hours_week"]].to_dict(orient="records")
        expl = f"Found {len(local[local['study_hours_week'] < 2 | local['study_hours_week'] > 10])} violating rows. Violating rows: {preview}."

    return truth, expl

def stmt_5(df: pd.DataFrame):
    """5. No students in the table have a test score of 100."""
    needed = ["test_score"]
    missing = set(needed) - set(df.columns)
    if missing:
        return False, f"Missing required columns: {missing}"

    local = df.copy()
    local["test_score"] = pd.to_numeric(local["test_score"], errors="coerce")
    local = local.dropna(subset=["test_score"])

    truth = bool(local["test_score"].eq(100).all())

    if truth:
        expl = f"No violations found. Checked {len(local)} rows."
    else:
        preview = local[["test_score"]].to_dict(orient="records")
        expl = f"Found {len(local[local['test_score'] == 100])} violating rows. Violating rows: {preview}."

    return truth, expl

def stmt_6(df: pd.DataFrame):
    """6. If a student is in grade level 10, then their study hours per week are between 2 and 10."""
    needed = ["grade_level", "study_hours_week"]
    missing = set(needed) - set(df.columns)
    if missing:
        return False, f"Missing required columns: {missing}"

    local = df.copy()
    local["grade_level"] = pd.to_numeric(local["grade_level"], errors="coerce")
    local["study_hours_week"] = pd.to_numeric(local["study_hours_week"], errors="coerce")
    local = local.dropna(subset=needed)

    antecedent = local["grade_level"] == 10
    consequent = local["study_hours_week"].between(2, 10, inclusive="both")

    viol = local[antecedent & ~(consequent)]

    truth = bool(viol.empty)

    if truth:
        expl = f"No violations found. Checked {len(local[antecedent])} applicable rows."
    else:
        preview = viol[needed].to_dict(orient="records")
        expl = f"Found {len(viol)} violating rows. Violating rows: {preview}."

    return truth, expl

def stmt_7(df: pd.DataFrame):
    """7. All students who are not club members have a test score below 90."""
    needed = ["club_member", "test_score"]
    missing = set(needed) - set(df.columns)
    if missing:
        return False, f"Missing required columns: {missing}"

    local = df.copy()
    local["club_member"] = local["club_member"].astype(str).str.strip().str.lower()
    club_member_yes = local["club_member"].isin(["yes", "y", "true", "t", "1"])
    local["test_score"] = pd.to_numeric(local["test_score"], errors="coerce")
    local = local.dropna(subset=needed)

    antecedent = ~club_member_yes
    consequent = local["test_score"] < 90

    viol = local[antecedent & ~(consequent)]

    truth = bool(viol.empty)

    if truth:
        expl = f"No violations found. Checked {len(local[antecedent])} applicable rows."
    else:
        preview = viol[needed].to_dict(orient="records")
        expl = f"Found {len(viol)} violating rows. Violating rows: {preview}."

    return truth, expl

def stmt_8(df: pd.DataFrame):
    """8. There exists at least one student in the table who is in grade level 9."""
    needed = ["grade_level"]
    missing = set(needed) - set(df.columns)
    if missing:
        return False, f"Missing required columns: {missing}"

    local = df.copy()
    local["grade_level"] = pd.to_numeric(local["grade_level"], errors="coerce")
    local = local.dropna(subset=["grade_level"])

    truth = bool(local["grade_level"].eq(9).any())

    if truth:
        expl = f"No violations found. Checked {len(local)} rows."
    else:
        preview = local[["grade_level"]].to_dict(orient="records")
        expl = f"Found {len(local[local['grade_level'] != 9])} violating rows. Violating rows: {preview}."

    return truth, expl

def stmt_9(df: pd.DataFrame):
    """9. For all students with a study hours per week above 7, their test score is above 80."""
    needed = ["study_hours_week", "test_score"]
    missing = set(needed) - set(df.columns)
    if missing:
        return False, f"Missing required columns: {missing}"

    local = df.copy()
    local["study_hours_week"] = pd.to_numeric(local["study_hours_week"], errors="coerce")
    local["test_score"] = pd.to_numeric(local["test_score"], errors="coerce")
    local = local.dropna(subset=needed)

    antecedent = local["study_hours_week"] > 7
    consequent = local["test_score"] > 80

    viol = local[antecedent & ~(consequent)]

    truth = bool(viol.empty)

    if truth:
        expl = f"No violations found. Checked {len(local[antecedent])} applicable rows."
    else:
        preview = viol[needed].to_dict(orient="records")
        expl = f"Found {len(viol)} violating rows. Violating rows: {preview}."

    return truth, expl

def stmt_10(df: pd.DataFrame):
    """10. Most students in the table have an attendance rate above 88."""
    needed = ["attendance_rate"]
    missing = set(needed) - set(df.columns)
    if missing:
        return False, f"Missing required columns: {missing}"

    local = df.copy()
    local["attendance_rate"] = pd.to_numeric(local["attendance_rate"], errors="coerce")
    local = local.dropna(subset=["attendance_rate"])

    truth = bool(local["attendance_rate"].gt(88).mode().eq(1).all())

    if truth:
        expl = f"No violations found. Checked {len(local)} rows."
    else:
        preview = local[["attendance_rate"]].to_dict(orient="records")
        expl = f"Found {len(local[local['attendance_rate'] <= 88])} violating rows. Violating rows: {preview}."

    return truth, expl

def stmt_11(df: pd.DataFrame):
    """11. If a student is in grade level 12, then their study hours per week are above 7."""
    needed = ["grade_level", "study_hours_week"]
    missing = set(needed) - set(df.columns)
    if missing:
        return False, f"Missing required columns: {missing}"

    local = df.copy()
    local["grade_level"] = pd.to_numeric(local["grade_level"], errors="coerce")
    local["study_hours_week"] = pd.to_numeric(local["study_hours_week"], errors="coerce")
    local = local.dropna(subset=needed)

    antecedent = local["grade_level"] == 12
    consequent = local["study_hours_week"] > 7

    viol = local[antecedent & ~(consequent)]

    truth = bool(viol.empty)

    if truth:
        expl = f"No violations found. Checked {len(local[antecedent])} applicable rows."
    else:
        preview = viol[needed].to_dict(orient="records")
        expl = f"Found {len(viol)} violating rows. Violating rows: {preview}."

    return truth, expl

def stmt_12(df: pd.DataFrame):
    """12. All students who are club members have a test score above 80."""
    needed = ["club_member", "test_score"]
    missing = set(needed) - set(df.columns)
    if missing:
        return False, f"Missing required columns: {missing}"

    local = df.copy()
    local["club_member"] = local["club_member"].astype(str).str.strip().str.lower()
    club_member_yes = local["club_member"].isin(["yes", "y", "true", "t", "1"])
    local["test_score"] = pd.to_numeric(local["test_score"], errors="coerce")
    local = local.dropna(subset=needed)

    antecedent = club_member_yes
    consequent = local["test_score"] > 80

    viol = local[antecedent & ~(consequent)]

    truth = bool(viol.empty)

    if truth:
        expl = f"No violations found. Checked {len(local[antecedent])} applicable rows."
    else:
        preview = viol[needed].to_dict(orient="records")
        expl = f"Found {len(viol)} violating rows. Violating rows: {preview}."

    return truth, expl

def stmt_13(df: pd.DataFrame):
    """13. There exists at least one student in the table who is in grade level 11."""
    needed = ["grade_level"]
    missing = set(needed) - set(df.columns)
    if missing:
        return False, f"Missing required columns: {missing}"

    local = df.copy()
    local["grade_level"] = pd.to_numeric(local["grade_level"], errors="coerce")
    local = local.dropna(subset=["grade_level"])

    truth = bool(local["grade_level"].eq(11).any())

    if truth:
        expl = f"No violations found. Checked {len(local)} rows."
    else:
        preview = local[["grade_level"]].to_dict(orient="records")
        expl = f"Found {len(local[local['grade_level'] != 11])} violating rows. Violating rows: {preview}."

    return truth, expl

def stmt_14(df: pd.DataFrame):
    """14. For all students with a test score above 90, their study hours per week are above 5."""
    needed = ["test_score", "study_hours_week"]
    missing = set(needed) - set(df.columns)
    if missing:
        return False, f"Missing required columns: {missing}"

    local = df.copy()
    local["test_score"] = pd.to_numeric(local["test_score"], errors="coerce")
    local["study_hours_week"] = pd.to_numeric(local["study_hours_week"], errors="coerce")
    local = local.dropna(subset=needed)

    antecedent = local["test_score"] > 90
    consequent = local["study_hours_week"] > 5

    viol = local[antecedent & ~(consequent)]

    truth = bool(viol.empty)

    if truth:
        expl = f"No violations found. Checked {len(local[antecedent])} applicable rows."
    else:
        preview = viol[needed].to_dict(orient="records")
        expl = f"Found {len(viol)} violating rows. Violating rows: {preview}."

    return truth, expl

def stmt_15(df: pd.DataFrame):
    """15. No students in the table have a study hours per week of 0."""
    needed = ["study_hours_week"]
    missing = set(needed) - set(df.columns)
    if missing:
        return False, f"Missing required columns: {missing}"

    local = df.copy()
    local["study_hours_week"] = pd.to_numeric(local["study_hours_week"], errors="coerce")
    local = local.dropna(subset=["study_hours_week"])

    truth = bool(local["study_hours_week"].gt(0).all())

    if truth:
        expl = f"No violations found. Checked {len(local)} rows."
    else:
        preview = local[["study_hours_week"]].to_dict(orient="records")
        expl = f"Found {len(local[local['study_hours_week'] == 0])} violating rows. Violating rows: {preview}."

    return truth, expl

def stmt_16(df: pd.DataFrame):
    """16. If a student is not a club member, then their attendance rate is above 88."""
    needed = ["club_member", "attendance_rate"]
    missing = set(needed) - set(df.columns)
    if missing:
        return False, f"Missing required columns: {missing}"

    local = df.copy()
    local["club_member"] = local["club_member"].astype(str).str.strip().str.lower()
    club_member_yes = local["club_member"].isin(["yes", "y", "true", "t", "1"])
    local["attendance_rate"] = pd.to_numeric(local["attendance_rate"], errors="coerce")
    local = local.dropna(subset=needed)

    antecedent = ~club_member_yes
    consequent = local["attendance_rate"] > 88

    viol = local[antecedent & ~(consequent)]

    truth = bool(viol.empty)

    if truth:
        expl = f"No violations found. Checked {len(local[antecedent])} applicable rows."
    else:
        preview = viol[needed].to_dict(orient="records")
        expl = f"Found {len(viol)} violating rows. Violating rows: {preview}."

    return truth, expl

def stmt_17(df: pd.DataFrame):
    """17. All students who are in grade level 10 have a study hours per week between 2 and 10."""
    needed = ["grade_level", "study_hours_week"]
    missing = set(needed) - set(df.columns)
    if missing:
        return False, f"Missing required columns: {missing}"

    local = df.copy()
    local["grade_level"] = pd.to_numeric(local["grade_level"], errors="coerce")
    local["study_hours_week"] = pd.to_numeric(local["study_hours_week"], errors="coerce")
    local = local.dropna(subset=needed)

    antecedent = local["grade_level"] == 10
    consequent = local["study_hours_week"].between(2, 10, inclusive="both")

    viol = local[antecedent & ~(consequent)]

    truth = bool(viol.empty)

    if truth:
        expl = f"No violations found. Checked {len(local[antecedent])} applicable rows."
    else:
        preview = viol[needed].to_dict(orient="records")
        expl = f"Found {len(viol)} violating rows. Violating rows: {preview}."

    return truth, expl

def stmt_18(df: pd.DataFrame):
    """18. There exists at least one student in the table who has a test score of 98."""
    needed = ["test_score"]
    missing = set(needed) - set(df.columns)
    if missing:
        return False, f"Missing required columns: {missing}"

    local = df.copy()
    local["test_score"] = pd.to_numeric(local["test_score"], errors="coerce")
    local = local.dropna(subset=["test_score"])

    truth = bool(local["test_score"].eq(98).any())

    if truth:
        expl = f"No violations found. Checked {len(local)} rows."
    else:
        preview = local[["test_score"]].to_dict(orient="records")
        expl = f"Found {len(local[local['test_score'] != 98])} violating rows. Violating rows: {preview}."

    return truth, expl

def stmt_19(df: pd.DataFrame):
    """19. For all students with a study hours per week above 10, their test score is above 90."""
    needed = ["study_hours_week", "test_score"]
    missing = set(needed) - set(df.columns)
    if missing:
        return False, f"Missing required columns: {missing}"

    local = df.copy()
    local["study_hours_week"] = pd.to_numeric(local["study_hours_week"], errors="coerce")
    local["test_score"] = pd.to_numeric(local["test_score"], errors="coerce")
    local = local.dropna(subset=needed)

    antecedent = local["study_hours_week"] > 10
    consequent = local["test_score"] > 90

    viol = local[antecedent & ~(consequent)]

    truth = bool(viol.empty)

    if truth:
        expl = f"No violations found. Checked {len(local[antecedent])} applicable rows."
    else:
        preview = viol[needed].to_dict(orient="records")
        expl = f"Found {len(viol)} violating rows. Violating rows: {preview}."

    return truth, expl

def stmt_20(df: pd.DataFrame):
    """20. Most students in the table have a test score above 80."""
    needed = ["test_score"]
    missing = set(needed) - set(df.columns)
    if missing:
        return False, f"Missing required columns: {missing}"

    local = df.copy()
    local["test_score"] = pd.to_numeric(local["test_score"], errors="coerce")
    local = local.dropna(subset=["test_score"])

    truth = bool(local["test_score"].gt(80).mode().eq(1).all())

    if truth:
        expl = f"No violations found. Checked {len(local)} rows."
    else:
        preview = local[["test_score"]].to_dict(orient="records")
        expl = f"Found {len(local[local['test_score'] <= 80])} violating rows. Violating rows: {preview}."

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
    main("/content/drive/MyDrive/RA2026/July_Final_Setup_Results/GPT-3-Tables/table_80.csv")