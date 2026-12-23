import pandas as pd

def print_result(statement_no: int, description: str, truth: bool, explanation: str):
    status = "TRUE" if truth else "FALSE"
    print(f"\nStatement {statement_no}: {status}")
    print(f"  - {description}")
    print(f"  - Explanation: {explanation}")

def _position_mask(df: pd.DataFrame, keyword: str) -> pd.Series:
    """Return boolean mask for rows whose position contains the given keyword (case‑insensitive)."""
    return df["position"].astype(str).str.contains(keyword, case=False, na=False)

def stmt_1(df: pd.DataFrame):
    """1. All centers have at least 3.8 rebounds per game."""
    mask = _position_mask(df, "C")
    centers = df[mask]
    condition = centers["rebounds_per_game"] >= 3.8
    truth = condition.all()
    if truth:
        expl = f"All {len(centers)} centers have rebounds ≥ 3.8."
    else:
        viol = centers[~condition]
        expl = f"{len(viol)} centers violate (min rebounds: {viol['rebounds_per_game'].min():.2f})."
    return truth, expl

def stmt_2(df: pd.DataFrame):
    """2. There exists a forward who averages more than 19 points per game."""
    mask = _position_mask(df, "F")
    forwards = df[mask]
    condition = forwards["points_per_game"] > 19
    truth = condition.any()
    if truth:
        expl = f"Found {condition.sum()} forward(s) with >19 PPG."
    else:
        expl = "No forward exceeds 19 points per game."
    return truth, expl

def stmt_3(df: pd.DataFrame):
    """3. Most players average more than 25 minutes per game."""
    condition = df["minutes_per_game"] > 25
    prop = condition.mean()
    truth = prop > 0.5
    expl = f"{prop:.1%} of players exceed 25 MPG."
    return truth, expl

def stmt_4(df: pd.DataFrame):
    """4. No guard averages fewer than 14 points per game."""
    mask = _position_mask(df, "G")
    guards = df[mask]
    condition = guards["points_per_game"] >= 14
    truth = condition.all()
    if truth:
        expl = f"All {len(guards)} guards have ≥14 PPG."
    else:
        viol = guards[~condition]
        expl = f"{len(viol)} guard(s) below 14 PPG (min: {viol['points_per_game'].min():.2f})."
    return truth, expl

def stmt_5(df: pd.DataFrame):
    """5. If a player is a forward older than 30, then they have at least 3.7 assists per game."""
    mask = _position_mask(df, "F") & (df["age"] > 30)
    subset = df[mask]
    condition = subset["assists_per_game"] >= 3.7
    truth = condition.all()
    if truth:
        expl = f"All {len(subset)} forwards >30 have ≥3.7 APG."
    else:
        viol = subset[~condition]
        expl = f"{len(viol)} forward(s) >30 violate (min APG: {viol['assists_per_game'].min():.2f})."
    return truth, expl

def stmt_6(df: pd.DataFrame):
    """6. If a player averages more than 23 points per game, then they are a center."""
    high_scorers = df[df["points_per_game"] > 23]
    is_center = _position_mask(df, "C")
    condition = is_center[high_scorers.index]
    truth = condition.all()
    if truth:
        expl = f"All {len(high_scorers)} players >23 PPG are centers."
    else:
        viol = high_scorers[~condition]
        expl = f"{len(viol)} player(s) >23 PPG are not centers (positions: {', '.join(viol['position'].unique())})."
    return truth, expl

def stmt_7(df: pd.DataFrame):
    """7. All players with rebounds per game above 8 also have points per game above 17."""
    subset = df[df["rebounds_per_game"] > 8]
    condition = subset["points_per_game"] > 17
    truth = condition.all()
    if truth:
        expl = f"All {len(subset)} players with >8 rebounds have >17 PPG."
    else:
        viol = subset[~condition]
        expl = f"{len(viol)} player(s) violate (min PPG: {viol['points_per_game'].min():.2f})."
    return truth, expl

def stmt_8(df: pd.DataFrame):
    """8. There exists a player aged 20 who records at least 7 assists per game."""
    subset = df[df["age"] == 20]
    condition = subset["assists_per_game"] >= 7
    truth = condition.any()
    if truth:
        expl = f"{condition.sum()} player(s) age 20 have ≥7 APG."
    else:
        expl = "No 20‑year‑old player reaches 7 assists per game."
    return truth, expl

def stmt_9(df: pd.DataFrame):
    """9. Most centers have minutes per game above 26."""
    mask = _position_mask(df, "C")
    centers = df[mask]
    condition = centers["minutes_per_game"] > 26
    prop = condition.mean()
    truth = prop > 0.5
    expl = f"{prop:.1%} of centers exceed 26 MPG."
    return truth, expl

def stmt_10(df: pd.DataFrame):
    """10. If a player is younger than 24, then they have rebounds per game at least 4.1."""
    subset = df[df["age"] < 24]
    condition = subset["rebounds_per_game"] >= 4.1
    truth = condition.all()
    if truth:
        expl = f"All {len(subset)} players <24 have ≥4.1 rebounds."
    else:
        viol = subset[~condition]
        expl = f"{len(viol)} player(s) <24 violate (min rebounds: {viol['rebounds_per_game'].min():.2f})."
    return truth, expl

