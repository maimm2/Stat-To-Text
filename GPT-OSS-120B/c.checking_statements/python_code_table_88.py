import pandas as pd

def print_result(statement_no: int, description: str, truth: bool, explanation: str):
    status = "TRUE" if truth else "FALSE"
    print(f"\nStatement {statement_no}: {status}")
    print(f"  - {description}")
    print(f"  - Explanation: {explanation}")

def stmt_1(df: pd.DataFrame):
    """1. All organic farms have a soil quality index of at least 68.0."""
    organic = df[df["organic"]]
    condition = organic["soil_quality_index"] >= 68.0
    truth = condition.all()
    if truth:
        expl = f"All {len(organic)} organic farms meet the threshold."
    else:
        viol = organic[~condition]
        expl = f"{len(viol)} organic farms have soil_quality_index below 68.0 (values: {viol['soil_quality_index'].tolist()})."
    return truth, expl

def stmt_2(df: pd.DataFrame):
    """2. Most farms (12 out of 15) are certified organic."""
    total = len(df)
    organic_cnt = df["organic"].sum()
    truth = (total == 15) and (organic_cnt == 12)
    if truth:
        expl = f"Exactly 12 of 15 farms are organic."
    else:
        expl = f"Found {organic_cnt} organic farms out of {total} (expected 12 of 15)."
    return truth, expl

def stmt_3(df: pd.DataFrame):
    """3. All rice farms receive between 11.6 and 19.3 irrigation hours per week."""
    rice = df[df["crop_type"].str.lower() == "rice"]
    condition = rice["irrigation_hours_week"].between(11.6, 19.3, inclusive="both")
    truth = condition.all()
    if truth:
        expl = f"All {len(rice)} rice farms are within the range."
    else:
        viol = rice[~condition]
        expl = f"{len(viol)} rice farms violate the range (values: {viol['irrigation_hours_week'].tolist()})."
    return truth, expl

def stmt_4(df: pd.DataFrame):
    """4. All corn farms have a yield per acre below 3.5 tons."""
    corn = df[df["crop_type"].str.lower() == "corn"]
    yield_per_acre = corn["yield_tons"] / corn["acreage"]
    condition = yield_per_acre < 3.5
    truth = condition.all()
    if truth:
        expl = f"All {len(corn)} corn farms have yield/acre < 3.5."
    else:
        viol = corn[~condition]
        viol_vals = (viol["yield_tons"] / viol["acreage"]).tolist()
        expl = f"{len(viol)} corn farms exceed 3.5 (yield/acre values: {viol_vals})."
    return truth, expl

def stmt_5(df: pd.DataFrame):
    """5. All wheat farms have a soil quality index between 70.0 and 78.7."""
    wheat = df[df["crop_type"].str.lower() == "wheat"]
    condition = wheat["soil_quality_index"].between(70.0, 78.7, inclusive="both")
    truth = condition.all()
    if truth:
        expl = f"All {len(wheat)} wheat farms satisfy the soil quality range."
    else:
        viol = wheat[~condition]
        expl = f"{len(viol)} wheat farms violate the range (values: {viol['soil_quality_index'].tolist()})."
    return truth, expl

def stmt_6(df: pd.DataFrame):
    """6. All soybean farms have a soil quality index between 68.0 and 71.3."""
    soy = df[df["crop_type"].str.lower() == "soybean"]
    condition = soy["soil_quality_index"].between(68.0, 71.3, inclusive="both")
    truth = condition.all()
    if truth:
        expl = f"All {len(soy)} soybean farms satisfy the soil quality range."
    else:
        viol = soy[~condition]
        expl = f"{len(viol)} soybean farms violate the range (values: {viol['soil_quality_index'].tolist()})."
    return truth, expl

def stmt_7(df: pd.DataFrame):
    """7. All farms with acreage less than 80 acres are rice farms."""
    small = df[df["acreage"] < 80]
    condition = small["crop_type"].str.lower() == "rice"
    truth = condition.all()
    if truth:
        expl = f"All {len(small)} farms <80 acres are rice."
    else:
        viol = small[~condition]
        expl = f"{len(viol)} farms <80 acres are not rice (crops: {viol['crop_type'].tolist()})."
    return truth, expl

