import pandas as pd

def print_result(statement_no: int, description: str, truth: bool, explanation: str):
    status = "TRUE" if truth else "FALSE"
    print(f"\nStatement {statement_no}: {status}")
    print(f"  - {description}")
    print(f"  - Explanation: {explanation}")

def stmt_1(df: pd.DataFrame):
    """1. All forwards have rebounds per game of at least 5.6."""
    forwards = df[df["position"].str.contains("Forward", case=False, na=False)]
    condition = forwards["rebounds_per_game"] >= 5.6
    truth = condition.all()
    if truth:
        expl = f"All {len(forwards)} forwards have rebounds >= 5.6."
    else:
        viol = forwards[~condition]
        ids = ", ".join(viol["player_id"].astype(str).tolist())
        expl = f"{len(viol)} forwards violate the rule (player_id: {ids})."
    return truth, expl

def stmt_2(df: pd.DataFrame):
    """2. No center records assists per game greater than 7."""
    centers = df[df["position"].str.contains("Center", case=False, na=False)]
    condition = centers["assists_per_game"] <= 7
    truth = condition.all()
    if truth:
        expl = f"No center has assists > 7."
    else:
        viol = centers[~condition]
        ids = ", ".join(viol["player_id"].astype(str).tolist())
        expl = f"{len(viol)} centers exceed 7 assists (player_id: {ids})."
    return truth, expl

def stmt_3(df: pd.DataFrame):
    """3. Most players (more than half) have rebounds per game of at least 6."""
    total = len(df)
    count = (df["rebounds_per_game"] >= 6).sum()
    truth = count > total / 2
    expl = f"{count} of {total} players have rebounds >= 6."
    return truth, expl

def stmt_4(df: pd.DataFrame):
    """4. The highest points per game in the table is 24.3, achieved by player PL076004."""
    max_ppg = df["points_per_game"].max()
    players_max = df[df["points_per_game"] == max_ppg]["player_id"].astype(str).tolist()
    truth = abs(max_ppg - 24.3) < 1e-6 and "PL076004" in players_max
    expl = f"Actual max PPG = {max_ppg} (players: {', '.join(players_max)})."
    return truth, expl

def stmt_5(df: pd.DataFrame):
    """5. There exists at least one guard older than 30 who averages more than 5 assists per game."""
    guards = df[df["position"].str.contains("Guard", case=False, na=False)]
    condition = (guards["age"] > 30) & (guards["assists_per_game"] > 5)
    truth = condition.any()
    if truth:
        ids = ", ".join(guards[condition]["player_id"].astype(str).tolist())
        expl = f"Guard(s) meeting criteria: {ids}."
    else:
        expl = "No guard older than 30 with >5 assists found."
    return truth, expl

def stmt_6(df: pd.DataFrame):
    """6. All players younger than 22 have points per game below 22.5."""
    younger = df[df["age"] < 22]
    condition = younger["points_per_game"] < 22.5
    truth = condition.all()
    if truth:
        expl = f"All {len(younger)} players <22 have PPG < 22.5."
    else:
        viol = younger[~condition]
        ids = ", ".join(viol["player_id"].astype(str).tolist())
        expl = f"{len(viol)} players violate (player_id: {ids})."
    return truth, expl

def stmt_7(df: pd.DataFrame):
    """7. If a player is a center and is 22 years old, then they have at least 10.2 rebounds per game."""
    centers22 = df[
        (df["position"].str.contains("Center", case=False, na=False)) &
        (df["age"] == 22)
    ]
    condition = centers22["rebounds_per_game"] >= 10.2
    truth = condition.all()
    if truth:
        expl = f"All {len(centers22)} centers aged 22 meet the rebound threshold."
    else:
        viol = centers22[~condition]
        ids = ", ".join(viol["player_id"].astype(str).tolist())
        expl = f"{len(viol)} center(s) aged 22 violate (player_id: {ids})."
    return truth, expl

def stmt_8(df: pd.DataFrame):
    """8. Most centers (at least five) have minutes per game above 28."""
    centers = df[df["position"].str.contains("Center", case=False, na=False)]
    total = len(centers)
    count_above = (centers["minutes_per_game"] > 28).sum()
    truth = (total >= 5) and (count_above > total / 2)
    expl = f"{count_above} of {total} centers have minutes > 28."
    return truth, expl

def stmt_9(df: pd.DataFrame):
    """9. The average points per game for guards exceeds 18."""
    guards = df[df["position"].str.contains("Guard", case=False, na=False)]
    avg = guards["points_per_game"].mean()
    truth = avg > 18
    expl = f"Average PPG for guards = {avg:.2f}."
    return truth, expl

def stmt_10(df: pd.DataFrame):
    """10. All players with rebounds per game above 10 have points per game of at least 12.8."""
    high_reb = df[df["rebounds_per_game"] > 10]
    condition = high_reb["points_per_game"] >= 12.8
    truth = condition.all()
    if truth:
        expl = f"All {len(high_reb)} players with rebounds >10 meet the PPG threshold."
    else:
        viol = high_reb[~condition]
        ids = ", ".join(viol["player_id"].astype(str).tolist())
        expl = f"{len(viol)} player(s) violate (player_id: {ids})."
    return truth, expl

