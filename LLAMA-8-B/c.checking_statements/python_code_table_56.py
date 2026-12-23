import pandas as pd

def print_result(statement_no: int, description: str, truth: bool, explanation: str):
    status = "TRUE" if truth else "FALSE"
    print(f"\nStatement {statement_no}: {status}")
    print(f"  - {description}")
    print(f"  - Explanation: {explanation}")

def stmt_1(df: pd.DataFrame):
    """1. All players are either a center, forward, or guard."""

    needed = ["position"]
    missing = set(needed) - set(df.columns)
    if missing:
        return False, f"Missing required columns: {missing}"

    local = df.dropna(subset=needed).copy()
    local["position"] = local["position"].astype(str).str.strip().str.lower()
    local = local.dropna(subset=["position"])

    truth = local["position"].isin(["center", "forward", "guard"]).all()

    if truth:
        expl = f"No violations found. Checked {len(local)} rows."
    else:
        preview = local[["position"]].to_dict(orient="records")
        expl = f"Found {len(local)} violating rows. Violating rows: {preview}."

    return truth, expl

def stmt_2(df: pd.DataFrame):
    """2. There exists at least one player who is a center."""

    needed = ["position"]
    missing = set(needed) - set(df.columns)
    if missing:
        return False, f"Missing required columns: {missing}"

    local = df.dropna(subset=needed).copy()
    local["position"] = local["position"].astype(str).str.strip().str.lower()
    local = local.dropna(subset=["position"])

    truth = local["position"].isin(["center"]).any()

    if truth:
        expl = f"No violations found. Checked {len(local)} rows."
    else:
        preview = local[["position"]].to_dict(orient="records")
        expl = f"Found {len(local)} violating rows. Violating rows: {preview}."

    return truth, expl

def stmt_3(df: pd.DataFrame):
    """3. Most players have played more than 60 games."""

    needed = ["games_played"]
    missing = set(needed) - set(df.columns)
    if missing:
        return False, f"Missing required columns: {missing}"

    local = df.dropna(subset=needed).copy()
    local["games_played"] = pd.to_numeric(local["games_played"], errors="coerce")
    local = local.dropna(subset=["games_played"])

    truth = local["games_played"] > 60.0).all()

    if truth:
        expl = f"No violations found. Checked {len(local)} rows."
    else:
        preview = local[["games_played"]].to_dict(orient="records")
        expl = f"Found {len(local)} violating rows. Violating rows: {preview}."

    return truth, expl

def stmt_4(df: pd.DataFrame):
    """4. No player has played less than 60 games."""

    needed = ["games_played"]
    missing = set(needed) - set(df.columns)
    if missing:
        return False, f"Missing required columns: {missing}"

    local = df.dropna(subset=needed).copy()
    local["games_played"] = pd.to_numeric(local["games_played"], errors="coerce")
    local = local.dropna(subset=["games_played"])

    truth = local["games_played"] >= 60.0).all()

    if truth:
        expl = f"No violations found. Checked {len(local)} rows."
    else:
        preview = local[["games_played"]].to_dict(orient="records")
        expl = f"Found {len(local)} violating rows. Violating rows: {preview}."

    return truth, expl

def stmt_5(df: pd.DataFrame):
    """5. If a player is a center, then their age is 23, 28, 31, or 32."""

    needed = ["position", "age"]
    missing = set(needed) - set(df.columns)
    if missing:
        return False, f"Missing required columns: {missing}"

    local = df.dropna(subset=needed).copy()
    local["position"] = local["position"].astype(str).str.strip().str.lower()
    local["age"] = pd.to_numeric(local["age"], errors="coerce")
    local = local.dropna(subset=["age"])

    antecedent = local["position"].isin(["center"])
    consequent = local["age"].isin([23, 28, 31, 32])

    viol = local[antecedent & ~(consequent)]

    truth = bool(viol.empty)

    if truth:
        expl = f"No violations found. Checked {len(local)} rows."
    else:
        preview = viol[["position", "age"]].to_dict(orient="records")
        expl = f"Found {len(viol)} violating rows. Violating rows: {preview}."

    return truth, expl

