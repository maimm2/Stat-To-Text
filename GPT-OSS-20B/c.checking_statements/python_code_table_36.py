import pandas as pd

def print_result(statement_no: int, description: str, truth: bool, explanation: str):
    status = "TRUE" if truth else "FALSE"
    print(f"\nStatement {statement_no}: {status}")
    print(f"  - {description}")
    print(f"  - Explanation: {explanation}")

def stmt_1(df: pd.DataFrame):
    """1. All forwards play at least 27.4 minutes per game."""
    forwards = df[df["position"] == "F"]
    condition = forwards["minutes_per_game"] >= 27.4
    truth = condition.all()
    if truth:
        expl = f"All {len(forwards)} forwards play at least 27.4 minutes per game."
    else:
        viol = forwards[~condition]
        expl = f"{len(viol)} forwards violate the rule (minutes: {', '.join(map(str, viol['minutes_per_game'].tolist()))})."
    return truth, expl

def stmt_2(df: pd.DataFrame):
    """2. All centers score fewer than 25 points per game."""
    centers = df[df["position"] == "C"]
    condition = centers["points_per_game"] < 25
    truth = condition.all()
    if truth:
        expl = f"All {len(centers)} centers score fewer than 25 points per game."
    else:
        viol = centers[~condition]
        expl = f"{len(viol)} centers violate the rule (points: {', '.join(map(str, viol['points_per_game'].tolist()))})."
    return truth, expl

def stmt_3(df: pd.DataFrame):
    """3. There exists at least one guard who averages more than 6 assists per game."""
    condition = (df["position"] == "G") & (df["assists_per_game"] > 6)
    truth = not df[condition].empty
    if truth:
        count = df[condition].shape[0]
        expl = f"Found {count} guard(s) averaging more than 6 assists per game."
    else:
        expl = "No guard averages more than 6 assists per game."
    return truth, expl

def stmt_4(df: pd.DataFrame):
    """4. There exists at least one player who averages more than 9.5 rebounds per game."""
    condition = df["rebounds_per_game"] > 9.5
    truth = not df[condition].empty
    if truth:
        count = df[condition].shape[0]
        expl = f"Found {count} player(s) averaging more than 9.5 rebounds per game."
    else:
        expl = "No player averages more than 9.5 rebounds per game."
    return truth, expl

def stmt_5(df: pd.DataFrame):
    """5. Most players have played more than 60 games."""
    condition = df["games_played"] > 60
    count = condition.sum()
    truth = count > len(df) / 2
    if truth:
        expl = f"{count} of {len(df)} players have played more than 60 games."
    else:
        expl = f"{count} of {len(df)} players have played more than 60 games, which is not a majority."
    return truth, expl

def stmt_6(df: pd.DataFrame):
    """6. Most players average more than 15 points per game."""
    condition = df["points_per_game"] > 15
    count = condition.sum()
    truth = count > len(df) / 2
    if truth:
        expl = f"{count} of {len(df)} players average more than 15 points per game."
    else:
        expl = f"{count} of {len(df)} players average more than 15 points per game, which is not a majority."
    return truth, expl

def stmt_7(df: pd.DataFrame):
    """7. No player averages fewer than 1.4 assists per game."""
    condition = df["assists_per_game"] >= 1.4
    truth = condition.all()
    if truth:
        expl = "All players average at least 1.4 assists per game."
    else:
        viol = df[~condition]
        expl = f"{len(viol)} player(s) average fewer than 1.4 assists per game (assists: {', '.join(map(str, viol['assists_per_game'].tolist()))})."
    return truth, expl

def stmt_8(df: pd.DataFrame):
    """8. Every guard scores fewer than 25 points per game."""
    guards = df[df["position"] == "G"]
    condition = guards["points_per_game"] < 25
    truth = condition.all()
    if truth:
        expl = f"All {len(guards)} guards score fewer than 25 points per game."
    else:
        viol = guards[~condition]
        expl = f"{len(viol)} guard(s) violate the rule (points: {', '.join(map(str, viol['points_per_game'].tolist()))})."
    return truth, expl

def stmt_9(df: pd.DataFrame):
    """9. Every forward averages at least 27.4 minutes per game."""
    forwards = df[df["position"] == "F"]
    condition = forwards["minutes_per_game"] >= 27.4
    truth = condition.all()
    if truth:
        expl = f"All {len(forwards)} forwards average at least 27.4 minutes per game."
    else:
        viol = forwards[~condition]
        expl = f"{len(viol)} forward(s) violate the rule (minutes: {', '.join(map(str, viol['minutes_per_game'].tolist()))})."
    return truth, expl

def stmt_10(df: pd.DataFrame):
    """10. Every center scores no more than 24.6 points per game."""
    centers = df[df["position"] == "C"]
    condition = centers["points_per_game"] <= 24.6
    truth = condition.all()
    if truth:
        expl = f"All {len(centers)} centers score no more than 24.6 points per game."
    else:
        viol = centers[~condition]
        expl = f"{len(viol)} center(s) violate the rule (points: {', '.join(map(str, viol['points_per_game'].tolist()))})."
    return truth, expl

def stmt_11(df: pd.DataFrame):
    """11. Every player aged 33 averages at least 12.5 points per game."""
    aged33 = df[df["age"] == 33]
    condition = aged33["points_per_game"] >= 12.5
    truth = condition.all()
    if truth:
        expl = f"All {len(aged33)} players aged 33 average at least 12.5 points per game."
    else:
        viol = aged33[~condition]
        expl = f"{len(viol)} player(s) aged 33 violate the rule (points: {', '.join(map(str, viol['points_per_game'].tolist()))})."
    return truth, expl

