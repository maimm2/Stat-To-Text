import pandas as pd

def print_result(statement_no: int, description: str, truth: bool, explanation: str):
    status = "TRUE" if truth else "FALSE"
    print(f"\nStatement {statement_no}: {status}")
    print(f"  - {description}")
    print(f"  - Explanation: {explanation}")

def stmt_1(df: pd.DataFrame):
    """1. All guards average at least 12.1 points per game."""
    guards = df[df["position"] == "guard"]
    condition = guards["points_per_game"] >= 12.1
    truth = condition.all()
    if truth:
        expl = f"All {len(guards)} guards have ≥12.1 PPG."
    else:
        viol = guards[~condition]
        expl = f"{len(viol)} guard(s) below 12.1 PPG (min: {viol['points_per_game'].min():.2f})."
    return truth, expl

def stmt_2(df: pd.DataFrame):
    """2. No center averages more than 8 assists per game."""
    centers = df[df["position"] == "center"]
    condition = centers["assists_per_game"] <= 8
    truth = condition.all()
    if truth:
        expl = f"All {len(centers)} centers have ≤8 APG."
    else:
        viol = centers[~condition]
        expl = f"{len(viol)} center(s) exceed 8 APG (max: {viol['assists_per_game'].max():.2f})."
    return truth, expl

def stmt_3(df: pd.DataFrame):
    """3. There exists at least one forward who averages at least 11 rebounds per game."""
    forwards = df[df["position"] == "forward"]
    condition = forwards["rebounds_per_game"] >= 11
    truth = condition.any()
    if truth:
        count = condition.sum()
        expl = f"{count} forward(s) meet the ≥11 RPG requirement."
    else:
        expl = "No forward has ≥11 RPG."
    return truth, expl

def stmt_4(df: pd.DataFrame):
    """4. Most players average more than 30 minutes per game."""
    condition = df["minutes_per_game"] > 30
    proportion = condition.mean()
    truth = proportion > 0.5
    expl = f"{proportion:.1%} of players exceed 30 MPG."
    return truth, expl

def stmt_5(df: pd.DataFrame):
    """5. If a guard is older than 28, then they average at least 14 points per game."""
    guards = df[df["position"] == "guard"]
    subset = guards[guards["age"] > 28]
    condition = subset["points_per_game"] >= 14
    truth = condition.all()
    if truth:
        expl = f"All {len(subset)} guards >28 yr have ≥14 PPG."
    else:
        viol = subset[~condition]
        expl = f"{len(viol)} guard(s) >28 yr below 14 PPG (min: {viol['points_per_game'].min():.2f})."
    return truth, expl

def stmt_6(df: pd.DataFrame):
    """6. All players aged 22 have points per game above 14."""
    aged_22 = df[df["age"] == 22]
    condition = aged_22["points_per_game"] > 14
    truth = condition.all()
    if truth:
        expl = f"All {len(aged_22)} players aged 22 have >14 PPG."
    else:
        viol = aged_22[~condition]
        expl = f"{len(viol)} player(s) aged 22 not >14 PPG (max: {viol['points_per_game'].max():.2f})."
    return truth, expl

def stmt_7(df: pd.DataFrame):
    """7. No player with fewer than 5 rebounds per game averages more than 25 points per game."""
    low_reb = df[df["rebounds_per_game"] < 5]
    condition = low_reb["points_per_game"] <= 25
    truth = condition.all()
    if truth:
        expl = f"All {len(low_reb)} low‑reb players stay ≤25 PPG."
    else:
        viol = low_reb[~condition]
        expl = f"{len(viol)} low‑reb player(s) exceed 25 PPG (max: {viol['points_per_game'].max():.2f})."
    return truth, expl

def stmt_8(df: pd.DataFrame):
    """8. The player with the highest points per game is a guard."""
    max_ppg = df["points_per_game"].max()
    top_players = df[df["points_per_game"] == max_ppg]
    condition = top_players["position"] == "guard"
    truth = condition.all()
    if truth:
        expl = f"Top scorer(s) ({len(top_players)}) are guard(s)."
    else:
        expl = f"Top scorer(s) include non‑guard position(s): {', '.join(top_players[~condition]['position'].unique())}."
    return truth, expl

def stmt_9(df: pd.DataFrame):
    """9. There exists at least one center who averages more than 6 rebounds per game."""
    centers = df[df["position"] == "center"]
    condition = centers["rebounds_per_game"] > 6
    truth = condition.any()
    if truth:
        expl = f"{condition.sum()} center(s) have >6 RPG."
    else:
        expl = "No center exceeds 6 RPG."
    return truth, expl

def stmt_10(df: pd.DataFrame):
    """10. All forwards have at least 4 assists per game."""
    forwards = df[df["position"] == "forward"]
    condition = forwards["assists_per_game"] >= 4
    truth = condition.all()
    if truth:
        expl = f"All {len(forwards)} forwards have ≥4 APG."
    else:
        viol = forwards[~condition]
        expl = f"{len(viol)} forward(s) below 4 APG (min: {viol['assists_per_game'].min():.2f})."
    return truth, expl

