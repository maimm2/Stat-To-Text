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
    local["club_member"] = local["club_member"].isin(["yes", "y", "true", "t", "1"])

    truth = bool(local["club_member"].any())

    if truth:
        expl = f"No violations found. Checked {len(local)} rows."
    else:
        expl = f"No club members found."

    return truth, expl

def stmt_3(df: pd.DataFrame):
    """3. For all students with a test score above 80, their attendance rate is above 90."""
    needed = ["test_score", "attendance_rate"]
    missing = set(needed) - set(df.columns)
    if missing:
        return False, f"Missing required columns: {missing}"

    local = df.copy()
    local["test_score"] = pd.to_numeric(local["test_score"], errors="coerce")
    local["attendance_rate"] = pd.to_numeric(local["attendance_rate"], errors="coerce")
    local = local.dropna(subset=needed)

    antecedent = local["test_score"] > 80
    consequent = local["attendance_rate"] > 90

    viol = local[antecedent & ~(consequent)]

    truth = bool(viol.empty)

    if truth:
        expl = f"No violations found. Checked {len(local[antecedent])} applicable rows."
    else:
        preview = viol[["test_score", "attendance_rate"]].to_dict(orient="records")
        expl = f"Found {len(viol)} violating rows. Violating rows: {preview}."

    return truth, expl

def stmt_4(df: pd.DataFrame):
    """4. Most students in the table have a study hours per week between 4 and 10."""
    needed = ["study_hours_week"]
    missing = set(needed) - set(df.columns)
    if missing:
        return False, f"Missing required columns: {missing}"

    local = df.copy()
    local["study_hours_week"] = pd.to_numeric(local["study_hours_week"], errors="coerce")
    local = local.dropna(subset=["study_hours_week"])

    truth = bool(local["study_hours_week"].between(4, 10, inclusive="both").mode().iloc[0] == 1)

    if truth:
        expl = f"No violations found. Checked {len(local)} rows."
    else:
        preview = local[["study_hours_week"]].to_dict(orient="records")
        expl = f"Found {len(local[local['study_hours_week'] < 4 | local['study_hours_week'] > 10])} violating rows. Violating rows: {preview}."

    return truth, expl

def stmt_5(df: pd.DataFrame):
    """5. No students in the table have a test score above 97 and attendance rate below 90."""
    needed = ["test_score", "attendance_rate"]
    missing = set(needed) - set(df.columns)
    if missing:
        return False, f"Missing required columns: {missing}"

    local = df.copy()
    local["test_score"] = pd.to_numeric(local["test_score"], errors="coerce")
    local["attendance_rate"] = pd.to_numeric(local["attendance_rate"], errors="coerce")
    local = local.dropna(subset=needed)

    viol = local[(local["test_score"] > 97) & (local["attendance_rate"] < 90)]

    truth = bool(viol.empty)

    if truth:
        expl = f"No violations found. Checked {len(local)} rows."
    else:
        preview = viol[["test_score", "attendance_rate"]].to_dict(orient="records")
        expl = f"Found {len(viol)} violating rows. Violating rows: {preview}."

    return truth, expl

def stmt_6(df: pd.DataFrame):
    """6. If a student is in grade level 10, then their study hours per week are between 4 and 11."""
    needed = ["grade_level", "study_hours_week"]
    missing = set(needed) - set(df.columns)
    if missing:
        return False, f"Missing required columns: {missing}"

    local = df.copy()
    local["grade_level"] = pd.to_numeric(local["grade_level"], errors="coerce")
    local["study_hours_week"] = pd.to_numeric(local["study_hours_week"], errors="coerce")
    local = local.dropna(subset=needed)

    antecedent = local["grade_level"] == 10
    consequent = local["study_hours_week"].between(4, 11, inclusive="both")

    viol = local[antecedent & ~(consequent)]

    truth = bool(viol.empty)

    if truth:
        expl = f"No violations found. Checked {len(local[antecedent])} applicable rows."
    else:
        preview = viol[["grade_level", "study_hours_week"]].to_dict(orient="records")
        expl = f"Found {len(viol)} violating rows. Violating rows: {preview}."

    return truth, expl

