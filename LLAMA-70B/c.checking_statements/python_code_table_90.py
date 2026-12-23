import pandas as pd

def print_result(statement_no: int, description: str, truth: bool, explanation: str):
    status = "TRUE" if truth else "FALSE"
    print(f"\nStatement {statement_no}: {status}")
    print(f"  - {description}")
    print(f"  - Explanation: {explanation}")

def stmt_1(df: pd.DataFrame):
    """1. All students in the table have a study hours per week value between 2.7 and 11.7 hours."""
    needed = ["study_hours_week"]
    missing = set(needed) - set(df.columns)
    if missing:
        return False, f"Missing required columns: {missing}"

    local = df.dropna(subset=needed).copy()
    local["study_hours_week"] = pd.to_numeric(local["study_hours_week"], errors="coerce")
    local = local.dropna(subset=["study_hours_week"])

    mask = (local["study_hours_week"] >= 2.7) & (local["study_hours_week"] <= 11.7)
    truth = bool(mask.all())

    if truth:
        expl = f"No violations found. Checked {len(local)} rows."
    else:
        preview = local[needed].to_dict(orient="records")
        expl = f"Found {len(local[~mask])} violating rows. Violating rows: {preview}."

    return truth, expl

def stmt_2(df: pd.DataFrame):
    """2. There exists at least one student in the table whose attendance rate is greater than 98%."""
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
        preview = local[mask][needed].to_dict(orient="records")
        expl = f"Found {len(local[mask])} students with attendance rate greater than 98%. Example rows: {preview}."
    else:
        expl = f"No students found with attendance rate greater than 98%."

    return truth, expl

def stmt_3(df: pd.DataFrame):
    """3. For all students with a grade level of 12, their test score is less than or equal to 92."""
    needed = ["grade_level", "test_score"]
    missing = set(needed) - set(df.columns)
    if missing:
        return False, f"Missing required columns: {missing}"

    local = df.dropna(subset=needed).copy()
    local["grade_level"] = pd.to_numeric(local["grade_level"], errors="coerce")
    local["test_score"] = pd.to_numeric(local["test_score"], errors="coerce")
    local = local.dropna(subset=["grade_level", "test_score"])

    antecedent = local["grade_level"] == 12
    consequent = local["test_score"] <= 92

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
    """4. If a student is a club member, then their attendance rate is greater than 84%."""
    needed = ["club_member", "attendance_rate"]
    missing = set(needed) - set(df.columns)
    if missing:
        return False, f"Missing required columns: {missing}"

    local = df.dropna(subset=needed).copy()
    local["attendance_rate"] = pd.to_numeric(local["attendance_rate"], errors="coerce")
    local = local.dropna(subset=["attendance_rate"])

    club_member = local["club_member"].astype(str).str.strip().eq("yes")
    consequent = local["attendance_rate"] > 84

    viol = local[club_member & ~(consequent)]

    truth = bool(viol.empty)

    if truth:
        expl = f"No violations found. Checked {len(local[club_member])} club members."
    else:
        preview = viol[needed].to_dict(orient="records")
        expl = f"Found {len(viol)} violating rows. Violating rows: {preview}."

    return truth, expl

def stmt_5(df: pd.DataFrame):
    """5. Most students in the table have a study hours per week value less than 7 hours."""
    needed = ["study_hours_week"]
    missing = set(needed) - set(df.columns)
    if missing:
        return False, f"Missing required columns: {missing}"

    local = df.dropna(subset=needed).copy()
    local["study_hours_week"] = pd.to_numeric(local["study_hours_week"], errors="coerce")
    local = local.dropna(subset=["study_hours_week"])

    mask = local["study_hours_week"] < 7
    truth = bool(mask.sum() > len(local) / 2)

    if truth:
        expl = f"Most students have study hours per week less than 7 hours."
    else:
        expl = f"Most students do not have study hours per week less than 7 hours."

    return truth, expl

