import pandas as pd

def print_result(statement_no: int, description: str, truth: bool, explanation: str):
    status = "TRUE" if truth else "FALSE"
    print(f"\nStatement {statement_no}: {status}")
    print(f"  - {description}")
    print(f"  - Explanation: {explanation}")

def stmt_1(df: pd.DataFrame):
    """1. All players in the table have played at least 62 games."""
    needed = ["games_played"]
    missing = set(needed) - set(df.columns)
    if missing:
        return False, f"Missing required columns: {missing}"

    local = df.dropna(subset=needed).copy()
    local["games_played"] = pd.to_numeric(local["games_played"], errors="coerce")
    local = local.dropna(subset=["games_played"])

    mask = local["games_played"] >= 62
    truth = bool(mask.all())

    if truth:
        expl = f"No violations found. Checked {len(local)} rows."
    else:
        preview = local[~mask][needed].to_dict(orient="records")
        expl = f"Found {len(local[~mask])} violating rows. Violating rows: {preview}."

    return truth, expl

def stmt_2(df: pd.DataFrame):
    """2. There exists at least one center who has played more than 75 games."""
    needed = ["position", "games_played"]
    missing = set(needed) - set(df.columns)
    if missing:
        return False, f"Missing required columns: {missing}"

    local = df.dropna(subset=needed).copy()
    local["games_played"] = pd.to_numeric(local["games_played"], errors="coerce")
    local = local.dropna(subset=["games_played"])

    mask = (local["position"].astype(str).str.strip().eq("center")) & (local["games_played"] > 75)
    truth = bool(mask.any())

    if truth:
        expl = f"Found at least one center who has played more than 75 games."
    else:
        expl = f"No center has played more than 75 games."

    return truth, expl

def stmt_3(df: pd.DataFrame):
    """3. Most players in the table have an average of more than 20 points per game."""
    needed = ["points_per_game"]
    missing = set(needed) - set(df.columns)
    if missing:
        return False, f"Missing required columns: {missing}"

    local = df.dropna(subset=needed).copy()
    local["points_per_game"] = pd.to_numeric(local["points_per_game"], errors="coerce")
    local = local.dropna(subset=["points_per_game"])

    mask = local["points_per_game"] > 20
    truth = bool(mask.mean() > 0.5)

    if truth:
        expl = f"Most players have an average of more than 20 points per game."
    else:
        expl = f"Most players do not have an average of more than 20 points per game."

    return truth, expl

def stmt_4(df: pd.DataFrame):
    """4. If a player is a center, then they have played more than 30 minutes per game."""
    needed = ["position", "minutes_per_game"]
    missing = set(needed) - set(df.columns)
    if missing:
        return False, f"Missing required columns: {missing}"

    local = df.dropna(subset=needed).copy()
    local["minutes_per_game"] = pd.to_numeric(local["minutes_per_game"], errors="coerce")
    local = local.dropna(subset=["minutes_per_game"])

    antecedent = local["position"].astype(str).str.strip().eq("center")
    consequent = local["minutes_per_game"] > 30

    viol = local[antecedent & ~(consequent)]

    truth = bool(viol.empty)

    if truth:
        expl = f"No violations found. Checked {len(local[antecedent])} applicable rows."
    else:
        preview = viol[needed].to_dict(orient="records")
        expl = f"Found {len(viol)} violating rows. Violating rows: {preview}."

    return truth, expl

def stmt_5(df: pd.DataFrame):
    """5. No player in the table has played less than 24 minutes per game."""
    needed = ["minutes_per_game"]
    missing = set(needed) - set(df.columns)
    if missing:
        return False, f"Missing required columns: {missing}"

    local = df.dropna(subset=needed).copy()
    local["minutes_per_game"] = pd.to_numeric(local["minutes_per_game"], errors="coerce")
    local = local.dropna(subset=["minutes_per_game"])

    mask = local["minutes_per_game"] < 24
    truth = bool(mask.empty)

    if truth:
        expl = f"No player has played less than 24 minutes per game."
    else:
        preview = local[mask][needed].to_dict(orient="records")
        expl = f"Found {len(local[mask])} violating rows. Violating rows: {preview}."

    return truth, expl