def stmt_7(df: pd.DataFrame):
    """7. All students who are club members have a test score above 77."""
    needed = ["club_member", "test_score"]
    missing = set(needed) - set(df.columns)
    if missing:
        return False, f"Missing required columns: {missing}"

    local = df.copy()
    local["club_member"] = local["club_member"].astype(str).str.strip().str.lower()
    local["club_member"] = local["club_member"].isin(["yes", "y", "true", "t", "1"])
    local["test_score"] = pd.to_numeric(local["test_score"], errors="coerce")
    local = local.dropna(subset=needed)

    antecedent = local["club_member"]
    consequent = local["test_score"] > 77

    viol = local[antecedent & ~(consequent)]

    truth = bool(viol.empty)

    if truth:
        expl = f"No violations found. Checked {len(local[antecedent])} applicable rows."
    else:
        preview = viol[["club_member", "test_score"]].to_dict(orient="records")
        expl = f"Found {len(viol)} violating rows. Violating rows: {preview}."

    return truth, expl

def stmt_8(df: pd.DataFrame):
    """8. There exists at least one student in the table who is not a club member."""
    needed = ["club_member"]
    missing = set(needed) - set(df.columns)
    if missing:
        return False, f"Missing required columns: {missing}"

    local = df.copy()
    local["club_member"] = local["club_member"].astype(str).str.strip().str.lower()
    local["club_member"] = local["club_member"].isin(["yes", "y", "true", "t", "1"])

    truth = bool(~local["club_member"].all())

    if truth:
        expl = f"No violations found. Checked {len(local)} rows."
    else:
        expl = f"No non-club members found."

    return truth, expl

def stmt_9(df: pd.DataFrame):
    """9. For all students with a test score above 93, their grade level is 11 or 12."""
    needed = ["test_score", "grade_level"]
    missing = set(needed) - set(df.columns)
    if missing:
        return False, f"Missing required columns: {missing}"

    local = df.copy()
    local["test_score"] = pd.to_numeric(local["test_score"], errors="coerce")
    local["grade_level"] = pd.to_numeric(local["grade_level"], errors="coerce")
    local = local.dropna(subset=needed)

    antecedent = local["test_score"] > 93
    consequent = local["grade_level"].isin([11, 12])

    viol = local[antecedent & ~(consequent)]

    truth = bool(viol.empty)

    if truth:
        expl = f"No violations found. Checked {len(local[antecedent])} applicable rows."
    else:
        preview = viol[["test_score", "grade_level"]].to_dict(orient="records")
        expl = f"Found {len(viol)} violating rows. Violating rows: {preview}."

    return truth, expl

def stmt_10(df: pd.DataFrame):
    """10. Most students in the table have an attendance rate above 85."""
    needed = ["attendance_rate"]
    missing = set(needed) - set(df.columns)
    if missing:
        return False, f"Missing required columns: {missing}"

    local = df.copy()
    local["attendance_rate"] = pd.to_numeric(local["attendance_rate"], errors="coerce")
    local = local.dropna(subset=["attendance_rate"])

    truth = bool(local["attendance_rate"].gt(85).mode().iloc[0] == 1)

    if truth:
        expl = f"No violations found. Checked {len(local)} rows."
    else:
        preview = local[["attendance_rate"]].to_dict(orient="records")
        expl = f"Found {len(local[local['attendance_rate'] <= 85])} violating rows. Violating rows: {preview}."

    return truth, expl

def stmt_11(df: pd.DataFrame):
    """11. If a student is in grade level 9, then their study hours per week are between 4 and 7."""
    needed = ["grade_level", "study_hours_week"]
    missing = set(needed) - set(df.columns)
    if missing:
        return False, f"Missing required columns: {missing}"

    local = df.copy()
    local["grade_level"] = pd.to_numeric(local["grade_level"], errors="coerce")
    local["study_hours_week"] = pd.to_numeric(local["study_hours_week"], errors="coerce")
    local = local.dropna(subset=needed)

    antecedent = local["grade_level"] == 9
    consequent = local["study_hours_week"].between(4, 7, inclusive="both")

    viol = local[antecedent & ~(consequent)]

    truth = bool(viol.empty)

    if truth:
        expl = f"No violations found. Checked {len(local[antecedent])} applicable rows."
    else:
        preview = viol[["grade_level", "study_hours_week"]].to_dict(orient="records")
        expl = f"Found {len(viol)} violating rows. Violating rows: {preview}."

    return truth, expl

