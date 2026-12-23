import pandas as pd

def print_result(statement_no: int, description: str, truth: bool, explanation: str):
    status = "TRUE" if truth else "FALSE"
    print(f"\nStatement {statement_no}: {status}")
    print(f"  - {description}")
    print(f"  - Explanation: {explanation}")

def stmt_1(df: pd.DataFrame):
    """1. All centers have played at least 62 games."""
    centers = df[df["position"].str.lower() == "center"]
    condition = centers["games_played"] >= 62
    truth = condition.all()
    if truth:
        expl = f"All {len(centers)} centers have played at least 62 games."
    else:
        viol = centers[~condition]
        expl = f"{len(viol)} center(s) violate the rule (games played: {', '.join(map(str, viol['games_played'].tolist()))})."
    return truth, expl

def stmt_2(df: pd.DataFrame):
    """2. All forwards have points per game less than 25.5."""
    forwards = df[df["position"].str.lower() == "forward"]
    condition = forwards["points_per_game"] < 25.5
    truth = condition.all()
    if truth:
        expl = f"All {len(forwards)} forwards have points per game less than 25.5."
    else:
        viol = forwards[~condition]
        expl = f"{len(viol)} forward(s) violate the rule (points per game: {', '.join(map(str, viol['points_per_game'].tolist()))})."
    return truth, expl

def stmt_3(df: pd.DataFrame):
    """3. All guards have assists per game greater than 1.3."""
    guards = df[df["position"].str.lower() == "guard"]
    condition = guards["assists_per_game"] > 1.3
    truth = condition.all()
    if truth:
        expl = f"All {len(guards)} guards have assists per game greater than 1.3."
    else:
        viol = guards[~condition]
        expl = f"{len(viol)} guard(s) violate the rule (assists per game: {', '.join(map(str, viol['assists_per_game'].tolist()))})."
    return truth, expl

def stmt_4(df: pd.DataFrame):
    """4. Most players have minutes per game above 27."""
    total = len(df)
    above = df["minutes_per_game"] > 27
    count_above = above.sum()
    truth = count_above > total / 2
    if truth:
        expl = f"{count_above} out of {total} players have minutes per game above 27."
    else:
        expl = f"Only {count_above} out of {total} players have minutes per game above 27."
    return truth, expl

def stmt_5(df: pd.DataFrame):
    """5. All players aged 30 or older have points per game above 15."""
    older = df[df["age"] >= 30]
    condition = older["points_per_game"] > 15
    truth = condition.all()
    if truth:
        expl = f"All {len(older)} players aged 30+ have points per game above 15."
    else:
        viol = older[~condition]
        expl = f"{len(viol)} player(s) aged 30+ violate the rule (points per game: {', '.join(map(str, viol['points_per_game'].tolist()))})."
    return truth, expl

def stmt_6(df: pd.DataFrame):
    """6. All players with rebounds per game above 10 have points per game above 20."""
    high_rb = df[df["rebounds_per_game"] > 10]
    condition = high_rb["points_per_game"] > 20
    truth = condition.all()
    if truth:
        expl = f"All {len(high_rb)} players with rebounds >10 have points per game >20."
    else:
        viol = high_rb[~condition]
        expl = f"{len(viol)} player(s) with rebounds >10 violate the rule (points per game: {', '.join(map(str, viol['points_per_game'].tolist()))})."
    return truth, expl

def stmt_7(df: pd.DataFrame):
    """7. All players with points per game over 20 are younger than 35."""
    high_ppg = df[df["points_per_game"] > 20]
    condition = high_ppg["age"] < 35
    truth = condition.all()
    if truth:
        expl = f"All {len(high_ppg)} players with points per game >20 are younger than 35."
    else:
        viol = high_ppg[~condition]
        expl = f"{len(viol)} player(s) with points per game >20 violate the rule (age: {', '.join(map(str, viol['age'].tolist()))})."
    return truth, expl

def stmt_8(df: pd.DataFrame):
    """8. All players with points per game over 20 have assists per game over 1.3."""
    high_ppg = df[df["points_per_game"] > 20]
    condition = high_ppg["assists_per_game"] > 1.3
    truth = condition.all()
    if truth:
        expl = f"All {len(high_ppg)} players with points per game >20 have assists per game >1.3."
    else:
        viol = high_ppg[~condition]
        expl = f"{len(viol)} player(s) with points per game >20 violate the rule (assists per game: {', '.join(map(str, viol['assists_per_game'].tolist()))})."
    return truth, expl

def stmt_9(df: pd.DataFrame):
    """9. All players with points per game over 20 have rebounds per game over 3.1."""
    high_ppg = df[df["points_per_game"] > 20]
    condition = high_ppg["rebounds_per_game"] > 3.1
    truth = condition.all()
    if truth:
        expl = f"All {len(high_ppg)} players with points per game >20 have rebounds per game >3.1."
    else:
        viol = high_ppg[~condition]
        expl = f"{len(viol)} player(s) with points per game >20 violate the rule (rebounds per game: {', '.join(map(str, viol['rebounds_per_game'].tolist()))})."
    return truth, expl

def stmt_10(df: pd.DataFrame):
    """10. All players with points per game over 20 have games played over 62."""
    high_ppg = df[df["points_per_game"] > 20]
    condition = high_ppg["games_played"] > 62
    truth = condition.all()
    if truth:
        expl = f"All {len(high_ppg)} players with points per game >20 have games played >62."
    else:
        viol = high_ppg[~condition]
        expl = f"{len(viol)} player(s) with points per game >20 violate the rule (games played: {', '.join(map(str, viol['games_played'].tolist()))})."
    return truth, expl

