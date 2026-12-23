import pandas as pd

def print_result(statement_no: int, description: str, truth: bool, explanation: str):
    status = "TRUE" if truth else "FALSE"
    print(f"\nStatement {statement_no}: {status}")
    print(f"  - {description}")
    print(f"  - Explanation: {explanation}")

def stmt_1(df: pd.DataFrame):
    """1. All players in the table have played at least 59 games."""
    needed = ["games_played"]
    missing = set(needed) - set(df.columns)
    if missing:
        return False, f"Missing required columns: {missing}"

    local = df.dropna(subset=needed).copy()
    local["games_played"] = pd.to_numeric(local["games_played"], errors="coerce")
    local = local.dropna(subset=["games_played"])

    truth = bool((local["games_played"] >= 59).all())

    if truth:
        expl = f"No violations found. Checked {len(local)} rows."
    else:
        preview = local[needed].to_dict(orient="records")
        expl = f"Found {len(local[local['games_played'] < 59])} violating rows. Violating rows: {preview}."

    return truth, expl

def stmt_2(df: pd.DataFrame):
    """2. There exists at least one center who has played 67 games."""
    needed = ["position", "games_played"]
    missing = set(needed) - set(df.columns)
    if missing:
        return False, f"Missing required columns: {missing}"

    local = df.dropna(subset=needed).copy()
    local["games_played"] = pd.to_numeric(local["games_played"], errors="coerce")
    local = local.dropna(subset=["games_played"])

    centers = local[local["position"].astype(str).str.strip().eq("center")]
    truth = bool((centers["games_played"] == 67).any())

    if truth:
        expl = f"Found at least one center who has played 67 games."
    else:
        expl = f"No center has played 67 games."

    return truth, expl

def stmt_3(df: pd.DataFrame):
    """3. Most players in the table have an average of more than 25 minutes per game."""
    needed = ["minutes_per_game"]
    missing = set(needed) - set(df.columns)
    if missing:
        return False, f"Missing required columns: {missing}"

    local = df.dropna(subset=needed).copy()
    local["minutes_per_game"] = pd.to_numeric(local["minutes_per_game"], errors="coerce")
    local = local.dropna(subset=["minutes_per_game"])

    truth = bool((local["minutes_per_game"] > 25).mean() > 0.5)

    if truth:
        expl = f"Most players have an average of more than 25 minutes per game."
    else:
        expl = f"Most players do not have an average of more than 25 minutes per game."

    return truth, expl

def stmt_4(df: pd.DataFrame):
    """4. If a player is a forward, then their points per game are greater than 14."""
    needed = ["position", "points_per_game"]
    missing = set(needed) - set(df.columns)
    if missing:
        return False, f"Missing required columns: {missing}"

    local = df.dropna(subset=needed).copy()
    local["points_per_game"] = pd.to_numeric(local["points_per_game"], errors="coerce")
    local = local.dropna(subset=["points_per_game"])

    antecedent = local["position"].astype(str).str.strip().eq("forward")
    consequent = local["points_per_game"] > 14

    viol = local[antecedent & ~(consequent)]

    truth = bool(viol.empty)

    if truth:
        expl = f"No violations found. Checked {len(local[antecedent])} applicable rows."
    else:
        preview = viol[needed].to_dict(orient="records")
        expl = f"Found {len(viol)} violating rows. Violating rows: {preview}."

    return truth, expl

def stmt_5(df: pd.DataFrame):
    """5. No player has played more than 78 games and averaged less than 24 minutes per game."""
    needed = ["games_played", "minutes_per_game"]
    missing = set(needed) - set(df.columns)
    if missing:
        return False, f"Missing required columns: {missing}"

    local = df.dropna(subset=needed).copy()
    local["games_played"] = pd.to_numeric(local["games_played"], errors="coerce")
    local["minutes_per_game"] = pd.to_numeric(local["minutes_per_game"], errors="coerce")
    local = local.dropna(subset=["games_played", "minutes_per_game"])

    viol = local[(local["games_played"] > 78) & (local["minutes_per_game"] < 24)]

    truth = bool(viol.empty)

    if truth:
        expl = f"No violations found. Checked {len(local)} rows."
    else:
        preview = viol[needed].to_dict(orient="records")
        expl = f"Found {len(viol)} violating rows. Violating rows: {preview}."

    return truth, expl

