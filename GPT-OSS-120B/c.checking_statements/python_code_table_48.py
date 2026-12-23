import pandas as pd

def print_result(statement_no: int, description: str, truth: bool, explanation: str):
    status = "TRUE" if truth else "FALSE"
    print(f"\nStatement {statement_no}: {status}")
    print(f"  - {description}")
    print(f"  - Explanation: {explanation}")

def stmt_1(df: pd.DataFrame):
    """1. No wheat farm in the table is certified organic."""
    wheat = df[df["crop_type"] == "wheat"]
    viol = wheat[wheat["organic"]]
    truth = viol.empty
    if truth:
        expl = "No wheat farms are organic."
    else:
        expl = f"{len(viol)} wheat farm(s) are organic: {', '.join(viol['farm_id'].tolist())}."
    return truth, expl

def stmt_2(df: pd.DataFrame):
    """2. All wheat farms have a soil quality index between 68.0 and 82.3."""
    wheat = df[df["crop_type"] == "wheat"]
    condition = wheat["soil_quality_index"].between(68.0, 82.3, inclusive="both")
    truth = condition.all()
    if truth:
        expl = "All wheat farms' soil quality indices lie within 68.0‑82.3."
    else:
        viol = wheat[~condition]
        expl = f"{len(viol)} wheat farm(s) violate the range: {', '.join(viol['farm_id'].tolist())}."
    return truth, expl

def stmt_3(df: pd.DataFrame):
    """3. Wheat farms have a higher average total yield (375 tons) than rice farms (about 334 tons)."""
    wheat_avg = df[df["crop_type"] == "wheat"]["yield_tons"].mean()
    rice_avg = df[df["crop_type"] == "rice"]["yield_tons"].mean()
    truth = wheat_avg > rice_avg
    expl = f"Wheat avg yield = {wheat_avg:.2f} tons; Rice avg yield = {rice_avg:.2f} tons."
    return truth, expl

def stmt_4(df: pd.DataFrame):
    """4. Rice farms receive more irrigation hours per week on average (≈16.7 h) than wheat farms (≈13.5 h)."""
    rice_avg = df[df["crop_type"] == "rice"]["irrigation_hours_week"].mean()
    wheat_avg = df[df["crop_type"] == "wheat"]["irrigation_hours_week"].mean()
    truth = rice_avg > wheat_avg
    expl = f"Rice avg irrigation = {rice_avg:.2f} h; Wheat avg irrigation = {wheat_avg:.2f} h."
    return truth, expl

def stmt_5(df: pd.DataFrame):
    """5. Every farm irrigated 19 hours or more per week is organic."""
    high_irrig = df[df["irrigation_hours_week"] >= 19]
    non_org = high_irrig[~high_irrig["organic"]]
    truth = non_org.empty
    if truth:
        expl = f"All {len(high_irrig)} farms with ≥19 h irrigation are organic."
    else:
        expl = f"{len(non_org)} farm(s) with ≥19 h irrigation are non‑organic: {', '.join(non_org['farm_id'].tolist())}."
    return truth, expl

def stmt_6(df: pd.DataFrame):
    """6. The only corn farm (F048006) is organic and has a soil quality index of 72.6."""
    corn = df[df["crop_type"] == "corn"]
    truth = (
        len(corn) == 1
        and corn.iloc[0]["farm_id"] == "F048006"
        and corn.iloc[0]["organic"]
        and abs(corn.iloc[0]["soil_quality_index"] - 72.6) < 1e-6
    )
    if truth:
        expl = "Corn farm F048006 is organic with soil quality index 72.6."
    else:
        expl = f"Corn farm check failed: rows={len(corn)}, details={corn[['farm_id','organic','soil_quality_index']].to_dict(orient='records')}."
    return truth, expl

def stmt_7(df: pd.DataFrame):
    """7. Most farms (9 of 15) are certified organic."""
    total = len(df)
    organic_cnt = df["organic"].sum()
    truth = total == 15 and organic_cnt == 9
    expl = f"{organic_cnt} organic farms out of {total} total."
    return truth, expl

