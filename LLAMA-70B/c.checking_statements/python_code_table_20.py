import pandas as pd

def print_result(statement_no: int, description: str, truth: bool, explanation: str):
    status = "TRUE" if truth else "FALSE"
    print(f"\nStatement {statement_no}: {status}")
    print(f"  - {description}")
    print(f"  - Explanation: {explanation}")

def stmt_1(df: pd.DataFrame):
    """1. All students in the table have a study hours per week value between 2.3 and 11.6 hours."""
    needed = ["study_hours_week"]
    missing = set(needed) - set(df.columns)
    if missing:
        return False, f"Missing required columns: {missing}"

    local = df.dropna(subset=needed).copy()
    local["study_hours_week"] = pd.to_numeric(local["study_hours_week"], errors="coerce")
    local = local.dropna(subset=["study_hours_week"])

    mask = (local["study_hours_week"] >= 2.3) & (local["study_hours_week"] <= 11.6)
    truth = bool(mask.all())

    if truth:
        expl = f"No violations found. Checked {len(local)} rows."
    else:
        preview = local[needed].to_dict(orient="records")
        expl = f"Found {len(local[~mask])} violating rows. Violating rows: {preview}."

    return truth, expl

def stmt_2(df: pd.DataFrame):
    """2. There exists at least one student in the table whose test score is greater than 95."""
    needed = ["test_score"]
    missing = set(needed) - set(df.columns)
    if missing:
        return False, f"Missing required columns: {missing}"

    local = df.dropna(subset=needed).copy()
    local["test_score"] = pd.to_numeric(local["test_score"], errors="coerce")
    local = local.dropna(subset=["test_score"])

    mask = local["test_score"] > 95
    truth = bool(mask.any())

    if truth:
        expl = f"Found at least one student with test score greater than 95."
    else:
        expl = f"No students with test score greater than 95 found."

    return truth, expl

def stmt_3(df: pd.DataFrame):
    """3. For all students with grade level 12, their attendance rate is greater than 92%."""
    needed = ["grade_level", "attendance_rate"]
    missing = set(needed) - set(df.columns)
    if missing:
        return False, f"Missing required columns: {missing}"

    local = df.dropna(subset=needed).copy()
    local["grade_level"] = pd.to_numeric(local["grade_level"], errors="coerce")
    local["attendance_rate"] = pd.to_numeric(local["attendance_rate"], errors="coerce")
    local = local.dropna(subset=["grade_level", "attendance_rate"])

    antecedent = local["grade_level"] == 12
    consequent = local["attendance_rate"] > 92

    applicable = local[antecedent]
    viol = local[antecedent & ~(consequent)]

    truth = bool(viol.empty)

    if truth:
        expl = f"No violations found. Checked {len(applicable)} applicable rows."
    else:
        preview = viol[needed].to_dict(orient="records")
        expl = f"Found {len(viol)} violating rows. Violating rows: {preview}."

    return truth, expl

def stmt_4(df: pd.DataFrame):
    """4. If a student is in grade level 10, then their test score is less than 95."""
    needed = ["grade_level", "test_score"]
    missing = set(needed) - set(df.columns)
    if missing:
        return False, f"Missing required columns: {missing}"

    local = df.dropna(subset=needed).copy()
    local["grade_level"] = pd.to_numeric(local["grade_level"], errors="coerce")
    local["test_score"] = pd.to_numeric(local["test_score"], errors="coerce")
    local = local.dropna(subset=["grade_level", "test_score"])

    antecedent = local["grade_level"] == 10
    consequent = local["test_score"] < 95

    applicable = local[antecedent]
    viol = local[antecedent & ~(consequent)]

    truth = bool(viol.empty)

    if truth:
        expl = f"No violations found. Checked {len(applicable)} applicable rows."
    else:
        preview = viol[needed].to_dict(orient="records")
        expl = f"Found {len(viol)} violating rows. Violating rows: {preview}."

    return truth, expl

def stmt_5(df: pd.DataFrame):
    """5. Most students in the table have an attendance rate greater than 90%."""
    needed = ["attendance_rate"]
    missing = set(needed) - set(df.columns)
    if missing:
        return False, f"Missing required columns: {missing}"

    local = df.dropna(subset=needed).copy()
    local["attendance_rate"] = pd.to_numeric(local["attendance_rate"], errors="coerce")
    local = local.dropna(subset=["attendance_rate"])

    mask = local["attendance_rate"] > 90
    truth = bool(mask.mean() > 0.5)

    if truth:
        expl = f"Most students have attendance rate greater than 90%."
    else:
        expl = f"Most students do not have attendance rate greater than 90%."

    return truth, expl

