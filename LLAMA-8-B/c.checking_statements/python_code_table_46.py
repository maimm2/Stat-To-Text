import pandas as pd

def print_result(statement_no: int, description: str, truth: bool, explanation: str):
    status = "TRUE" if truth else "FALSE"
    print(f"\nStatement {statement_no}: {status}")
    print(f"  - {description}")
    print(f"  - Explanation: {explanation}")

def stmt_1(df: pd.DataFrame):
    """1. All players in the table are either forwards, centers, or guards."""

    needed = ["position"]
    missing = set(needed) - set(df.columns)
    if missing:
        return False, f"Missing required columns: {missing}"

    local = df.dropna(subset=needed).copy()
    position_norm = local["position"].astype(str).str.strip().str.lower()
    forward = position_norm.isin(["forward", "forwards"])
    center = position_norm.isin(["center", "centers"])
    guard = position_norm.isin(["guard", "guards"])

    truth = (forward | center | guard).all()

    if truth:
        expl = f"All players are either forwards, centers, or guards."
    else:
        viol = local[~(forward | center | guard)]
        preview = viol[["position"]].to_dict(orient="records")
        expl = f"Found {len(viol)} players who are not forwards, centers, or guards. Violating rows: {preview}."

    return truth, expl

def stmt_2(df: pd.DataFrame):
    """2. There exists at least one forward in the table who has played more than 70 games."""

    needed = ["position", "games_played"]
    missing = set(needed) - set(df.columns)
    if missing:
        return False, f"Missing required columns: {missing}"

    local = df.dropna(subset=needed).copy()
    local["games_played"] = pd.to_numeric(local["games_played"], errors="coerce")
    local = local.dropna(subset=["games_played"])

    position_norm = local["position"].astype(str).str.strip().str.lower()
    forward = position_norm.isin(["forward", "forwards"])
    games_played = local["games_played"] > 70

    viol = local[forward & games_played]

    truth = not viol.empty

    if truth:
        expl = f"There exists at least one forward who has played more than 70 games."
    else:
        preview = viol[["position", "games_played"]].to_dict(orient="records")
        expl = f"No forward has played more than 70 games. Violating rows: {preview}."

    return truth, expl

def stmt_3(df: pd.DataFrame):
    """3. For all players with more than 70 games played, their minutes per game are greater than 25."""

    needed = ["games_played", "minutes_per_game"]
    missing = set(needed) - set(df.columns)
    if missing:
        return False, f"Missing required columns: {missing}"

    local = df.dropna(subset=needed).copy()
    local["games_played"] = pd.to_numeric(local["games_played"], errors="coerce")
    local["minutes_per_game"] = pd.to_numeric(local["minutes_per_game"], errors="coerce")
    local = local.dropna(subset=["games_played", "minutes_per_game"])

    games_played = local["games_played"] > 70
    minutes_per_game = local["minutes_per_game"] > 25

    viol = local[games_played & ~minutes_per_game]

    truth = viol.empty

    if truth:
        expl = f"For all players with more than 70 games played, their minutes per game are greater than 25."
    else:
        preview = viol[["games_played", "minutes_per_game"]].to_dict(orient="records")
        expl = f"Found {len(viol)} players with more than 70 games played and minutes per game less than or equal to 25. Violating rows: {preview}."

    return truth, expl

def stmt_4(df: pd.DataFrame):
    """4. Most players in the table have played fewer than 75 games."""

    needed = ["games_played"]
    missing = set(needed) - set(df.columns)
    if missing:
        return False, f"Missing required columns: {missing}"

    local = df.dropna(subset=needed).copy()
    local["games_played"] = pd.to_numeric(local["games_played"], errors="coerce")
    local = local.dropna(subset=["games_played"])

    games_played = local["games_played"] < 75

    truth = games_played.mean() > 0.5

    if truth:
        expl = f"Most players have played fewer than 75 games."
    else:
        viol = local[~games_played]
        preview = viol[["games_played"]].to_dict(orient="records")
        expl = f"Most players have played 75 games or more. Violating rows: {preview}."

    return truth, expl

