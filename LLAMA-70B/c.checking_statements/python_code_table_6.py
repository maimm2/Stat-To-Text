import pandas as pd

def print_result(statement_no: int, description: str, truth: bool, explanation: str):
    status = "TRUE" if truth else "FALSE"
    print(f"\nStatement {statement_no}: {status}")
    print(f"  - {description}")
    print(f"  - Explanation: {explanation}")

def stmt_1(df: pd.DataFrame):
    needed = ["games_played"]
    missing = set(needed) - set(df.columns)
    if missing:
        return False, f"Missing required columns: {missing}"

    local = df.dropna(subset=needed).copy()
    local["games_played"] = pd.to_numeric(local["games_played"], errors="coerce")
    local = local.dropna(subset=["games_played"])

    truth = bool(local["games_played"].min() >= 58)

    if truth:
        expl = f"No violations found. All players have played at least 58 games."
    else:
        preview = local[["games_played"]].to_dict(orient="records")
        expl = f"Found {len(local)} players who have played less than 58 games. Violating rows: {preview}."

    return truth, expl

def stmt_2(df: pd.DataFrame):
    needed = ["position", "points_per_game"]
    missing = set(needed) - set(df.columns)
    if missing:
        return False, f"Missing required columns: {missing}"

    local = df.dropna(subset=needed).copy()
    local["points_per_game"] = pd.to_numeric(local["points_per_game"], errors="coerce")
    local = local.dropna(subset=["points_per_game"])

    forward = local["position"].astype(str).str.strip().eq("forward")
    high_points = local["points_per_game"] > 24

    truth = bool(local[forward & high_points].any().any())

    if truth:
        expl = f"Found at least one forward with points per game greater than 24."
    else:
        expl = f"No forward found with points per game greater than 24."

    return truth, expl

def stmt_3(df: pd.DataFrame):
    needed = ["minutes_per_game"]
    missing = set(needed) - set(df.columns)
    if missing:
        return False, f"Missing required columns: {missing}"

    local = df.dropna(subset=needed).copy()
    local["minutes_per_game"] = pd.to_numeric(local["minutes_per_game"], errors="coerce")
    local = local.dropna(subset=["minutes_per_game"])

    low_minutes = local["minutes_per_game"] < 35

    truth = bool(low_minutes.sum() > len(local) / 2)

    if truth:
        expl = f"Most players have a minutes per game average of less than 35."
    else:
        expl = f"Most players have a minutes per game average of 35 or more."

    return truth, expl

def stmt_4(df: pd.DataFrame):
    needed = ["position", "rebounds_per_game"]
    missing = set(needed) - set(df.columns)
    if missing:
        return False, f"Missing required columns: {missing}"

    local = df.dropna(subset=needed).copy()
    local["rebounds_per_game"] = pd.to_numeric(local["rebounds_per_game"], errors="coerce")
    local = local.dropna(subset=["rebounds_per_game"])

    center = local["position"].astype(str).str.strip().eq("center")
    high_rebounds = local["rebounds_per_game"] > 3

    viol = local[center & ~(high_rebounds)]

    truth = bool(viol.empty)

    if truth:
        expl = f"No center found with rebounds per game less than or equal to 3."
    else:
        preview = viol[["position", "rebounds_per_game"]].to_dict(orient="records")
        expl = f"Found {len(viol)} centers with rebounds per game less than or equal to 3. Violating rows: {preview}."

    return truth, expl

def stmt_5(df: pd.DataFrame):
    needed = ["games_played", "minutes_per_game"]
    missing = set(needed) - set(df.columns)
    if missing:
        return False, f"Missing required columns: {missing}"

    local = df.dropna(subset=needed).copy()
    local["games_played"] = pd.to_numeric(local["games_played"], errors="coerce")
    local["minutes_per_game"] = pd.to_numeric(local["minutes_per_game"], errors="coerce")
    local = local.dropna(subset=["games_played", "minutes_per_game"])

    high_games = local["games_played"] > 77
    high_minutes = local["minutes_per_game"] > 36

    viol = local[high_games & high_minutes]

    truth = bool(viol.empty)

    if truth:
        expl = f"No player found with more than 77 games and more than 36 minutes per game."
    else:
        preview = viol[["games_played", "minutes_per_game"]].to_dict(orient="records")
        expl = f"Found {len(viol)} players with more than 77 games and more than 36 minutes per game. Violating rows: {preview}."

    return truth, expl

