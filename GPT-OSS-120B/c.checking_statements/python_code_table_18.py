import pandas as pd

def print_result(statement_no: int, description: str, truth: bool, explanation: str):
    status = "TRUE" if truth else "FALSE"
    print(f"\nStatement {statement_no}: {status}")
    print(f"  - {description}")
    print(f"  - Explanation: {explanation}")

def stmt_1(df: pd.DataFrame):
    """1. All organic farms have a soil quality index of at least 69.6."""
    organic = df[df["organic"] == True]
    condition = organic["soil_quality_index"] >= 69.6
    truth = condition.all()
    if truth:
        expl = f"All {len(organic)} organic farms meet the threshold."
    else:
        viol = organic[~condition]
        expl = f"{len(viol)} organic farms violate (soil_quality_index: {viol['soil_quality_index'].tolist()})."
    return truth, expl

def stmt_2(df: pd.DataFrame):
    """2. All non‑organic farms receive more than 11 irrigation hours per week."""
    non_org = df[df["organic"] == False]
    condition = non_org["irrigation_hours_week"] > 11
    truth = condition.all()
    if truth:
        expl = f"All {len(non_org)} non‑organic farms have >11 irrigation hours."
    else:
        viol = non_org[~condition]
        expl = f"{len(viol)} non‑organic farms violate (irrigation_hours_week: {viol['irrigation_hours_week'].tolist()})."
    return truth, expl

def stmt_3(df: pd.DataFrame):
    """3. There is at least one corn farm with a soil quality index greater than 80."""
    corn = df[df["crop_type"].str.lower() == "corn"]
    condition = corn["soil_quality_index"] > 80
    truth = condition.any()
    if truth:
        expl = f"Found {condition.sum()} corn farm(s) with soil_quality_index >80."
    else:
        expl = "No corn farm has soil_quality_index >80."
    return truth, expl

def stmt_4(df: pd.DataFrame):
    """4. At least one wheat farm applies less than 800 kilograms of fertilizer."""
    wheat = df[df["crop_type"].str.lower() == "wheat"]
    condition = wheat["fertilizer_kg"] < 800
    truth = condition.any()
    if truth:
        expl = f"Found {condition.sum()} wheat farm(s) with fertilizer_kg <800."
    else:
        expl = "No wheat farm applies less than 800 kg fertilizer."
    return truth, expl

def stmt_5(df: pd.DataFrame):
    """5. Most farms have an acreage exceeding 100 acres."""
    total = len(df)
    count = (df["acreage"] > 100).sum()
    truth = count > total / 2
    expl = f"{count}/{total} farms exceed 100 acres ({count/total:.1%})."
    return truth, expl

def stmt_6(df: pd.DataFrame):
    """6. The majority of organic farms produce yields greater than 300 tons."""
    organic = df[df["organic"] == True]
    total = len(organic)
    if total == 0:
        return True, "No organic farms; condition vacuously true."
    count = (organic["yield_tons"] > 300).sum()
    truth = count > total / 2
    expl = f"{count}/{total} organic farms yield >300 tons ({count/total:.1%})."
    return truth, expl

def stmt_7(df: pd.DataFrame):
    """7. No rice farm receives less than 15 irrigation hours per week."""
    rice = df[df["crop_type"].str.lower() == "rice"]
    condition = rice["irrigation_hours_week"] >= 15
    truth = condition.all()
    if truth:
        expl = f"All {len(rice)} rice farms have >=15 irrigation hours."
    else:
        viol = rice[~condition]
        expl = f"{len(viol)} rice farms violate (irrigation_hours_week: {viol['irrigation_hours_week'].tolist()})."
    return truth, expl

def stmt_8(df: pd.DataFrame):
    """8. If a farm cultivates soybean, its fertilizer application does not exceed 1003 kilograms."""
    soy = df[df["crop_type"].str.lower() == "soybean"]
    condition = soy["fertilizer_kg"] <= 1003
    truth = condition.all()
    if truth:
        expl = f"All {len(soy)} soybean farms use <=1003 kg fertilizer."
    else:
        viol = soy[~condition]
        expl = f"{len(viol)} soybean farms exceed limit (fertilizer_kg: {viol['fertilizer_kg'].tolist()})."
    return truth, expl

def stmt_9(df: pd.DataFrame):
    """9. If a farm receives 19 or more irrigation hours per week, its crop type is either soybean or corn."""
    high_irrig = df[df["irrigation_hours_week"] >= 19]
    condition = high_irrig["crop_type"].str.lower().isin(["soybean", "corn"])
    truth = condition.all()
    if truth:
        expl = f"All {len(high_irrig)} farms with >=19 irrigation hours are soybean or corn."
    else:
        viol = high_irrig[~condition]
        expl = f"{len(viol)} farms violate (crop_type: {viol['crop_type'].tolist()})."
    return truth, expl

def stmt_10(df: pd.DataFrame):
    """10. If a farm applies less than 700 kilograms of fertilizer, its soil quality index is below 75."""
    low_fert = df[df["fertilizer_kg"] < 700]
    condition = low_fert["soil_quality_index"] < 75
    truth = condition.all()
    if truth:
        expl = f"All {len(low_fert)} low‑fertilizer farms have soil_quality_index <75."
    else:
        viol = low_fert[~condition]
        expl = f"{len(viol)} farms violate (soil_quality_index: {viol['soil_quality_index'].tolist()})."
    return truth, expl

