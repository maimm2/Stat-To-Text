import pandas as pd

def print_result(statement_no: int, description: str, truth: bool, explanation: str):
    status = "TRUE" if truth else "FALSE"
    print(f"\nStatement {statement_no}: {status}")
    print(f"  - {description}")
    print(f"  - Explanation: {explanation}")

def stmt_1(df: pd.DataFrame):
    """1. All organic farms have a soil quality index of at least 68.5."""
    organic = df[df["organic"]]
    condition = organic["soil_quality_index"] >= 68.5
    truth = condition.all()
    if truth:
        expl = f"All {len(organic)} organic farms meet the threshold."
    else:
        viol = organic[~condition]
        expl = f"{len(viol)} organic farms violate (soil_quality_index values: {viol['soil_quality_index'].tolist()})."
    return truth, expl

def stmt_2(df: pd.DataFrame):
    """2. No farm with a soil quality index greater than 80 is organic."""
    high_soil = df[df["soil_quality_index"] > 80]
    condition = ~high_soil["organic"]
    truth = condition.all()
    if truth:
        expl = f"No farm with soil_quality_index > 80 is organic (found {len(high_soil)} such farms)."
    else:
        viol = high_soil[high_soil["organic"]]
        expl = f"{len(viol)} farms violate (farm_id: {viol['farm_id'].tolist()})."
    return truth, expl

def stmt_3(df: pd.DataFrame):
    """3. There exists at least one corn farm with irrigation hours per week above 19."""
    corn = df[df["crop_type"].str.lower() == "corn"]
    condition = corn["irrigation_hours_week"] > 19
    truth = condition.any()
    if truth:
        viol = corn[condition]
        expl = f"Found {len(viol)} corn farm(s) with irrigation > 19 (e.g., farm_id {viol.iloc[0]['farm_id']})."
    else:
        expl = "No corn farm has irrigation > 19."
    return truth, expl

def stmt_4(df: pd.DataFrame):
    """4. There exists at least one wheat farm with fertilizer usage below 700 kg."""
    wheat = df[df["crop_type"].str.lower() == "wheat"]
    condition = wheat["fertilizer_kg"] < 700
    truth = condition.any()
    if truth:
        viol = wheat[condition]
        expl = f"Found {len(viol)} wheat farm(s) with fertilizer < 700 (e.g., farm_id {viol.iloc[0]['farm_id']})."
    else:
        expl = "No wheat farm uses < 700 kg fertilizer."
    return truth, expl

def stmt_5(df: pd.DataFrame):
    """5. Most farms have a soil quality index of at least 70."""
    condition = df["soil_quality_index"] >= 70
    count_true = condition.sum()
    total = len(df)
    truth = count_true > total / 2
    expl = f"{count_true}/{total} farms meet the threshold."
    return truth, expl

def stmt_6(df: pd.DataFrame):
    """6. Most farms use less than 1000 kg of fertilizer."""
    condition = df["fertilizer_kg"] < 1000
    count_true = condition.sum()
    total = len(df)
    truth = count_true > total / 2
    expl = f"{count_true}/{total} farms use < 1000 kg fertilizer."
    return truth, expl

def stmt_7(df: pd.DataFrame):
    """7. If a farm grows corn, then its soil quality index is at least 68.5."""
    corn = df[df["crop_type"].str.lower() == "corn"]
    condition = corn["soil_quality_index"] >= 68.5
    truth = condition.all()
    if truth:
        expl = f"All {len(corn)} corn farms satisfy the soil quality condition."
    else:
        viol = corn[~condition]
        expl = f"{len(viol)} corn farms violate (soil_quality_index values: {viol['soil_quality_index'].tolist()})."
    return truth, expl

def stmt_8(df: pd.DataFrame):
    """8. If a farm's soil quality index is below 70, then it is organic."""
    low_soil = df[df["soil_quality_index"] < 70]
    condition = low_soil["organic"]
    truth = condition.all()
    if truth:
        expl = f"All {len(low_soil)} low‑soil farms are organic."
    else:
        viol = low_soil[~condition]
        expl = f"{len(viol)} low‑soil farms are not organic (farm_id: {viol['farm_id'].tolist()})."
    return truth, expl

def stmt_9(df: pd.DataFrame):
    """9. No wheat farm has a soil quality index below 70."""
    wheat = df[df["crop_type"].str.lower() == "wheat"]
    condition = wheat["soil_quality_index"] >= 70
    truth = condition.all()
    if truth:
        expl = f"All {len(wheat)} wheat farms have soil_quality_index >= 70."
    else:
        viol = wheat[~condition]
        expl = f"{len(viol)} wheat farms violate (soil_quality_index values: {viol['soil_quality_index'].tolist()})."
    return truth, expl

def stmt_10(df: pd.DataFrame):
    """10. All soybean farms have fertilizer usage of at least 800 kg."""
    soy = df[df["crop_type"].str.lower() == "soybean"]
    condition = soy["fertilizer_kg"] >= 800
    truth = condition.all()
    if truth:
        expl = f"All {len(soy)} soybean farms meet the fertilizer threshold."
    else:
        viol = soy[~condition]
        expl = f"{len(viol)} soybean farms violate (fertilizer_kg values: {viol['fertilizer_kg'].tolist()})."
    return truth, expl

def stmt_11(df: pd.DataFrame):
    """11. If a farm's fertilizer usage is exactly 1024 kg, then it is not organic."""
    exact = df[df["fertilizer_kg"] == 1024]
    condition = ~exact["organic"]
    truth = condition.all()
    if truth:
        expl = f"All {len(exact)} farms with 1024 kg fertilizer are non‑organic."
    else:
        viol = exact[exact["organic"]]
        expl = f"{len(viol)} farms violate (farm_id: {viol['farm_id'].tolist()})."
    return truth, expl