def stmt_11(df: pd.DataFrame):
    """11. All players who play at least 75 games have points per game above 17."""
    subset = df[df["games_played"] >= 75]
    condition = subset["points_per_game"] > 17
    truth = condition.all()
    if truth:
        expl = f"All {len(subset)} players with ≥75 games have >17 PPG."
    else:
        viol = subset[~condition]
        expl = f"{len(viol)} player(s) violate (min PPG: {viol['points_per_game'].min():.2f})."
    return truth, expl

def stmt_12(df: pd.DataFrame):
    """12. There exists a center who averages fewer than 2 assists per game."""
    mask = _position_mask(df, "C")
    centers = df[mask]
    condition = centers["assists_per_game"] < 2
    truth = condition.any()
    if truth:
        expl = f"{condition.sum()} center(s) have <2 APG."
    else:
        expl = "No center averages fewer than 2 assists per game."
    return truth, expl

def stmt_13(df: pd.DataFrame):
    """13. Most players have assists per game between 4 and 7 inclusive."""
    condition = df["assists_per_game"].between(4, 7, inclusive="both")
    prop = condition.mean()
    truth = prop > 0.5
    expl = f"{prop:.1%} of players have APG in [4,7]."
    return truth, expl

def stmt_14(df: pd.DataFrame):
    """14. If a player is a guard, then their minutes per game are at least 25.3."""
    mask = _position_mask(df, "G")
    guards = df[mask]
    condition = guards["minutes_per_game"] >= 25.3
    truth = condition.all()
    if truth:
        expl = f"All {len(guards)} guards have ≥25.3 MPG."
    else:
        viol = guards[~condition]
        expl = f"{len(viol)} guard(s) violate (min MPG: {viol['minutes_per_game'].min():.2f})."
    return truth, expl

def stmt_15(df: pd.DataFrame):
    """15. All players with points per game above 23 are centers."""
    # Same logic as stmt_6 (redundant but kept separate)
    return stmt_6(df)

def stmt_16(df: pd.DataFrame):
    """16. There exists a forward who records at least 9 rebounds per game."""
    mask = _position_mask(df, "F")
    forwards = df[mask]
    condition = forwards["rebounds_per_game"] >= 9
    truth = condition.any()
    if truth:
        expl = f"{condition.sum()} forward(s) have ≥9 rebounds."
    else:
        expl = "No forward reaches 9 rebounds per game."
    return truth, expl

def stmt_17(df: pd.DataFrame):
    """17. If a player averages at least 8 rebounds per game, then they are either a forward or a center."""
    subset = df[df["rebounds_per_game"] >= 8]
    is_forward = _position_mask(df, "F")
    is_center = _position_mask(df, "C")
    condition = is_forward[subset.index] | is_center[subset.index]
    truth = condition.all()
    if truth:
        expl = f"All {len(subset)} players with ≥8 rebounds are forwards or centers."
    else:
        viol = subset[~condition]
        expl = f"{len(viol)} player(s) violate (positions: {', '.join(viol['position'].unique())})."
    return truth, expl

def stmt_18(df: pd.DataFrame):
    """18. No player older than 31 averages fewer than 14 points per game."""
    subset = df[df["age"] > 31]
    condition = subset["points_per_game"] >= 14
    truth = condition.all()
    if truth:
        expl = f"All {len(subset)} players >31 have ≥14 PPG."
    else:
        viol = subset[~condition]
        expl = f"{len(viol)} player(s) >31 violate (min PPG: {viol['points_per_game'].min():.2f})."
    return truth, expl

def stmt_19(df: pd.DataFrame):
    """19. Most players have games played at least 60."""
    condition = df["games_played"] >= 60
    prop = condition.mean()
    truth = prop > 0.5
    expl = f"{prop:.1%} of players have ≥60 games."
    return truth, expl

def stmt_20(df: pd.DataFrame):
    """20. If a player’s minutes per game exceed 34, then they are either a forward or a center."""
    subset = df[df["minutes_per_game"] > 34]
    is_forward = _position_mask(df, "F")
    is_center = _position_mask(df, "C")
    condition = is_forward[subset.index] | is_center[subset.index]
    truth = condition.all()
    if truth:
        expl = f"All {len(subset)} players >34 MPG are forwards or centers."
    else:
        viol = subset[~condition]
        expl = f"{len(viol)} player(s) violate (positions: {', '.join(viol['position'].unique())})."
    return truth, expl

def main():
    df = pd.read_csv("./GPT-3-Tables/table_66.csv")
    # Convert numeric columns safely
    numeric_cols = ["age", "games_played", "minutes_per_game", "points_per_game",
                    "assists_per_game", "rebounds_per_game"]
    for col in numeric_cols:
        df[col] = pd.to_numeric(df[col], errors="coerce")
    checks = [
        (1, stmt_1), (2, stmt_2), (3, stmt_3), (4, stmt_4), (5, stmt_5),
        (6, stmt_6), (7, stmt_7), (8, stmt_8), (9, stmt_9), (10, stmt_10),
        (11, stmt_11), (12, stmt_12), (13, stmt_13), (14, stmt_14), (15, stmt_15),
        (16, stmt_16), (17, stmt_17), (18, stmt_18), (19, stmt_19), (20, stmt_20)
    ]
    for num, func in checks:
        truth, explanation = func(df)
        print_result(num, func.__doc__.strip(), truth, explanation)

if __name__ == "__main__":
    main()