def stmt_6(df: pd.DataFrame):
    """6. There exists at least one player who is a forward and has played more than 70 games."""

    needed = ["position", "games_played"]
    missing = set(needed) - set(df.columns)
    if missing:
        return False, f"Missing required columns: {missing}"

    local = df.dropna(subset=needed).copy()
    local["position"] = local["position"].astype(str).str.strip().str.lower()
    local["games_played"] = pd.to_numeric(local["games_played"], errors="coerce")
    local = local.dropna(subset=["games_played"])

    truth = (local["position"].isin(["forward"]) & (local["games_played"] > 70.0)).any()

    if truth:
        expl = f"No violations found. Checked {len(local)} rows."
    else:
        preview = local[["position", "games_played"]].to_dict(orient="records")
        expl = f"Found {len(local)} violating rows. Violating rows: {preview}."

    return truth, expl

def stmt_7(df: pd.DataFrame):
    """7. For all players, if their age is 23, then they are a center."""

    needed = ["age", "position"]
    missing = set(needed) - set(df.columns)
    if missing:
        return False, f"Missing required columns: {missing}"

    local = df.dropna(subset=needed).copy()
    local["age"] = pd.to_numeric(local["age"], errors="coerce")
    local["position"] = local["position"].astype(str).str.strip().str.lower()
    local = local.dropna(subset=["age", "position"])

    antecedent = local["age"] == 23
    consequent = local["position"].isin(["center"])

    viol = local[antecedent & ~(consequent)]

    truth = bool(viol.empty)

    if truth:
        expl = f"No violations found. Checked {len(local)} rows."
    else:
        preview = viol[["age", "position"]].to_dict(orient="records")
        expl = f"Found {len(viol)} violating rows. Violating rows: {preview}."

    return truth, expl

def stmt_8(df: pd.DataFrame):
    """8. Most players have an average of more than 10 rebounds per game."""

    needed = ["rebounds_per_game"]
    missing = set(needed) - set(df.columns)
    if missing:
        return False, f"Missing required columns: {missing}"

    local = df.dropna(subset=needed).copy()
    local["rebounds_per_game"] = pd.to_numeric(local["rebounds_per_game"], errors="coerce")
    local = local.dropna(subset=["rebounds_per_game"])

    truth = local["rebounds_per_game"] > 10.0).all()

    if truth:
        expl = f"No violations found. Checked {len(local)} rows."
    else:
        preview = local[["rebounds_per_game"]].to_dict(orient="records")
        expl = f"Found {len(local)} violating rows. Violating rows: {preview}."

    return truth, expl

def stmt_9(df: pd.DataFrame):
    """9. No player has an average of more than 35 minutes per game."""

    needed = ["minutes_per_game"]
    missing = set(needed) - set(df.columns)
    if missing:
        return False, f"Missing required columns: {missing}"

    local = df.dropna(subset=needed).copy()
    local["minutes_per_game"] = pd.to_numeric(local["minutes_per_game"], errors="coerce")
    local = local.dropna(subset=["minutes_per_game"])

    truth = local["minutes_per_game"] <= 35.0).all()

    if truth:
        expl = f"No violations found. Checked {len(local)} rows."
    else:
        preview = local[["minutes_per_game"]].to_dict(orient="records")
        expl = f"Found {len(local)} violating rows. Violating rows: {preview}."

    return truth, expl

def stmt_10(df: pd.DataFrame):
    """10. If a player is a guard, then their age is 26, 27, or 34."""

    needed = ["position", "age"]
    missing = set(needed) - set(df.columns)
    if missing:
        return False, f"Missing required columns: {missing}"

    local = df.dropna(subset=needed).copy()
    local["position"] = local["position"].astype(str).str.strip().str.lower()
    local["age"] = pd.to_numeric(local["age"], errors="coerce")
    local = local.dropna(subset=["age"])

    antecedent = local["position"].isin(["guard"])
    consequent = local["age"].isin([26, 27, 34])

    viol = local[antecedent & ~(consequent)]

    truth = bool(viol.empty)

    if truth:
        expl = f"No violations found. Checked {len(local)} rows."
    else:
        preview = viol[["position", "age"]].to_dict(orient="records")
        expl = f"Found {len(viol)} violating rows. Violating rows: {preview}."

    return truth, expl

