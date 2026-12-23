import pandas as pd

def print_result(statement_no: int, description: str, truth: bool, explanation: str):
    status = "TRUE" if truth else "FALSE"
    print(f"\nStatement {statement_no}: {status}")
    print(f"  - {description}")
    print(f"  - Explanation: {explanation}")

def stmt_1(df: pd.DataFrame):
    """1. All guards average at least 6.6 rebounds per game."""
    guards = df[df["position"].str.lower() == "guard"]
    condition = guards["rebounds_per_game"] >= 6.6
    truth = condition.all()
    if truth:
        expl = f"All {len(guards)} guards have rebounds >= 6.6."
    else:
        viol = guards[~condition]
        expl = f"{len(viol)} guard(s) have rebounds below 6.6 (values: {', '.join(map(str, viol['rebounds_per_game'].tolist()))})."
    return truth, expl

def stmt_2(df: pd.DataFrame):
    """2. There exists at least one forward who scores more than 24 points per game."""
    forwards = df[df["position"].str.lower() == "forward"]
    condition = forwards["points_per_game"] > 24
    truth = condition.any()
    if truth:
        expl = f"At least one forward exceeds 24 PPG (e.g., {forwards[condition].iloc[0]['player_id']})."
    else:
        expl = "No forward exceeds 24 points per game."
    return truth, expl

def stmt_3(df: pd.DataFrame):
    """3. Most players have points per game above 15."""
    total = len(df)
    above = (df["points_per_game"] > 15).sum()
    truth = above > total / 2
    expl = f"{above}/{total} players ({above/total:.1%}) have >15 PPG."
    return truth, expl

def stmt_4(df: pd.DataFrame):
    """4. If a player is a guard, then they have at least 1.4 assists per game."""
    guards = df[df["position"].str.lower() == "guard"]
    condition = guards["assists_per_game"] >= 1.4
    truth = condition.all()
    if truth:
        expl = f"All {len(guards)} guards have assists >= 1.4."
    else:
        viol = guards[~condition]
        expl = f"{len(viol)} guard(s) have assists below 1.4 (values: {', '.join(map(str, viol['assists_per_game'].tolist()))})."
    return truth, expl

def stmt_5(df: pd.DataFrame):
    """5. No forward averages more than 12 rebounds per game."""
    forwards = df[df["position"].str.lower() == "forward"]
    condition = forwards["rebounds_per_game"] <= 12
    truth = condition.all()
    if truth:
        expl = f"No forward exceeds 12 rebounds per game."
    else:
        viol = forwards[~condition]
        expl = f"{len(viol)} forward(s) exceed 12 rebounds (values: {', '.join(map(str, viol['rebounds_per_game'].tolist()))})."
    return truth, expl

def stmt_6(df: pd.DataFrame):
    """6. There exists at least one player who played all 78 games."""
    condition = df["games_played"] == 78
    truth = condition.any()
    if truth:
        expl = f"Player(s) {', '.join(df[condition]['player_id'].astype(str).tolist())} played all 78 games."
    else:
        expl = "No player played all 78 games."
    return truth, expl

def stmt_7(df: pd.DataFrame):
    """7. All players older than 30 have points per game of at least 15."""
    older = df[df["age"] > 30]
    condition = older["points_per_game"] >= 15
    truth = condition.all()
    if truth:
        expl = f"All {len(older)} players >30 have >=15 PPG."
    else:
        viol = older[~condition]
        expl = f"{len(viol)} player(s) >30 have <15 PPG (values: {', '.join(map(str, viol['points_per_game'].tolist()))})."
    return truth, expl

def stmt_8(df: pd.DataFrame):
    """8. If a player averages more than 5 assists per game, then they are either a center or a guard."""
    high_ast = df[df["assists_per_game"] > 5]
    condition = high_ast["position"].str.lower().isin(["center", "guard"])
    truth = condition.all()
    if truth:
        expl = f"All {len(high_ast)} players with >5 assists are centers or guards."
    else:
        viol = high_ast[~condition]
        expl = f"{len(viol)} player(s) with >5 assists are not center/guard (positions: {', '.join(viol['position'].tolist())})."
    return truth, expl

def stmt_9(df: pd.DataFrame):
    """9. Most players have minutes per game above 25."""
    total = len(df)
    above = (df["minutes_per_game"] > 25).sum()
    truth = above > total / 2
    expl = f"{above}/{total} players ({above/total:.1%}) have >25 minutes per game."
    return truth, expl

def stmt_10(df: pd.DataFrame):
    """10. There exists at least one guard who averages more than 10 rebounds per game."""
    guards = df[df["position"].str.lower() == "guard"]
    condition = guards["rebounds_per_game"] > 10
    truth = condition.any()
    if truth:
        expl = f"Guard(s) {', '.join(guards[condition]['player_id'].astype(str).tolist())} exceed 10 rebounds."
    else:
        expl = "No guard exceeds 10 rebounds per game."
    return truth, expl

