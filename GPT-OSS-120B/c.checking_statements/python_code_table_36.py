import pandas as pd

def print_result(statement_no: int, description: str, truth: bool, explanation: str):
    status = "TRUE" if truth else "FALSE"
    print(f"\nStatement {statement_no}: {status}")
    print(f"  - {description}")
    print(f"  - Explanation: {explanation}")

def _position_masks(df: pd.DataFrame):
    pos = df["position"].astype(str).str.lower()
    forward = pos.isin(["forward", "f"])
    center = pos.isin(["center", "c"])
    guard = pos.isin(["guard", "g"])
    return forward, center, guard

def stmt_1(df: pd.DataFrame):
    """All forwards have minutes per game greater than 27."""
    forward, _, _ = _position_masks(df)
    condition = df.loc[forward, "minutes_per_game"] > 27
    truth = condition.all()
    if truth:
        expl = f"All {forward.sum()} forwards satisfy minutes_per_game > 27."
    else:
        viol = df.loc[forward & ~condition, "minutes_per_game"]
        expl = f"{len(viol)} forwards violate the rule (minutes: {', '.join(map(str, viol.tolist()))})."
    return truth, expl

def stmt_2(df: pd.DataFrame):
    """All centers have rebounds per game at least 3.4."""
    _, center, _ = _position_masks(df)
    condition = df.loc[center, "rebounds_per_game"] >= 3.4
    truth = condition.all()
    if truth:
        expl = f"All {center.sum()} centers have rebounds_per_game >= 3.4."
    else:
        viol = df.loc[center & ~condition, "rebounds_per_game"]
        expl = f"{len(viol)} centers violate the rule (rebounds: {', '.join(map(str, viol.tolist()))})."
    return truth, expl

def stmt_3(df: pd.DataFrame):
    """All guards have points per game less than 25."""
    _, _, guard = _position_masks(df)
    condition = df.loc[guard, "points_per_game"] < 25
    truth = condition.all()
    if truth:
        expl = f"All {guard.sum()} guards have points_per_game < 25."
    else:
        viol = df.loc[guard & ~condition, "points_per_game"]
        expl = f"{len(viol)} guards violate the rule (points: {', '.join(map(str, viol.tolist()))})."
    return truth, expl

def stmt_4(df: pd.DataFrame):
    """Most players have rebounds per game greater than 6."""
    condition = df["rebounds_per_game"] > 6
    proportion = condition.mean()
    truth = proportion > 0.5
    expl = f"{condition.sum()} out of {len(df)} players ({proportion:.1%}) have rebounds_per_game > 6."
    return truth, expl

def stmt_5(df: pd.DataFrame):
    """There exists at least one guard with assists per game above 6."""
    _, _, guard = _position_masks(df)
    exists = (df.loc[guard, "assists_per_game"] > 6).any()
    truth = bool(exists)
    if truth:
        expl = "At least one guard satisfies assists_per_game > 6."
    else:
        expl = "No guard has assists_per_game > 6."
    return truth, expl

def stmt_6(df: pd.DataFrame):
    """There exists at least one forward with points per game above 23."""
    forward, _, _ = _position_masks(df)
    exists = (df.loc[forward, "points_per_game"] > 23).any()
    truth = bool(exists)
    if truth:
        expl = "At least one forward satisfies points_per_game > 23."
    else:
        expl = "No forward has points_per_game > 23."
    return truth, expl

def stmt_7(df: pd.DataFrame):
    """No center has minutes per game below 24."""
    _, center, _ = _position_masks(df)
    condition = df.loc[center, "minutes_per_game"] >= 24
    truth = condition.all()
    if truth:
        expl = f"All {center.sum()} centers have minutes_per_game >= 24."
    else:
        viol = df.loc[center & ~condition, "minutes_per_game"]
        expl = f"{len(viol)} centers violate the rule (minutes: {', '.join(map(str, viol.tolist()))})."
    return truth, expl

def stmt_8(df: pd.DataFrame):
    """If a guard is aged 23, then his points per game are above 22."""
    _, _, guard = _position_masks(df)
    subset = df.loc[guard & (df["age"] == 23), "points_per_game"]
    condition = subset > 22
    truth = condition.all()  # vacuously true if subset empty
    if len(subset) == 0:
        expl = "No guard aged 23; implication holds vacuously."
    elif truth:
        expl = f"All {len(subset)} guards aged 23 have points_per_game > 22."
    else:
        viol = subset[~condition]
        expl = f"{len(viol)} guard(s) aged 23 violate the rule (points: {', '.join(map(str, viol.tolist()))})."
    return truth, expl

def stmt_9(df: pd.DataFrame):
    """If a player has rebounds per game above 10, then he is a guard."""
    forward, center, guard = _position_masks(df)
    condition = df["rebounds_per_game"] > 10
    viol = df.loc[condition & ~guard]
    truth = viol.empty
    if truth:
        expl = "All players with rebounds_per_game > 10 are guards."
    else:
        expl = f"{len(viol)} player(s) with rebounds_per_game > 10 are not guards (positions: {', '.join(viol['position'].tolist())})."
    return truth, expl