def stmt_11(df: pd.DataFrame):
    """11. No guard has rebounds per game below 4.9."""
    guards = df[df["position"].str.contains("Guard", case=False, na=False)]
    condition = guards["rebounds_per_game"] >= 4.9
    truth = condition.all()
    if truth:
        expl = f"All {len(guards)} guards have rebounds >= 4.9."
    else:
        viol = guards[~condition]
        ids = ", ".join(viol["player_id"].astype(str).tolist())
        expl = f"{len(viol)} guard(s) violate (player_id: {ids})."
    return truth, expl

def stmt_12(df: pd.DataFrame):
    """12. If a player is older than 33, then they score fewer than 22.5 points per game."""
    older = df[df["age"] > 33]
    condition = older["points_per_game"] < 22.5
    truth = condition.all()
    if truth:
        expl = f"All {len(older)} players >33 have PPG < 22.5."
    else:
        viol = older[~condition]
        ids = ", ".join(viol["player_id"].astype(str).tolist())
        expl = f"{len(viol)} player(s) violate (player_id: {ids})."
    return truth, expl

def stmt_13(df: pd.DataFrame):
    """13. Most players have minutes per game greater than 28."""
    total = len(df)
    count = (df["minutes_per_game"] > 28).sum()
    truth = count > total / 2
    expl = f"{count} of {total} players have minutes > 28."
    return truth, expl

def stmt_14(df: pd.DataFrame):
    """14. There exists at least one center with assists per game above 6."""
    centers = df[df["position"].str.contains("Center", case=False, na=False)]
    condition = centers["assists_per_game"] > 6
    truth = condition.any()
    if truth:
        ids = ", ".join(centers[condition]["player_id"].astype(str).tolist())
        expl = f"Center(s) meeting criteria: {ids}."
    else:
        expl = "No center has assists > 6."
    return truth, expl

def stmt_15(df: pd.DataFrame):
    """15. All players with points per game of at least 22.5 are either guards or centers."""
    high_ppg = df[df["points_per_game"] >= 22.5]
    condition = high_ppg["position"].str.contains("Guard|Center", case=False, na=False, regex=True)
    truth = condition.all()
    if truth:
        expl = f"All {len(high_ppg)} high‑scoring players are Guard or Center."
    else:
        viol = high_ppg[~condition]
        ids = ", ".join(viol["player_id"].astype(str).tolist())
        expl = f"{len(viol)} player(s) violate (player_id: {ids})."
    return truth, expl

def stmt_16(df: pd.DataFrame):
    """16. No forward has minutes per game below 28."""
    forwards = df[df["position"].str.contains("Forward", case=False, na=False)]
    condition = forwards["minutes_per_game"] >= 28
    truth = condition.all()
    if truth:
        expl = f"All {len(forwards)} forwards have minutes >= 28."
    else:
        viol = forwards[~condition]
        ids = ", ".join(viol["player_id"].astype(str).tolist())
        expl = f"{len(viol)} forward(s) violate (player_id: {ids})."
    return truth, expl

def stmt_17(df: pd.DataFrame):
    """17. If a player averages more than 6 assists per game, then they are younger than 35."""
    high_ast = df[df["assists_per_game"] > 6]
    condition = high_ast["age"] < 35
    truth = condition.all()
    if truth:
        expl = f"All {len(high_ast)} players with >6 assists are younger than 35."
    else:
        viol = high_ast[~condition]
        ids = ", ".join(viol["player_id"].astype(str).tolist())
        expl = f"{len(viol)} player(s) violate (player_id: {ids})."
    return truth, expl

def stmt_18(df: pd.DataFrame):
    """18. Most players have points per game above 15."""
    total = len(df)
    count = (df["points_per_game"] > 15).sum()
    truth = count > total / 2
    expl = f"{count} of {total} players have PPG > 15."
    return truth, expl

def stmt_19(df: pd.DataFrame):
    """19. All guards have rebounds per game of at least 4.9."""
    # Same logic as stmt_11
    guards = df[df["position"].str.contains("Guard", case=False, na=False)]
    condition = guards["rebounds_per_game"] >= 4.9
    truth = condition.all()
    if truth:
        expl = f"All {len(guards)} guards have rebounds >= 4.9."
    else:
        viol = guards[~condition]
        ids = ", ".join(viol["player_id"].astype(str).tolist())
        expl = f"{len(viol)} guard(s) violate (player_id: {ids})."
    return truth, expl

def stmt_20(df: pd.DataFrame):
    """20. All centers aged 27 or older have rebounds per game of at least 4.6."""
    centers27 = df[
        (df["position"].str.contains("Center", case=False, na=False)) &
        (df["age"] >= 27)
    ]
    condition = centers27["rebounds_per_game"] >= 4.6
    truth = condition.all()
    if truth:
        expl = f"All {len(centers27)} centers aged >=27 meet rebound threshold."
    else:
        viol = centers27[~condition]
        ids = ", ".join(viol["player_id"].astype(str).tolist())
        expl = f"{len(viol)} center(s) violate (player_id: {ids})."
    return truth, expl

def main():
    df = pd.read_csv("./GPT-3-Tables/table_76.csv")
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