def stmt_11(df: pd.DataFrame):
    """11. All players with points per game over 20 have minutes per game over 24."""
    high_ppg = df[df["points_per_game"] > 20]
    condition = high_ppg["minutes_per_game"] > 24
    truth = condition.all()
    if truth:
        expl = f"All {len(high_ppg)} players with points per game >20 have minutes per game >24."
    else:
        viol = high_ppg[~condition]
        expl = f"{len(viol)} player(s) with points per game >20 violate the rule (minutes per game: {', '.join(map(str, viol['minutes_per_game'].tolist()))})."
    return truth, expl

def stmt_12(df: pd.DataFrame):
    """12. All players with assists per game over 4 have rebounds per game over 5."""
    high_ast = df[df["assists_per_game"] > 4]
    condition = high_ast["rebounds_per_game"] > 5
    truth = condition.all()
    if truth:
        expl = f"All {len(high_ast)} players with assists per game >4 have rebounds per game >5."
    else:
        viol = high_ast[~condition]
        expl = f"{len(viol)} player(s) with assists per game >4 violate the rule (rebounds per game: {', '.join(map(str, viol['rebounds_per_game'].tolist()))})."
    return truth, expl

def stmt_13(df: pd.DataFrame):
    """13. All players with rebounds per game over 10 have minutes per game over 27."""
    high_rb = df[df["rebounds_per_game"] > 10]
    condition = high_rb["minutes_per_game"] > 27
    truth = condition.all()
    if truth:
        expl = f"All {len(high_rb)} players with rebounds >10 have minutes per game >27."
    else:
        viol = high_rb[~condition]
        expl = f"{len(viol)} player(s) with rebounds >10 violate the rule (minutes per game: {', '.join(map(str, viol['minutes_per_game'].tolist()))})."
    return truth, expl

def stmt_14(df: pd.DataFrame):
    """14. All players with rebounds per game over 10 have age less than 35."""
    high_rb = df[df["rebounds_per_game"] > 10]
    condition = high_rb["age"] < 35
    truth = condition.all()
    if truth:
        expl = f"All {len(high_rb)} players with rebounds >10 are younger than 35."
    else:
        viol = high_rb[~condition]
        expl = f"{len(viol)} player(s) with rebounds >10 violate the rule (age: {', '.join(map(str, viol['age'].tolist()))})."
    return truth, expl

def stmt_15(df: pd.DataFrame):
    """15. All players with rebounds per game over 10 have points per game over 20."""
    high_rb = df[df["rebounds_per_game"] > 10]
    condition = high_rb["points_per_game"] > 20
    truth = condition.all()
    if truth:
        expl = f"All {len(high_rb)} players with rebounds >10 have points per game >20."
    else:
        viol = high_rb[~condition]
        expl = f"{len(viol)} player(s) with rebounds >10 violate the rule (points per game: {', '.join(map(str, viol['points_per_game'].tolist()))})."
    return truth, expl

def stmt_16(df: pd.DataFrame):
    """16. All players with games played over 70 have minutes per game over 24."""
    high_gp = df[df["games_played"] > 70]
    condition = high_gp["minutes_per_game"] > 24
    truth = condition.all()
    if truth:
        expl = f"All {len(high_gp)} players with games played >70 have minutes per game >24."
    else:
        viol = high_gp[~condition]
        expl = f"{len(viol)} player(s) with games played >70 violate the rule (minutes per game: {', '.join(map(str, viol['minutes_per_game'].tolist()))})."
    return truth, expl

def stmt_17(df: pd.DataFrame):
    """17. All players with games played over 70 have age less than 35."""
    high_gp = df[df["games_played"] > 70]
    condition = high_gp["age"] < 35
    truth = condition.all()
    if truth:
        expl = f"All {len(high_gp)} players with games played >70 are younger than 35."
    else:
        viol = high_gp[~condition]
        expl = f"{len(viol)} player(s) with games played >70 violate the rule (age: {', '.join(map(str, viol['age'].tolist()))})."
    return truth, expl

def stmt_18(df: pd.DataFrame):
    """18. There exists at least one center with points per game above 25."""
    exists = not df[(df["position"].str.lower() == "center") & (df["points_per_game"] > 25)].empty
    if exists:
        expl = "At least one center has points per game above 25."
    else:
        expl = "No center has points per game above 25."
    return exists, expl

def stmt_19(df: pd.DataFrame):
    """19. There exists at least one guard with assists per game above 5."""
    exists = not df[(df["position"].str.lower() == "guard") & (df["assists_per_game"] > 5)].empty
    if exists:
        expl = "At least one guard has assists per game above 5."
    else:
        expl = "No guard has assists per game above 5."
    return exists, expl

def stmt_20(df: pd.DataFrame):
    """20. There exists at least one player with points per game over 25."""
    exists = not df[df["points_per_game"] > 25].empty
    if exists:
        expl = "At least one player has points per game over 25."
    else:
        expl = "No player has points per game over 25."
    return exists, expl

def main():
    df = pd.read_csv("/content/drive/MyDrive/PhD2020/Year6/Spring2026/RA2026/July_Final_Setup_Results/GPT-3-Tables/table_26.csv")

    # Convert numeric columns safely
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