def stmt_5(df: pd.DataFrame):
    """5. No player in the table has played fewer than 61 games and has a points per game average of less than 10."""

    needed = ["games_played", "points_per_game"]
    missing = set(needed) - set(df.columns)
    if missing:
        return False, f"Missing required columns: {missing}"

    local = df.dropna(subset=needed).copy()
    local["games_played"] = pd.to_numeric(local["games_played"], errors="coerce")
    local["points_per_game"] = pd.to_numeric(local["points_per_game"], errors="coerce")
    local = local.dropna(subset=["games_played", "points_per_game"])

    games_played = local["games_played"] >= 61
    points_per_game = local["points_per_game"] >= 10

    viol = local[~(games_played & points_per_game)]

    truth = viol.empty

    if truth:
        expl = f"No player has played fewer than 61 games and has a points per game average of less than 10."
    else:
        preview = viol[["games_played", "points_per_game"]].to_dict(orient="records")
        expl = f"Found {len(viol)} players who have played fewer than 61 games and have a points per game average of less than 10. Violating rows: {preview}."

    return truth, expl

def stmt_6(df: pd.DataFrame):
    """6. If a player is a center, then their rebounds per game average is greater than 7."""

    needed = ["position", "rebounds_per_game"]
    missing = set(needed) - set(df.columns)
    if missing:
        return False, f"Missing required columns: {missing}"

    local = df.dropna(subset=needed).copy()
    local["position"] = local["position"].astype(str).str.strip().str.lower()
    local["rebounds_per_game"] = pd.to_numeric(local["rebounds_per_game"], errors="coerce")
    local = local.dropna(subset=["rebounds_per_game"])

    position_norm = local["position"].astype(str).str.strip().str.lower()
    center = position_norm.isin(["center", "centers"])
    rebounds_per_game = local["rebounds_per_game"] > 7

    viol = local[center & ~(rebounds_per_game)]

    truth = viol.empty

    if truth:
        expl = f"If a player is a center, then their rebounds per game average is greater than 7."
    else:
        preview = viol[["position", "rebounds_per_game"]].to_dict(orient="records")
        expl = f"Found {len(viol)} centers with a rebounds per game average of 7 or less. Violating rows: {preview}."

    return truth, expl

def stmt_7(df: pd.DataFrame):
    """7. There exists at least one guard in the table who has a points per game average of more than 16."""

    needed = ["position", "points_per_game"]
    missing = set(needed) - set(df.columns)
    if missing:
        return False, f"Missing required columns: {missing}"

    local = df.dropna(subset=needed).copy()
    local["position"] = local["position"].astype(str).str.strip().str.lower()
    local["points_per_game"] = pd.to_numeric(local["points_per_game"], errors="coerce")
    local = local.dropna(subset=["points_per_game"])

    position_norm = local["position"].astype(str).str.strip().str.lower()
    guard = position_norm.isin(["guard", "guards"])
    points_per_game = local["points_per_game"] > 16

    viol = local[guard & points_per_game]

    truth = not viol.empty

    if truth:
        expl = f"There exists at least one guard who has a points per game average of more than 16."
    else:
        preview = viol[["position", "points_per_game"]].to_dict(orient="records")
        expl = f"No guard has a points per game average of more than 16. Violating rows: {preview}."

    return truth, expl

def stmt_8(df: pd.DataFrame):
    """8. For all players with an age of 29 or more, their games played are greater than 60."""

    needed = ["age", "games_played"]
    missing = set(needed) - set(df.columns)
    if missing:
        return False, f"Missing required columns: {missing}"

    local = df.dropna(subset=needed).copy()
    local["age"] = pd.to_numeric(local["age"], errors="coerce")
    local["games_played"] = pd.to_numeric(local["games_played"], errors="coerce")
    local = local.dropna(subset=["age", "games_played"])

    age = local["age"] >= 29
    games_played = local["games_played"] > 60

    viol = local[age & ~games_played]

    truth = viol.empty

    if truth:
        expl = f"For all players with an age of 29 or more, their games played are greater than 60."
    else:
        preview = viol[["age", "games_played"]].to_dict(orient="records")
        expl = f"Found {len(viol)} players with an age of 29 or more and games played less than or equal to 60. Violating rows: {preview}."

    return truth, expl

