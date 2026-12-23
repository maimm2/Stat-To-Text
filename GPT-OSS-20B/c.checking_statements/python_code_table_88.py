import pandas as pd

def print_result(statement_no: int, description: str, truth: bool, explanation: str):
    status = "TRUE" if truth else "FALSE"
    print(f"\nStatement {statement_no}: {status}")
    print(f"  - {description}")
    print(f"  - Explanation: {explanation}")

def stmt_1(df: pd.DataFrame):
    """1. All corn farms have acreage between 90 and 137 acres."""
    corn = df[df["crop_type"] == "corn"]
    condition = corn["acreage"].between(90, 137, inclusive="both")
    truth = condition.all()
    if truth:
        expl = f"All {len(corn)} corn farms have acreage between 90 and 137."
    else:
        viol = corn[~condition]
        expl = f"{len(viol)} corn farms violate the acreage range."
    return truth, expl

def stmt_2(df: pd.DataFrame):
    """2. All wheat farms have yield_tons greater than 250."""
    wheat = df[df["crop_type"] == "wheat"]
    condition = wheat["yield_tons"] > 250
    truth = condition.all()
    if truth:
        expl = f"All {len(wheat)} wheat farms have yield_tons > 250."
    else:
        viol = wheat[~condition]
        expl = f"{len(viol)} wheat farms violate the yield_tons rule."
    return truth, expl

def stmt_3(df: pd.DataFrame):
    """3. There exists at least one rice farm with irrigation_hours_week less than 12."""
    rice = df[df["crop_type"] == "rice"]
    condition = rice["irrigation_hours_week"] < 12
    truth = condition.any()
    if truth:
        count = condition.sum()
        expl = f"{count} rice farm(s) have irrigation_hours_week < 12."
    else:
        expl = "No rice farm has irrigation_hours_week < 12."
    return truth, expl

def stmt_4(df: pd.DataFrame):
    """4. Most farms in the dataset are organic."""
    total = len(df)
    organic_count = (df["organic"] == "yes").sum()
    truth = organic_count > total / 2
    if truth:
        expl = f"{organic_count} out of {total} farms are organic."
    else:
        expl = f"Only {organic_count} out of {total} farms are organic."
    return truth, expl

def stmt_5(df: pd.DataFrame):
    """5. No soybean farm has soil_quality_index above 72."""
    soybean = df[df["crop_type"] == "soybean"]
    condition = soybean["soil_quality_index"] <= 72
    truth = condition.all()
    if truth:
        expl = f"All {len(soybean)} soybean farms have soil_quality_index <= 72."
    else:
        viol = soybean[~condition]
        expl = f"{len(viol)} soybean farms violate the soil_quality_index rule."
    return truth, expl

def stmt_6(df: pd.DataFrame):
    """6. If a farm has soil_quality_index above 80, then its yield_tons is less than 350."""
    high_soil = df[df["soil_quality_index"] > 80]
    condition = high_soil["yield_tons"] < 350
    truth = condition.all()
    if truth:
        expl = f"All {len(high_soil)} farms with soil_quality_index > 80 have yield_tons < 350."
    else:
        viol = high_soil[~condition]
        expl = f"{len(viol)} farms with soil_quality_index > 80 violate the yield_tons rule."
    return truth, expl

def stmt_7(df: pd.DataFrame):
    """7. All farms with irrigation_hours_week above 18 have yield_tons above 300."""
    high_irrig = df[df["irrigation_hours_week"] > 18]
    condition = high_irrig["yield_tons"] > 300
    truth = condition.all()
    if truth:
        expl = f"All {len(high_irrig)} farms with irrigation_hours_week > 18 have yield_tons > 300."
    else:
        viol = high_irrig[~condition]
        expl = f"{len(viol)} farms with irrigation_hours_week > 18 violate the yield_tons rule."
    return truth, expl

def stmt_8(df: pd.DataFrame):
    """8. There exists at least one farm with acreage less than 100 that is organic."""
    condition = (df["acreage"] < 100) & (df["organic"] == "yes")
    truth = condition.any()
    if truth:
        count = condition.sum()
        expl = f"{count} farm(s) have acreage < 100 and are organic."
    else:
        expl = "No farm has acreage < 100 and is organic."
    return truth, expl

def stmt_9(df: pd.DataFrame):
    """9. No farm has fertilizer_kg less than 600."""
    condition = df["fertilizer_kg"] >= 600
    truth = condition.all()
    if truth:
        expl = "All farms have fertilizer_kg >= 600."
    else:
        viol = df[~condition]
        expl = f"{len(viol)} farm(s) have fertilizer_kg < 600."
    return truth, expl

def stmt_10(df: pd.DataFrame):
    """10. All corn farms are organic."""
    corn = df[df["crop_type"] == "corn"]
    condition = corn["organic"] == "yes"
    truth = condition.all()
    if truth:
        expl = f"All {len(corn)} corn farms are organic."
    else:
        viol = corn[~condition]
        expl = f"{len(viol)} corn farms are not organic."
    return truth, expl