def stmt_6(df: pd.DataFrame):
    """6. All players who are 30 years old or more have an average of more than 15 points per game."""
    needed = ["age", "points_per_game"]
    missing = set(needed) - set(df.columns)
    if missing:
        return False, f"Missing required columns: {missing}"

    local = df.dropna(subset=needed).copy()
    local["age"] = pd.to_numeric(local["age"], errors="coerce")
    local["points_per_game"] = pd.to_numeric(local["points_per_game"], errors="coerce")
    local = local.dropna(subset=["age", "points_per_game"])

    antecedent = local["age"] >= 30
    consequent = local["points_per_game"] > 15

    viol = local[antecedent & ~(consequent)]

    truth = bool(viol.empty)

    if truth:
        expl = f"No violations found. Checked {len(local[antecedent])} applicable rows."
    else:
        preview = viol[needed].to_dict(orient="records")
        expl = f"Found {len(viol)} violating rows. Violating rows: {preview}."

    return truth, expl

def stmt_7(df: pd.DataFrame):
    """7. There exists at least one guard who has an average of more than 20 assists per game."""
    needed = ["position", "assists_per_game"]
    missing = set(needed) - set(df.columns)
    if missing:
        return False, f"Missing required columns: {missing}"

    local = df.dropna(subset=needed).copy()
    local["assists_per_game"] = pd.to_numeric(local["assists_per_game"], errors="coerce")
    local = local.dropna(subset=["assists_per_game"])

    mask = (local["position"].astype(str).str.strip().eq("guard")) & (local["assists_per_game"] > 20)
    truth = bool(mask.any())

    if truth:
        expl = f"Found at least one guard who has an average of more than 20 assists per game."
    else:
        expl = f"No guard has an average of more than 20 assists per game."

    return truth, expl

def stmt_8(df: pd.DataFrame):
    """8. Most players in the table have an average of more than 4 rebounds per game."""
    needed = ["rebounds_per_game"]
    missing = set(needed) - set(df.columns)
    if missing:
        return False, f"Missing required columns: {missing}"

    local = df.dropna(subset=needed).copy()
    local["rebounds_per_game"] = pd.to_numeric(local["rebounds_per_game"], errors="coerce")
    local = local.dropna(subset=["rebounds_per_game"])

    mask = local["rebounds_per_game"] > 4
    truth = bool(mask.mean() > 0.5)

    if truth:
        expl = f"Most players have an average of more than 4 rebounds per game."
    else:
        expl = f"Most players do not have an average of more than 4 rebounds per game."

    return truth, expl

def stmt_9(df: pd.DataFrame):
    """9. If a player is a forward, then they have an average of more than 2 assists per game."""
    needed = ["position", "assists_per_game"]
    missing = set(needed) - set(df.columns)
    if missing:
        return False, f"Missing required columns: {missing}"

    local = df.dropna(subset=needed).copy()
    local["assists_per_game"] = pd.to_numeric(local["assists_per_game"], errors="coerce")
    local = local.dropna(subset=["assists_per_game"])

    antecedent = local["position"].astype(str).str.strip().eq("forward")
    consequent = local["assists_per_game"] > 2

    viol = local[antecedent & ~(consequent)]

    truth = bool(viol.empty)

    if truth:
        expl = f"No violations found. Checked {len(local[antecedent])} applicable rows."
    else:
        preview = viol[needed].to_dict(orient="records")
        expl = f"Found {len(viol)} violating rows. Violating rows: {preview}."

    return truth, expl

def stmt_10(df: pd.DataFrame):
    """10. All players who have played more than 70 games have an average of more than 10 rebounds per game."""
    needed = ["games_played", "rebounds_per_game"]
    missing = set(needed) - set(df.columns)
    if missing:
        return False, f"Missing required columns: {missing}"

    local = df.dropna(subset=needed).copy()
    local["games_played"] = pd.to_numeric(local["games_played"], errors="coerce")
    local["rebounds_per_game"] = pd.to_numeric(local["rebounds_per_game"], errors="coerce")
    local = local.dropna(subset=["games_played", "rebounds_per_game"])

    antecedent = local["games_played"] > 70
    consequent = local["rebounds_per_game"] > 10

    viol = local[antecedent & ~(consequent)]

    truth = bool(viol.empty)

    if truth:
        expl = f"No violations found. Checked {len(local[antecedent])} applicable rows."
    else:
        preview = viol[needed].to_dict(orient="records")
        expl = f"Found {len(viol)} violating rows. Violating rows: {preview}."

    return truth, expl