def stmt_9(df: pd.DataFrame):
    """9. Most players in the table have an age of 28 or less."""

    needed = ["age"]
    missing = set(needed) - set(df.columns)
    if missing:
        return False, f"Missing required columns: {missing}"

    local = df.dropna(subset=needed).copy()
    local["age"] = pd.to_numeric(local["age"], errors="coerce")
    local = local.dropna(subset=["age"])

    age = local["age"] <= 28

    truth = age.mean() > 0.5

    if truth:
        expl = f"Most players have an age of 28 or less."
    else:
        viol = local[~age]
        preview = viol[["age"]].to_dict(orient="records")
        expl = f"Most players have an age of 29 or more. Violating rows: {preview}."

    return truth, expl

def stmt_10(df: pd.DataFrame):
    """10. If a player is a forward, then their assists per game average is less than 7."""

    needed = ["position", "assists_per_game"]
    missing = set(needed) - set(df.columns)
    if missing:
        return False, f"Missing required columns: {missing}"

    local = df.dropna(subset=needed).copy()
    local["position"] = local["position"].astype(str).str.strip().str.lower()
    local["assists_per_game"] = pd.to_numeric(local["assists_per_game"], errors="coerce")
    local = local.dropna(subset=["assists_per_game"])

    position_norm = local["position"].astype(str).str.strip().str.lower()
    forward = position_norm.isin(["forward", "forwards"])
    assists_per_game = local["assists_per_game"] < 7

    viol = local[forward & ~(assists_per_game)]

    truth = viol.empty

    if truth:
        expl = f"If a player is a forward, then their assists per game average is less than 7."
    else:
        preview = viol[["position", "assists_per_game"]].to_dict(orient="records")
        expl = f"Found {len(viol)} forwards with an assists per game average of 7 or more. Violating rows: {preview}."

    return truth, expl

def stmt_11(df: pd.DataFrame):
    """11. There exists at least one player in the table who has played more than 70 games and has a points per game average of more than 16."""

    needed = ["games_played", "points_per_game"]
    missing = set(needed) - set(df.columns)
    if missing:
        return False, f"Missing required columns: {missing}"

    local = df.dropna(subset=needed).copy()
    local["games_played"] = pd.to_numeric(local["games_played"], errors="coerce")
    local["points_per_game"] = pd.to_numeric(local["points_per_game"], errors="coerce")
    local = local.dropna(subset=["games_played", "points_per_game"])

    games_played = local["games_played"] > 70
    points_per_game = local["points_per_game"] > 16

    viol = local[games_played & points_per_game]

    truth = not viol.empty

    if truth:
        expl = f"There exists at least one player who has played more than 70 games and has a points per game average of more than 16."
    else:
        preview = viol[["games_played", "points_per_game"]].to_dict(orient="records")
        expl = f"No player has played more than 70 games and has a points per game average of more than 16. Violating rows: {preview}."

    return truth, expl

def stmt_12(df: pd.DataFrame):
    """12. For all players with a points per game average of more than 20, their age is less than 32."""

    needed = ["points_per_game", "age"]
    missing = set(needed) - set(df.columns)
    if missing:
        return False, f"Missing required columns: {missing}"

    local = df.dropna(subset=needed).copy()
    local["points_per_game"] = pd.to_numeric(local["points_per_game"], errors="coerce")
    local["age"] = pd.to_numeric(local["age"], errors="coerce")
    local = local.dropna(subset=["points_per_game", "age"])

    points_per_game = local["points_per_game"] > 20
    age = local["age"] < 32

    viol = local[points_per_game & ~age]

    truth = viol.empty

    if truth:
        expl = f"For all players with a points per game average of more than 20, their age is less than 32."
    else:
        preview = viol[["points_per_game", "age"]].to_dict(orient="records")
        expl = f"Found {len(viol)} players with a points per game average of more than 20 and age 32 or more. Violating rows: {preview}."

    return truth, expl

