import pandas as pd

def print_result(statement_no: int, description: str, truth: bool, explanation: str):
    status = "TRUE" if truth else "FALSE"
    print(f"\nStatement {statement_no}: {status}")
    print(f"  - {description}")
    print(f"  - Explanation: {explanation}")

def stmt_1(df: pd.DataFrame):
    """1. All organic farms have a soil quality index of at least 68.9."""
    organic = df[df["organic"]]
    condition = organic["soil_quality_index"] >= 68.9
    truth = condition.all()
    if truth:
        expl = f"All {len(organic)} organic farms meet the threshold."
    else:
        viol = organic[~condition]
        expl = f"{len(viol)} organic farms violate (soil_quality_index: {viol['soil_quality_index'].tolist()})."
    return truth, expl

def stmt_2(df: pd.DataFrame):
    """2. All corn farms have acreage between 95 and 124 acres."""
    corn = df[df["crop_type"] == "corn"]
    condition = corn["acreage"].between(95, 124, inclusive="both")
    truth = condition.all()
    if truth:
        expl = f"All {len(corn)} corn farms are within 95‑124 acres."
    else:
        viol = corn[~condition]
        expl = f"{len(viol)} corn farms violate (acreage: {viol['acreage'].tolist()})."
    return truth, expl

def stmt_3(df: pd.DataFrame):
    """3. There exists at least one wheat farm with irrigation hours greater than 19 per week."""
    wheat = df[df["crop_type"] == "wheat"]
    truth = (wheat["irrigation_hours_week"] > 19).any()
    if truth:
        viol = wheat[wheat["irrigation_hours_week"] > 19]
        expl = f"Found {len(viol)} wheat farm(s) with >19 hrs (e.g., {viol.iloc[0]['irrigation_hours_week']})."
    else:
        expl = "No wheat farm exceeds 19 irrigation hours."
    return truth, expl

def stmt_4(df: pd.DataFrame):
    """4. There exists at least one rice farm with a yield exceeding 370 tons."""
    rice = df[df["crop_type"] == "rice"]
    truth = (rice["yield_tons"] > 370).any()
    if truth:
        viol = rice[rice["yield_tons"] > 370]
        expl = f"Found {len(viol)} rice farm(s) with >370 tons (e.g., {viol.iloc[0]['yield_tons']})."
    else:
        expl = "No rice farm exceeds 370 tons."
    return truth, expl

def stmt_5(df: pd.DataFrame):
    """5. Most farms (more than half) use more than 700 kg of fertilizer."""
    count = (df["fertilizer_kg"] > 700).sum()
    truth = count > len(df) / 2
    expl = f"{count} out of {len(df)} farms use >700 kg fertilizer."
    return truth, expl

def stmt_6(df: pd.DataFrame):
    """6. No organic farm uses less than 560 kg of fertilizer."""
    organic = df[df["organic"]]
    condition = organic["fertilizer_kg"] >= 560
    truth = condition.all()
    if truth:
        expl = f"All {len(organic)} organic farms use ≥560 kg fertilizer."
    else:
        viol = organic[~condition]
        expl = f"{len(viol)} organic farms violate (fertilizer_kg: {viol['fertilizer_kg'].tolist()})."
    return truth, expl

def stmt_7(df: pd.DataFrame):
    """7. If a farm grows wheat, then its soil quality index is at least 68.9."""
    wheat = df[df["crop_type"] == "wheat"]
    condition = wheat["soil_quality_index"] >= 68.9
    truth = condition.all()
    if truth:
        expl = f"All {len(wheat)} wheat farms meet the soil quality threshold."
    else:
        viol = wheat[~condition]
        expl = f"{len(viol)} wheat farms violate (soil_quality_index: {viol['soil_quality_index'].tolist()})."
    return truth, expl

def stmt_8(df: pd.DataFrame):
    """8. If irrigation hours per week exceed 18, then the crop is not rice."""
    viol = df[(df["irrigation_hours_week"] > 18) & (df["crop_type"] == "rice")]
    truth = viol.empty
    if truth:
        expl = "No farm irrigated >18 hrs is a rice farm."
    else:
        expl = f"{len(viol)} farm(s) violate (farm_id: {viol['farm_id'].tolist()})."
    return truth, expl

def stmt_9(df: pd.DataFrame):
    """9. If a farm is organic, then its yield is at least 285.7 tons."""
    organic = df[df["organic"]]
    condition = organic["yield_tons"] >= 285.7
    truth = condition.all()
    if truth:
        expl = f"All {len(organic)} organic farms yield ≥285.7 tons."
    else:
        viol = organic[~condition]
        expl = f"{len(viol)} organic farms violate (yield_tons: {viol['yield_tons'].tolist()})."
    return truth, expl

def stmt_10(df: pd.DataFrame):
    """10. All farms with a soil quality index above 80 are organic."""
    high_sq = df[df["soil_quality_index"] > 80]
    condition = high_sq["organic"]
    truth = condition.all()
    if truth:
        expl = f"All {len(high_sq)} farms with SQI>80 are organic."
    else:
        viol = high_sq[~condition]
        expl = f"{len(viol)} farms violate (farm_id: {viol['farm_id'].tolist()})."
    return truth, expl