def stmt_11(df: pd.DataFrame):
    """11. There exists at least one player who has an average of more than 25 points per game."""
    needed = ["points_per_game"]
    missing = set(needed) - set(df.columns)
    if missing:
        return False, f"Missing required columns: {missing}"

    local = df.dropna(subset=needed).copy()
    local["points_per_game"] = pd.to_numeric(local["points_per_game"], errors="coerce")
    local = local.dropna(subset=["points_per_game"])

    mask = local["points_per_game"] > 25
    truth = bool(mask.any())

    if truth:
        expl = f"Found at least one player who has an average of more than 25 points per game."
    else:
        expl = f"No player has an average of more than 25 points per game."

    return truth, expl

def stmt_12(df: pd.DataFrame):
    """12. No player in the table has an average of more than 12 assists per game."""
    needed = ["assists_per_game"]
    missing = set(needed) - set(df.columns)
    if missing:
        return False, f"Missing required columns: {missing}"

    local = df.dropna(subset=needed).copy()
    local["assists_per_game"] = pd.to_numeric(local["assists_per_game"], errors="coerce")
    local = local.dropna(subset=["assists_per_game"])

    mask = local["assists_per_game"] > 12
    truth = bool(mask.empty)

    if truth:
        expl = f"No player has an average of more than 12 assists per game."
    else:
        preview = local[mask][needed].to_dict(orient="records")
        expl = f"Found {len(local[mask])} violating rows. Violating rows: {preview}."

    return truth, expl

def stmt_13(df: pd.DataFrame):
    """13. All players who are 25 years old or less have an average of more than 10 points per game."""
    needed = ["age", "points_per_game"]
    missing = set(needed) - set(df.columns)
    if missing:
        return False, f"Missing required columns: {missing}"

    local = df.dropna(subset=needed).copy()
    local["age"] = pd.to_numeric(local["age"], errors="coerce")
    local["points_per_game"] = pd.to_numeric(local["points_per_game"], errors="coerce")
    local = local.dropna(subset=["age", "points_per_game"])

    antecedent = local["age"] <= 25
    consequent = local["points_per_game"] > 10

    viol = local[antecedent & ~(consequent)]

    truth = bool(viol.empty)

    if truth:
        expl = f"No violations found. Checked {len(local[antecedent])} applicable rows."
    else:
        preview = viol[needed].to_dict(orient="records")
        expl = f"Found {len(viol)} violating rows. Violating rows: {preview}."

    return truth, expl

def stmt_14(df: pd.DataFrame):
    """14. Most players in the table have an average of more than 20 minutes per game."""
    needed = ["minutes_per_game"]
    missing = set(needed) - set(df.columns)
    if missing:
        return False, f"Missing required columns: {missing}"

    local = df.dropna(subset=needed).copy()
    local["minutes_per_game"] = pd.to_numeric(local["minutes_per_game"], errors="coerce")
    local = local.dropna(subset=["minutes_per_game"])

    mask = local["minutes_per_game"] > 20
    truth = bool(mask.mean() > 0.5)

    if truth:
        expl = f"Most players have an average of more than 20 minutes per game."
    else:
        expl = f"Most players do not have an average of more than 20 minutes per game."

    return truth, expl

def stmt_15(df: pd.DataFrame):
    """15. If a player is a center, then they have an average of more than 3 rebounds per game."""
    needed = ["position", "rebounds_per_game"]
    missing = set(needed) - set(df.columns)
    if missing:
        return False, f"Missing required columns: {missing}"

    local = df.dropna(subset=needed).copy()
    local["rebounds_per_game"] = pd.to_numeric(local["rebounds_per_game"], errors="coerce")
    local = local.dropna(subset=["rebounds_per_game"])

    antecedent = local["position"].astype(str).str.strip().eq("center")
    consequent = local["rebounds_per_game"] > 3

    viol = local[antecedent & ~(consequent)]

    truth = bool(viol.empty)

    if truth:
        expl = f"No violations found. Checked {len(local[antecedent])} applicable rows."
    else:
        preview = viol[needed].to_dict(orient="records")
        expl = f"Found {len(viol)} violating rows. Violating rows: {preview}."

    return truth, expl