def stmt_11(df: pd.DataFrame):
    """11. There exists at least one player who is a center and has an average of more than 10 rebounds per game."""

    needed = ["position", "rebounds_per_game"]
    missing = set(needed) - set(df.columns)
    if missing:
        return False, f"Missing required columns: {missing}"

    local = df.dropna(subset=needed).copy()
    local["position"] = local["position"].astype(str).str.strip().str.lower()
    local["rebounds_per_game"] = pd.to_numeric(local["rebounds_per_game"], errors="coerce")
    local = local.dropna(subset=["rebounds_per_game"])

    truth = (local["position"].isin(["center"]) & (local["rebounds_per_game"] > 10.0)).any()

    if truth:
        expl = f"No violations found. Checked {len(local)} rows."
    else:
        preview = local[["position", "rebounds_per_game"]].to_dict(orient="records")
        expl = f"Found {len(local)} violating rows. Violating rows: {preview}."

    return truth, expl

def stmt_12(df: pd.DataFrame):
    """12. For all players, if they are a center, then their age is 23, 28, 31, or 32."""

    needed = ["position", "age"]
    missing = set(needed) - set(df.columns)
    if missing:
        return False, f"Missing required columns: {missing}"

    local = df.dropna(subset=needed).copy()
    local["position"] = local["position"].astype(str).str.strip().str.lower()
    local["age"] = pd.to_numeric(local["age"], errors="coerce")
    local = local.dropna(subset=["age"])

    antecedent = local["position"].isin(["center"])
    consequent = local["age"].isin([23, 28, 31, 32])

    viol = local[antecedent & ~(consequent)]

    truth = bool(viol.empty)

    if truth:
        expl = f"No violations found. Checked {len(local)} rows."
    else:
        preview = viol[["position", "age"]].to_dict(orient="records")
        expl = f"Found {len(viol)} violating rows. Violating rows: {preview}."

    return truth, expl

def stmt_13(df: pd.DataFrame):
    """13. Most players have an average of more than 15 points per game."""

    needed = ["points_per_game"]
    missing = set(needed) - set(df.columns)
    if missing:
        return False, f"Missing required columns: {missing}"

    local = df.dropna(subset=needed).copy()
    local["points_per_game"] = pd.to_numeric(local["points_per_game"], errors="coerce")
    local = local.dropna(subset=["points_per_game"])

    truth = local["points_per_game"] > 15.0).all()

    if truth:
        expl = f"No violations found. Checked {len(local)} rows."
    else:
        preview = local[["points_per_game"]].to_dict(orient="records")
        expl = f"Found {len(local)} violating rows. Violating rows: {preview}."

    return truth, expl

def stmt_14(df: pd.DataFrame):
    """14. No player has an average of more than 25 points per game."""

    needed = ["points_per_game"]
    missing = set(needed) - set(df.columns)
    if missing:
        return False, f"Missing required columns: {missing}"

    local = df.dropna(subset=needed).copy()
    local["points_per_game"] = pd.to_numeric(local["points_per_game"], errors="coerce")
    local = local.dropna(subset=["points_per_game"])

    truth = local["points_per_game"] <= 25.0).all()

    if truth:
        expl = f"No violations found. Checked {len(local)} rows."
    else:
        preview = local[["points_per_game"]].to_dict(orient="records")
        expl = f"Found {len(local)} violating rows. Violating rows: {preview}."

    return truth, expl

def stmt_15(df: pd.DataFrame):
    """15. If a player is a forward, then their age is 21, 24, 27, or 31."""

    needed = ["position", "age"]
    missing = set(needed) - set(df.columns)
    if missing:
        return False, f"Missing required columns: {missing}"

    local = df.dropna(subset=needed).copy()
    local["position"] = local["position"].astype(str).str.strip().str.lower()
    local["age"] = pd.to_numeric(local["age"], errors="coerce")
    local = local.dropna(subset=["age"])

    antecedent = local["position"].isin(["forward"])
    consequent = local["age"].isin([21, 24, 27, 31])

    viol = local[antecedent & ~(consequent)]

    truth = bool(viol.empty)

    if truth:
        expl = f"No violations found. Checked {len(local)} rows."
    else:
        preview = viol[["position", "age"]].to_dict(orient="records")
        expl = f"Found {len(viol)} violating rows. Violating rows: {preview}."

    return truth, expl

