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

    truth = bool(local["games_played"].ge(59).all())

    if truth:
        expl = f"No violations found. Checked {len(local)} rows."
    else:
        preview = local[needed].to_dict(orient="records")
        expl = f"Found {len(local[~local['games_played'].ge(59)])} violating rows. Violating rows: {preview}."

    return truth, expl

def stmt_2(df: pd.DataFrame):
    """2. There exists at least one forward who has played 78 games."""
    needed = ["position", "games_played"]
    missing = set(needed) - set(df.columns)
    if missing:
        return False, f"Missing required columns: {missing}"

    local = df.dropna(subset=needed).copy()
    local["games_played"] = pd.to_numeric(local["games_played"], errors="coerce")
    local = local.dropna(subset=["games_played"])

    forward = local["position"].astype(str).str.strip().eq("forward")
    played_78 = local["games_played"].eq(78)

    truth = bool(local[forward & played_78].any().any())

    if truth:
        expl = f"Found at least one forward who has played 78 games."
    else:
        expl = f"No forward has played 78 games."

    return truth, expl

def stmt_3(df: pd.DataFrame):
    """3. Most players in the table are forwards."""
    needed = ["position"]
    missing = set(needed) - set(df.columns)
    if missing:
        return False, f"Missing required columns: {missing}"

    local = df.dropna(subset=needed).copy()

    forward = local["position"].astype(str).str.strip().eq("forward")

    truth = bool(forward.sum() > (len(local) / 2))

    if truth:
        expl = f"Most players in the table are forwards."
    else:
        expl = f"Not most players in the table are forwards."

    return truth, expl

def stmt_4(df: pd.DataFrame):
    """4. If a player is a center, then their age is between 27 and 28 years."""
    needed = ["position", "age"]
    missing = set(needed) - set(df.columns)
    if missing:
        return False, f"Missing required columns: {missing}"

    local = df.dropna(subset=needed).copy()
    local["age"] = pd.to_numeric(local["age"], errors="coerce")
    local = local.dropna(subset=["age"])

    antecedent = local["position"].astype(str).str.strip().eq("center")
    consequent = local["age"].between(27, 28, inclusive="both")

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
    """5. All guards in the table have played less than 80 games."""
    needed = ["position", "games_played"]
    missing = set(needed) - set(df.columns)
    if missing:
        return False, f"Missing required columns: {missing}"

    local = df.dropna(subset=needed).copy()
    local["games_played"] = pd.to_numeric(local["games_played"], errors="coerce")
    local = local.dropna(subset=["games_played"])

    guard = local["position"].astype(str).str.strip().eq("guard")
    played_less_than_80 = local["games_played"].lt(80)

    truth = bool(local[guard & ~played_less_than_80].empty)

    if truth:
        expl = f"No violations found. Checked {len(local[guard])} applicable rows."
    else:
        preview = local[guard & ~played_less_than_80][needed].to_dict(orient="records")
        expl = f"Found {len(local[guard & ~played_less_than_80])} violating rows. Violating rows: {preview}."

    return truth, expl

def stmt_6(df: pd.DataFrame):
    """6. There exists at least one player who has played more than 70 games and scored more than 20 points per game."""
    needed = ["games_played", "points_per_game"]
    missing = set(needed) - set(df.columns)
    if missing:
        return False, f"Missing required columns: {missing}"

    local = df.dropna(subset=needed).copy()
    local["games_played"] = pd.to_numeric(local["games_played"], errors="coerce")
    local["points_per_game"] = pd.to_numeric(local["points_per_game"], errors="coerce")
    local = local.dropna(subset=["games_played", "points_per_game"])

    played_more_than_70 = local["games_played"].gt(70)
    scored_more_than_20 = local["points_per_game"].gt(20)

    truth = bool(local[played_more_than_70 & scored_more_than_20].any().any())

    if truth:
        expl = f"Found at least one player who has played more than 70 games and scored more than 20 points per game."
    else:
        expl = f"No player has played more than 70 games and scored more than 20 points per game."

    return truth, expl