def stmt_6(df: pd.DataFrame):
    """6. No student in the table has a study hours per week value greater than 12 hours and is a club member."""
    needed = ["study_hours_week", "club_member"]
    missing = set(needed) - set(df.columns)
    if missing:
        return False, f"Missing required columns: {missing}"

    local = df.dropna(subset=needed).copy()
    local["study_hours_week"] = pd.to_numeric(local["study_hours_week"], errors="coerce")
    local = local.dropna(subset=["study_hours_week"])

    club_member = local["club_member"].astype(str).str.strip().eq("yes")

    mask = (local["study_hours_week"] > 12) & club_member
    truth = bool(mask.any())

    if truth:
        expl = f"Found at least one student with study hours per week greater than 12 hours and is a club member."
    else:
        expl = f"No students with study hours per week greater than 12 hours and is a club member found."

    return not truth, expl

def stmt_7(df: pd.DataFrame):
    """7. Every student with a test score greater than 90 has an attendance rate greater than 90%."""
    needed = ["test_score", "attendance_rate"]
    missing = set(needed) - set(df.columns)
    if missing:
        return False, f"Missing required columns: {missing}"

    local = df.dropna(subset=needed).copy()
    local["test_score"] = pd.to_numeric(local["test_score"], errors="coerce")
    local["attendance_rate"] = pd.to_numeric(local["attendance_rate"], errors="coerce")
    local = local.dropna(subset=["test_score", "attendance_rate"])

    antecedent = local["test_score"] > 90
    consequent = local["attendance_rate"] > 90

    applicable = local[antecedent]
    viol = local[antecedent & ~(consequent)]

    truth = bool(viol.empty)

    if truth:
        expl = f"No violations found. Checked {len(applicable)} applicable rows."
    else:
        preview = viol[needed].to_dict(orient="records")
        expl = f"Found {len(viol)} violating rows. Violating rows: {preview}."

    return truth, expl

def stmt_8(df: pd.DataFrame):
    """8. For all students with study hours per week greater than 7 hours, their test score is greater than 80."""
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

    applicable = local[antecedent]
    viol = local[antecedent & ~(consequent)]

    truth = bool(viol.empty)

    if truth:
        expl = f"No violations found. Checked {len(applicable)} applicable rows."
    else:
        preview = viol[needed].to_dict(orient="records")
        expl = f"Found {len(viol)} violating rows. Violating rows: {preview}."

    return truth, expl

def stmt_9(df: pd.DataFrame):
    """9. There exists at least one student in the table whose attendance rate is greater than 98%."""
    needed = ["attendance_rate"]
    missing = set(needed) - set(df.columns)
    if missing:
        return False, f"Missing required columns: {missing}"

    local = df.dropna(subset=needed).copy()
    local["attendance_rate"] = pd.to_numeric(local["attendance_rate"], errors="coerce")
    local = local.dropna(subset=["attendance_rate"])

    mask = local["attendance_rate"] > 98
    truth = bool(mask.any())

    if truth:
        expl = f"Found at least one student with attendance rate greater than 98%."
    else:
        expl = f"No students with attendance rate greater than 98% found."

    return truth, expl

def stmt_10(df: pd.DataFrame):
    """10. If a student is a club member, then their test score is greater than 65."""
    needed = ["club_member", "test_score"]
    missing = set(needed) - set(df.columns)
    if missing:
        return False, f"Missing required columns: {missing}"

    local = df.dropna(subset=needed).copy()
    local["test_score"] = pd.to_numeric(local["test_score"], errors="coerce")
    local = local.dropna(subset=["test_score"])

    club_member = local["club_member"].astype(str).str.strip().eq("yes")

    antecedent = club_member
    consequent = local["test_score"] > 65

    applicable = local[antecedent]
    viol = local[antecedent & ~(consequent)]

    truth = bool(viol.empty)

    if truth:
        expl = f"No violations found. Checked {len(applicable)} applicable rows."
    else:
        preview = viol[needed].to_dict(orient="records")
        expl = f"Found {len(viol)} violating rows. Violating rows: {preview}."

    return truth, expl