def stmt_6(df: pd.DataFrame):
    """6. No student in the table has a test score greater than 92 and is not a club member."""
    needed = ["test_score", "club_member"]
    missing = set(needed) - set(df.columns)
    if missing:
        return False, f"Missing required columns: {missing}"

    local = df.dropna(subset=needed).copy()
    local["test_score"] = pd.to_numeric(local["test_score"], errors="coerce")
    local = local.dropna(subset=["test_score"])

    club_member = local["club_member"].astype(str).str.strip().eq("yes")
    mask = (local["test_score"] > 92) & ~(club_member)

    truth = bool(mask.sum() == 0)

    if truth:
        expl = f"No students found with test score greater than 92 and not a club member."
    else:
        preview = local[mask][needed].to_dict(orient="records")
        expl = f"Found {len(local[mask])} students with test score greater than 92 and not a club member. Example rows: {preview}."

    return truth, expl

def stmt_7(df: pd.DataFrame):
    """7. For all students with a study hours per week value greater than 9 hours, their test score is greater than 83."""
    needed = ["study_hours_week", "test_score"]
    missing = set(needed) - set(df.columns)
    if missing:
        return False, f"Missing required columns: {missing}"

    local = df.dropna(subset=needed).copy()
    local["study_hours_week"] = pd.to_numeric(local["study_hours_week"], errors="coerce")
    local["test_score"] = pd.to_numeric(local["test_score"], errors="coerce")
    local = local.dropna(subset=["study_hours_week", "test_score"])

    antecedent = local["study_hours_week"] > 9
    consequent = local["test_score"] > 83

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
    """8. There exists at least one student in the table whose attendance rate is less than 85%."""
    needed = ["attendance_rate"]
    missing = set(needed) - set(df.columns)
    if missing:
        return False, f"Missing required columns: {missing}"

    local = df.dropna(subset=needed).copy()
    local["attendance_rate"] = pd.to_numeric(local["attendance_rate"], errors="coerce")
    local = local.dropna(subset=["attendance_rate"])

    mask = local["attendance_rate"] < 85
    truth = bool(mask.any())

    if truth:
        preview = local[mask][needed].to_dict(orient="records")
        expl = f"Found {len(local[mask])} students with attendance rate less than 85%. Example rows: {preview}."
    else:
        expl = f"No students found with attendance rate less than 85%."

    return truth, expl

def stmt_9(df: pd.DataFrame):
    """9. All students with a grade level of 10 have a test score less than or equal to 91."""
    needed = ["grade_level", "test_score"]
    missing = set(needed) - set(df.columns)
    if missing:
        return False, f"Missing required columns: {missing}"

    local = df.dropna(subset=needed).copy()
    local["grade_level"] = pd.to_numeric(local["grade_level"], errors="coerce")
    local["test_score"] = pd.to_numeric(local["test_score"], errors="coerce")
    local = local.dropna(subset=["grade_level", "test_score"])

    antecedent = local["grade_level"] == 10
    consequent = local["test_score"] <= 91

    applicable = local[antecedent]
    viol = local[antecedent & ~(consequent)]

    truth = bool(viol.empty)

    if truth:
        expl = f"No violations found. Checked {len(applicable)} applicable rows."
    else:
        preview = viol[needed].to_dict(orient="records")
        expl = f"Found {len(viol)} violating rows. Violating rows: {preview}."

    return truth, expl

def stmt_10(df: pd.DataFrame):
    """10. If a student has a study hours per week value greater than 6 hours, then their test score is greater than 77."""
    needed = ["study_hours_week", "test_score"]
    missing = set(needed) - set(df.columns)
    if missing:
        return False, f"Missing required columns: {missing}"

    local = df.dropna(subset=needed).copy()
    local["study_hours_week"] = pd.to_numeric(local["study_hours_week"], errors="coerce")
    local["test_score"] = pd.to_numeric(local["test_score"], errors="coerce")
    local = local.dropna(subset=["study_hours_week", "test_score"])

    antecedent = local["study_hours_week"] > 6
    consequent = local["test_score"] > 77

    viol = local[antecedent & ~(consequent)]

    truth = bool(viol.empty)

    if truth:
        expl = f"No violations found. Checked {len(local[antecedent])} applicable rows."
    else:
        preview = viol[needed].to_dict(orient="records")
        expl = f"Found {len(viol)} violating rows. Violating rows: {preview}."

    return truth, expl