def stmt_11(df: pd.DataFrame):
    """11. All players with minutes per game above 34 have at least 1.7 assists per game."""
    high_min = df[df["minutes_per_game"] > 34]
    condition = high_min["assists_per_game"] >= 1.7
    truth = condition.all()
    if truth:
        expl = f"All {len(high_min)} players >34 minutes have >=1.7 assists."
    else:
        viol = high_min[~condition]
        expl = f"{len(viol)} player(s) >34 minutes have <1.7 assists (values: {', '.join(map(str, viol['assists_per_game'].tolist()))})."
    return truth, expl

def stmt_12(df: pd.DataFrame):
    """12. If a player is younger than 25, then they have points per game less than 24."""
    young = df[df["age"] < 25]
    condition = young["points_per_game"] < 24
    truth = condition.all()
    if truth:
        expl = f"All {len(young)} players <25 have <24 PPG."
    else:
        viol = young[~condition]
        expl = f"{len(viol)} player(s) <25 have >=24 PPG (values: {', '.join(map(str, viol['points_per_game'].tolist()))})."
    return truth, expl

def stmt_13(df: pd.DataFrame):
    """13. No player older than 33 has minutes per game below 30."""
    older = df[df["age"] > 33]
    condition = older["minutes_per_game"] >= 30
    truth = condition.all()
    if truth:
        expl = f"No player >33 has minutes <30."
    else:
        viol = older[~condition]
        expl = f"{len(viol)} player(s) >33 have minutes <30 (values: {', '.join(map(str, viol['minutes_per_game'].tolist()))})."
    return truth, expl

def stmt_14(df: pd.DataFrame):
    """14. There exists at least one forward with assists per game above 4.0."""
    forwards = df[df["position"].str.lower() == "forward"]
    condition = forwards["assists_per_game"] > 4.0
    truth = condition.any()
    if truth:
        expl = f"Forward(s) {', '.join(forwards[condition]['player_id'].astype(str).tolist())} have >4 assists."
    else:
        expl = "No forward has assists >4.0."
    return truth, expl

def stmt_15(df: pd.DataFrame):
    """15. Most guards have rebounds per game above 8."""
    guards = df[df["position"].str.lower() == "guard"]
    total = len(guards)
    above = (guards["rebounds_per_game"] > 8).sum()
    truth = above > total / 2
    expl = f"{above}/{total} guards ({above/total:.1%}) have >8 rebounds."
    return truth, expl

def stmt_16(df: pd.DataFrame):
    """16. All players with points per game above 25 also have assists per game above 4."""
    high_pts = df[df["points_per_game"] > 25]
    condition = high_pts["assists_per_game"] > 4
    truth = condition.all()
    if truth:
        expl = f"All {len(high_pts)} players >25 PPG have >4 assists."
    else:
        viol = high_pts[~condition]
        expl = f"{len(viol)} player(s) >25 PPG have <=4 assists (values: {', '.join(map(str, viol['assists_per_game'].tolist()))})."
    return truth, expl

def stmt_17(df: pd.DataFrame):
    """17. If a player’s assists per game are below 2, then they have points per game below 24."""
    low_ast = df[df["assists_per_game"] < 2]
    condition = low_ast["points_per_game"] < 24
    truth = condition.all()
    if truth:
        expl = f"All {len(low_ast)} players with <2 assists have <24 PPG."
    else:
        viol = low_ast[~condition]
        expl = f"{len(viol)} player(s) with <2 assists have >=24 PPG (values: {', '.join(map(str, viol['points_per_game'].tolist()))})."
    return truth, expl

def stmt_18(df: pd.DataFrame):
    """18. There exists at least one center who averages more than 10 rebounds per game."""
    centers = df[df["position"].str.lower() == "center"]
    condition = centers["rebounds_per_game"] > 10
    truth = condition.any()
    if truth:
        expl = f"Center(s) {', '.join(centers[condition]['player_id'].astype(str).tolist())} exceed 10 rebounds."
    else:
        expl = "No center exceeds 10 rebounds per game."
    return truth, expl

def stmt_19(df: pd.DataFrame):
    """19. Most players have games played of at least 70."""
    total = len(df)
    above = (df["games_played"] >= 70).sum()
    truth = above > total / 2
    expl = f"{above}/{total} players ({above/total:.1%}) have >=70 games played."
    return truth, expl

def stmt_20(df: pd.DataFrame):
    """20. All forwards are older than 20."""
    forwards = df[df["position"].str.lower() == "forward"]
    condition = forwards["age"] > 20
    truth = condition.all()
    if truth:
        expl = f"All {len(forwards)} forwards are older than 20."
    else:
        viol = forwards[~condition]
        expl = f"{len(viol)} forward(s) are 20 or younger (ages: {', '.join(map(str, viol['age'].tolist()))})."
    return truth, expl

def main():
    df = pd.read_csv("./GPT-3-Tables/table_26.csv")
    # Convert numeric columns
    numeric_cols = ["age", "games_played", "minutes_per_game", "points_per_game",
                    "assists_per_game", "rebounds_per_game"]
    for col in numeric_cols:
        if col in df.columns:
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