import pandas as pd

def print_result(statement_no: int, description: str, truth: bool, explanation: str):
    status = "TRUE" if truth else "FALSE"
    print(f"\nStatement {statement_no}: {status}")
    print(f"  - {description}")
    print(f"  - Explanation: {explanation}")

def stmt_1(df: pd.DataFrame):
    """1. All players are aged between 21 and 34 years."""
    condition = df["age"].between(21, 34, inclusive="both")
    truth = condition.all()
    if truth:
        expl = f"All {len(df)} players are aged 21-34."
    else:
        viol = df[~condition]
        expl = f"{len(viol)} players violate the rule (ages: {', '.join(map(str, viol['age'].tolist()))})."
    return truth, expl

def stmt_2(df: pd.DataFrame):
    """2. All players have played between 58 and 78 games."""
    condition = df["games_played"].between(58, 78, inclusive="both")
    truth = condition.all()
    if truth:
        expl = f"All {len(df)} players have played 58-78 games."
    else:
        viol = df[~condition]
        expl = f"{len(viol)} players violate the rule (games: {', '.join(map(str, viol['games_played'].tolist()))})."
    return truth, expl

def stmt_3(df: pd.DataFrame):
    """3. All players average between 25.1 and 34.5 minutes per game."""
    condition = df["minutes_per_game"].between(25.1, 34.5, inclusive="both")
    truth = condition.all()
    if truth:
        expl = f"All {len(df)} players average 25.1-34.5 minutes per game."
    else:
        viol = df[~condition]
        expl = f"{len(viol)} players violate the rule (minutes: {', '.join(map(str, viol['minutes_per_game'].tolist()))})."
    return truth, expl

def stmt_4(df: pd.DataFrame):
    """4. All players average between 10.6 and 22.8 points per game."""
    condition = df["points_per_game"].between(10.6, 22.8, inclusive="both")
    truth = condition.all()
    if truth:
        expl = f"All {len(df)} players average 10.6-22.8 points per game."
    else:
        viol = df[~condition]
        expl = f"{len(viol)} players violate the rule (points: {', '.join(map(str, viol['points_per_game'].tolist()))})."
    return truth, expl

def stmt_5(df: pd.DataFrame):
    """5. All players average between 1.4 and 7.2 assists per game."""
    condition = df["assists_per_game"].between(1.4, 7.2, inclusive="both")
    truth = condition.all()
    if truth:
        expl = f"All {len(df)} players average 1.4-7.2 assists per game."
    else:
        viol = df[~condition]
        expl = f"{len(viol)} players violate the rule (assists: {', '.join(map(str, viol['assists_per_game'].tolist()))})."
    return truth, expl

def stmt_6(df: pd.DataFrame):
    """6. All players average between 3.5 and 11.2 rebounds per game."""
    condition = df["rebounds_per_game"].between(3.5, 11.2, inclusive="both")
    truth = condition.all()
    if truth:
        expl = f"All {len(df)} players average 3.5-11.2 rebounds per game."
    else:
        viol = df[~condition]
        expl = f"{len(viol)} players violate the rule (rebounds: {', '.join(map(str, viol['rebounds_per_game'].tolist()))})."
    return truth, expl

def stmt_7(df: pd.DataFrame):
    """7. The forward with the highest points per game (22.8) has more points per game than the highest points per game of any center (20.4)."""
    is_forward = df["position"].str.upper().str.contains("F")
    is_center = df["position"].str.upper().str.contains("C")
    max_fwd = df[is_forward]["points_per_game"].max()
    max_ctr = df[is_center]["points_per_game"].max()
    truth = (abs(max_fwd - 22.8) < 1e-6) and (abs(max_ctr - 20.4) < 1e-6) and (max_fwd > max_ctr)
    if truth:
        expl = f"Forward max points {max_fwd} > center max points {max_ctr}."
    else:
        expl = f"Forward max {max_fwd} vs center max {max_ctr} (expected 22.8 vs 20.4)."
    return truth, expl

def stmt_8(df: pd.DataFrame):
    """8. The guard with the lowest points per game (10.6) has fewer points per game than the lowest points per game of any forward (13.2)."""
    is_guard = df["position"].str.upper().str.contains("G")
    is_forward = df["position"].str.upper().str.contains("F")
    min_gd = df[is_guard]["points_per_game"].min()
    min_fwd = df[is_forward]["points_per_game"].min()
    truth = (abs(min_gd - 10.6) < 1e-6) and (abs(min_fwd - 13.2) < 1e-6) and (min_gd < min_fwd)
    if truth:
        expl = f"Guard min points {min_gd} < forward min points {min_fwd}."
    else:
        expl = f"Guard min {min_gd} vs forward min {min_fwd} (expected 10.6 vs 13.2)."
    return truth, expl

def stmt_9(df: pd.DataFrame):
    """9. All centers average more rebounds per game (9.63) than all forwards (7.51) and all guards (7.86)."""
    is_center = df["position"].str.upper().str.contains("C")
    is_forward = df["position"].str.upper().str.contains("F")
    is_guard = df["position"].str.upper().str.contains("G")
    mean_ctr = df[is_center]["rebounds_per_game"].mean()
    mean_fwd = df[is_forward]["rebounds_per_game"].mean()
    mean_gd = df[is_guard]["rebounds_per_game"].mean()
    truth = (abs(mean_ctr - 9.63) < 1e-2) and (abs(mean_fwd - 7.51) < 1e-2) and (abs(mean_gd - 7.86) < 1e-2) and (mean_ctr > mean_fwd) and (mean_ctr > mean_gd)
    if truth:
        expl = f"Center mean {mean_ctr:.2f} > forward mean {mean_fwd:.2f} and guard mean {mean_gd:.2f}."
    else:
        expl = f"Means: center {mean_ctr:.2f}, forward {mean_fwd:.2f}, guard {mean_gd:.2f} (expected 9.63, 7.51, 7.86)."
    return truth, expl

