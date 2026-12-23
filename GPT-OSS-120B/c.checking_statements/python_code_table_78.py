import pandas as pd

def print_result(statement_no: int, description: str, truth: bool, explanation: str):
    status = "TRUE" if truth else "FALSE"
    print(f"\nStatement {statement_no}: {status}")
    print(f"  - {description}")
    print(f"  - Explanation: {explanation}")

def stmt_1(df: pd.DataFrame):
    """1. For all wheat farms, soil quality index is at least 72.9."""
    wheat = df[df["crop_type"] == "wheat"]
    condition = wheat["soil_quality_index"] >= 72.9
    truth = condition.all()
    if truth:
        expl = f"All {len(wheat)} wheat farms satisfy the condition."
    else:
        viol = wheat[~condition]
        expl = f"{len(viol)} wheat farms violate (soil_quality_index: {viol['soil_quality_index'].tolist()})."
    return truth, expl

def stmt_2(df: pd.DataFrame):
    """2. For all corn farms, irrigation hours per week are between 14.4 and 17.4 inclusive."""
    corn = df[df["crop_type"] == "corn"]
    condition = corn["irrigation_hours_week"].between(14.4, 17.4, inclusive="both")
    truth = condition.all()
    if truth:
        expl = f"All {len(corn)} corn farms satisfy the irrigation range."
    else:
        viol = corn[~condition]
        expl = f"{len(viol)} corn farms violate (irrigation_hours_week: {viol['irrigation_hours_week'].tolist()})."
    return truth, expl

def stmt_3(df: pd.DataFrame):
    """3. All soybean farms have acreage under 150 acres."""
    soy = df[df["crop_type"] == "soybean"]
    condition = soy["acreage"] < 150
    truth = condition.all()
    if truth:
        expl = f"All {len(soy)} soybean farms have acreage < 150."
    else:
        viol = soy[~condition]
        expl = f"{len(viol)} soybean farms violate (acreage: {viol['acreage'].tolist()})."
    return truth, expl

def stmt_4(df: pd.DataFrame):
    """4. All rice farms have yield below 430 tons."""
    rice = df[df["crop_type"] == "rice"]
    condition = rice["yield_tons"] < 430
    truth = condition.all()
    if truth:
        expl = f"All {len(rice)} rice farms have yield < 430."
    else:
        viol = rice[~condition]
        expl = f"{len(viol)} rice farms violate (yield_tons: {viol['yield_tons'].tolist()})."
    return truth, expl

def stmt_5(df: pd.DataFrame):
    """5. Any farm using more than 1000 kg of fertilizer is a wheat farm and is not organic."""
    high_fert = df[df["fertilizer_kg"] > 1000]
    condition = (high_fert["crop_type"] == "wheat") & (high_fert["organic"] == False)
    truth = condition.all()
    if truth:
        expl = f"All {len(high_fert)} farms with >1000 kg fertilizer are wheat and non‑organic."
    else:
        viol = high_fert[~condition]
        expl = f"{len(viol)} farms violate (crop_type, organic): {list(zip(viol['crop_type'], viol['organic']))}."
    return truth, expl

def stmt_6(df: pd.DataFrame):
    """6. Any farm with soil quality index above 80 is a wheat farm and is organic."""
    high_sqi = df[df["soil_quality_index"] > 80]
    condition = (high_sqi["crop_type"] == "wheat") & (high_sqi["organic"] == True)
    truth = condition.all()
    if truth:
        expl = f"All {len(high_sqi)} farms with SQI > 80 are wheat and organic."
    else:
        viol = high_sqi[~condition]
        expl = f"{len(viol)} farms violate (crop_type, organic): {list(zip(viol['crop_type'], viol['organic']))}."
    return truth, expl

def stmt_7(df: pd.DataFrame):
    """7. No rice farm is organic."""
    rice = df[df["crop_type"] == "rice"]
    condition = rice["organic"] == False
    truth = condition.all()
    if truth:
        expl = f"All {len(rice)} rice farms are non‑organic."
    else:
        viol = rice[~condition]
        expl = f"{len(viol)} rice farms are organic."
    return truth, expl

def stmt_8(df: pd.DataFrame):
    """8. No corn farm has soil quality index below 73."""
    corn = df[df["crop_type"] == "corn"]
    condition = corn["soil_quality_index"] >= 73
    truth = condition.all()
    if truth:
        expl = f"All {len(corn)} corn farms have SQI >= 73."
    else:
        viol = corn[~condition]
        expl = f"{len(viol)} corn farms violate (SQI: {viol['soil_quality_index'].tolist()})."
    return truth, expl

def stmt_9(df: pd.DataFrame):
    """9. Most farms have soil quality index greater than 70."""
    total = len(df)
    count = (df["soil_quality_index"] > 70).sum()
    truth = count > total / 2
    expl = f"{count}/{total} farms ({count/total:.1%}) have SQI > 70."
    return truth, expl

def stmt_10(df: pd.DataFrame):
    """10. Most farms are non-organic."""
    total = len(df)
    non_org = (df["organic"] == False).sum()
    truth = non_org > total / 2
    expl = f"{non_org}/{total} farms ({non_org/total:.1%}) are non‑organic."
    return truth, expl