def stmt_11(df: pd.DataFrame):
    """11. All students in the table have a test score value between 67 and 96."""
    needed = ["test_score"]
    missing = set(needed) - set(df.columns)
    if missing:
        return False, f"Missing required columns: {missing}"

    local = df.dropna(subset=needed).copy()
    local["test_score"] = pd.to_numeric(local["test_score"], errors="coerce")
    local = local.dropna(subset=["test_score"])

    mask = (local["test_score"] >= 67) & (local["test_score"] <= 96)
    truth = bool(mask.all())

    if truth:
        expl = f"No violations found. Checked {len(local)} rows."
    else:
        preview = local[needed].to_dict(orient="records")
        expl = f"Found {len(local[~mask])} violating rows. Violating rows: {preview}."

    return truth, expl

def stmt_12(df: pd.DataFrame):
    """12. Most students in the table have a study hours per week value less than 8 hours."""
    needed = ["study_hours_week"]
    missing = set(needed) - set(df.columns)
    if missing:
        return False, f"Missing required columns: {missing}"

    local = df.dropna(subset=needed).copy()
    local["study_hours_week"] = pd.to_numeric(local["study_hours_week"], errors="coerce")
    local = local.dropna(subset=["study_hours_week"])

    mask = local["study_hours_week"] < 8
    truth = bool(mask.mean() > 0.5)

    if truth:
        expl = f"Most students have study hours per week less than 8 hours."
    else:
        expl = f"Most students do not have study hours per week less than 8 hours."

    return truth, expl

def stmt_13(df: pd.DataFrame):
    """13. No student in the table has a grade level of 9 and is not a club member."""
    needed = ["grade_level", "club_member"]
    missing = set(needed) - set(df.columns)
    if missing:
        return False, f"Missing required columns: {missing}"

    local = df.dropna(subset=needed).copy()
    local["grade_level"] = pd.to_numeric(local["grade_level"], errors="coerce")
    local = local.dropna(subset=["grade_level"])

    club_member = local["club_member"].astype(str).str.strip().eq("yes")

    mask = (local["grade_level"] == 9) & ~(club_member)
    truth = bool(mask.any())

    if truth:
        expl = f"Found at least one student with grade level 9 and is not a club member."
    else:
        expl = f"No students with grade level 9 and is not a club member found."

    return not truth, expl

def stmt_14(df: pd.DataFrame):
    """14. Every student with an attendance rate greater than 94% has a test score greater than 70."""
    needed = ["attendance_rate", "test_score"]
    missing = set(needed) - set(df.columns)
    if missing:
        return False, f"Missing required columns: {missing}"

    local = df.dropna(subset=needed).copy()
    local["attendance_rate"] = pd.to_numeric(local["attendance_rate"], errors="coerce")
    local["test_score"] = pd.to_numeric(local["test_score"], errors="coerce")
    local = local.dropna(subset=["attendance_rate", "test_score"])

    antecedent = local["attendance_rate"] > 94
    consequent = local["test_score"] > 70

    applicable = local[antecedent]
    viol = local[antecedent & ~(consequent)]

    truth = bool(viol.empty)

    if truth:
        expl = f"No violations found. Checked {len(applicable)} applicable rows."
    else:
        preview = viol[needed].to_dict(orient="records")
        expl = f"Found {len(viol)} violating rows. Violating rows: {preview}."

    return truth, expl

def stmt_15(df: pd.DataFrame):
    """15. For all students with test score greater than 85, their study hours per week is greater than 3 hours."""
    needed = ["test_score", "study_hours_week"]
    missing = set(needed) - set(df.columns)
    if missing:
        return False, f"Missing required columns: {missing}"

    local = df.dropna(subset=needed).copy()
    local["test_score"] = pd.to_numeric(local["test_score"], errors="coerce")
    local["study_hours_week"] = pd.to_numeric(local["study_hours_week"], errors="coerce")
    local = local.dropna(subset=["test_score", "study_hours_week"])

    antecedent = local["test_score"] > 85
    consequent = local["study_hours_week"] > 3

    applicable = local[antecedent]
    viol = local[antecedent & ~(consequent)]

    truth = bool(viol.empty)

    if truth:
        expl = f"No violations found. Checked {len(applicable)} applicable rows."
    else:
        preview = viol[needed].to_dict(orient="records")
        expl = f"Found {len(viol)} violating rows. Violating rows: {preview}."

    return truth, expl