def stmt_6(df: pd.DataFrame):
    needed = ["position", "assists_per_game"]
    missing = set(needed) - set(df.columns)
    if missing:
        return False, f"Missing required columns: {missing}"

    local = df.dropna(subset=needed).copy()
    local["assists_per_game"] = pd.to_numeric(local["assists_per_game"], errors="coerce")
    local = local.dropna(subset=["assists_per_game"])

    guard = local["position"].astype(str).str.strip().eq("guard")
    high_assists = local["assists_per_game"] > 5

    viol = local[guard & ~(high_assists)]

    truth = bool(viol.empty)

    if truth:
        expl = f"No guard found with assists per game less than or equal to 5."
    else:
        preview = viol[["position", "assists_per_game"]].to_dict(orient="records")
        expl = f"Found {len(viol)} guards with assists per game less than or equal to 5. Violating rows: {preview}."

    return truth, expl

def stmt_7(df: pd.DataFrame):
    needed = ["age", "games_played"]
    missing = set(needed) - set(df.columns)
    if missing:
        return False, f"Missing required columns: {missing}"

    local = df.dropna(subset=needed).copy()
    local["age"] = pd.to_numeric(local["age"], errors="coerce")
    local["games_played"] = pd.to_numeric(local["games_played"], errors="coerce")
    local = local.dropna(subset=["age", "games_played"])

    young = local["age"].eq(20)
    high_games = local["games_played"] > 58

    truth = bool(local[young & high_games].any().any())

    if truth:
        expl = f"Found at least one 20-year-old player with more than 58 games."
    else:
        expl = f"No 20-year-old player found with more than 58 games."

    return truth, expl

def stmt_8(df: pd.DataFrame):
    needed = ["points_per_game"]
    missing = set(needed) - set(df.columns)
    if missing:
        return False, f"Missing required columns: {missing}"

    local = df.dropna(subset=needed).copy()
    local["points_per_game"] = pd.to_numeric(local["points_per_game"], errors="coerce")
    local = local.dropna(subset=["points_per_game"])

    low_points = local["points_per_game"] < 25

    truth = bool(low_points.sum() > len(local) / 2)

    if truth:
        expl = f"Most players have a points per game average of less than 25."
    else:
        expl = f"Most players have a points per game average of 25 or more."

    return truth, expl

def stmt_9(df: pd.DataFrame):
    needed = ["position", "rebounds_per_game"]
    missing = set(needed) - set(df.columns)
    if missing:
        return False, f"Missing required columns: {missing}"

    local = df.dropna(subset=needed).copy()
    local["rebounds_per_game"] = pd.to_numeric(local["rebounds_per_game"], errors="coerce")
    local = local.dropna(subset=["rebounds_per_game"])

    forward = local["position"].astype(str).str.strip().eq("forward")
    high_rebounds = local["rebounds_per_game"] > 3

    viol = local[forward & ~(high_rebounds)]

    truth = bool(viol.empty)

    if truth:
        expl = f"No forward found with rebounds per game less than or equal to 3."
    else:
        preview = viol[["position", "rebounds_per_game"]].to_dict(orient="records")
        expl = f"Found {len(viol)} forwards with rebounds per game less than or equal to 3. Violating rows: {preview}."

    return truth, expl

def stmt_10(df: pd.DataFrame):
    needed = ["age", "games_played"]
    missing = set(needed) - set(df.columns)
    if missing:
        return False, f"Missing required columns: {missing}"

    local = df.dropna(subset=needed).copy()
    local["age"] = pd.to_numeric(local["age"], errors="coerce")
    local["games_played"] = pd.to_numeric(local["games_played"], errors="coerce")
    local = local.dropna(subset=["age", "games_played"])

    young = local["age"].eq(20)
    low_games = local["games_played"] < 58

    viol = local[young & low_games]

    truth = bool(viol.empty)

    if truth:
        expl = f"No 20-year-old player found with less than 58 games."
    else:
        preview = viol[["age", "games_played"]].to_dict(orient="records")
        expl = f"Found {len(viol)} 20-year-old players with less than 58 games. Violating rows: {preview}."

    return truth, expl