def stmt_12(df: pd.DataFrame):
    """12. There exists at least one 26‑year‑old player who averages more than 5 assists per game."""
    condition = (df["age"] == 26) & (df["assists_per_game"] > 5)
    truth = not df[condition].empty
    if truth:
        count = df[condition].shape[0]
        expl = f"Found {count} 26‑year‑old player(s) averaging more than 5 assists per game."
    else:
        expl = "No 26‑year‑old player averages more than 5 assists per game."
    return truth, expl

def stmt_13(df: pd.DataFrame):
    """13. Most players average more than 6 rebounds per game."""
    condition = df["rebounds_per_game"] > 6
    count = condition.sum()
    truth = count > len(df) / 2
    if truth:
        expl = f"{count} of {len(df)} players average more than 6 rebounds per game."
    else:
        expl = f"{count} of {len(df)} players average more than 6 rebounds per game, which is not a majority."
    return truth, expl

def stmt_14(df: pd.DataFrame):
    """14. No player averages fewer than 24.4 minutes per game."""
    condition = df["minutes_per_game"] >= 24.4
    truth = condition.all()
    if truth:
        expl = "All players average at least 24.4 minutes per game."
    else:
        viol = df[~condition]
        expl = f"{len(viol)} player(s) average fewer than 24.4 minutes per game (minutes: {', '.join(map(str, viol['minutes_per_game'].tolist()))})."
    return truth, expl

def stmt_15(df: pd.DataFrame):
    """15. Every guard averages no more than 6.1 assists per game."""
    guards = df[df["position"] == "G"]
    condition = guards["assists_per_game"] <= 6.1
    truth = condition.all()
    if truth:
        expl = f"All {len(guards)} guards average no more than 6.1 assists per game."
    else:
        viol = guards[~condition]
        expl = f"{len(viol)} guard(s) violate the rule (assists: {', '.join(map(str, viol['assists_per_game'].tolist()))})."
    return truth, expl

def stmt_16(df: pd.DataFrame):
    """16. There exists at least one player who has played exactly 75 games."""
    condition = df["games_played"] == 75
    truth = not df[condition].empty
    if truth:
        count = df[condition].shape[0]
        expl = f"Found {count} player(s) who have played exactly 75 games."
    else:
        expl = "No player has played exactly 75 games."
    return truth, expl

def stmt_17(df: pd.DataFrame):
    """17. If a player averages more than 34 minutes per game, then they score at least 10.8 points per game."""
    antecedent = df["minutes_per_game"] > 34
    if antecedent.sum() == 0:
        truth = True
        expl = "No player averages more than 34 minutes per game; implication holds vacuously."
    else:
        consequent = df.loc[antecedent, "points_per_game"] >= 10.8
        truth = consequent.all()
        if truth:
            expl = f"All {antecedent.sum()} players averaging more than 34 minutes per game score at least 10.8 points per game."
        else:
            viol = df[antecedent & (~consequent)]
            expl = f"{len(viol)} player(s) average more than 34 minutes but score fewer than 10.8 points per game."
    return truth, expl

def stmt_18(df: pd.DataFrame):
    """18. Most players average more than 2.5 assists per game."""
    condition = df["assists_per_game"] > 2.5
    count = condition.sum()
    truth = count > len(df) / 2
    if truth:
        expl = f"{count} of {len(df)} players average more than 2.5 assists per game."
    else:
        expl = f"{count} of {len(df)} players average more than 2.5 assists per game, which is not a majority."
    return truth, expl

def stmt_19(df: pd.DataFrame):
    """19. If a player has played more than 70 games, then they are 34 years old or younger."""
    antecedent = df["games_played"] > 70
    if antecedent.sum() == 0:
        truth = True
        expl = "No player has played more than 70 games; implication holds vacuously."
    else:
        consequent = df.loc[antecedent, "age"] <= 34
        truth = consequent.all()
        if truth:
            expl = f"All {antecedent.sum()} players who have played more than 70 games are 34 years old or younger."
        else:
            viol = df[antecedent & (~consequent)]
            expl = f"{len(viol)} player(s) have played more than 70 games but are older than 34."
    return truth, expl

def stmt_20(df: pd.DataFrame):
    """20. If a guard averages more than 5 assists per game, then they score more than 20 points per game."""
    antecedent = (df["position"] == "G") & (df["assists_per_game"] > 5)
    if antecedent.sum() == 0:
        truth = True
        expl = "No guard averages more than 5 assists per game; implication holds vacuously."
    else:
        consequent = df.loc[antecedent, "points_per_game"] > 20
        truth = consequent.all()
        if truth:
            expl = f"All {antecedent.sum()} guards averaging more than 5 assists per game score more than 20 points per game."
        else:
            viol = df[antecedent & (~consequent)]
            expl = f"{len(viol)} guard(s) average more than 5 assists but score 20 or fewer points per game."
    return truth, expl

def main():
    df = pd.read_csv("/content/drive/MyDrive/PhD2020/Year6/Spring2026/RA2026/July_Final_Setup_Results/GPT-3-Tables/table_36.csv")

    # Convert numeric columns safely.
    for col in df.columns:
        try:
            df[col] = pd.to_numeric(df[col], errors='coerce')
        except Exception:
            pass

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