def stmt_8(df: pd.DataFrame):
    """8. All farms with acreage greater than 150 acres are soybean farms."""
    large = df[df["acreage"] > 150]
    condition = large["crop_type"].str.lower() == "soybean"
    truth = condition.all()
    if truth:
        expl = f"All {len(large)} farms >150 acres are soybean."
    else:
        viol = large[~condition]
        expl = f"{len(viol)} farms >150 acres are not soybean (crops: {viol['crop_type'].tolist()})."
    return truth, expl

def stmt_9(df: pd.DataFrame):
    """9. All farms with fertilizer usage below 600 kg are soybean farms."""
    low_fert = df[df["fertilizer_kg"] < 600]
    condition = low_fert["crop_type"].str.lower() == "soybean"
    truth = condition.all()
    if truth:
        expl = f"All {len(low_fert)} farms with fertilizer <600 kg are soybean."
    else:
        viol = low_fert[~condition]
        expl = f"{len(viol)} farms with fertilizer <600 kg are not soybean (crops: {viol['crop_type'].tolist()})."
    return truth, expl

def stmt_10(df: pd.DataFrame):
    """10. There exists at least one soybean farm with fertilizer usage above 900 kg."""
    cond = (df["crop_type"].str.lower() == "soybean") & (df["fertilizer_kg"] > 900)
    truth = cond.any()
    if truth:
        cnt = cond.sum()
        expl = f"Found {cnt} soybean farm(s) with fertilizer >900 kg."
    else:
        expl = "No soybean farm has fertilizer >900 kg."
    return truth, expl

def stmt_11(df: pd.DataFrame):
    """11. There exists at least one rice farm with the highest yield per acre (5.645 tons per acre)."""
    df = df.copy()
    df["yield_per_acre"] = df["yield_tons"] / df["acreage"]
    max_yield = df["yield_per_acre"].max()
    cond = (df["crop_type"].str.lower() == "rice") & (df["yield_per_acre"] == 5.645)
    truth = cond.any()
    if truth:
        expl = f"At least one rice farm has yield per acre exactly 5.645 (max yield per acre is {max_yield})."
    else:
        expl = f"No rice farm has yield per acre exactly 5.645 (max yield per acre is {max_yield})."
    return truth, expl

def stmt_12(df: pd.DataFrame):
    """12. If a farm is organic and grows corn, its fertilizer usage is below 822 kg."""
    subset = df[(df["organic"]) & (df["crop_type"].str.lower() == "corn")]
    condition = subset["fertilizer_kg"] < 822
    truth = condition.all()
    if truth:
        expl = f"All {len(subset)} organic corn farms have fertilizer <822 kg."
    else:
        viol = subset[~condition]
        expl = f"{len(viol)} organic corn farms violate the limit (fertilizer values: {viol['fertilizer_kg'].tolist()})."
    return truth, expl

def stmt_13(df: pd.DataFrame):
    """13. If a farm grows wheat and is non‑organic, its irrigation hours exceed 16 hours per week."""
    subset = df[(df["crop_type"].str.lower() == "wheat") & (~df["organic"])]
    condition = subset["irrigation_hours_week"] > 16
    truth = condition.all()
    if truth:
        expl = f"All {len(subset)} non‑organic wheat farms have irrigation >16 hrs."
    else:
        viol = subset[~condition]
        expl = f"{len(viol)} non‑organic wheat farms violate the rule (irrigation values: {viol['irrigation_hours_week'].tolist()})."
    return truth, expl

def stmt_14(df: pd.DataFrame):
    """14. All farms with irrigation hours above 18 hours per week are either wheat or rice."""
    high_irrig = df[df["irrigation_hours_week"] > 18]
    condition = high_irrig["crop_type"].str.lower().isin(["wheat", "rice"])
    truth = condition.all()
    if truth:
        expl = f"All {len(high_irrig)} farms with >18 hrs irrigation are wheat or rice."
    else:
        viol = high_irrig[~condition]
        expl = f"{len(viol)} farms with >18 hrs irrigation are not wheat/rice (crops: {viol['crop_type'].tolist()})."
    return truth, expl