def stmt_11(df: pd.DataFrame):
    """11. All wheat farms receive between 11.4 and 16.9 irrigation hours per week."""
    wheat = df[df["crop_type"].str.lower() == "wheat"]
    condition = wheat["irrigation_hours_week"].between(11.4, 16.9, inclusive="both")
    truth = condition.all()
    if truth:
        expl = f"All {len(wheat)} wheat farms are within the range."
    else:
        viol = wheat[~condition]
        expl = f"{len(viol)} wheat farms violate (irrigation_hours_week: {viol['irrigation_hours_week'].tolist()})."
    return truth, expl

def stmt_12(df: pd.DataFrame):
    """12. At least one farm has an acreage of exactly 100 acres."""
    condition = df["acreage"] == 100
    truth = condition.any()
    if truth:
        expl = f"Found {condition.sum()} farm(s) with exactly 100 acres."
    else:
        expl = "No farm has exactly 100 acres."
    return truth, expl

def stmt_13(df: pd.DataFrame):
    """13. The majority of farms with a soil quality index above 80 are organic."""
    high_sqi = df[df["soil_quality_index"] > 80]
    total = len(high_sqi)
    if total == 0:
        return True, "No farms with SQI >80; condition vacuously true."
    organic_count = (high_sqi["organic"] == True).sum()
    truth = organic_count > total / 2
    expl = f"{organic_count}/{total} are organic ({organic_count/total:.1%})."
    return truth, expl

def stmt_14(df: pd.DataFrame):
    """14. No corn farm yields less than 300 tons."""
    corn = df[df["crop_type"].str.lower() == "corn"]
    condition = corn["yield_tons"] >= 300
    truth = condition.all()
    if truth:
        expl = f"All {len(corn)} corn farms yield >=300 tons."
    else:
        viol = corn[~condition]
        expl = f"{len(viol)} corn farms violate (yield_tons: {viol['yield_tons'].tolist()})."
    return truth, expl

def stmt_15(df: pd.DataFrame):
    """15. If a farm grows rice, its soil quality index lies between 74.3 and 75.7."""
    rice = df[df["crop_type"].str.lower() == "rice"]
    condition = rice["soil_quality_index"].between(74.3, 75.7, inclusive="both")
    truth = condition.all()
    if truth:
        expl = f"All {len(rice)} rice farms have SQI within the range."
    else:
        viol = rice[~condition]
        expl = f"{len(viol)} rice farms violate (soil_quality_index: {viol['soil_quality_index'].tolist()})."
    return truth, expl

def stmt_16(df: pd.DataFrame):
    """16. All farms with acreage exceeding 150 acres receive at least 15.6 irrigation hours per week."""
    large = df[df["acreage"] > 150]
    condition = large["irrigation_hours_week"] >= 15.6
    truth = condition.all()
    if truth:
        expl = f"All {len(large)} farms >150 acres meet irrigation requirement."
    else:
        viol = large[~condition]
        expl = f"{len(viol)} farms violate (irrigation_hours_week: {viol['irrigation_hours_week'].tolist()})."
    return truth, expl

def stmt_17(df: pd.DataFrame):
    """17. At least one farm applies more than 1000 kilograms of fertilizer."""
    condition = df["fertilizer_kg"] > 1000
    truth = condition.any()
    if truth:
        expl = f"Found {condition.sum()} farm(s) with fertilizer_kg >1000."
    else:
        expl = "No farm applies more than 1000 kg fertilizer."
    return truth, expl

def stmt_18(df: pd.DataFrame):
    """18. The majority of non‑organic farms receive more than 15 irrigation hours per week."""
    non_org = df[df["organic"] == False]
    total = len(non_org)
    if total == 0:
        return True, "No non‑organic farms; condition vacuously true."
    count = (non_org["irrigation_hours_week"] > 15).sum()
    truth = count > total / 2
    expl = f"{count}/{total} non‑organic farms have >15 irrigation hours ({count/total:.1%})."
    return truth, expl

def stmt_19(df: pd.DataFrame):
    """19. If a farm's yield is greater than 430 tons, its soil quality index is at least 69.6."""
    high_yield = df[df["yield_tons"] > 430]
    condition = high_yield["soil_quality_index"] >= 69.6
    truth = condition.all()
    if truth:
        expl = f"All {len(high_yield)} high‑yield farms meet SQI >=69.6."
    else:
        viol = high_yield[~condition]
        expl = f"{len(viol)} farms violate (soil_quality_index: {viol['soil_quality_index'].tolist()})."
    return truth, expl

def stmt_20(df: pd.DataFrame):
    """20. No non‑organic wheat farm has a soil quality index above 75."""
    subset = df[(df["organic"] == False) & (df["crop_type"].str.lower() == "wheat")]
    condition = subset["soil_quality_index"] <= 75
    truth = condition.all()
    if truth:
        expl = f"All {len(subset)} non‑organic wheat farms have SQI <=75."
    else:
        viol = subset[~condition]
        expl = f"{len(viol)} farms violate (soil_quality_index: {viol['soil_quality_index'].tolist()})."
    return truth, expl

def main():
    df = pd.read_csv("./GPT-3-Tables/table_18.csv")
    # Convert numeric columns
    numeric_cols = ["acreage", "yield_tons", "irrigation_hours_week", "fertilizer_kg", "soil_quality_index"]
    for col in numeric_cols:
        df[col] = pd.to_numeric(df[col], errors="coerce")
    # Normalize organic column to boolean
    if df["organic"].dtype != bool:
        df["organic"] = df["organic"].astype(str).str.lower().map({"true": True, "false": False, "1": True, "0": False})
    # Ensure crop_type is string
    df["crop_type"] = df["crop_type"].astype(str)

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