def stmt_6(df: pd.DataFrame):
    """6. All players who have averaged more than 30 minutes per game have scored more than 16 points per game."""
    needed = ["minutes_per_game", "points_per_game"]
    missing = set(needed) - set(df.columns)
    if missing:
        return False, f"Missing required columns: {missing}"

    local = df.dropna(subset=needed).copy()
    local["minutes_per_game"] = pd.to_numeric(local["minutes_per_game"], errors="coerce")
    local["points_per_game"] = pd.to_numeric(local["points_per_game"], errors="coerce")
    local = local.dropna(subset=["minutes_per_game", "points_per_game"])

    antecedent = local["minutes_per_game"] > 30
    consequent = local["points_per_game"] > 16

    viol = local[antecedent & ~(consequent)]

    truth = bool(viol.empty)

    if truth:
        expl = f"No violations found. Checked {len(local[antecedent])} applicable rows."
    else:
        preview = viol[needed].to_dict(orient="records")
        expl = f"Found {len(viol)} violating rows. Violating rows: {preview}."

    return truth, expl

def stmt_7(df: pd.DataFrame):
    """7. There exists at least one guard who has averaged more than 30 minutes per game."""
    needed = ["position", "minutes_per_game"]
    missing = set(needed) - set(df.columns)
    if missing:
        return False, f"Missing required columns: {missing}"

    local = df.dropna(subset=needed).copy()
    local["minutes_per_game"] = pd.to_numeric(local["minutes_per_game"], errors="coerce")
    local = local.dropna(subset=["minutes_per_game"])

    guards = local[local["position"].astype(str).str.strip().eq("guard")]
    truth = bool((guards["minutes_per_game"] > 30).any())

    if truth:
        expl = f"Found at least one guard who has averaged more than 30 minutes per game."
    else:
        expl = f"No guard has averaged more than 30 minutes per game."

    return truth, expl

def stmt_8(df: pd.DataFrame):
    """8. Most centers in the table have an average of more than 6 rebounds per game."""
    needed = ["position", "rebounds_per_game"]
    missing = set(needed) - set(df.columns)
    if missing:
        return False, f"Missing required columns: {missing}"

    local = df.dropna(subset=needed).copy()
    local["rebounds_per_game"] = pd.to_numeric(local["rebounds_per_game"], errors="coerce")
    local = local.dropna(subset=["rebounds_per_game"])

    centers = local[local["position"].astype(str).str.strip().eq("center")]
    truth = bool((centers["rebounds_per_game"] > 6).mean() > 0.5)

    if truth:
        expl = f"Most centers have an average of more than 6 rebounds per game."
    else:
        expl = f"Most centers do not have an average of more than 6 rebounds per game."

    return truth, expl

def stmt_9(df: pd.DataFrame):
    """9. If a player is a center, then their assists per game are less than 8."""
    needed = ["position", "assists_per_game"]
    missing = set(needed) - set(df.columns)
    if missing:
        return False, f"Missing required columns: {missing}"

    local = df.dropna(subset=needed).copy()
    local["assists_per_game"] = pd.to_numeric(local["assists_per_game"], errors="coerce")
    local = local.dropna(subset=["assists_per_game"])

    antecedent = local["position"].astype(str).str.strip().eq("center")
    consequent = local["assists_per_game"] < 8

    viol = local[antecedent & ~(consequent)]

    truth = bool(viol.empty)

    if truth:
        expl = f"No violations found. Checked {len(local[antecedent])} applicable rows."
    else:
        preview = viol[needed].to_dict(orient="records")
        expl = f"Found {len(viol)} violating rows. Violating rows: {preview}."

    return truth, expl

def stmt_10(df: pd.DataFrame):
    """10. All players who have averaged more than 7 assists per game have scored more than 14 points per game."""
    needed = ["assists_per_game", "points_per_game"]
    missing = set(needed) - set(df.columns)
    if missing:
        return False, f"Missing required columns: {missing}"

    local = df.dropna(subset=needed).copy()
    local["assists_per_game"] = pd.to_numeric(local["assists_per_game"], errors="coerce")
    local["points_per_game"] = pd.to_numeric(local["points_per_game"], errors="coerce")
    local = local.dropna(subset=["assists_per_game", "points_per_game"])

    antecedent = local["assists_per_game"] > 7
    consequent = local["points_per_game"] > 14

    viol = local[antecedent & ~(consequent)]

    truth = bool(viol.empty)

    if truth:
        expl = f"No violations found. Checked {len(local[antecedent])} applicable rows."
    else:
        preview = viol[needed].to_dict(orient="records")
        expl = f"Found {len(viol)} violating rows. Violating rows: {preview}."

    return truth, expl