def stmt_7(df: pd.DataFrame):
    """7. No player in the table has played more than 80 games and scored less than 12 points per game."""
    needed = ["games_played", "points_per_game"]
    missing = set(needed) - set(df.columns)
    if missing:
        return False, f"Missing required columns: {missing}"

    local = df.dropna(subset=needed).copy()
    local["games_played"] = pd.to_numeric(local["games_played"], errors="coerce")
    local["points_per_game"] = pd.to_numeric(local["points_per_game"], errors="coerce")
    local = local.dropna(subset=["games_played", "points_per_game"])

    played_more_than_80 = local["games_played"].gt(80)
    scored_less_than_12 = local["points_per_game"].lt(12)

    truth = bool(local[played_more_than_80 & scored_less_than_12].empty)

    if truth:
        expl = f"No violations found. Checked {len(local)} rows."
    else:
        preview = local[played_more_than_80 & scored_less_than_12][needed].to_dict(orient="records")
        expl = f"Found {len(local[played_more_than_80 & scored_less_than_12])} violating rows. Violating rows: {preview}."

    return truth, expl

def stmt_8(df: pd.DataFrame):
    """8. Most players in the table have played more than 60 games."""
    needed = ["games_played"]
    missing = set(needed) - set(df.columns)
    if missing:
        return False, f"Missing required columns: {missing}"

    local = df.dropna(subset=needed).copy()
    local["games_played"] = pd.to_numeric(local["games_played"], errors="coerce")
    local = local.dropna(subset=["games_played"])

    played_more_than_60 = local["games_played"].gt(60)

    truth = bool(played_more_than_60.sum() > (len(local) / 2))

    if truth:
        expl = f"Most players in the table have played more than 60 games."
    else:
        expl = f"Not most players in the table have played more than 60 games."

    return truth, expl

def stmt_9(df: pd.DataFrame):
    """9. If a player is a forward, then their rebounds per game are greater than 4."""
    needed = ["position", "rebounds_per_game"]
    missing = set(needed) - set(df.columns)
    if missing:
        return False, f"Missing required columns: {missing}"

    local = df.dropna(subset=needed).copy()
    local["rebounds_per_game"] = pd.to_numeric(local["rebounds_per_game"], errors="coerce")
    local = local.dropna(subset=["rebounds_per_game"])

    antecedent = local["position"].astype(str).str.strip().eq("forward")
    consequent = local["rebounds_per_game"].gt(4)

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
    """10. All players who have played more than 75 games have scored more than 12 points per game."""
    needed = ["games_played", "points_per_game"]
    missing = set(needed) - set(df.columns)
    if missing:
        return False, f"Missing required columns: {missing}"

    local = df.dropna(subset=needed).copy()
    local["games_played"] = pd.to_numeric(local["games_played"], errors="coerce")
    local["points_per_game"] = pd.to_numeric(local["points_per_game"], errors="coerce")
    local = local.dropna(subset=["games_played", "points_per_game"])

    played_more_than_75 = local["games_played"].gt(75)
    scored_more_than_12 = local["points_per_game"].gt(12)

    truth = bool(local[played_more_than_75 & ~scored_more_than_12].empty)

    if truth:
        expl = f"No violations found. Checked {len(local[played_more_than_75])} applicable rows."
    else:
        preview = local[played_more_than_75 & ~scored_more_than_12][needed].to_dict(orient="records")
        expl = f"Found {len(local[played_more_than_75 & ~scored_more_than_12])} violating rows. Violating rows: {preview}."

    return truth, expl

def stmt_11(df: pd.DataFrame):
    """11. There exists at least one player who has scored more than 20 points per game and has more than 5 rebounds per game."""
    needed = ["points_per_game", "rebounds_per_game"]
    missing = set(needed) - set(df.columns)
    if missing:
        return False, f"Missing required columns: {missing}"

    local = df.dropna(subset=needed).copy()
    local["points_per_game"] = pd.to_numeric(local["points_per_game"], errors="coerce")
    local["rebounds_per_game"] = pd.to_numeric(local["rebounds_per_game"], errors="coerce")
    local = local.dropna(subset=["points_per_game", "rebounds_per_game"])

    scored_more_than_20 = local["points_per_game"].gt(20)
    has_more_than_5_rebounds = local["rebounds_per_game"].gt(5)

    truth = bool(local[scored_more_than_20 & has_more_than_5_rebounds].any().any())

    if truth:
        expl = f"Found at least one player who has scored more than 20 points per game and has more than 5 rebounds per game."
    else:
        expl = f"No player has scored more than 20 points per game and has more than 5 rebounds per game."

    return truth, expl