def stmt_10(df: pd.DataFrame):
    """10. The guard with the highest minutes per game (34.5) has more minutes per game than the highest minutes per game of any center (29.1)."""
    is_guard = df["position"].str.upper().str.contains("G")
    is_center = df["position"].str.upper().str.contains("C")
    max_gd = df[is_guard]["minutes_per_game"].max()
    max_ctr = df[is_center]["minutes_per_game"].max()
    truth = (abs(max_gd - 34.5) < 1e-6) and (abs(max_ctr - 29.1) < 1e-6) and (max_gd > max_ctr)
    if truth:
        expl = f"Guard max minutes {max_gd} > center max minutes {max_ctr}."
    else:
        expl = f"Guard max {max_gd} vs center max {max_ctr} (expected 34.5 vs 29.1)."
    return truth, expl

def stmt_11(df: pd.DataFrame):
    """11. There exists at least one forward who averages more than 22 points per game."""
    is_forward = df["position"].str.upper().str.contains("F")
    exists = (df[is_forward]["points_per_game"] > 22).any()
    if exists:
        expl = f"Found {df[is_forward][df[is_forward]['points_per_game'] > 22].shape[0]} forward(s) with >22 points."
    else:
        expl = "No forward found with >22 points."
    return exists, expl

def stmt_12(df: pd.DataFrame):
    """12. There exists at least one guard who averages less than 12 points per game."""
    is_guard = df["position"].str.upper().str.contains("G")
    exists = (df[is_guard]["points_per_game"] < 12).any()
    if exists:
        expl = f"Found {df[is_guard][df[is_guard]['points_per_game'] < 12].shape[0]} guard(s) with <12 points."
    else:
        expl = "No guard found with <12 points."
    return exists, expl

def stmt_13(df: pd.DataFrame):
    """13. There exists at least one center who averages more than 20 points per game."""
    is_center = df["position"].str.upper().str.contains("C")
    exists = (df[is_center]["points_per_game"] > 20).any()
    if exists:
        expl = f"Found {df[is_center][df[is_center]['points_per_game'] > 20].shape[0]} center(s) with >20 points."
    else:
        expl = "No center found with >20 points."
    return exists, expl

def stmt_14(df: pd.DataFrame):
    """14. There exists at least one player who averages more than 7 assists per game."""
    exists = (df["assists_per_game"] > 7).any()
    if exists:
        expl = f"Found {df[df['assists_per_game'] > 7].shape[0]} player(s) with >7 assists."
    else:
        expl = "No player found with >7 assists."
    return exists, expl

def stmt_15(df: pd.DataFrame):
    """15. There exists at least one player who averages less than 4 rebounds per game."""
    exists = (df["rebounds_per_game"] < 4).any()
    if exists:
        expl = f"Found {df[df['rebounds_per_game'] < 4].shape[0]} player(s) with <4 rebounds."
    else:
        expl = "No player found with <4 rebounds."
    return exists, expl

def stmt_16(df: pd.DataFrame):
    """16. There exists at least one player who averages more than 30 minutes per game."""
    exists = (df["minutes_per_game"] > 30).any()
    if exists:
        expl = f"Found {df[df['minutes_per_game'] > 30].shape[0]} player(s) with >30 minutes."
    else:
        expl = "No player found with >30 minutes."
    return exists, expl

def stmt_17(df: pd.DataFrame):
    """17. There exists at least one player who averages less than 2 assists per game."""
    exists = (df["assists_per_game"] < 2).any()
    if exists:
        expl = f"Found {df[df['assists_per_game'] < 2].shape[0]} player(s) with <2 assists."
    else:
        expl = "No player found with <2 assists."
    return exists, expl

def stmt_18(df: pd.DataFrame):
    """18. There exists at least one player who averages more than 20 points per game."""
    exists = (df["points_per_game"] > 20).any()
    if exists:
        expl = f"Found {df[df['points_per_game'] > 20].shape[0]} player(s) with >20 points."
    else:
        expl = "No player found with >20 points."
    return exists, expl

def stmt_19(df: pd.DataFrame):
    """19. There exists at least one player who averages less than 12 points per game."""
    exists = (df["points_per_game"] < 12).any()
    if exists:
        expl = f"Found {df[df['points_per_game'] < 12].shape[0]} player(s) with <12 points."
    else:
        expl = "No player found with <12 points."
    return exists, expl

def stmt_20(df: pd.DataFrame):
    """20. Most players have a points per game greater than 15."""
    count_gt15 = (df["points_per_game"] > 15).sum()
    total = len(df)
    truth = count_gt15 > total / 2
    if truth:
        expl = f"{count_gt15}/{total} players have >15 points per game."
    else:
        expl = f"{count_gt15}/{total} players have >15 points per game (not a majority)."
    return truth, expl

def main():
    df = pd.read_csv("/content/drive/MyDrive/PhD2020/Year6/Spring2026/RA2026/July_Final_Setup_Results/GPT-3-Tables/table_46.csv")
    # Convert numeric columns
    for col in df.columns:
        if col not in ["player_id", "position"]:
            df[col] = pd.to_numeric(df[col], errors="coerce")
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
        print_result(num, func.__doc__.strip(), truth, explanation)

if __name__ == "__main__":
    main()