def stmt_16(df: pd.DataFrame):
    """16. There exists at least one player who is a guard and has an average of more than 20 points per game."""

    needed = ["position", "points_per_game"]
    missing = set(needed) - set(df.columns)
    if missing:
        return False, f"Missing required columns: {missing}"

    local = df.dropna(subset=needed).copy()
    local["position"] = local["position"].astype(str).str.strip().str.lower()
    local["points_per_game"] = pd.to_numeric(local["points_per_game"], errors="coerce")
    local = local.dropna(subset=["points_per_game"])

    truth = (local["position"].isin(["guard"]) & (local["points_per_game"] > 20.0)).any()

    if truth:
        expl = f"No violations found. Checked {len(local)} rows."
    else:
        preview = local[["position", "points_per_game"]].to_dict(orient="records")
        expl = f"Found {len(local)} violating rows. Violating rows: {preview}."

    return truth, expl

def stmt_17(df: pd.DataFrame):
    """17. For all players, if their age is 31, then they are either a center or a forward."""

    needed = ["age", "position"]
    missing = set(needed) - set(df.columns)
    if missing:
        return False, f"Missing required columns: {missing}"

    local = df.dropna(subset=needed).copy()
    local["age"] = pd.to_numeric(local["age"], errors="coerce")
    local["position"] = local["position"].astype(str).str.strip().str.lower()
    local = local.dropna(subset=["age", "position"])

    antecedent = local["age"] == 31
    consequent = local["position"].isin(["center", "forward"])

    viol = local[antecedent & ~(consequent)]

    truth = bool(viol.empty)

    if truth:
        expl = f"No violations found. Checked {len(local)} rows."
    else:
        preview = viol[["age", "position"]].to_dict(orient="records")
        expl = f"Found {len(viol)} violating rows. Violating rows: {preview}."

    return truth, expl

def stmt_18(df: pd.DataFrame):
    """18. Most players have played more than 60 minutes per game."""

    needed = ["minutes_per_game"]
    missing = set(needed) - set(df.columns)
    if missing:
        return False, f"Missing required columns: {missing}"

    local = df.dropna(subset=needed).copy()
    local["minutes_per_game"] = pd.to_numeric(local["minutes_per_game"], errors="coerce")
    local = local.dropna(subset=["minutes_per_game"])

    truth = local["minutes_per_game"] > 60.0).all()

    if truth:
        expl = f"No violations found. Checked {len(local)} rows."
    else:
        preview = local[["minutes_per_game"]].to_dict(orient="records")
        expl = f"Found {len(local)} violating rows. Violating rows: {preview}."

    return truth, expl

def stmt_19(df: pd.DataFrame):
    """19. No player has played less than 60 minutes per game."""

    needed = ["minutes_per_game"]
    missing = set(needed) - set(df.columns)
    if missing:
        return False, f"Missing required columns: {missing}"

    local = df.dropna(subset=needed).copy()
    local["minutes_per_game"] = pd.to_numeric(local["minutes_per_game"], errors="coerce")
    local = local.dropna(subset=["minutes_per_game"])

    truth = local["minutes_per_game"] >= 60.0).all()

    if truth:
        expl = f"No violations found. Checked {len(local)} rows."
    else:
        preview = local[["minutes_per_game"]].to_dict(orient="records")
        expl = f"Found {len(local)} violating rows. Violating rows: {preview}."

    return truth, expl

def stmt_20(df: pd.DataFrame):
    """20. If a player is a center, then their age is 23, 28, 31, or 32."""

    needed = ["position", "age"]
    missing = set(needed) - set(df.columns)
    if missing:
        return False, f"Missing required columns: {missing}"

    local = df.dropna(subset=needed).copy()
    local["position"] = local["position"].astype(str).str.strip().str.lower()
    local["age"] = pd.to_numeric(local["age"], errors="coerce")
    local = local.dropna(subset=["age"])

    antecedent = local["position"].isin(["center"])
    consequent = local["age"].isin([23, 28, 31, 32])

    viol = local[antecedent & ~(consequent)]

    truth = bool(viol.empty)

    if truth:
        expl = f"No violations found. Checked {len(local)} rows."
    else:
        preview = viol[["position", "age"]].to_dict(orient="records")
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
    main("/content/drive/MyDrive/RA2026/July_Final_Setup_Results/GPT-3-Tables/table_56.csv")