def stmt_11(df: pd.DataFrame):
    """11. There exists at least one player who has averaged more than 9 rebounds per game."""
    needed = ["rebounds_per_game"]
    missing = set(needed) - set(df.columns)
    if missing:
        return False, f"Missing required columns: {missing}"

    local = df.dropna(subset=needed).copy()
    local["rebounds_per_game"] = pd.to_numeric(local["rebounds_per_game"], errors="coerce")
    local = local.dropna(subset=["rebounds_per_game"])

    truth = bool((local["rebounds_per_game"] > 9).any())

    if truth:
        expl = f"Found at least one player who has averaged more than 9 rebounds per game."
    else:
        expl = f"No player has averaged more than 9 rebounds per game."

    return truth, expl

def stmt_12(df: pd.DataFrame):
    """12. No player has averaged more than 25 points per game and played less than 60 games."""
    needed = ["points_per_game", "games_played"]
    missing = set(needed) - set(df.columns)
    if missing:
        return False, f"Missing required columns: {missing}"

    local = df.dropna(subset=needed).copy()
    local["points_per_game"] = pd.to_numeric(local["points_per_game"], errors="coerce")
    local["games_played"] = pd.to_numeric(local["games_played"], errors="coerce")
    local = local.dropna(subset=["points_per_game", "games_played"])

    viol = local[(local["points_per_game"] > 25) & (local["games_played"] < 60)]

    truth = bool(viol.empty)

    if truth:
        expl = f"No violations found. Checked {len(local)} rows."
    else:
        preview = viol[needed].to_dict(orient="records")
        expl = f"Found {len(viol)} violating rows. Violating rows: {preview}."

    return truth, expl

def stmt_13(df: pd.DataFrame):
    """13. All players who have averaged more than 6 rebounds per game have played at least 59 games."""
    needed = ["rebounds_per_game", "games_played"]
    missing = set(needed) - set(df.columns)
    if missing:
        return False, f"Missing required columns: {missing}"

    local = df.dropna(subset=needed).copy()
    local["rebounds_per_game"] = pd.to_numeric(local["rebounds_per_game"], errors="coerce")
    local["games_played"] = pd.to_numeric(local["games_played"], errors="coerce")
    local = local.dropna(subset=["rebounds_per_game", "games_played"])

    antecedent = local["rebounds_per_game"] > 6
    consequent = local["games_played"] >= 59

    viol = local[antecedent & ~(consequent)]

    truth = bool(viol.empty)

    if truth:
        expl = f"No violations found. Checked {len(local[antecedent])} applicable rows."
    else:
        preview = viol[needed].to_dict(orient="records")
        expl = f"Found {len(viol)} violating rows. Violating rows: {preview}."

    return truth, expl

def stmt_14(df: pd.DataFrame):
    """14. Most players in the table have an average of more than 4 assists per game."""
    needed = ["assists_per_game"]
    missing = set(needed) - set(df.columns)
    if missing:
        return False, f"Missing required columns: {missing}"

    local = df.dropna(subset=needed).copy()
    local["assists_per_game"] = pd.to_numeric(local["assists_per_game"], errors="coerce")
    local = local.dropna(subset=["assists_per_game"])

    truth = bool((local["assists_per_game"] > 4).mean() > 0.5)

    if truth:
        expl = f"Most players have an average of more than 4 assists per game."
    else:
        expl = f"Most players do not have an average of more than 4 assists per game."

    return truth, expl