def stmt_11(df: pd.DataFrame):
    """11. Most students in the table have an attendance rate greater than 86%."""
    needed = ["attendance_rate"]
    missing = set(needed) - set(df.columns)
    if missing:
        return False, f"Missing required columns: {missing}"

    local = df.dropna(subset=needed).copy()
    local["attendance_rate"] = pd.to_numeric(local["attendance_rate"], errors="coerce")
    local = local.dropna(subset=["attendance_rate"])

    mask = local["attendance_rate"] > 86
    truth = bool(mask.sum() > len(local) / 2)

    if truth:
        expl = f"Most students have attendance rate greater than 86%."
    else:
        expl = f"Most students do not have attendance rate greater than 86%."

    return truth, expl

def stmt_12(df: pd.DataFrame):
    """12. For all students who are not club members, their test score is less than or equal to 90."""
    needed = ["club_member", "test_score"]
    missing = set(needed) - set(df.columns)
    if missing:
        return False, f"Missing required columns: {missing}"

    local = df.dropna(subset=needed).copy()
    local["test_score"] = pd.to_numeric(local["test_score"], errors="coerce")
    local = local.dropna(subset=["test_score"])

    club_member = local["club_member"].astype(str).str.strip().eq("yes")
    antecedent = ~(club_member)
    consequent = local["test_score"] <= 90

    applicable = local[antecedent]
    viol = local[antecedent & ~(consequent)]

    truth = bool(viol.empty)

    if truth:
        expl = f"No violations found. Checked {len(applicable)} applicable rows."
    else:
        preview = viol[needed].to_dict(orient="records")
        expl = f"Found {len(viol)} violating rows. Violating rows: {preview}."

    return truth, expl

def stmt_13(df: pd.DataFrame):
    """13. There exists at least one student in the table whose study hours per week value is less than 3 hours."""
    needed = ["study_hours_week"]
    missing = set(needed) - set(df.columns)
    if missing:
        return False, f"Missing required columns: {missing}"

    local = df.dropna(subset=needed).copy()
    local["study_hours_week"] = pd.to_numeric(local["study_hours_week"], errors="coerce")
    local = local.dropna(subset=["study_hours_week"])

    mask = local["study_hours_week"] < 3
    truth = bool(mask.any())

    if truth:
        preview = local[mask][needed].to_dict(orient="records")
        expl = f"Found {len(local[mask])} students with study hours per week less than 3 hours. Example rows: {preview}."
    else:
        expl = f"No students found with study hours per week less than 3 hours."

    return truth, expl

def stmt_14(df: pd.DataFrame):
    """14. No student in the table has a test score greater than 92 and is not in grade level 12."""
    needed = ["test_score", "grade_level"]
    missing = set(needed) - set(df.columns)
    if missing:
        return False, f"Missing required columns: {missing}"

    local = df.dropna(subset=needed).copy()
    local["test_score"] = pd.to_numeric(local["test_score"], errors="coerce")
    local["grade_level"] = pd.to_numeric(local["grade_level"], errors="coerce")
    local = local.dropna(subset=["test_score", "grade_level"])

    mask = (local["test_score"] > 92) & ~(local["grade_level"] == 12)

    truth = bool(mask.sum() == 0)

    if truth:
        expl = f"No students found with test score greater than 92 and not in grade level 12."
    else:
        preview = local[mask][needed].to_dict(orient="records")
        expl = f"Found {len(local[mask])} students with test score greater than 92 and not in grade level 12. Example rows: {preview}."

    return truth, expl

def stmt_15(df: pd.DataFrame):
    """15. For all students with a grade level of 11, their test score is less than or equal to 90."""
    needed = ["grade_level", "test_score"]
    missing = set(needed) - set(df.columns)
    if missing:
        return False, f"Missing required columns: {missing}"

    local = df.dropna(subset=needed).copy()
    local["grade_level"] = pd.to_numeric(local["grade_level"], errors="coerce")
    local["test_score"] = pd.to_numeric(local["test_score"], errors="coerce")
    local = local.dropna(subset=["grade_level", "test_score"])

    antecedent = local["grade_level"] == 11
    consequent = local["test_score"] <= 90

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
    """16. If a student has a study hours per week value greater than 7 hours, then they are a club member."""
    needed = ["study_hours_week", "club_member"]
    missing = set(needed) - set(df.columns)
    if missing:
        return False, f"Missing required columns: {missing}"

    local = df.dropna(subset=needed).copy()
    local["study_hours_week"] = pd.to_numeric(local["study_hours_week"], errors="coerce")
    local = local.dropna(subset=["study_hours_week"])

    club_member = local["club_member"].astype(str).str.strip().eq("yes")
    antecedent = local["study_hours_week"] > 7
    consequent = club_member

    viol = local[antecedent & ~(consequent)]

    truth = bool(viol.empty)

    if truth:
        expl = f"No violations found. Checked {len(local[antecedent])} applicable rows."
    else:
        preview = viol[needed].to_dict(orient="records")
        expl = f"Found {len(viol)} violating rows. Violating rows: {preview}."

    return truth, expl