def stmt_16(df: pd.DataFrame):
    """16. There exists at least one player who has played more than 75 games and has an average of more than 20 points per game."""
    needed = ["games_played", "points_per_game"]
    missing = set(needed) - set(df.columns)
    if missing:
        return False, f"Missing required columns: {missing}"

    local = df.dropna(subset=needed).copy()
    local["games_played"] = pd.to_numeric(local["games_played"], errors="coerce")
    local["points_per_game"] = pd.to_numeric(local["points_per_game"], errors="coerce")
    local = local.dropna(subset=["games_played", "points_per_game"])

    mask = (local["games_played"] > 75) & (local["points_per_game"] > 20)
    truth = bool(mask.any())

    if truth:
        expl = f"Found at least one player who has played more than 75 games and has an average of more than 20 points per game."
    else:
        expl = f"No player has played more than 75 games and has an average of more than 20 points per game."

    return truth, expl

def stmt_17(df: pd.DataFrame):
    """17. All players who have an average of more than 20 points per game have played more than 60 games."""
    needed = ["games_played", "points_per_game"]
    missing = set(needed) - set(df.columns)
    if missing:
        return False, f"Missing required columns: {missing}"

    local = df.dropna(subset=needed).copy()
    local["games_played"] = pd.to_numeric(local["games_played"], errors="coerce")
    local["points_per_game"] = pd.to_numeric(local["points_per_game"], errors="coerce")
    local = local.dropna(subset=["games_played", "points_per_game"])

    antecedent = local["points_per_game"] > 20
    consequent = local["games_played"] > 60

    viol = local[antecedent & ~(consequent)]

    truth = bool(viol.empty)

    if truth:
        expl = f"No violations found. Checked {len(local[antecedent])} applicable rows."
    else:
        preview = viol[needed].to_dict(orient="records")
        expl = f"Found {len(viol)} violating rows. Violating rows: {preview}."

    return truth, expl

def stmt_18(df: pd.DataFrame):
    """18. No player in the table has an average of less than 10 points per game."""
    needed = ["points_per_game"]
    missing = set(needed) - set(df.columns)
    if missing:
        return False, f"Missing required columns: {missing}"

    local = df.dropna(subset=needed).copy()
    local["points_per_game"] = pd.to_numeric(local["points_per_game"], errors="coerce")
    local = local.dropna(subset=["points_per_game"])

    mask = local["points_per_game"] < 10
    truth = bool(mask.empty)

    if truth:
        expl = f"No player has an average of less than 10 points per game."
    else:
        preview = local[mask][needed].to_dict(orient="records")
        expl = f"Found {len(local[mask])} violating rows. Violating rows: {preview}."

    return truth, expl

def stmt_19(df: pd.DataFrame):
    """19. Most players in the table have an average of more than 2 assists per game."""
    needed = ["assists_per_game"]
    missing = set(needed) - set(df.columns)
    if missing:
        return False, f"Missing required columns: {missing}"

    local = df.dropna(subset=needed).copy()
    local["assists_per_game"] = pd.to_numeric(local["assists_per_game"], errors="coerce")
    local = local.dropna(subset=["assists_per_game"])

    mask = local["assists_per_game"] > 2
    truth = bool(mask.mean() > 0.5)

    if truth:
        expl = f"Most players have an average of more than 2 assists per game."
    else:
        expl = f"Most players do not have an average of more than 2 assists per game."

    return truth, expl

def stmt_20(df: pd.DataFrame):
    """20. If a player is a guard, then they have an average of more than 20 points per game."""
    needed = ["position", "points_per_game"]
    missing = set(needed) - set(df.columns)
    if missing:
        return False, f"Missing required columns: {missing}"

    local = df.dropna(subset=needed).copy()
    local["points_per_game"] = pd.to_numeric(local["points_per_game"], errors="coerce")
    local = local.dropna(subset=["points_per_game"])

    antecedent = local["position"].astype(str).str.strip().eq("guard")
    consequent = local["points_per_game"] > 20

    viol = local[antecedent & ~(consequent)]

    truth = bool(viol.empty)

    if truth:
        expl = f"No violations found. Checked {len(local[antecedent])} applicable rows."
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
    main("./GPT-3-Tables/table_26.csv")