def stmt_15(df: pd.DataFrame):
    """15. If a player is a forward, then their rebounds per game are greater than 3."""
    needed = ["position", "rebounds_per_game"]
    missing = set(needed) - set(df.columns)
    if missing:
        return False, f"Missing required columns: {missing}"

    local = df.dropna(subset=needed).copy()
    local["rebounds_per_game"] = pd.to_numeric(local["rebounds_per_game"], errors="coerce")
    local = local.dropna(subset=["rebounds_per_game"])

    antecedent = local["position"].astype(str).str.strip().eq("forward")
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
    """16. There exists at least one player who has averaged more than 7 points per game and played more than 75 games."""
    needed = ["points_per_game", "games_played"]
    missing = set(needed) - set(df.columns)
    if missing:
        return False, f"Missing required columns: {missing}"

    local = df.dropna(subset=needed).copy()
    local["points_per_game"] = pd.to_numeric(local["points_per_game"], errors="coerce")
    local["games_played"] = pd.to_numeric(local["games_played"], errors="coerce")
    local = local.dropna(subset=["points_per_game", "games_played"])

    truth = bool(((local["points_per_game"] > 7) & (local["games_played"] > 75)).any())

    if truth:
        expl = f"Found at least one player who has averaged more than 7 points per game and played more than 75 games."
    else:
        expl = f"No player has averaged more than 7 points per game and played more than 75 games."

    return truth, expl

def stmt_17(df: pd.DataFrame):
    """17. All players who have averaged more than 18 points per game have played at least 60 games."""
    needed = ["points_per_game", "games_played"]
    missing = set(needed) - set(df.columns)
    if missing:
        return False, f"Missing required columns: {missing}"

    local = df.dropna(subset=needed).copy()
    local["points_per_game"] = pd.to_numeric(local["points_per_game"], errors="coerce")
    local["games_played"] = pd.to_numeric(local["games_played"], errors="coerce")
    local = local.dropna(subset=["points_per_game", "games_played"])

    antecedent = local["points_per_game"] > 18
    consequent = local["games_played"] >= 60

    viol = local[antecedent & ~(consequent)]

    truth = bool(viol.empty)

    if truth:
        expl = f"No violations found. Checked {len(local[antecedent])} applicable rows."
    else:
        preview = viol[needed].to_dict(orient="records")
        expl = f"Found {len(viol)} violating rows. Violating rows: {preview}."

    return truth, expl

def stmt_18(df: pd.DataFrame):
    """18. No player has averaged more than 8 rebounds per game and played less than 62 games."""
    needed = ["rebounds_per_game", "games_played"]
    missing = set(needed) - set(df.columns)
    if missing:
        return False, f"Missing required columns: {missing}"

    local = df.dropna(subset=needed).copy()
    local["rebounds_per_game"] = pd.to_numeric(local["rebounds_per_game"], errors="coerce")
    local["games_played"] = pd.to_numeric(local["games_played"], errors="coerce")
    local = local.dropna(subset=["rebounds_per_game", "games_played"])

    viol = local[(local["rebounds_per_game"] > 8) & (local["games_played"] < 62)]

    truth = bool(viol.empty)

    if truth:
        expl = f"No violations found. Checked {len(local)} rows."
    else:
        preview = viol[needed].to_dict(orient="records")
        expl = f"Found {len(viol)} violating rows. Violating rows: {preview}."

    return truth, expl

def stmt_19(df: pd.DataFrame):
    """19. Most players in the table have an average of more than 14 points per game."""
    needed = ["points_per_game"]
    missing = set(needed) - set(df.columns)
    if missing:
        return False, f"Missing required columns: {missing}"

    local = df.dropna(subset=needed).copy()
    local["points_per_game"] = pd.to_numeric(local["points_per_game"], errors="coerce")
    local = local.dropna(subset=["points_per_game"])

    truth = bool((local["points_per_game"] > 14).mean() > 0.5)

    if truth:
        expl = f"Most players have an average of more than 14 points per game."
    else:
        expl = f"Most players do not have an average of more than 14 points per game."

    return truth, expl

def stmt_20(df: pd.DataFrame):
    """20. If a player is a center, then their points per game are greater than 14."""
    needed = ["position", "points_per_game"]
    missing = set(needed) - set(df.columns)
    if missing:
        return False, f"Missing required columns: {missing}"

    local = df.dropna(subset=needed).copy()
    local["points_per_game"] = pd.to_numeric(local["points_per_game"], errors="coerce")
    local = local.dropna(subset=["points_per_game"])

    antecedent = local["position"].astype(str).str.strip().eq("center")
    consequent = local["points_per_game"] > 14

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
    main("./GPT-3-Tables/table_66.csv")