def stmt_11(df: pd.DataFrame):
    """11. All rice farms have yield_tons greater than 330."""
    rice = df[df["crop_type"] == "rice"]
    condition = rice["yield_tons"] > 330
    truth = condition.all()
    if truth:
        expl = f"All {len(rice)} rice farms have yield_tons > 330."
    else:
        viol = rice[~condition]
        expl = f"{len(viol)} rice farms violate the yield_tons rule."
    return truth, expl

def stmt_12(df: pd.DataFrame):
    """12. All soybean farms have yield_tons between 341 and 433.3."""
    soybean = df[df["crop_type"] == "soybean"]
    condition = soybean["yield_tons"].between(341, 433.3, inclusive="both")
    truth = condition.all()
    if truth:
        expl = f"All {len(soybean)} soybean farms have yield_tons between 341 and 433.3."
    else:
        viol = soybean[~condition]
        expl = f"{len(viol)} soybean farms violate the yield_tons range."
    return truth, expl

def stmt_13(df: pd.DataFrame):
    """13. The average irrigation_hours_week for corn farms is less than 18."""
    corn = df[df["crop_type"] == "corn"]
    mean_val = corn["irrigation_hours_week"].mean()
    truth = mean_val < 18
    if truth:
        expl = f"Average irrigation_hours_week for corn farms is {mean_val:.2f} (< 18)."
    else:
        expl = f"Average irrigation_hours_week for corn farms is {mean_val:.2f} (>= 18)."
    return truth, expl

def stmt_14(df: pd.DataFrame):
    """14. The maximum fertilizer_kg among wheat farms is 905."""
    wheat = df[df["crop_type"] == "wheat"]
    max_val = wheat["fertilizer_kg"].max()
    truth = max_val == 905
    if truth:
        expl = f"Maximum fertilizer_kg among wheat farms is {max_val}."
    else:
        expl = f"Maximum fertilizer_kg among wheat farms is {max_val} (expected 905)."
    return truth, expl

def stmt_15(df: pd.DataFrame):
    """15. The minimum soil_quality_index among all farms is 68.0."""
    min_val = df["soil_quality_index"].min()
    truth = min_val == 68.0
    if truth:
        expl = f"Minimum soil_quality_index is {min_val}."
    else:
        expl = f"Minimum soil_quality_index is {min_val} (expected 68.0)."
    return truth, expl

def stmt_16(df: pd.DataFrame):
    """16. The farm with the highest yield_tons is F088003."""
    max_row = df.loc[df["yield_tons"].idxmax()]
    farm_id = max_row["farm_id"]
    truth = farm_id == "F088003"
    if truth:
        expl = f"Farm with highest yield_tons is {farm_id}."
    else:
        expl = f"Farm with highest yield_tons is {farm_id} (expected F088003)."
    return truth, expl

def stmt_17(df: pd.DataFrame):
    """17. The farm with the lowest acreage is F088014."""
    min_row = df.loc[df["acreage"].idxmin()]
    farm_id = min_row["farm_id"]
    truth = farm_id == "F088014"
    if truth:
        expl = f"Farm with lowest acreage is {farm_id}."
    else:
        expl = f"Farm with lowest acreage is {farm_id} (expected F088014)."
    return truth, expl

def stmt_18(df: pd.DataFrame):
    """18. The number of farms with organic = yes is 13."""
    count = (df["organic"] == "yes").sum()
    truth = count == 13
    if truth:
        expl = f"There are {count} organic farms."
    else:
        expl = f"There are {count} organic farms (expected 13)."
    return truth, expl

def stmt_19(df: pd.DataFrame):
    """19. The average soil_quality_index for corn farms is greater than 75."""
    corn = df[df["crop_type"] == "corn"]
    mean_val = corn["soil_quality_index"].mean()
    truth = mean_val > 75
    if truth:
        expl = f"Average soil_quality_index for corn farms is {mean_val:.2f} (> 75)."
    else:
        expl = f"Average soil_quality_index for corn farms is {mean_val:.2f} (<= 75)."
    return truth, expl

def stmt_20(df: pd.DataFrame):
    """20. The average irrigation_hours_week for all farms is less than 18."""
    mean_val = df["irrigation_hours_week"].mean()
    truth = mean_val < 18
    if truth:
        expl = f"Average irrigation_hours_week for all farms is {mean_val:.2f} (< 18)."
    else:
        expl = f"Average irrigation_hours_week for all farms is {mean_val:.2f} (>= 18)."
    return truth, expl

def main():
    df = pd.read_csv("/content/drive/MyDrive/PhD2020/Year6/Spring2026/RA2026/July_Final_Setup_Results/GPT-3-Tables/table_88.csv")

    # Convert numeric columns
    numeric_cols = ["acreage", "yield_tons", "irrigation_hours_week", "fertilizer_kg", "soil_quality_index"]
    for col in numeric_cols:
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