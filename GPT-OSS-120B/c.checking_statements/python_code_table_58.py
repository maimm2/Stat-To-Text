import pandas as pd

def print_result(statement_no: int, description: str, truth: bool, explanation: str):
    status = "TRUE" if truth else "FALSE"
    print(f"\nStatement {statement_no}: {status}")
    print(f"  - {description}")
    print(f"  - Explanation: {explanation}")

def stmt_1(df: pd.DataFrame):
    """1. All organic farms have a soil_quality_index of at least 72.4."""
    organic = df[df["organic"]]
    condition = organic["soil_quality_index"] >= 72.4
    truth = condition.all()
    if truth:
        expl = f"All {len(organic)} organic farms meet the threshold."
    else:
        viol = organic[~condition]
        expl = f"{len(viol)} organic farms violate (soil_quality_index: {viol['soil_quality_index'].tolist()})."
    return truth, expl

def stmt_2(df: pd.DataFrame):
    """2. No non-organic farm has a soil_quality_index above 81.6."""
    non_org = df[~df["organic"]]
    condition = non_org["soil_quality_index"] <= 81.6
    truth = condition.all()
    if truth:
        expl = f"All {len(non_org)} non‑organic farms are ≤ 81.6."
    else:
        viol = non_org[~condition]
        expl = f"{len(viol)} non‑organic farms exceed 81.6 (values: {viol['soil_quality_index'].tolist()})."
    return truth, expl

def stmt_3(df: pd.DataFrame):
    """3. Most farms (60 %) have irrigation_hours_week of at least 13 hours."""
    prop = (df["irrigation_hours_week"] >= 13).mean()
    truth = prop >= 0.60
    expl = f"{prop:.2%} of farms have ≥ 13 h (required ≥ 60 %)."
    return truth, expl

def stmt_4(df: pd.DataFrame):
    """4. Every corn farm has a soil_quality_index of 72.3 or higher."""
    corn = df[df["crop_type"].str.lower() == "corn"]
    condition = corn["soil_quality_index"] >= 72.3
    truth = condition.all()
    if truth:
        expl = f"All {len(corn)} corn farms satisfy the condition."
    else:
        viol = corn[~condition]
        expl = f"{len(viol)} corn farms violate (soil_quality_index: {viol['soil_quality_index'].tolist()})."
    return truth, expl

def stmt_5(df: pd.DataFrame):
    """5. The maximum yield_tons recorded is 458.3, achieved by a soybean farm with 78 acres."""
    max_yield = df["yield_tons"].max()
    truth = max_yield == 458.3
    if truth:
        rows = df[(df["yield_tons"] == max_yield) &
                  (df["crop_type"].str.lower() == "soybean") &
                  (df["acreage"] == 78)]
        truth = not rows.empty
        expl = ("Maximum yield matches 458.3 and is a soybean farm with 78 acres."
                if truth else "Maximum yield matches but not a soybean farm with 78 acres.")
    else:
        expl = f"Maximum yield is {max_yield}, not 458.3."
    return truth, expl

def stmt_6(df: pd.DataFrame):
    """6. The minimum yield_tons recorded is 260.7, from a corn farm of 91 acres."""
    min_yield = df["yield_tons"].min()
    truth = min_yield == 260.7
    if truth:
        rows = df[(df["yield_tons"] == min_yield) &
                  (df["crop_type"].str.lower() == "corn") &
                  (df["acreage"] == 91)]
        truth = not rows.empty
        expl = ("Minimum yield matches 260.7 and is a corn farm with 91 acres."
                if truth else "Minimum yield matches but not a corn farm with 91 acres.")
    else:
        expl = f"Minimum yield is {min_yield}, not 260.7."
    return truth, expl

def stmt_7(df: pd.DataFrame):
    """7. Wheat farms have an average soil_quality_index of about 79.2."""
    wheat = df[df["crop_type"].str.lower() == "wheat"]
    avg = wheat["soil_quality_index"].mean()
    truth = abs(avg - 79.2) <= 0.1
    expl = f"Average soil_quality_index for wheat = {avg:.2f} (target 79.2±0.1)."
    return truth, expl

def stmt_8(df: pd.DataFrame):
    """8. Soybean farms use on average roughly 825 kg of fertilizer."""
    soy = df[df["crop_type"].str.lower() == "soybean"]
    avg = soy["fertilizer_kg"].mean()
    truth = abs(avg - 825) <= 5
    expl = f"Average fertilizer for soybean = {avg:.1f} kg (target 825±5)."
    return truth, expl

def stmt_9(df: pd.DataFrame):
    """9. The only farm with a soil_quality_index above 81 is organic."""
    above = df[df["soil_quality_index"] > 81]
    truth = not above.empty and above["organic"].all()
    if truth:
        expl = f"All {len(above)} farms above 81 are organic."
    else:
        if above.empty:
            expl = "No farm has soil_quality_index > 81."
        else:
            non_org = above[~above["organic"]]
            expl = f"{len(non_org)} non‑organic farms have soil_quality_index > 81."
    return truth, expl

def stmt_10(df: pd.DataFrame):
    """10. There exists at least one rice farm with irrigation_hours_week below 15 hours."""
    cond = (df["crop_type"].str.lower() == "rice") & (df["irrigation_hours_week"] < 15)
    truth = cond.any()
    expl = ("At least one such farm exists."
           if truth else "No rice farm has irrigation_hours_week < 15.")
    return truth, expl

def stmt_11(df: pd.DataFrame):
    """11. All rice farms have an acreage greater than 70 acres."""
    rice = df[df["crop_type"].str.lower() == "rice"]
    condition = rice["acreage"] > 70
    truth = condition.all()
    if truth:
        expl = f"All {len(rice)} rice farms exceed 70 acres."
    else:
        viol = rice[~condition]
        expl = f"{len(viol)} rice farms violate (acreage: {viol['acreage'].tolist()})."
    return truth, expl