def stmt_11(df: pd.DataFrame):
    needed = ["age", "games_played"]
    missing = set(needed) - set(df.columns)
    if missing:
        return False, f"Missing required columns: {missing}"

    local = df.dropna(subset=needed).copy()
    local["age"] = pd.to_numeric(local["age"], errors="coerce")
    local["games_played"] = pd.to_numeric(local["games_played"], errors="coerce")
    local = local.dropna(subset=["age", "games_played"])

    old = local["age"] > 30
    high_games = local["games_played"] > 70

    truth = bool(local[old & high_games].any().any())

    if truth:
        expl = f"Found at least one player older than 30 with more than 70 games."
    else:
        expl = f"No player found older than 30 with more than 70 games."

    return truth, expl

def stmt_12(df: pd.DataFrame):
    needed = ["points_per_game", "games_played"]
    missing = set(needed) - set(df.columns)
    if missing:
        return False, f"Missing required columns: {missing}"

    local = df.dropna(subset=needed).copy()
    local["points_per_game"] = pd.to_numeric(local["points_per_game"], errors="coerce")
    local["games_played"] = pd.to_numeric(local["games_played"], errors="coerce")
    local = local.dropna(subset=["points_per_game", "games_played"])

    high_points = local["points_per_game"] > 25
    low_games = local["games_played"] < 60

    viol = local[high_points & low_games]

    truth = bool(viol.empty)

    if truth:
        expl = f"No player found with more than 25 points per game and less than 60 games."
    else:
        preview = viol[["points_per_game", "games_played"]].to_dict(orient="records")
        expl = f"Found {len(viol)} players with more than 25 points per game and less than 60 games. Violating rows: {preview}."

    return truth, expl

def stmt_13(df: pd.DataFrame):
    needed = ["assists_per_game"]
    missing = set(needed) - set(df.columns)
    if missing:
        return False, f"Missing required columns: {missing}"

    local = df.dropna(subset=needed).copy()
    local["assists_per_game"] = pd.to_numeric(local["assists_per_game"], errors="coerce")
    local = local.dropna(subset=["assists_per_game"])

    low_assists = local["assists_per_game"] < 6

    truth = bool(low_assists.sum() > len(local) / 2)

    if truth:
        expl = f"Most players have an assists per game average of less than 6."
    else:
        expl = f"Most players have an assists per game average of 6 or more."

    return truth, expl

def stmt_14(df: pd.DataFrame):
    needed = ["position", "points_per_game"]
    missing = set(needed) - set(df.columns)
    if missing:
        return False, f"Missing required columns: {missing}"

    local = df.dropna(subset=needed).copy()
    local["points_per_game"] = pd.to_numeric(local["points_per_game"], errors="coerce")
    local = local.dropna(subset=["points_per_game"])

    center = local["position"].astype(str).str.strip().eq("center")
    high_points = local["points_per_game"] >= 20

    viol = local[center & high_points]

    truth = bool(viol.empty)

    if truth:
        expl = f"No center found with points per game greater than or equal to 20."
    else:
        preview = viol[["position", "points_per_game"]].to_dict(orient="records")
        expl = f"Found {len(viol)} centers with points per game greater than or equal to 20. Violating rows: {preview}."

    return truth, expl

def stmt_15(df: pd.DataFrame):
    needed = ["games_played", "age"]
    missing = set(needed) - set(df.columns)
    if missing:
        return False, f"Missing required columns: {missing}"

    local = df.dropna(subset=needed).copy()
    local["games_played"] = pd.to_numeric(local["games_played"], errors="coerce")
    local["age"] = pd.to_numeric(local["age"], errors="coerce")
    local = local.dropna(subset=["games_played", "age"])

    high_games = local["games_played"] > 75
    young = local["age"] <= 20

    viol = local[high_games & young]

    truth = bool(viol.empty)

    if truth:
        expl = f"No player found with more than 75 games and age 20 or less."
    else:
        preview = viol[["games_played", "age"]].to_dict(orient="records")
        expl = f"Found {len(viol)} players with more than 75 games and age 20 or less. Violating rows: {preview}."

    return truth, expl

