import pandas as pd

def print_result(statement_no: int, description: str, truth: bool, explanation: str):
    status = "TRUE" if truth else "FALSE"
    print(f"\nStatement {statement_no}: {status}")
    print(f"  - {description}")
    print(f"  - Explanation: {explanation}")

def stmt_1(df: pd.DataFrame):
    """1. All centers have rebounds per game of at least 3.5."""
    centers = df[df["position"].str.lower() == "center"]
    condition = centers["rebounds_per_game"] >= 3.5
    truth = condition.all()
    if truth:
        expl = f"All {len(centers)} centers have rebounds >= 3.5."
    else:
        viol = centers[~condition]
        expl = f"{len(viol)} centers violate (rebounds: {', '.join(map(str, viol['rebounds_per_game'].tolist()))})."
    return truth, expl

def stmt_2(df: pd.DataFrame):
    """2. No guard averages more than 22.0 points per game."""
    guards = df[df["position"].str.lower() == "guard"]
    condition = guards["points_per_game"] <= 22.0
    truth = condition.all()
    if truth:
        expl = f"All {len(guards)} guards have points <= 22.0."
    else:
        viol = guards[~condition]
        expl = f"{len(viol)} guards exceed 22.0 points (max: {viol['points_per_game'].max()})."
    return truth, expl

def stmt_3(df: pd.DataFrame):
    """3. There exists at least one forward who records at least 7 assists per game."""
    forwards = df[df["position"].str.lower() == "forward"]
    condition = forwards["assists_per_game"] >= 7
    truth = condition.any()
    if truth:
        expl = f"At least one forward meets the assists threshold (e.g., {forwards[condition].iloc[0]['player_id']})."
    else:
        expl = "No forward has assists >= 7."
    return truth, expl

def stmt_4(df: pd.DataFrame):
    """4. Most players have minutes per game greater than 28.0."""
    prop = (df["minutes_per_game"] > 28.0).mean()
    truth = prop > 0.5
    expl = f"{prop:.1%} of players have minutes > 28.0."
    return truth, expl

def stmt_5(df: pd.DataFrame):
    """5. All players older than 30 have points per game less than or equal to 24.4."""
    older = df[df["age"] > 30]
    condition = older["points_per_game"] <= 24.4
    truth = condition.all()
    if truth:
        expl = f"All {len(older)} players >30 satisfy the points limit."
    else:
        viol = older[~condition]
        expl = f"{len(viol)} players >30 exceed 24.4 points (max: {viol['points_per_game'].max()})."
    return truth, expl

def stmt_6(df: pd.DataFrame):
    """6. Exactly two centers average at least 10 rebounds per game."""
    centers = df[df["position"].str.lower() == "center"]
    count = (centers["rebounds_per_game"] >= 10).sum()
    truth = count == 2
    expl = f"{count} centers have rebounds >= 10."
    return truth, expl

def stmt_7(df: pd.DataFrame):
    """7. The youngest player is a forward aged 21 with 21.4 points per game."""
    youngest_age = df["age"].min()
    youngest = df[df["age"] == youngest_age]
    cond_age = youngest_age == 21
    cond_one = len(youngest) == 1
    cond_pos = youngest.iloc[0]["position"].lower() == "forward" if cond_one else False
    cond_pts = abs(youngest.iloc[0]["points_per_game"] - 21.4) < 1e-6 if cond_one else False
    truth = cond_age and cond_one and cond_pos and cond_pts
    if truth:
        expl = "The unique youngest player matches the described forward."
    else:
        expl = f"Youngest age={youngest_age}, count={len(youngest)}; conditions met? age21={cond_age}, single={cond_one}, forward={cond_pos}, points21.4={cond_pts}."
    return truth, expl

def stmt_8(df: pd.DataFrame):
    """8. All guards have assists per game of at least 1.9."""
    guards = df[df["position"].str.lower() == "guard"]
    condition = guards["assists_per_game"] >= 1.9
    truth = condition.all()
    if truth:
        expl = f"All {len(guards)} guards have assists >= 1.9."
    else:
        viol = guards[~condition]
        expl = f"{len(viol)} guards violate (min assists: {viol['assists_per_game'].min()})."
    return truth, expl

def stmt_9(df: pd.DataFrame):
    """9. There exists at least one player who played all 78 games and averaged more than 30 minutes per game."""
    condition = (df["games_played"] == 78) & (df["minutes_per_game"] > 30)
    truth = condition.any()
    if truth:
        expl = f"Player(s) found: {df[condition].iloc[0]['player_id']}."
    else:
        expl = "No player meets both criteria."
    return truth, expl

def stmt_10(df: pd.DataFrame):
    """10. If a player is a center and is older than 32, then their rebounds per game are below 9.0."""
    subset = df[(df["position"].str.lower() == "center") & (df["age"] > 32)]
    condition = subset["rebounds_per_game"] < 9.0
    truth = condition.all()
    if truth:
        expl = f"All {len(subset)} qualifying centers have rebounds < 9.0."
    else:
        viol = subset[~condition]
        expl = f"{len(viol)} centers violate (rebounds: {', '.join(map(str, viol['rebounds_per_game'].tolist()))})."
    return truth, expl