def stmt_11(df: pd.DataFrame):
    """11. There exists at least one farm with exactly 135 acres."""
    truth = (df["acreage"] == 135).any()
    if truth:
        expl = f"Farm(s) found with 135 acres (farm_id: {df[df['acreage']==135]['farm_id'].iloc[0]})."
    else:
        expl = "No farm has exactly 135 acres."
    return truth, expl

def stmt_12(df: pd.DataFrame):
    """12. There exists at least one farm where fertilizer applied is exactly 568 kg."""
    truth = (df["fertilizer_kg"] == 568).any()
    if truth:
        expl = f"Farm(s) found with 568 kg fertilizer (farm_id: {df[df['fertilizer_kg']==568]['farm_id'].iloc[0]})."
    else:
        expl = "No farm has exactly 568 kg fertilizer."
    return truth, expl

def stmt_13(df: pd.DataFrame):
    """13. Most farms have a soil quality index above 70."""
    count = (df["soil_quality_index"] > 70).sum()
    truth = count > len(df) / 2
    expl = f"{count} out of {len(df)} farms have SQI >70."
    return truth, expl

def stmt_14(df: pd.DataFrame):
    """14. No rice farm has a soil quality index below 67."""
    rice = df[df["crop_type"] == "rice"]
    condition = rice["soil_quality_index"] >= 67
    truth = condition.all()
    if truth:
        expl = f"All {len(rice)} rice farms have SQI ≥67."
    else:
        viol = rice[~condition]
        expl = f"{len(viol)} rice farms violate (SQI: {viol['soil_quality_index'].tolist()})."
    return truth, expl

def stmt_15(df: pd.DataFrame):
    """15. If the crop is soybean, then irrigation hours are at least 14.8 per week."""
    soy = df[df["crop_type"] == "soybean"]
    condition = soy["irrigation_hours_week"] >= 14.8
    truth = condition.all()
    if truth:
        expl = f"All {len(soy)} soybean farms meet the irrigation threshold."
    else:
        viol = soy[~condition]
        expl = f"{len(viol)} soybean farms violate (irrigation_hours_week: {viol['irrigation_hours_week'].tolist()})."
    return truth, expl

def stmt_16(df: pd.DataFrame):
    """16. All wheat farms have acreage between 88 and 135 acres."""
    wheat = df[df["crop_type"] == "wheat"]
    condition = wheat["acreage"].between(88, 135, inclusive="both")
    truth = condition.all()
    if truth:
        expl = f"All {len(wheat)} wheat farms are within 88‑135 acres."
    else:
        viol = wheat[~condition]
        expl = f"{len(viol)} wheat farms violate (acreage: {viol['acreage'].tolist()})."
    return truth, expl

def stmt_17(df: pd.DataFrame):
    """17. There exists at least one farm where yield per acre exceeds 3.5 tons."""
    # avoid division by zero
    valid = df[df["acreage"] > 0]
    ypa = valid["yield_tons"] / valid["acreage"]
    truth = (ypa > 3.5).any()
    if truth:
        viol = valid[ypa > 3.5].iloc[0]
        expl = f"Farm {viol['farm_id']} has yield/acre = {viol['yield_tons']/viol['acreage']:.2f} >3.5."
    else:
        expl = "No farm exceeds 3.5 tons per acre."
    return truth, expl

def stmt_18(df: pd.DataFrame):
    """18. Most farms have irrigation hours per week between 13 and 20 inclusive."""
    condition = df["irrigation_hours_week"].between(13, 20, inclusive="both")
    count = condition.sum()
    truth = count > len(df) / 2
    expl = f"{count} out of {len(df)} farms have irrigation between 13‑20 hrs."
    return truth, expl

def stmt_19(df: pd.DataFrame):
    """19. No organic farm has irrigation hours less than 13 per week."""
    organic = df[df["organic"]]
    condition = organic["irrigation_hours_week"] >= 13
    truth = condition.all()
    if truth:
        expl = f"All {len(organic)} organic farms have ≥13 irrigation hours."
    else:
        viol = organic[~condition]
        expl = f"{len(viol)} organic farms violate (irrigation_hours_week: {viol['irrigation_hours_week'].tolist()})."
    return truth, expl

def stmt_20(df: pd.DataFrame):
    """20. If soil quality index is at least 80, then the farm is organic."""
    high_sq = df[df["soil_quality_index"] >= 80]
    condition = high_sq["organic"]
    truth = condition.all()
    if truth:
        expl = f"All {len(high_sq)} farms with SQI≥80 are organic."
    else:
        viol = high_sq[~condition]
        expl = f"{len(viol)} farms violate (farm_id: {viol['farm_id'].tolist()})."
    return truth, expl

def main():
    df = pd.read_csv("./GPT-3-Tables/table_68.csv")

    # Convert numeric columns where possible
    for col in df.columns:
        try:
            df[col] = pd.to_numeric(df[col])
        except Exception:
            pass

    # Standardize organic column to boolean
    if df["organic"].dtype != bool:
        df["organic"] = df["organic"].astype(str).str.lower().map(
            {"yes": True, "y": True, "true": True, "1": True, "no": False, "n": False, "false": False, "0": False}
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