def stmt_13(df: pd.DataFrame):
    """13. No player in the table has played more than 78 games and has a rebounds per game average of less than 8."""

    needed = ["games_played", "rebounds_per_game"]
    missing = set(needed) - set(df.columns)
    if missing:
        return False, f"Missing required columns: {missing}"

    local = df.dropna(subset=needed).copy()
    local["games_played"] = pd.to_numeric(local["games_played"], errors="coerce")
    local["rebounds_per_game"] = pd.to_numeric(local["rebounds_per_game"], errors="coerce")
    local = local.dropna(subset=["games_played", "rebounds_per_game"])

    games_played = local["games_played"] > 78
    rebounds_per_game = local["rebounds_per_game"] < 8

    viol = local[games_played & rebounds_per_game]

    truth = viol.empty

    if truth:
        expl = f"No player has played more than 78 games and has a rebounds per game average of less than 8."
    else:
        preview = viol[["games_played", "rebounds_per_game"]].to_dict(orient="records")
        expl = f"Found {len(viol)} players who have played more than 78 games and have a rebounds per game average of less than 8. Violating rows: {preview}."

    return truth, expl

def stmt_14(df: pd.DataFrame):
    """14. If a player is a guard, then their minutes per game average is greater than 25."""

    needed = ["position", "minutes_per_game"]
    missing = set(needed) - set(df.columns)
    if missing:
        return False, f"Missing required columns: {missing}"

    local = df.dropna(subset=needed).copy()
    local["position"] = local["position"].astype(str).str.strip().str.lower()
    local["minutes_per_game"] = pd.to_numeric(local["minutes_per_game"], errors="coerce")
    local = local.dropna(subset=["minutes_per_game"])

    position_norm = local["position"].astype(str).str.strip().str.lower()
    guard = position_norm.isin(["guard", "guards"])
    minutes_per_game = local["minutes_per_game"] > 25

    viol = local[guard & ~(minutes_per_game)]

    truth = viol.empty

    if truth:
        expl = f"If a player is a guard, then their minutes per game average is greater than 25."
    else:
        preview = viol[["position", "minutes_per_game"]].to_dict(orient="records")
        expl = f"Found {len(viol)} guards with a minutes per game average of 25 or less. Violating rows: {preview}."

    return truth, expl

def stmt_15(df: pd.DataFrame):
    """15. There exists at least one player in the table who has played fewer than 61 games and has a points per game average of more than 14."""

    needed = ["games_played", "points_per_game"]
    missing = set(needed) - set(df.columns)
    if missing:
        return False, f"Missing required columns: {missing}"

    local = df.dropna(subset=needed).copy()
    local["games_played"] = pd.to_numeric(local["games_played"], errors="coerce")
    local["points_per_game"] = pd.to_numeric(local["points_per_game"], errors="coerce")
    local = local.dropna(subset=["games_played", "points_per_game"])

    games_played = local["games_played"] < 61
    points_per_game = local["points_per_game"] > 14

    viol = local[games_played & points_per_game]

    truth = not viol.empty

    if truth:
        expl = f"There exists at least one player who has played fewer than 61 games and has a points per game average of more than 14."
    else:
        preview = viol[["games_played", "points_per_game"]].to_dict(orient="records")
        expl = f"No player has played fewer than 61 games and has a points per game average of more than 14. Violating rows: {preview}."

    return truth, expl

def stmt_16(df: pd.DataFrame):
    """16. For all players with a minutes per game average of more than 30, their games played are greater than 60."""

    needed = ["minutes_per_game", "games_played"]
    missing = set(needed) - set(df.columns)
    if missing:
        return False, f"Missing required columns: {missing}"

    local = df.dropna(subset=needed).copy()
    local["minutes_per_game"] = pd.to_numeric(local["minutes_per_game"], errors="coerce")
    local["games_played"] = pd.to_numeric(local["games_played"], errors="coerce")
    local = local.dropna(subset=["minutes_per_game", "games_played"])

    minutes_per_game = local["minutes_per_game"] > 30
    games_played = local["games_played"] > 60

    viol = local[minutes_per_game & ~games_played]

    truth = viol.empty

    if truth:
        expl = f"For all players with a minutes per game average of more than 30, their games played are greater than 60."
    else:
        preview = viol[["minutes_per_game", "games_played"]].to_dict(orient="records")
        expl = f"Found {len(viol)} players with a minutes per game average of more than 30 and games played less than or equal to 60. Violating rows: {preview}."

    return truth, expl