def stmt_8(df: pd.DataFrame):
    """8. All organic farms use less than 1,000 kg of fertilizer, while two non‑organic farms use more than 1,000 kg."""
    organic = df[df["organic"]]
    non_org = df[~df["organic"]]
    cond_org = (organic["fertilizer_kg"] < 1000).all()
    cnt_non_org_high = (non_org["fertilizer_kg"] > 1000).sum()
    truth = cond_org and cnt_non_org_high == 2
    expl = f"Organic farms <1000 kg: {cond_org}; Non‑organic >1000 kg count: {cnt_non_org_high}."
    return truth, expl

def stmt_9(df: pd.DataFrame):
    """9. The highest yield per acre (about 5 tons per acre) is achieved by the organic rice farm F048002."""
    df["yield_per_acre"] = df["yield_tons"] / df["acreage"]
    max_row = df.loc[df["yield_per_acre"].idxmax()]
    truth = (
        max_row["farm_id"] == "F048002"
        and max_row["organic"]
        and max_row["crop_type"] == "rice"
    )
    expl = f"Max yield/acre = {max_row['yield_per_acre']:.2f} (farm {max_row['farm_id']})."
    return truth, expl

def stmt_10(df: pd.DataFrame):
    """10. Organic farms have an average soil quality index of ≈73.5, slightly lower than the ≈74.9 average for non‑organic farms."""
    org_avg = df[df["organic"]]["soil_quality_index"].mean()
    non_org_avg = df[~df["organic"]]["soil_quality_index"].mean()
    truth = org_avg < non_org_avg
    expl = f"Organic avg = {org_avg:.2f}; Non‑organic avg = {non_org_avg:.2f}."
    return truth, expl

def stmt_11(df: pd.DataFrame):
    """11. The farm with the highest soil quality index (82.3) is a non‑organic wheat farm (F048001)."""
    max_val = df["soil_quality_index"].max()
    max_row = df.loc[df["soil_quality_index"].idxmax()]
    truth = (
        abs(max_val - 82.3) < 1e-6
        and max_row["farm_id"] == "F048001"
        and max_row["crop_type"] == "wheat"
        and not max_row["organic"]
    )
    expl = f"Highest SQI = {max_val} (farm {max_row['farm_id']}, organic={max_row['organic']})."
    return truth, expl

def stmt_12(df: pd.DataFrame):
    """12. The lowest soil quality index (68.0) belongs to a non‑organic wheat farm (F048003)."""
    min_val = df["soil_quality_index"].min()
    min_row = df.loc[df["soil_quality_index"].idxmin()]
    truth = (
        abs(min_val - 68.0) < 1e-6
        and min_row["farm_id"] == "F048003"
        and min_row["crop_type"] == "wheat"
        and not min_row["organic"]
    )
    expl = f"Lowest SQI = {min_val} (farm {min_row['farm_id']}, organic={min_row['organic']})."
    return truth, expl

def stmt_13(df: pd.DataFrame):
    """13. Soybean farms have an average total yield (≈323 tons) lower than wheat farms but higher than the single corn farm (302.8 tons)."""
    soy_avg = df[df["crop_type"] == "soybean"]["yield_tons"].mean()
    wheat_avg = df[df["crop_type"] == "wheat"]["yield_tons"].mean()
    corn_avg = df[df["crop_type"] == "corn"]["yield_tons"].mean()
    truth = soy_avg < wheat_avg and soy_avg > corn_avg
    expl = f"Soy avg = {soy_avg:.2f}; Wheat avg = {wheat_avg:.2f}; Corn avg = {corn_avg:.2f}."
    return truth, expl

def stmt_14(df: pd.DataFrame):
    """14. All rice farms have irrigation hours per week between 10.9 and 20.0."""
    rice = df[df["crop_type"] == "rice"]
    condition = rice["irrigation_hours_week"].between(10.9, 20.0, inclusive="both")
    truth = condition.all()
    if truth:
        expl = "All rice farms satisfy the irrigation range."
    else:
        viol = rice[~condition]
        expl = f"{len(viol)} rice farm(s) violate: {', '.join(viol['farm_id'].tolist())}."
    return truth, expl