def stmt_12(df: pd.DataFrame):
    """12. No player in the table has played less than 60 games and scored more than 20 points per game."""
    needed = ["games_played", "points_per_game"]
    missing = set(needed) - set(df.columns)
    if missing:
        return False, f"Missing required columns: {missing}"

    local = df.dropna(subset=needed).copy()
    local["games_played"] = pd.to_numeric(local["games_played"], errors="coerce")
    local["points_per_game"] = pd.to_numeric(local["points_per_game"], errors="coerce")
    local = local.dropna(subset=["games_played", "points_per_game"])

    played_less_than_60 = local["games_played"].lt(60)
    scored_more_than_20 = local["points_per_game"].gt(20)

    truth = bool(local[played_less_than_60 & scored_more_than_20].empty)

    if truth:
        expl = f"No violations found. Checked {len(local)} rows."
    else:
        preview = local[played_less_than_60 & scored_more_than_20][needed].to_dict(orient="records")
        expl = f"Found {len(local[played_less_than_60 & scored_more_than_20])} violating rows. Violating rows: {preview}."

    return truth, expl

def stmt_13(df: pd.DataFrame):
    """13. Most players in the table have scored more than 12 points per game."""
    needed = ["points_per_game"]
    missing = set(needed) - set(df.columns)
    if missing:
        return False, f"Missing required columns: {missing}"

    local = df.dropna(subset=needed).copy()
    local["points_per_game"] = pd.to_numeric(local["points_per_game"], errors="coerce")
    local = local.dropna(subset=["points_per_game"])

    scored_more_than_12 = local["points_per_game"].gt(12)

    truth = bool(scored_more_than_12.sum() > (len(local) / 2))

    if truth:
        expl = f"Most players in the table have scored more than 12 points per game."
    else:
        expl = f"Not most players in the table have scored more than 12 points per game."

    return truth, expl

def stmt_14(df: pd.DataFrame):
    """14. If a player is a guard, then their assists per game are less than 7."""
    needed = ["position", "assists_per_game"]
    missing = set(needed) - set(df.columns)
    if missing:
        return False, f"Missing required columns: {missing}"

    local = df.dropna(subset=needed).copy()
    local["assists_per_game"] = pd.to_numeric(local["assists_per_game"], errors="coerce")
    local = local.dropna(subset=["assists_per_game"])

    antecedent = local["position"].astype(str).str.strip().eq("guard")
    consequent = local["assists_per_game"].lt(7)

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
    """15. All players who have scored more than 20 points per game have played more than 60 games."""
    needed = ["points_per_game", "games_played"]
    missing = set(needed) - set(df.columns)
    if missing:
        return False, f"Missing required columns: {missing}"

    local = df.dropna(subset=needed).copy()
    local["points_per_game"] = pd.to_numeric(local["points_per_game"], errors="coerce")
    local["games_played"] = pd.to_numeric(local["games_played"], errors="coerce")
    local = local.dropna(subset=["points_per_game", "games_played"])

    scored_more_than_20 = local["points_per_game"].gt(20)
    played_more_than_60 = local["games_played"].gt(60)

    truth = bool(local[scored_more_than_20 & ~played_more_than_60].empty)

    if truth:
        expl = f"No violations found. Checked {len(local[scored_more_than_20])} applicable rows."
    else:
        preview = local[scored_more_than_20 & ~played_more_than_60][needed].to_dict(orient="records")
        expl = f"Found {len(local[scored_more_than_20 & ~played_more_than_60])} violating rows. Violating rows: {preview}."

    return truth, expl