def stmt_12(df: pd.DataFrame):
    """12. Every student with a test score above 80 has a study hours per week above 4."""
    needed = ["test_score", "study_hours_week"]
    missing = set(needed) - set(df.columns)
    if missing:
        return False, f"Missing required columns: {missing}"

    local = df.copy()
    local["test_score"] = pd.to_numeric(local["test_score"], errors="coerce")
    local["study_hours_week"] = pd.to_numeric(local["study_hours_week"], errors="coerce")
    local = local.dropna(subset=needed)

    antecedent = local["test_score"] > 80
    consequent = local["study_hours_week"] > 4

    viol = local[antecedent & ~(consequent)]

    truth = bool(viol.empty)

    if truth:
        expl = f"No violations found. Checked {len(local[antecedent])} applicable rows."
    else:
        preview = viol[["test_score", "study_hours_week"]].to_dict(orient="records")
        expl = f"Found {len(viol)} violating rows. Violating rows: {preview}."

    return truth, expl

def stmt_13(df: pd.DataFrame):
    """13. For all students with a study hours per week above 8, their test score is above 79."""
    needed = ["study_hours_week", "test_score"]
    missing = set(needed) - set(df.columns)
    if missing:
        return False, f"Missing required columns: {missing}"

    local = df.copy()
    local["study_hours_week"] = pd.to_numeric(local["study_hours_week"], errors="coerce")
    local["test_score"] = pd.to_numeric(local["test_score"], errors="coerce")
    local = local.dropna(subset=needed)

    antecedent = local["study_hours_week"] > 8
    consequent = local["test_score"] > 79

    viol = local[antecedent & ~(consequent)]

    truth = bool(viol.empty)

    if truth:
        expl = f"No violations found. Checked {len(local[antecedent])} applicable rows."
    else:
        preview = viol[["study_hours_week", "test_score"]].to_dict(orient="records")
        expl = f"Found {len(viol)} violating rows. Violating rows: {preview}."

    return truth, expl

def stmt_14(df: pd.DataFrame):
    """14. There exists at least one student in the table who has a test score above 93."""
    needed = ["test_score"]
    missing = set(needed) - set(df.columns)
    if missing:
        return False, f"Missing required columns: {missing}"

    local = df.copy()
    local["test_score"] = pd.to_numeric(local["test_score"], errors="coerce")
    local = local.dropna(subset=["test_score"])

    truth = bool(~local["test_score"].le(93).all())

    if truth:
        expl = f"No violations found. Checked {len(local)} rows."
    else:
        expl = f"No students with test score above 93 found."

    return truth, expl

def stmt_15(df: pd.DataFrame):
    """15. No students in the table have a study hours per week above 11 and attendance rate below 88."""
    needed = ["study_hours_week", "attendance_rate"]
    missing = set(needed) - set(df.columns)
    if missing:
        return False, f"Missing required columns: {missing}"

    local = df.copy()
    local["study_hours_week"] = pd.to_numeric(local["study_hours_week"], errors="coerce")
    local["attendance_rate"] = pd.to_numeric(local["attendance_rate"], errors="coerce")
    local = local.dropna(subset=needed)

    viol = local[(local["study_hours_week"] > 11) & (local["attendance_rate"] < 88)]

    truth = bool(viol.empty)

    if truth:
        expl = f"No violations found. Checked {len(local)} rows."
    else:
        preview = viol[["study_hours_week", "attendance_rate"]].to_dict(orient="records")
        expl = f"Found {len(viol)} violating rows. Violating rows: {preview}."

    return truth, expl