def stmt_15(df: pd.DataFrame):
    """15. Every organic farm’s soil quality index lies between 69.7 and 78.5."""
    org = df[df["organic"]]
    condition = org["soil_quality_index"].between(69.7, 78.5, inclusive="both")
    truth = condition.all()
    if truth:
        expl = "All organic farms' SQI within 69.7‑78.5."
    else:
        viol = org[~condition]
        expl = f"{len(viol)} organic farm(s) violate: {', '.join(viol['farm_id'].tolist())}."
    return truth, expl

def stmt_16(df: pd.DataFrame):
    """16. The average acreage of organic farms (≈108 acres) is slightly lower than that of non‑organic farms (≈109 acres)."""
    org_avg = df[df["organic"]]["acreage"].mean()
    non_org_avg = df[~df["organic"]]["acreage"].mean()
    truth = org_avg < non_org_avg
    expl = f"Organic avg acreage = {org_avg:.2f}; Non‑organic avg acreage = {non_org_avg:.2f}."
    return truth, expl

def stmt_17(df: pd.DataFrame):
    """17. The three farms with irrigation above 19 hours per week are all rice or soybean and are organic."""
    high = df[df["irrigation_hours_week"] > 19]
    truth = (
        len(high) == 3
        and set(high["crop_type"]).issubset({"rice", "soybean"})
        and high["organic"].all()
    )
    expl = f"{len(high)} farms >19 h: IDs={', '.join(high['farm_id'].tolist())}, crops={set(high['crop_type'])}, all organic={high['organic'].all()}."
    return truth, expl

def stmt_18(df: pd.DataFrame):
    """18. Organic farms together use about 7,300 kg of fertilizer, which exceeds the ≈5,250 kg used by non‑organic farms."""
    org_sum = df[df["organic"]]["fertilizer_kg"].sum()
    non_org_sum = df[~df["organic"]]["fertilizer_kg"].sum()
    truth = org_sum > non_org_sum
    expl = f"Organic total = {org_sum:.0f} kg; Non‑organic total = {non_org_sum:.0f} kg."
    return truth, expl

def stmt_19(df: pd.DataFrame):
    """19. Rice farms have the highest average yield per acre (≈3.5 tons/acre), surpassing wheat (≈3.26) and soybean (≈2.82)."""
    df["yield_per_acre"] = df["yield_tons"] / df["acreage"]
    avg_by_crop = df.groupby("crop_type")["yield_per_acre"].mean()
    truth = (
        avg_by_crop["rice"] > avg_by_crop.get("wheat", -1)
        and avg_by_crop["rice"] > avg_by_crop.get("soybean", -1)
    )
    expl = f"Avg yield/acre: {avg_by_crop.to_dict()}."
    return truth, expl

def stmt_20(df: pd.DataFrame):
    """20. The farm with the greatest acreage (140 acres) is the organic corn farm F048006."""
    max_acre = df["acreage"].max()
    max_row = df.loc[df["acreage"].idxmax()]
    truth = (
        abs(max_acre - 140) < 1e-6
        and max_row["farm_id"] == "F048006"
        and max_row["crop_type"] == "corn"
        and max_row["organic"]
    )
    expl = f"Max acreage = {max_acre} (farm {max_row['farm_id']}, organic={max_row['organic']})."
    return truth, expl

def main():
    df = pd.read_csv("./GPT-3-Tables/table_48.csv")

    # Convert numeric columns
    numeric_cols = ["acreage", "yield_tons", "irrigation_hours_week", "fertilizer_kg", "soil_quality_index"]
    for col in numeric_cols:
        df[col] = pd.to_numeric(df[col], errors="coerce")

    # Standardize organic column to boolean
    df["organic"] = df["organic"].astype(str).str.lower().map({"true": True, "false": False, "yes": True, "no": False, "1": True, "0": False})
    df["organic"] = df["organic"].fillna(False)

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
        truth, explanation = func(df.copy())
        print_result(num, func.__doc__.strip(), truth, explanation)

if __name__ == "__main__":
    main()