def stmt_17(df: pd.DataFrame):
    """17. Most players in the table have a points per game average of less than 17."""

    needed = ["points_per_game"]
    missing = set(needed) - set(df.columns)
    if missing:
        return False, f"Missing required columns: {missing}"

    local = df.dropna(subset=needed).copy()
    local["points_per_game"] = pd.to_numeric(local["points_per_game"], errors="coerce")
    local = local.dropna(subset=["points_per_game"])

    points_per_game = local["points_per_game"] < 17

    truth = points_per_game.mean() > 0.5

    if truth:
        expl = f"Most players have a points per game average of less than 17."
    else:
        viol = local[~points_per_game]
        preview = viol[["points_per_game"]].to_dict(orient="records")
        expl = f"Most players have a points per game average of 17 or more. Violating rows: {preview}."

    return truth, expl

def stmt_18(df: pd.DataFrame):
    """18. If a player is a center, then their assists per game average is less than 7."""

    needed = ["position", "assists_per_game"]
    missing = set(needed) - set(df.columns)
    if missing:
        return False, f"Missing required columns: {missing}"

    local = df.dropna(subset=needed).copy()
    local["position"] = local["position"].astype(str).str.strip().str.lower()
    local["assists_per_game"] = pd.to_numeric(local["assists_per_game"], errors="coerce")
    local = local.dropna(subset=["assists_per_game"])

    position_norm = local["position"].astype(str).str.strip().str.lower()
    center = position_norm.isin(["center", "centers"])
    assists_per_game = local["assists_per_game"] < 7

    viol = local[center & ~(assists_per_game)]

    truth = viol.empty

    if truth:
        expl = f"If a player is a center, then their assists per game average is less than 7."
    else:
        preview = viol[["position", "assists_per_game"]].to_dict(orient="records")
        expl = f"Found {len(viol)} centers with an assists per game average of 7 or more. Violating rows: {preview}."

    return truth, expl

def stmt_19(df: pd.DataFrame):
    """19. There exists at least one player in the table who has played more than 70 games and has a rebounds per game average of more than 9."""

    needed = ["games_played", "rebounds_per_game"]
    missing = set(needed) - set(df.columns)
    if missing:
        return False, f"Missing required columns: {missing}"

    local = df.dropna(subset=needed).copy()
    local["games_played"] = pd.to_numeric(local["games_played"], errors="coerce")
    local["rebounds_per_game"] = pd.to_numeric(local["rebounds_per_game"], errors="coerce")
    local = local.dropna(subset=["games_played", "rebounds_per_game"])

    games_played = local["games_played"] > 70
    rebounds_per_game = local["rebounds_per_game"] > 9

    viol = local[games_played & rebounds_per_game]

    truth = not viol.empty

    if truth:
        expl = f"There exists at least one player who has played more than 70 games and has a rebounds per game average of more than 9."
    else:
        preview = viol[["games_played", "rebounds_per_game"]].to_dict(orient="records")
        expl = f"No player has played more than 70 games and has a rebounds per game average of more than 9. Violating rows: {preview}."

    return truth, expl

def stmt_20(df: pd.DataFrame):
    """20. For all players with a rebounds per game average of more than 11, their age is less than 30."""

    needed = ["rebounds_per_game", "age"]
    missing = set(needed) - set(df.columns)
    if missing:
        return False, f"Missing required columns: {missing}"

    local = df.dropna(subset=needed).copy()
    local["rebounds_per_game"] = pd.to_numeric(local["rebounds_per_game"], errors="coerce")
    local["age"] = pd.to_numeric(local["age"], errors="coerce")
    local = local.dropna(subset=["rebounds_per_game", "age"])

    rebounds_per_game = local["rebounds_per_game"] > 11
    age = local["age"] < 30

    viol = local[rebounds_per_game & ~age]

    truth = viol.empty

    if truth:
        expl = f"For all players with a rebounds per game average of more than 11, their age is less than 30."
    else:
        preview = viol[["rebounds_per_game", "age"]].to_dict(orient="records")
        expl = f"Found {len(viol)} players with a rebounds per game average of more than 11 and age 30 or more. Violating rows: {preview}."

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
    main("/content/drive/MyDrive/RA2026/July_Final_Setup_Results/GPT-3-Tables/table_46.csv")