def stmt_11(df: pd.DataFrame):
    """11. All forwards have points per game above 13."""
    forwards = df[df["position"].str.lower() == "forward"]
    condition = forwards["points_per_game"] > 13
    truth = condition.all()
    if truth:
        expl = f"All {len(forwards)} forwards have points > 13."
    else:
        viol = forwards[~condition]
        expl = f"{len(viol)} forwards violate (points: {', '.join(map(str, viol['points_per_game'].tolist()))})."
    return truth, expl

def stmt_12(df: pd.DataFrame):
    """12. No player older than 33 averages more than 13 points per game."""
    older = df[df["age"] > 33]
    condition = older["points_per_game"] <= 13
    truth = condition.all()
    if truth:
        expl = f"All {len(older)} players >33 satisfy the points limit."
    else:
        viol = older[~condition]
        expl = f"{len(viol)} players >33 exceed 13 points (max: {viol['points_per_game'].max()})."
    return truth, expl

def stmt_13(df: pd.DataFrame):
    """13. If a player is a guard, then their minutes per game are between 28.6 and 30.2."""
    guards = df[df["position"].str.lower() == "guard"]
    condition = guards["minutes_per_game"].between(28.6, 30.2, inclusive="both")
    truth = condition.all()
    if truth:
        expl = f"All {len(guards)} guards have minutes within [28.6, 30.2]."
    else:
        viol = guards[~condition]
        expl = f"{len(viol)} guards violate (minutes: {', '.join(map(str, viol['minutes_per_game'].tolist()))})."
    return truth, expl

def stmt_14(df: pd.DataFrame):
    """14. There exists at least one center who averages more than 24 points per game."""
    centers = df[df["position"].str.lower() == "center"]
    truth = (centers["points_per_game"] > 24).any()
    if truth:
        expl = f"Center(s) found: {centers[centers['points_per_game'] > 24].iloc[0]['player_id']}."
    else:
        expl = "No center exceeds 24 points per game."
    return truth, expl

def stmt_15(df: pd.DataFrame):
    """15. All players with rebounds per game above 10 have assists per game above 4."""
    high_reb = df[df["rebounds_per_game"] > 10]
    condition = high_reb["assists_per_game"] > 4
    truth = condition.all()
    if truth:
        expl = f"All {len(high_reb)} players with rebounds >10 have assists >4."
    else:
        viol = high_reb[~condition]
        expl = f"{len(viol)} players violate (assists: {', '.join(map(str, viol['assists_per_game'].tolist()))})."
    return truth, expl

def stmt_16(df: pd.DataFrame):
    """16. The average age of guards is 29 years."""
    guards = df[df["position"].str.lower() == "guard"]
    avg_age = guards["age"].mean()
    truth = abs(avg_age - 29) < 1e-6
    expl = f"Average guard age = {avg_age:.2f}."
    return truth, expl

def stmt_17(df: pd.DataFrame):
    """17. No player has both points per game below 12 and assists per game above 6."""
    condition = ~((df["points_per_game"] < 12) & (df["assists_per_game"] > 6))
    truth = condition.all()
    if truth:
        expl = "No player meets the prohibited combination."
    else:
        viol = df[(df["points_per_game"] < 12) & (df["assists_per_game"] > 6)]
        expl = f"{len(viol)} players violate (points, assists): {list(zip(viol['points_per_game'], viol['assists_per_game']))}."
    return truth, expl

def stmt_18(df: pd.DataFrame):
    """18. The player with the highest points per game is a center aged 23."""
    max_ppg = df["points_per_game"].max()
    top_players = df[df["points_per_game"] == max_ppg]
    truth = (len(top_players) == 1) and (top_players.iloc[0]["position"].lower() == "center") and (top_players.iloc[0]["age"] == 23)
    if truth:
        expl = f"Unique top scorer is player {top_players.iloc[0]['player_id']} (center, age 23)."
    else:
        expl = f"Top scorer count={len(top_players)}; conditions met? center={top_players['position'].str.lower().eq('center').all()}, age23={top_players['age'].eq(23).all()}."
    return truth, expl

def stmt_19(df: pd.DataFrame):
    """19. The player with the most rebounds per game is a center aged 32."""
    max_reb = df["rebounds_per_game"].max()
    top_players = df[df["rebounds_per_game"] == max_reb]
    truth = (len(top_players) == 1) and (top_players.iloc[0]["position"].lower() == "center") and (top_players.iloc[0]["age"] == 32)
    if truth:
        expl = f"Unique top rebounder is player {top_players.iloc[0]['player_id']} (center, age 32)."
    else:
        expl = f"Top rebounder count={len(top_players)}; conditions met? center={top_players['position'].str.lower().eq('center').all()}, age32={top_players['age'].eq(32).all()}."
    return truth, expl

def stmt_20(df: pd.DataFrame):
    """20. All players with points per game above 22 also have assists per game of at least 1.6."""
    subset = df[df["points_per_game"] > 22]
    condition = subset["assists_per_game"] >= 1.6
    truth = condition.all()
    if truth:
        expl = f"All {len(subset)} high‑scoring players meet the assists threshold."
    else:
        viol = subset[~condition]
        expl = f"{len(viol)} players violate (assists: {', '.join(map(str, viol['assists_per_game'].tolist()))})."
    return truth, expl

def main():
    df = pd.read_csv("./GPT-3-Tables/table_56.csv")
    # Convert numeric columns
    numeric_cols = ["age", "games_played", "minutes_per_game", "points_per_game", "assists_per_game", "rebounds_per_game"]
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