def stmt_16(df: pd.DataFrame):
    """16. There exists at least one player who has played more than 70 games and has more than 10 rebounds per game."""
    needed = ["games_played", "rebounds_per_game"]
    missing = set(needed) - set(df.columns)
    if missing:
        return False, f"Missing required columns: {missing}"

    local = df.dropna(subset=needed).copy()
    local["games_played"] = pd.to_numeric(local["games_played"], errors="coerce")
    local["rebounds_per_game"] = pd.to_numeric(local["rebounds_per_game"], errors="coerce")
    local = local.dropna(subset=["games_played", "rebounds_per_game"])

    played_more_than_70 = local["games_played"].gt(70)
    has_more_than_10_rebounds = local["rebounds_per_game"].gt(10)

    truth = bool(local[played_more_than_70 & has_more_than_10_rebounds].any().any())

    if truth:
        expl = f"Found at least one player who has played more than 70 games and has more than 10 rebounds per game."
    else:
        expl = f"No player has played more than 70 games and has more than 10 rebounds per game."

    return truth, expl

def stmt_17(df: pd.DataFrame):
    """17. No player in the table has played more than 75 games and has less than 3 rebounds per game."""
    needed = ["games_played", "rebounds_per_game"]
    missing = set(needed) - set(df.columns)
    if missing:
        return False, f"Missing required columns: {missing}"

    local = df.dropna(subset=needed).copy()
    local["games_played"] = pd.to_numeric(local["games_played"], errors="coerce")
    local["rebounds_per_game"] = pd.to_numeric(local["rebounds_per_game"], errors="coerce")
    local = local.dropna(subset=["games_played", "rebounds_per_game"])

    played_more_than_75 = local["games_played"].gt(75)
    has_less_than_3_rebounds = local["rebounds_per_game"].lt(3)

    truth = bool(local[played_more_than_75 & has_less_than_3_rebounds].empty)

    if truth:
        expl = f"No violations found. Checked {len(local)} rows."
    else:
        preview = local[played_more_than_75 & has_less_than_3_rebounds][needed].to_dict(orient="records")
        expl = f"Found {len(local[played_more_than_75 & has_less_than_3_rebounds])} violating rows. Violating rows: {preview}."

    return truth, expl

def stmt_18(df: pd.DataFrame):
    """18. Most players in the table have played more than 65 games."""
    needed = ["games_played"]
    missing = set(needed) - set(df.columns)
    if missing:
        return False, f"Missing required columns: {missing}"

    local = df.dropna(subset=needed).copy()
    local["games_played"] = pd.to_numeric(local["games_played"], errors="coerce")
    local = local.dropna(subset=["games_played"])

    played_more_than_65 = local["games_played"].gt(65)

    truth = bool(played_more_than_65.sum() > (len(local) / 2))

    if truth:
        expl = f"Most players in the table have played more than 65 games."
    else:
        expl = f"Not most players in the table have played more than 65 games."

    return truth, expl

def stmt_19(df: pd.DataFrame):
    """19. If a player is a forward, then their points per game are greater than 12."""
    needed = ["position", "points_per_game"]
    missing = set(needed) - set(df.columns)
    if missing:
        return False, f"Missing required columns: {missing}"

    local = df.dropna(subset=needed).copy()
    local["points_per_game"] = pd.to_numeric(local["points_per_game"], errors="coerce")
    local = local.dropna(subset=["points_per_game"])

    antecedent = local["position"].astype(str).str.strip().eq("forward")
    consequent = local["points_per_game"].gt(12)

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
    """20. All players who have played more than 70 games have more than 2 assists per game."""
    needed = ["games_played", "assists_per_game"]
    missing = set(needed) - set(df.columns)
    if missing:
        return False, f"Missing required columns: {missing}"

    local = df.dropna(subset=needed).copy()
    local["games_played"] = pd.to_numeric(local["games_played"], errors="coerce")
    local["assists_per_game"] = pd.to_numeric(local["assists_per_game"], errors="coerce")
    local = local.dropna(subset=["games_played", "assists_per_game"])

    played_more_than_70 = local["games_played"].gt(70)
    has_more_than_2_assists = local["assists_per_game"].gt(2)

    truth = bool(local[played_more_than_70 & ~has_more_than_2_assists].empty)

    if truth:
        expl = f"No violations found. Checked {len(local[played_more_than_70])} applicable rows."
    else:
        preview = local[played_more_than_70 & ~has_more_than_2_assists][needed].to_dict(orient="records")
        expl = f"Found {len(local[played_more_than_70 & ~has_more_than_2_assists])} violating rows. Violating rows: {preview}."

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
    main("./GPT-3-Tables/table_16.csv")