def stmt_15(df: pd.DataFrame):
    """15. All non‑organic farms have irrigation hours of at least 11.5 hours per week."""
    non_org = df[~df["organic"]]
    condition = non_org["irrigation_hours_week"] >= 11.5
    truth = condition.all()
    if truth:
        expl = f"All {len(non_org)} non‑organic farms meet the minimum irrigation."
    else:
        viol = non_org[~condition]
        expl = f"{len(viol)} non‑organic farms fall below 11.5 hrs (values: {viol['irrigation_hours_week'].tolist()})."
    return truth, expl

def stmt_16(df: pd.DataFrame):
    """16. All organic farms have irrigation hours less than 20 hours per week."""
    org = df[df["organic"]]
    condition = org["irrigation_hours_week"] < 20
    truth = condition.all()
    if truth:
        expl = f"All {len(org)} organic farms have irrigation <20 hrs."
    else:
        viol = org[~condition]
        expl = f"{len(viol)} organic farms exceed 20 hrs (values: {viol['irrigation_hours_week'].tolist()})."
    return truth, expl

def stmt_17(df: pd.DataFrame):
    """17. No non‑organic farm has a soil quality index above 80.0."""
    non_org = df[~df["organic"]]
    condition = non_org["soil_quality_index"] <= 80.0
    truth = condition.all()
    if truth:
        expl = f"All {len(non_org)} non‑organic farms have soil_quality_index ≤ 80."
    else:
        viol = non_org[~condition]
        expl = f"{len(viol)} non‑organic farms exceed 80 (values: {viol['soil_quality_index'].tolist()})."
    return truth, expl

def stmt_18(df: pd.DataFrame):
    """18. All farms with yield below 260 tons are wheat farms."""
    low_yield = df[df["yield_tons"] < 260]
    condition = low_yield["crop_type"].str.lower() == "wheat"
    truth = condition.all()
    if truth:
        expl = f"All {len(low_yield)} farms with yield <260 tons are wheat."
    else:
        viol = low_yield[~condition]
        expl = f"{len(viol)} low‑yield farms are not wheat (crops: {viol['crop_type'].tolist()})."
    return truth, expl

def stmt_19(df: pd.DataFrame):
    """19. All farms with fertilizer usage exactly 811 kg are corn farms."""
    exact = df[df["fertilizer_kg"] == 811]
    condition = exact["crop_type"].str.lower() == "corn"
    truth = condition.all()
    if truth:
        expl = f"All {len(exact)} farms with fertilizer 811 kg are corn."
    else:
        viol = exact[~condition]
        expl = f"{len(viol)} farms with fertilizer 811 kg are not corn (crops: {viol['crop_type'].tolist()})."
    return truth, expl

def stmt_20(df: pd.DataFrame):
    """20. All rice farms have a soil quality index between 68.9 and 79.1."""
    rice = df[df["crop_type"].str.lower() == "rice"]
    condition = rice["soil_quality_index"].between(68.9, 79.1, inclusive="both")
    truth = condition.all()
    if truth:
        expl = f"All {len(rice)} rice farms satisfy the soil quality range."
    else:
        viol = rice[~condition]
        expl = f"{len(viol)} rice farms violate the range (values: {viol['soil_quality_index'].tolist()})."
    return truth, expl

def main():
    df = pd.read_csv("./GPT-3-Tables/table_88.csv")
    # Convert numeric columns
    numeric_cols = ["acreage", "yield_tons", "irrigation_hours_week", "fertilizer_kg", "soil_quality_index"]
    for col in numeric_cols:
        df[col] = pd.to_numeric(df[col], errors="coerce")
    # Convert organic to boolean
    df["organic"] = df["organic"].astype(str).str.lower().map({"true": True, "false": False, "yes": True, "no": False, "1": True, "0": False})
    df["organic"] = df["organic"].fillna(False).astype(bool)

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