def stmt_11(df: pd.DataFrame):
    """11. Most wheat farms have yield above 350 tons."""
    wheat = df[df["crop_type"] == "wheat"]
    total = len(wheat)
    if total == 0:
        return False, "No wheat farms in data."
    count = (wheat["yield_tons"] > 350).sum()
    truth = count > total / 2
    expl = f"{count}/{total} wheat farms ({count/total:.1%}) have yield > 350."
    return truth, expl

def stmt_12(df: pd.DataFrame):
    """12. Most corn farms use more than 700 kg of fertilizer."""
    corn = df[df["crop_type"] == "corn"]
    total = len(corn)
    if total == 0:
        return False, "No corn farms in data."
    count = (corn["fertilizer_kg"] > 700).sum()
    truth = count > total / 2
    expl = f"{count}/{total} corn farms ({count/total:.1%}) use >700 kg fertilizer."
    return truth, expl

def stmt_13(df: pd.DataFrame):
    """13. There exists at least one organic corn farm."""
    exists = ((df["crop_type"] == "corn") & (df["organic"] == True)).any()
    truth = bool(exists)
    expl = "At least one organic corn farm found." if truth else "No organic corn farms present."
    return truth, expl

def stmt_14(df: pd.DataFrame):
    """14. There exists at least one wheat farm with yield above 440 tons."""
    exists = ((df["crop_type"] == "wheat") & (df["yield_tons"] > 440)).any()
    truth = bool(exists)
    expl = "At least one wheat farm with yield > 440 found." if truth else "No wheat farm exceeds 440 tons yield."
    return truth, expl

def stmt_15(df: pd.DataFrame):
    """15. There exists at least one soybean farm with soil quality index below 70."""
    exists = ((df["crop_type"] == "soybean") & (df["soil_quality_index"] < 70)).any()
    truth = bool(exists)
    expl = "At least one soybean farm with SQI < 70 found." if truth else "No soybean farm has SQI < 70."
    return truth, expl

def stmt_16(df: pd.DataFrame):
    """16. There exists at least one farm using less than 600 kg of fertilizer."""
    exists = (df["fertilizer_kg"] < 600).any()
    truth = bool(exists)
    expl = "At least one farm uses <600 kg fertilizer." if truth else "All farms use >=600 kg fertilizer."
    return truth, expl

def stmt_17(df: pd.DataFrame):
    """17. There exists at least one wheat farm with irrigation less than 12 hours per week."""
    exists = ((df["crop_type"] == "wheat") & (df["irrigation_hours_week"] < 12)).any()
    truth = bool(exists)
    expl = "At least one wheat farm irrigates <12 hrs/week." if truth else "No wheat farm irrigates <12 hrs/week."
    return truth, expl

def stmt_18(df: pd.DataFrame):
    """18. There exists at least one farm where yield per acre exceeds 3.5 tons."""
    # avoid division by zero
    valid = df["acreage"] > 0
    ratio = df.loc[valid, "yield_tons"] / df.loc[valid, "acreage"]
    exists = (ratio > 3.5).any()
    truth = bool(exists)
    expl = "At least one farm has yield/acre > 3.5 tons." if truth else "No farm exceeds 3.5 tons per acre."
    return truth, expl

def stmt_19(df: pd.DataFrame):
    """19. If a farm's fertilizer usage is below 800 kg, then its soil quality index is at least 72."""
    low_fert = df[df["fertilizer_kg"] < 800]
    condition = low_fert["soil_quality_index"] >= 72
    truth = condition.all()
    if truth:
        expl = f"All {len(low_fert)} low‑fertilizer farms meet SQI >= 72."
    else:
        viol = low_fert[~condition]
        expl = f"{len(viol)} farms violate (SQI: {viol['soil_quality_index'].tolist()})."
    return truth, expl

def stmt_20(df: pd.DataFrame):
    """20. If a farm is wheat, then its irrigation hours are at least 11.7 per week."""
    wheat = df[df["crop_type"] == "wheat"]
    condition = wheat["irrigation_hours_week"] >= 11.7
    truth = condition.all()
    if truth:
        expl = f"All {len(wheat)} wheat farms irrigate >=11.7 hrs/week."
    else:
        viol = wheat[~condition]
        expl = f"{len(viol)} wheat farms violate (irrigation_hours_week: {viol['irrigation_hours_week'].tolist()})."
    return truth, expl

def main():
    df = pd.read_csv("./GPT-3-Tables/table_78.csv")

    # Convert numeric columns
    numeric_cols = ["acreage", "yield_tons", "irrigation_hours_week", "fertilizer_kg", "soil_quality_index"]
    for col in numeric_cols:
        df[col] = pd.to_numeric(df[col], errors="coerce")

    # Standardize organic column to boolean
    if df["organic"].dtype != bool:
        df["organic"] = df["organic"].astype(str).str.lower().map({
            "true": True,
            "t": True,
            "yes": True,
            "1": True,
            "false": False,
            "f": False,
            "no": False,
            "0": False
        }).fillna(False)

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