def stmt_12(df: pd.DataFrame):
    """12. No wheat farm uses less than 500 kg of fertilizer."""
    wheat = df[df["crop_type"].str.lower() == "wheat"]
    condition = wheat["fertilizer_kg"] >= 500
    truth = condition.all()
    if truth:
        expl = f"All {len(wheat)} wheat farms use ≥ 500 kg."
    else:
        viol = wheat[~condition]
        expl = f"{len(viol)} wheat farms use < 500 kg (values: {viol['fertilizer_kg'].tolist()})."
    return truth, expl

def stmt_13(df: pd.DataFrame):
    """13. The farm with the highest fertilizer application (1 009 kg) is a non-organic soybean farm."""
    max_fert = df["fertilizer_kg"].max()
    truth = max_fert == 1009
    if truth:
        row = df[df["fertilizer_kg"] == max_fert].iloc[0]
        truth = (row["crop_type"].lower() == "soybean") and (not row["organic"])
        expl = ("Highest fertilizer farm matches criteria."
               if truth else "Highest fertilizer farm does not match crop/organic criteria.")
    else:
        expl = f"Maximum fertilizer is {max_fert}, not 1009."
    return truth, expl

def stmt_14(df: pd.DataFrame):
    """14. Non-organic farms have a higher average yield per acre (≈3.51 t/acre) than organic farms (≈3.23 t/acre)."""
    df["yield_per_acre"] = df["yield_tons"] / df["acreage"]
    org_avg = df[df["organic"]]["yield_per_acre"].mean()
    non_org_avg = df[~df["organic"]]["yield_per_acre"].mean()
    truth = (non_org_avg > org_avg) and (abs(non_org_avg - 3.51) <= 0.05) and (abs(org_avg - 3.23) <= 0.05)
    expl = (f"Organic avg = {org_avg:.3f} t/acre, Non‑organic avg = {non_org_avg:.3f} t/acre. "
            f"Both close to targets and non‑organic > organic.")
    return truth, expl

def stmt_15(df: pd.DataFrame):
    """15. Corn and soybean each appear in five farms, the highest frequency among crops."""
    counts = df["crop_type"].str.lower().value_counts()
    corn_cnt = counts.get("corn", 0)
    soy_cnt = counts.get("soybean", 0)
    max_cnt = counts.max()
    truth = (corn_cnt == 5) and (soy_cnt == 5) and (max_cnt == 5)
    expl = f"Counts – corn: {corn_cnt}, soybean: {soy_cnt}, max count: {max_cnt}."
    return truth, expl

def stmt_16(df: pd.DataFrame):
    """16. Every farm with a soil_quality_index below 73 is non-organic."""
    low = df[df["soil_quality_index"] < 73]
    truth = (~low["organic"]).all()
    if truth:
        expl = f"All {len(low)} low‑soil farms are non‑organic."
    else:
        viol = low[low["organic"]]
        expl = f"{len(viol)} farms below 73 are organic (ids: {viol['farm_id'].tolist()})."
    return truth, expl

def stmt_17(df: pd.DataFrame):
    """17. Organic farms have a higher average irrigation_hours_week (≈14.9 h) than non-organic farms (≈13.7 h)."""
    org_avg = df[df["organic"]]["irrigation_hours_week"].mean()
    non_org_avg = df[~df["organic"]]["irrigation_hours_week"].mean()
    truth = (org_avg > non_org_avg) and (abs(org_avg - 14.9) <= 0.2) and (abs(non_org_avg - 13.7) <= 0.2)
    expl = f"Organic avg = {org_avg:.2f} h, Non‑organic avg = {non_org_avg:.2f} h."
    return truth, expl

def stmt_18(df: pd.DataFrame):
    """18. The total fertilizer applied to all corn farms is 3 741 kg."""
    total = df[df["crop_type"].str.lower() == "corn"]["fertilizer_kg"].sum()
    truth = total == 3741
    expl = f"Total fertilizer for corn = {total} kg (target 3741)."
    return truth, expl

def stmt_19(df: pd.DataFrame):
    """19. Wheat farms together produce a total yield of 1 084.3 tons."""
    total = df[df["crop_type"].str.lower() == "wheat"]["yield_tons"].sum()
    truth = abs(total - 1084.3) <= 0.1
    expl = f"Total wheat yield = {total:.1f} t (target 1084.3±0.1)."
    return truth, expl

def stmt_20(df: pd.DataFrame):
    """20. Organic farms have a higher average soil_quality_index (≈78.3) than non-organic farms (≈74.8)."""
    org_avg = df[df["organic"]]["soil_quality_index"].mean()
    non_org_avg = df[~df["organic"]]["soil_quality_index"].mean()
    truth = (org_avg > non_org_avg) and (abs(org_avg - 78.3) <= 0.2) and (abs(non_org_avg - 74.8) <= 0.2)
    expl = f"Organic avg = {org_avg:.2f}, Non‑organic avg = {non_org_avg:.2f}."
    return truth, expl

def main():
    df = pd.read_csv("./GPT-3-Tables/table_58.csv")

    # Convert numeric columns
    for col in ["acreage", "yield_tons", "irrigation_hours_week", "fertilizer_kg", "soil_quality_index"]:
        df[col] = pd.to_numeric(df[col], errors="coerce")

    # Standardize organic column to boolean
    if df["organic"].dtype == object:
        df["organic"] = df["organic"].astype(str).str.strip().str.lower().map(
            {"true": True, "yes": True, "1": True, "t": True, "false": False, "no": False, "0": False, "f": False}
        )
    else:
        df["organic"] = df["organic"].astype(bool)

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