def stmt_11(df: pd.DataFrame):
    """11. No guard averages fewer than 1.5 assists per game."""
    guards = df[df["position"] == "guard"]
    condition = guards["assists_per_game"] >= 1.5
    truth = condition.all()
    if truth:
        expl = f"All {len(guards)} guards have ≥1.5 APG."
    else:
        viol = guards[~condition]
        expl = f"{len(viol)} guard(s) below 1.5 APG (min: {viol['assists_per_game'].min():.2f})."
    return truth, expl

def stmt_12(df: pd.DataFrame):
    """12. If a player averages more than 22 points per game, then they are either a guard or a center."""
    high_ppg = df[df["points_per_game"] > 22]
    condition = high_ppg["position"].isin(["guard", "center"])
    truth = condition.all()
    if truth:
        expl = f"All {len(high_ppg)} players >22 PPG are guard or center."
    else:
        viol = high_ppg[~condition]
        expl = f"{len(viol)} high‑scorer(s) are not guard/center (positions: {', '.join(viol['position'].unique())})."
    return truth, expl

def stmt_13(df: pd.DataFrame):
    """13. Most guards have at least 5 assists per game."""
    guards = df[df["position"] == "guard"]
    condition = guards["assists_per_game"] >= 5
    proportion = condition.mean()
    truth = proportion > 0.5
    expl = f"{proportion:.1%} of guards have ≥5 APG."
    return truth, expl

def stmt_14(df: pd.DataFrame):
    """14. The average minutes per game for centers is greater than 31."""
    centers = df[df["position"] == "center"]
    avg_min = centers["minutes_per_game"].mean()
    truth = avg_min > 31
    expl = f"Center average MPG = {avg_min:.2f}."
    return truth, expl

def stmt_15(df: pd.DataFrame):
    """15. There exists at least one player who averages exactly 7.0 assists per game."""
    condition = df["assists_per_game"] == 7.0
    truth = condition.any()
    if truth:
        expl = f"{condition.sum()} player(s) have exactly 7.0 APG."
    else:
        expl = "No player has exactly 7.0 APG."
    return truth, expl

def stmt_16(df: pd.DataFrame):
    """16. All players with more than 70 games played have at least 4.4 rebounds per game."""
    subset = df[df["games_played"] > 70]
    condition = subset["rebounds_per_game"] >= 4.4
    truth = condition.all()
    if truth:
        expl = f"All {len(subset)} players >70 games have ≥4.4 RPG."
    else:
        viol = subset[~condition]
        expl = f"{len(viol)} player(s) >70 games below 4.4 RPG (min: {viol['rebounds_per_game'].min():.2f})."
    return truth, expl

def stmt_17(df: pd.DataFrame):
    """17. No forward averages less than 25 minutes per game."""
    forwards = df[df["position"] == "forward"]
    condition = forwards["minutes_per_game"] >= 25
    truth = condition.all()
    if truth:
        expl = f"All {len(forwards)} forwards have ≥25 MPG."
    else:
        viol = forwards[~condition]
        expl = f"{len(viol)} forward(s) below 25 MPG (min: {viol['minutes_per_game'].min():.2f})."
    return truth, expl

def stmt_18(df: pd.DataFrame):
    """18. If a player is younger than 25, then they average at least 14 points per game."""
    young = df[df["age"] < 25]
    condition = young["points_per_game"] >= 14
    truth = condition.all()
    if truth:
        expl = f"All {len(young)} players <25 yr have ≥14 PPG."
    else:
        viol = young[~condition]
        expl = f"{len(viol)} young player(s) below 14 PPG (min: {viol['points_per_game'].min():.2f})."
    return truth, expl

def stmt_19(df: pd.DataFrame):
    """19. The player with the most rebounds per game is a guard."""
    max_rpg = df["rebounds_per_game"].max()
    top_players = df[df["rebounds_per_game"] == max_rpg]
    condition = top_players["position"] == "guard"
    truth = condition.all()
    if truth:
        expl = f"Top rebounder(s) ({len(top_players)}) are guard(s)."
    else:
        expl = f"Top rebounder(s) include non‑guard position(s): {', '.join(top_players[~condition]['position'].unique())}."
    return truth, expl

def stmt_20(df: pd.DataFrame):
    """20. Most players have points per game between 12 and 20 inclusive."""
    condition = df["points_per_game"].between(12, 20, inclusive="both")
    proportion = condition.mean()
    truth = proportion > 0.5
    expl = f"{proportion:.1%} of players fall in 12‑20 PPG range."
    return truth, expl

def main():
    df = pd.read_csv("./GPT-3-Tables/table_96.csv")
    # Standardize column types
    numeric_cols = ["age", "games_played", "minutes_per_game", "points_per_game", "assists_per_game", "rebounds_per_game"]
    for col in numeric_cols:
        df[col] = pd.to_numeric(df[col], errors="coerce")
    # Standardize position strings
    df["position"] = df["position"].astype(str).str.lower().str.strip()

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