def stmt_16(df: pd.DataFrame):
    """16. If a student is in grade level 12, then their study hours per week are between 4 and 10."""
    needed = ["grade_level", "study_hours_week"]
    missing = set(needed) - set(df.columns)
    if missing:
        return False, f"Missing required columns: {missing}"

    local = df.copy()
    local["grade_level"] = pd.to_numeric(local["grade_level"], errors="coerce")
    local["study_hours_week"] = pd.to_numeric(local["study_hours_week"], errors="coerce")
    local = local.dropna(subset=needed)

    antecedent = local["grade_level"] == 12
    consequent = local["study_hours_week"].between(4, 10, inclusive="both")

    viol = local[antecedent & ~(consequent)]

    truth = bool(viol.empty)

    if truth:
        expl = f"No violations found. Checked {len(local[antecedent])} applicable rows."
    else:
        preview = viol[["grade_level", "study_hours_week"]].to_dict(orient="records")
        expl = f"Found {len(viol)} violating rows. Violating rows: {preview}."

    return truth, expl

def stmt_17(df: pd.DataFrame):
    """17. All students who have a test score above 86 have a study hours per week above 4."""
    needed = ["test_score", "study_hours_week"]
    missing = set(needed) - set(df.columns)
    if missing:
        return False, f"Missing required columns: {missing}"

    local = df.copy()
    local["test_score"] = pd.to_numeric(local["test_score"], errors="coerce")
    local["study_hours_week"] = pd.to_numeric(local["study_hours_week"], errors="coerce")
    local = local.dropna(subset=needed)

    antecedent = local["test_score"] > 86
    consequent = local["study_hours_week"] > 4

    viol = local[antecedent & ~(consequent)]

    truth = bool(viol.empty)

    if truth:
        expl = f"No violations found. Checked {len(local[antecedent])} applicable rows."
    else:
        preview = viol[["test_score", "study_hours_week"]].to_dict(orient="records")
        expl = f"Found {len(viol)} violating rows. Violating rows: {preview}."

    return truth, expl

def stmt_18(df: pd.DataFrame):
    """18. There exists at least one student in the table who has a study hours per week above 10."""
    needed = ["study_hours_week"]
    missing = set(needed) - set(df.columns)
    if missing:
        return False, f"Missing required columns: {missing}"

    local = df.copy()
    local["study_hours_week"] = pd.to_numeric(local["study_hours_week"], errors="coerce")
    local = local.dropna(subset=["study_hours_week"])

    truth = bool(~local["study_hours_week"].le(10).all())

    if truth:
        expl = f"No violations found. Checked {len(local)} rows."
    else:
        expl = f"No students with study hours per week above 10 found."

    return truth, expl

def stmt_19(df: pd.DataFrame):
    """19. For all students with a test score above 80, their grade level is 11 or 12."""
    needed = ["test_score", "grade_level"]
    missing = set(needed) - set(df.columns)
    if missing:
        return False, f"Missing required columns: {missing}"

    local = df.copy()
    local["test_score"] = pd.to_numeric(local["test_score"], errors="coerce")
    local["grade_level"] = pd.to_numeric(local["grade_level"], errors="coerce")
    local = local.dropna(subset=needed)

    antecedent = local["test_score"] > 80
    consequent = local["grade_level"].isin([11, 12])

    viol = local[antecedent & ~(consequent)]

    truth = bool(viol.empty)

    if truth:
        expl = f"No violations found. Checked {len(local[antecedent])} applicable rows."
    else:
        preview = viol[["test_score", "grade_level"]].to_dict(orient="records")
        expl = f"Found {len(viol)} violating rows. Violating rows: {preview}."

    return truth, expl

def stmt_20(df: pd.DataFrame):
    """20. Most students in the table have a test score above 77."""
    needed = ["test_score"]
    missing = set(needed) - set(df.columns)
    if missing:
        return False, f"Missing required columns: {missing}"

    local = df.copy()
    local["test_score"] = pd.to_numeric(local["test_score"], errors="coerce")
    local = local.dropna(subset=["test_score"])

    truth = bool(local["test_score"].gt(77).mode().iloc[0] == 1)

    if truth:
        expl = f"No violations found. Checked {len(local)} rows."
    else:
        preview = local[["test_score"]].to_dict(orient="records")
        expl = f"Found {len(local[local['test_score'] <= 77])} violating rows. Violating rows: {preview}."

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
    main("/content/drive/MyDrive/RA2026/July_Final_Setup_Results/GPT-3-Tables/table_50.csv")