def stmt_12(df: pd.DataFrame):
    """12. All rice farms have acreage greater than 150."""
    rice = df[df["crop_type"].str.lower() == "rice"]
    condition = rice["acreage"] > 150
    truth = condition.all()
    if truth:
        expl = f"All {len(rice)} rice farms have acreage > 150."
    else:
        viol = rice[~condition]
        expl = f"{len(viol)} rice farms violate (acreage values: {viol['acreage'].tolist()})."
    return truth, expl

def stmt_13(df: pd.DataFrame):
    """13. All corn farms have irrigation hours per week of at most 20."""
    corn = df[df["crop_type"].str.lower() == "corn"]
    condition = corn["irrigation_hours_week"] <= 20
    truth = condition.all()
    if truth:
        expl = f"All {len(corn)} corn farms have irrigation ≤ 20."
    else:
        viol = corn[~condition]
        expl = f"{len(viol)} corn farms violate (irrigation_hours_week values: {viol['irrigation_hours_week'].tolist()})."
    return truth, expl

def stmt_14(df: pd.DataFrame):
    """14. The average yield of wheat farms exceeds 350 tons."""
    wheat = df[df["crop_type"].str.lower() == "wheat"]
    avg_yield = wheat["yield_tons"].mean()
    truth = avg_yield > 350
    expl = f"Average wheat yield = {avg_yield:.2f} tons."
    return truth, expl

def stmt_15(df: pd.DataFrame):
    """15. All farms with irrigation hours per week of at least 18 have a soil quality index of at least 71.4."""
    high_irrig = df[df["irrigation_hours_week"] >= 18]
    condition = high_irrig["soil_quality_index"] >= 71.4
    truth = condition.all()
    if truth:
        expl = f"All {len(high_irrig)} farms with irrigation ≥ 18 meet the soil quality threshold."
    else:
        viol = high_irrig[~condition]
        expl = f"{len(viol)} farms violate (soil_quality_index values: {viol['soil_quality_index'].tolist()})."
    return truth, expl

def stmt_16(df: pd.DataFrame):
    """16. No soybean farm has a soil quality index below 69.2."""
    soy = df[df["crop_type"].str.lower() == "soybean"]
    condition = soy["soil_quality_index"] >= 69.2
    truth = condition.all()
    if truth:
        expl = f"All {len(soy)} soybean farms have soil_quality_index ≥ 69.2."
    else:
        viol = soy[~condition]
        expl = f"{len(viol)} soybean farms violate (soil_quality_index values: {viol['soil_quality_index'].tolist()})."
    return truth, expl

def stmt_17(df: pd.DataFrame):
    """17. All farms with acreage less than 80 are wheat."""
    small = df[df["acreage"] < 80]
    condition = small["crop_type"].str.lower() == "wheat"
    truth = condition.all()
    if truth:
        expl = f"All {len(small)} farms with acreage < 80 are wheat."
    else:
        viol = small[~condition]
        expl = f"{len(viol)} farms violate (crop_type values: {viol['crop_type'].tolist()})."
    return truth, expl

def stmt_18(df: pd.DataFrame):
    """18. The highest yield per acre in the table is achieved by a wheat farm."""
    df = df.copy()
    df["yield_per_acre"] = df["yield_tons"] / df["acreage"]
    max_yield = df["yield_per_acre"].max()
    farms_max = df[df["yield_per_acre"] == max_yield]
    truth = any(farms_max["crop_type"].str.lower() == "wheat")
    if truth:
        expl = f"Maximum yield/acre = {max_yield:.4f}, achieved by {len(farms_max)} farm(s), including wheat."
    else:
        expl = f"Maximum yield/acre = {max_yield:.4f}, but no wheat farm attains it."
    return truth, expl

def stmt_19(df: pd.DataFrame):
    """19. All farms with fertilizer usage of exactly 958 kg have a soil quality index of 71.4."""
    exact = df[df["fertilizer_kg"] == 958]
    condition = exact["soil_quality_index"] == 71.4
    truth = condition.all()
    if truth:
        expl = f"All {len(exact)} farms with 958 kg fertilizer have soil_quality_index 71.4."
    else:
        viol = exact[~condition]
        expl = f"{len(viol)} farms violate (soil_quality_index values: {viol['soil_quality_index'].tolist()})."
    return truth, expl

def stmt_20(df: pd.DataFrame):
    """20. There are more organic farms than non-organic farms."""
    organic_count = df["organic"].sum()
    non_organic_count = len(df) - organic_count
    truth = organic_count > non_organic_count
    expl = f"Organic: {organic_count}, Non‑organic: {non_organic_count}."
    return truth, expl

def main():
    df = pd.read_csv("./GPT-3-Tables/table_38.csv")

    # Convert numeric columns
    numeric_cols = ["farm_id", "acreage", "yield_tons", "irrigation_hours_week",
                    "fertilizer_kg", "soil_quality_index"]
    for col in numeric_cols:
        df[col] = pd.to_numeric(df[col], errors="coerce")

    # Standardize organic column to boolean
    if df["organic"].dtype != bool:
        df["organic"] = df["organic"].astype(str).str.strip().str.lower().map(
            {"true": True, "t": True, "yes": True, "y": True, "1": True,
             "false": False, "f": False, "no": False, "n": False, "0": False}
        ).fillna(False)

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