def stmt_10(df: pd.DataFrame):
    """All players with minutes per game above 35 have points per game above 17."""
    condition = df["minutes_per_game"] > 35
    sub = df.loc[condition, "points_per_game"] > 17
    truth = sub.all()
    if truth:
        expl = f"All {condition.sum()} players with minutes_per_game > 35 satisfy points_per_game > 17."
    else:
        viol = df.loc[condition & ~sub, ["minutes_per_game", "points_per_game"]]
        expl = f"{len(viol)} player(s) violate the rule (minutes, points): {viol.values.tolist()}."
    return truth, expl

def stmt_11(df: pd.DataFrame):
    """All players with games played equal to 75 have points per game above 23."""
    condition = df["games_played"] == 75
    sub = df.loc[condition, "points_per_game"] > 23
    truth = sub.all()
    if truth:
        expl = f"All {condition.sum()} players with games_played == 75 have points_per_game > 23."
    else:
        viol = df.loc[condition & ~sub, ["games_played", "points_per_game"]]
        expl = f"{len(viol)} player(s) violate the rule (games_played, points): {viol.values.tolist()}."
    return truth, expl

def stmt_12(df: pd.DataFrame):
    """All players with rebounds per game above 9 are guards."""
    _, _, guard = _position_masks(df)
    condition = df["rebounds_per_game"] > 9
    viol = df.loc[condition & ~guard]
    truth = viol.empty
    if truth:
        expl = "All players with rebounds_per_game > 9 are guards."
    else:
        expl = f"{len(viol)} player(s) with rebounds_per_game > 9 are not guards (positions: {', '.join(viol['position'].tolist())})."
    return truth, expl

def stmt_13(df: pd.DataFrame):
    """Most forwards have points per game above 12."""
    forward, _, _ = _position_masks(df)
    condition = df.loc[forward, "points_per_game"] > 12
    proportion = condition.mean()
    truth = proportion > 0.5
    expl = f"{condition.sum()} out of {forward.sum()} forwards ({proportion:.1%}) have points_per_game > 12."
    return truth, expl

def stmt_14(df: pd.DataFrame):
    """Most guards have assists per game below 5."""
    _, _, guard = _position_masks(df)
    condition = df.loc[guard, "assists_per_game"] < 5
    proportion = condition.mean()
    truth = proportion > 0.5
    expl = f"{condition.sum()} out of {guard.sum()} guards ({proportion:.1%}) have assists_per_game < 5."
    return truth, expl

def stmt_15(df: pd.DataFrame):
    """There exists at least one center with points per game above 20."""
    _, center, _ = _position_masks(df)
    exists = (df.loc[center, "points_per_game"] > 20).any()
    truth = bool(exists)
    if truth:
        expl = "At least one center satisfies points_per_game > 20."
    else:
        expl = "No center has points_per_game > 20."
    return truth, expl

def stmt_16(df: pd.DataFrame):
    """There exists at least one forward with rebounds per game above 8."""
    forward, _, _ = _position_masks(df)
    exists = (df.loc[forward, "rebounds_per_game"] > 8).any()
    truth = bool(exists)
    if truth:
        expl = "At least one forward satisfies rebounds_per_game > 8."
    else:
        expl = "No forward has rebounds_per_game > 8."
    return truth, expl

def stmt_17(df: pd.DataFrame):
    """No guard has minutes per game below 26."""
    _, _, guard = _position_masks(df)
    condition = df.loc[guard, "minutes_per_game"] >= 26
    truth = condition.all()
    if truth:
        expl = f"All {guard.sum()} guards have minutes_per_game >= 26."
    else:
        viol = df.loc[guard & ~condition, "minutes_per_game"]
        expl = f"{len(viol)} guards violate the rule (minutes: {', '.join(map(str, viol.tolist()))})."
    return truth, expl

def stmt_18(df: pd.DataFrame):
    """No player is older than 34."""
    condition = df["age"] <= 34
    truth = condition.all()
    if truth:
        expl = f"All {len(df)} players are aged 34 or younger."
    else:
        viol = df.loc[~condition, "age"]
        expl = f"{len(viol)} player(s) older than 34 (ages: {', '.join(map(str, viol.tolist()))})."
    return truth, expl

def stmt_19(df: pd.DataFrame):
    """If a center is aged under 28, then his assists per game are at least 4.8."""
    _, center, _ = _position_masks(df)
    subset = df.loc[center & (df["age"] < 28), "assists_per_game"]
    condition = subset >= 4.8
    truth = condition.all()  # vacuously true if subset empty
    if len(subset) == 0:
        expl = "No center younger than 28; implication holds vacuously."
    elif truth:
        expl = f"All {len(subset)} centers under 28 have assists_per_game >= 4.8."
    else:
        viol = subset[~condition]
        expl = f"{len(viol)} center(s) under 28 violate the rule (assists: {', '.join(map(str, viol.tolist()))})."
    return truth, expl

def stmt_20(df: pd.DataFrame):
    """Most players have minutes per game above 30."""
    condition = df["minutes_per_game"] > 30
    proportion = condition.mean()
    truth = proportion > 0.5
    expl = f"{condition.sum()} out of {len(df)} players ({proportion:.1%}) have minutes_per_game > 30."
    return truth, expl

def main():
    df = pd.read_csv("./GPT-3-Tables/table_36.csv")
    # Convert numeric columns
    for col in ["age", "games_played", "minutes_per_game", "points_per_game",
                "assists_per_game", "rebounds_per_game"]:
        if col in df.columns:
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