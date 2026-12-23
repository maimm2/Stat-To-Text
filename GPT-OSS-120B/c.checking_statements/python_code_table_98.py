import pandas as pd

def print_result(statement_no: int, description: str, truth: bool, explanation: str):
    status = "TRUE" if truth else "FALSE"
    print(f"\nStatement {statement_no}: {status}")
    print(f"  - {description}")
    print(f"  - Explanation: {explanation}")

def to_bool(series):
    return series.astype(str).str.lower().isin(["true", "yes", "y", "1"])

def stmt_1(df):
    """1. All corn farms have irrigation hours per week of at least 10.4 hours."""
    corn = df[df["crop_type"] == "corn"]
    condition = corn["irrigation_hours_week"] >= 10.4
    truth = condition.all()
    if truth:
        expl = f"All {len(corn)} corn farms meet the minimum irrigation."
    else:
        viol = corn[~condition]
        expl = f"{len(viol)} corn farms violate (irrigation: {viol['irrigation_hours_week'].tolist()})."
    return truth, expl

def stmt_2(df):
    """2. No wheat farm has irrigation hours per week above 13.2 hours."""
    wheat = df[df["crop_type"] == "wheat"]
    condition = wheat["irrigation_hours_week"] <= 13.2
    truth = condition.all()
    if truth:
        expl = f"All {len(wheat)} wheat farms have irrigation ≤13.2."
    else:
        viol = wheat[~condition]
        expl = f"{len(viol)} wheat farms exceed (irrigation: {viol['irrigation_hours_week'].tolist()})."
    return truth, expl

def stmt_3(df):
    """3. Most farms (9 out of 15) are certified organic."""
    total = len(df)
    organic_cnt = df["organic"].sum()
    truth = (total == 15) and (organic_cnt == 9)
    expl = f"{organic_cnt} organic out of {total} farms."
    return truth, expl

def stmt_4(df):
    """4. The farm with the highest soil quality index (82.0) is a corn farm (F098014) and it is organic."""
    max_val = df["soil_quality_index"].max()
    row = df[df["soil_quality_index"] == max_val]
    truth = (
        abs(max_val - 82.0) < 1e-6
        and len(row) == 1
        and row.iloc[0]["farm_id"] == "F098014"
        and row.iloc[0]["crop_type"] == "corn"
        and row.iloc[0]["organic"]
    )
    if truth:
        expl = "Farm F098014 matches all conditions."
    else:
        expl = f"Max soil quality = {max_val}. Row details: {row.to_dict(orient='records')}."
    return truth, expl

def stmt_5(df):
    """5. There exists at least one soybean farm with a yield exceeding 450 tons (F098001 with 459.8 tons)."""
    soy = df[df["crop_type"] == "soybean"]
    condition = soy["yield_tons"] > 450
    truth = condition.any()
    if truth:
        viol = soy[condition]
        expl = f"Found {len(viol)} soybean farm(s) exceeding 450 tons (e.g., {viol.iloc[0]['farm_id']})."
    else:
        expl = "No soybean farm exceeds 450 tons."
    return truth, expl

def stmt_6(df):
    """6. Any farm using over 1000 kg of fertilizer is organic."""
    high_fert = df[df["fertilizer_kg"] > 1000]
    condition = high_fert["organic"]
    truth = condition.all()
    if truth:
        expl = f"All {len(high_fert)} farms with >1000 kg fertilizer are organic."
    else:
        viol = high_fert[~condition]
        expl = f"{len(viol)} farm(s) with >1000 kg fertilizer are non‑organic (ids: {viol['farm_id'].tolist()})."
    return truth, expl

def stmt_7(df):
    """7. The average yield of rice farms is approximately 358 tons, which is below 400 tons."""
    rice = df[df["crop_type"] == "rice"]
    avg_yield = rice["yield_tons"].mean()
    truth = avg_yield < 400
    expl = f"Average rice yield = {avg_yield:.2f} tons."
    return truth, expl

def stmt_8(df):
    """8. All organic farms have irrigation hours per week of at most 18.8 hours."""
    organic = df[df["organic"]]
    condition = organic["irrigation_hours_week"] <= 18.8
    truth = condition.all()
    if truth:
        expl = f"All {len(organic)} organic farms satisfy the irrigation limit."
    else:
        viol = organic[~condition]
        expl = f"{len(viol)} organic farm(s) exceed limit (irrigation: {viol['irrigation_hours_week'].tolist()})."
    return truth, expl

def stmt_9(df):
    """9. No soybean farm has a soil quality index below 68.2."""
    soy = df[df["crop_type"] == "soybean"]
    condition = soy["soil_quality_index"] >= 68.2
    truth = condition.all()
    if truth:
        expl = f"All {len(soy)} soybean farms have soil quality ≥68.2."
    else:
        viol = soy[~condition]
        expl = f"{len(viol)} soybean farm(s) below threshold (soil quality: {viol['soil_quality_index'].tolist()})."
    return truth, expl

def stmt_10(df):
    """10. Most corn farms (4 out of 5) have yields above 400 tons."""
    corn = df[df["crop_type"] == "corn"]
    total = len(corn)
    high_yield = corn[corn["yield_tons"] > 400]
    truth = (total == 5) and (len(high_yield) >= 4)
    expl = f"{len(high_yield)} out of {total} corn farms exceed 400 tons."
    return truth, expl