def stmt_16(df: pd.DataFrame):
    """16. There exists at least one student in the table whose study hours per week is greater than 10 hours."""
    needed = ["study_hours_week"]
    missing = set(needed) - set(df.columns)
    if missing:
        return False, f"Missing required columns: {missing}"

    local = df.dropna(subset=needed).copy()
    local["study_hours_week"] = pd.to_numeric(local["study_hours_week"], errors="coerce")
    local = local.dropna(subset=["study_hours_week"])

    mask = local["study_hours_week"] > 10
    truth = bool(mask.any())

    if truth:
        expl = f"Found at least one student with study hours per week greater than 10 hours."
    else:
        expl = f"No students with study hours per week greater than 10 hours found."

    return truth, expl

def stmt_17(df: pd.DataFrame):
    """17. If a student is in grade level 11, then their attendance rate is greater than 88%."""
    needed = ["grade_level", "attendance_rate"]
    missing = set(needed) - set(df.columns)
    if missing:
        return False, f"Missing required columns: {missing}"

    local = df.dropna(subset=needed).copy()
    local["grade_level"] = pd.to_numeric(local["grade_level"], errors="coerce")
    local["attendance_rate"] = pd.to_numeric(local["attendance_rate"], errors="coerce")
    local = local.dropna(subset=["grade_level", "attendance_rate"])

    antecedent = local["grade_level"] == 11
    consequent = local["attendance_rate"] > 88

    applicable = local[antecedent]
    viol = local[antecedent & ~(consequent)]

    truth = bool(viol.empty)

    if truth:
        expl = f"No violations found. Checked {len(applicable)} applicable rows."
    else:
        preview = viol[needed].to_dict(orient="records")
        expl = f"Found {len(viol)} violating rows. Violating rows: {preview}."

    return truth, expl

def stmt_18(df: pd.DataFrame):
    """18. All students in the table have an attendance rate value between 88.3% and 98.7%."""
    needed = ["attendance_rate"]
    missing = set(needed) - set(df.columns)
    if missing:
        return False, f"Missing required columns: {missing}"

    local = df.dropna(subset=needed).copy()
    local["attendance_rate"] = pd.to_numeric(local["attendance_rate"], errors="coerce")
    local = local.dropna(subset=["attendance_rate"])

    mask = (local["attendance_rate"] >= 88.3) & (local["attendance_rate"] <= 98.7)
    truth = bool(mask.all())

    if truth:
        expl = f"No violations found. Checked {len(local)} rows."
    else:
        preview = local[needed].to_dict(orient="records")
        expl = f"Found {len(local[~mask])} violating rows. Violating rows: {preview}."

    return truth, expl

def stmt_19(df: pd.DataFrame):
    """19. Most students in the table have a test score value less than 90."""
    needed = ["test_score"]
    missing = set(needed) - set(df.columns)
    if missing:
        return False, f"Missing required columns: {missing}"

    local = df.dropna(subset=needed).copy()
    local["test_score"] = pd.to_numeric(local["test_score"], errors="coerce")
    local = local.dropna(subset=["test_score"])

    mask = local["test_score"] < 90
    truth = bool(mask.mean() > 0.5)

    if truth:
        expl = f"Most students have test score less than 90."
    else:
        expl = f"Most students do not have test score less than 90."

    return truth, expl

def stmt_20(df: pd.DataFrame):
    """20. No student in the table has a study hours per week value less than 2 hours and is not a club member."""
    needed = ["study_hours_week", "club_member"]
    missing = set(needed) - set(df.columns)
    if missing:
        return False, f"Missing required columns: {missing}"

    local = df.dropna(subset=needed).copy()
    local["study_hours_week"] = pd.to_numeric(local["study_hours_week"], errors="coerce")
    local = local.dropna(subset=["study_hours_week"])

    club_member = local["club_member"].astype(str).str.strip().eq("yes")

    mask = (local["study_hours_week"] < 2) & ~(club_member)
    truth = bool(mask.any())

    if truth:
        expl = f"Found at least one student with study hours per week less than 2 hours and is not a club member."
    else:
        expl = f"No students with study hours per week less than 2 hours and is not a club member found."

    return not truth, expl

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
    main("./GPT-3-Tables/table_20.csv")