def stmt_17(df: pd.DataFrame):
    """17. Most students in the table have a study hours per week value less than 8 hours."""
    needed = ["study_hours_week"]
    missing = set(needed) - set(df.columns)
    if missing:
        return False, f"Missing required columns: {missing}"

    local = df.dropna(subset=needed).copy()
    local["study_hours_week"] = pd.to_numeric(local["study_hours_week"], errors="coerce")
    local = local.dropna(subset=["study_hours_week"])

    mask = local["study_hours_week"] < 8
    truth = bool(mask.sum() > len(local) / 2)

    if truth:
        expl = f"Most students have study hours per week less than 8 hours."
    else:
        expl = f"Most students do not have study hours per week less than 8 hours."

    return truth, expl

def stmt_18(df: pd.DataFrame):
    """18. There exists at least one student in the table whose attendance rate is greater than 96%."""
    needed = ["attendance_rate"]
    missing = set(needed) - set(df.columns)
    if missing:
        return False, f"Missing required columns: {missing}"

    local = df.dropna(subset=needed).copy()
    local["attendance_rate"] = pd.to_numeric(local["attendance_rate"], errors="coerce")
    local = local.dropna(subset=["attendance_rate"])

    mask = local["attendance_rate"] > 96
    truth = bool(mask.any())

    if truth:
        preview = local[mask][needed].to_dict(orient="records")
        expl = f"Found {len(local[mask])} students with attendance rate greater than 96%. Example rows: {preview}."
    else:
        expl = f"No students found with attendance rate greater than 96%."

    return truth, expl

def stmt_19(df: pd.DataFrame):
    """19. All students with a test score greater than 90 are club members."""
    needed = ["test_score", "club_member"]
    missing = set(needed) - set(df.columns)
    if missing:
        return False, f"Missing required columns: {missing}"

    local = df.dropna(subset=needed).copy()
    local["test_score"] = pd.to_numeric(local["test_score"], errors="coerce")
    local = local.dropna(subset=["test_score"])

    club_member = local["club_member"].astype(str).str.strip().eq("yes")
    antecedent = local["test_score"] > 90
    consequent = club_member

    applicable = local[antecedent]
    viol = local[antecedent & ~(consequent)]

    truth = bool(viol.empty)

    if truth:
        expl = f"No violations found. Checked {len(applicable)} applicable rows."
    else:
        preview = viol[needed].to_dict(orient="records")
        expl = f"Found {len(viol)} violating rows. Violating rows: {preview}."

    return truth, expl

def stmt_20(df: pd.DataFrame):
    """20. For all students with a grade level of 9, their test score is less than or equal to 72."""
    needed = ["grade_level", "test_score"]
    missing = set(needed) - set(df.columns)
    if missing:
        return False, f"Missing required columns: {missing}"

    local = df.dropna(subset=needed).copy()
    local["grade_level"] = pd.to_numeric(local["grade_level"], errors="coerce")
    local["test_score"] = pd.to_numeric(local["test_score"], errors="coerce")
    local = local.dropna(subset=["grade_level", "test_score"])

    antecedent = local["grade_level"] == 9
    consequent = local["test_score"] <= 72

    applicable = local[antecedent]
    viol = local[antecedent & ~(consequent)]

    truth = bool(viol.empty)

    if truth:
        expl = f"No violations found. Checked {len(applicable)} applicable rows."
    else:
        preview = viol[needed].to_dict(orient="records")
        expl = f"Found {len(viol)} violating rows. Violating rows: {preview}."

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
    main("./GPT-3-Tables/table_90.csv")