def stmt_11(df):
    """11. The farm with the smallest fertilizer application (621 kg) is a corn farm (F098005) and it is organic."""
    min_val = df["fertilizer_kg"].min()
    row = df[df["fertilizer_kg"] == min_val]
    truth = (
        abs(min_val - 621) < 1e-6
        and len(row) == 1
        and row.iloc[0]["farm_id"] == "F098005"
        and row.iloc[0]["crop_type"] == "corn"
        and row.iloc[0]["organic"]
    )
    if truth:
        expl = "Farm F098005 matches all conditions."
    else:
        expl = f"Min fertilizer = {min_val}. Row details: {row.to_dict(orient='records')}."
    return truth, expl

def stmt_12(df):
    """12. All wheat farms have soil quality indices above 74.0."""
    wheat = df[df["crop_type"] == "wheat"]
    condition = wheat["soil_quality_index"] > 74.0
    truth = condition.all()
    if truth:
        expl = f"All {len(wheat)} wheat farms have soil quality >74.0."
    else:
        viol = wheat[~condition]
        expl = f"{len(viol)} wheat farm(s) violate (soil quality: {viol['soil_quality_index'].tolist()})."
    return truth, expl

def stmt_13(df):
    """13. There exists at least one organic rice farm with irrigation hours above 15 hours (F098011)."""
    cond = (df["organic"]) & (df["crop_type"] == "rice") & (df["irrigation_hours_week"] > 15)
    truth = cond.any()
    if truth:
        viol = df[cond]
        expl = f"Found {len(viol)} farm(s) (e.g., {viol.iloc[0]['farm_id']})."
    else:
        expl = "No organic rice farm exceeds 15 irrigation hours."
    return truth, expl

def stmt_14(df):
    """14. No farm with acreage greater than 140 acres is non‑organic."""
    large = df[df["acreage"] > 140]
    condition = large["organic"]
    truth = condition.all()
    if truth:
        expl = f"All {len(large)} large farms are organic."
    else:
        viol = large[~condition]
        expl = f"{len(viol)} large farm(s) are non‑organic (ids: {viol['farm_id'].tolist()})."
    return truth, expl

def stmt_15(df):
    """15. If a farm’s yield is below 350 tons, it is a rice farm."""
    low_yield = df[df["yield_tons"] < 350]
    condition = low_yield["crop_type"] == "rice"
    truth = condition.all()
    if truth:
        expl = f"All {len(low_yield)} low‑yield farms are rice."
    else:
        viol = low_yield[~condition]
        expl = f"{len(viol)} low‑yield farm(s) are not rice (ids: {viol['farm_id'].tolist()})."
    return truth, expl

def stmt_16(df):
    """16. All farms with soil quality index above 80 are organic."""
    high_sq = df[df["soil_quality_index"] > 80]
    condition = high_sq["organic"]
    truth = condition.all()
    if truth:
        expl = f"All {len(high_sq)} farms with SQ >80 are organic."
    else:
        viol = high_sq[~condition]
        expl = f"{len(viol)} farm(s) with SQ >80 are non‑organic (ids: {viol['farm_id'].tolist()})."
    return truth, expl

def stmt_17(df):
    """17. The median irrigation hours per week across all farms is 13.2 hours."""
    median_val = df["irrigation_hours_week"].median()
    truth = abs(median_val - 13.2) < 1e-6
    expl = f"Median irrigation = {median_val:.2f} hours."
    return truth, expl

def stmt_18(df):
    """18. Most farms (12 out of 15) have soil quality indices of at least 70.0."""
    total = len(df)
    cnt = (df["soil_quality_index"] >= 70.0).sum()
    truth = (total == 15) and (cnt >= 12)
    expl = f"{cnt} out of {total} farms have SQ ≥70.0."
    return truth, expl

def stmt_19(df):
    """19. No soybean farm has irrigation hours exceeding 18.0 hours."""
    soy = df[df["crop_type"] == "soybean"]
    condition = soy["irrigation_hours_week"] <= 18.0
    truth = condition.all()
    if truth:
        expl = f"All {len(soy)} soybean farms meet the irrigation limit."
    else:
        viol = soy[~condition]
        expl = f"{len(viol)} soybean farm(s) exceed limit (irrigation: {viol['irrigation_hours_week'].tolist()})."
    return truth, expl

def stmt_20(df):
    """20. If a farm is non‑organic, its fertilizer usage is at most 918 kg."""
    non_org = df[~df["organic"]]
    condition = non_org["fertilizer_kg"] <= 918
    truth = condition.all()
    if truth:
        expl = f"All {len(non_org)} non‑organic farms have fertilizer ≤918 kg."
    else:
        viol = non_org[~condition]
        expl = f"{len(viol)} non‑organic farm(s) exceed limit (fertilizer: {viol['fertilizer_kg'].tolist()})."
    return truth, expl

def main():
    df = pd.read_csv("./GPT-3-Tables/table_98.csv")
    # Convert numeric columns
    for col in ["acreage", "yield_tons", "irrigation_hours_week", "fertilizer_kg", "soil_quality_index"]:
        df[col] = pd.to_numeric(df[col], errors="coerce")
    # Convert organic to boolean
    if df["organic"].dtype != bool:
        df["organic"] = to_bool(df["organic"])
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