def stmt_16(df: pd.DataFrame):
    needed = ["rebounds_per_game"]
    missing = set(needed) - set(df.columns)
    if missing:
        return False, f"Missing required columns: {missing}"

    local = df.dropna(subset=needed).copy()
    local["rebounds_per_game"] = pd.to_numeric(local["rebounds_per_game"], errors="coerce")
    local = local.dropna(subset=["rebounds_per_game"])

    high_rebounds = local["rebounds_per_game"] > 10

    truth = bool(high_rebounds.any())

    if truth:
        expl = f"Found at least one player with rebounds per game greater than 10."
    else:
        expl = f"No player found with rebounds per game greater than 10."

    return truth, expl

def stmt_17(df: pd.DataFrame):
    needed = ["minutes_per_game", "games_played"]
    missing = set(needed) - set(df.columns)
    if missing:
        return False, f"Missing required columns: {missing}"

    local = df.dropna(subset=needed).copy()
    local["minutes_per_game"] = pd.to_numeric(local["minutes_per_game"], errors="coerce")
    local["games_played"] = pd.to_numeric(local["games_played"], errors="coerce")
    local = local.dropna(subset=["minutes_per_game", "games_played"])

    high_minutes = local["minutes_per_game"] > 35
    low_games = local["games_played"] < 65

    viol = local[high_minutes & low_games]

    truth = bool(viol.empty)

    if truth:
        expl = f"No player found with more than 35 minutes per game and less than 65 games."
    else:
        preview = viol[["minutes_per_game", "games_played"]].to_dict(orient="records")
        expl = f"Found {len(viol)} players with more than 35 minutes per game and less than 65 games. Violating rows: {preview}."

    return truth, expl

def stmt_18(df: pd.DataFrame):
    needed = ["rebounds_per_game"]
    missing = set(needed) - set(df.columns)
    if missing:
        return False, f"Missing required columns: {missing}"

    local = df.dropna(subset=needed).copy()
    local["rebounds_per_game"] = pd.to_numeric(local["rebounds_per_game"], errors="coerce")
    local = local.dropna(subset=["rebounds_per_game"])

    low_rebounds = local["rebounds_per_game"] < 8

    truth = bool(low_rebounds.sum() > len(local) / 2)

    if truth:
        expl = f"Most players have a rebounds per game average of less than 8."
    else:
        expl = f"Most players have a rebounds per game average of 8 or more."

    return truth, expl

def stmt_19(df: pd.DataFrame):
    needed = ["position", "points_per_game"]
    missing = set(needed) - set(df.columns)
    if missing:
        return False, f"Missing required columns: {missing}"

    local = df.dropna(subset=needed).copy()
    local["points_per_game"] = pd.to_numeric(local["points_per_game"], errors="coerce")
    local = local.dropna(subset=["points_per_game"])

    guard = local["position"].astype(str).str.strip().eq("guard")
    low_points = local["points_per_game"] <= 13

    viol = local[guard & low_points]

    truth = bool(viol.empty)

    if truth:
        expl = f"No guard found with points per game less than or equal to 13."
    else:
        preview = viol[["position", "points_per_game"]].to_dict(orient="records")
        expl = f"Found {len(viol)} guards with points per game less than or equal to 13. Violating rows: {preview}."

    return truth, expl

def stmt_20(df: pd.DataFrame):
    needed = ["age", "games_played"]
    missing = set(needed) - set(df.columns)
    if missing:
        return False, f"Missing required columns: {missing}"

    local = df.dropna(subset=needed).copy()
    local["age"] = pd.to_numeric(local["age"], errors="coerce")
    local["games_played"] = pd.to_numeric(local["games_played"], errors="coerce")
    local = local.dropna(subset=["age", "games_played"])

    old = local["age"].eq(33)
    low_games = local["games_played"] <= 70

    viol = local[old & low_games]

    truth = bool(viol.empty)

    if truth:
        expl = f"No 33-year-old player found with 70 or less games."
    else:
        preview = viol[["age", "games_played"]].to_dict(orient="records")
        expl = f"Found {len(viol)} 33-year-old players with 70 or less games. Violating rows: {preview}."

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
    main("./GPT-3-Tables/table_6.csv")