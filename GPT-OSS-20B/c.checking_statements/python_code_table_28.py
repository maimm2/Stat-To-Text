import pandas as pd

def print_result(statement_no: int, description: str, truth: bool, explanation: str):
    status = "TRUE" if truth else "FALSE"
    print(f"\nStatement {statement_no}: {status}")
    print(f"  - {description}")
    print(f"  - Explanation: {explanation}")

def stmt_1(df: pd.DataFrame):
    """1. All organic farms have soil quality index greater than 68."""
    organic = df[df["organic_bool"]]
    if organic.empty:
        return True, "No organic farms to evaluate."
    condition = organic["soil_quality_index"] > 68
    truth = condition.all()
    if truth:
        expl = f"All {len(organic)} organic farms have soil quality index > 68."
    else:
        viol = organic[~condition]
        expl = f"{len(viol)} organic farms violate the rule (soil quality indices: {', '.join(map(str, viol['soil_quality_index'].tolist()))})."
    return truth, expl

def stmt_2(df: pd.DataFrame):
    """2. All wheat farms have irrigation hours greater than 12."""
    wheat = df[df["crop_type"] == "wheat"]
    if wheat.empty:
        return True, "No wheat farms to evaluate."
    condition = wheat["irrigation_hours_week"] > 12
    truth = condition.all()
    if truth:
        expl = f"All {len(wheat)} wheat farms have irrigation hours > 12."
    else:
        viol = wheat[~condition]
        expl = f"{len(viol)} wheat farms violate the rule (irrigation hours: {', '.join(map(str, viol['irrigation_hours_week'].tolist()))})."
    return truth, expl

def stmt_3(df: pd.DataFrame):
    """3. All soybean farms use between 700 and 1000 kg of fertilizer."""
    soybean = df[df["crop_type"] == "soybean"]
    if soybean.empty:
        return True, "No soybean farms to evaluate."
    condition = soybean["fertilizer_kg"].between(700, 1000, inclusive="both")
    truth = condition.all()
    if truth:
        expl = f"All {len(soybean)} soybean farms use 700-1000 kg of fertilizer."
    else:
        viol = soybean[~condition]
        expl = f"{len(viol)} soybean farms violate the rule (fertilizer kg: {', '.join(map(str, viol['fertilizer_kg'].tolist()))})."
    return truth, expl

def stmt_4(df: pd.DataFrame):
    """4. Most farms use less than 1000 kg of fertilizer."""
    total = len(df)
    if total == 0:
        return True, "No farms to evaluate."
    count_lt = df["fertilizer_kg"] < 1000
    truth = count_lt.sum() > total / 2
    if truth:
        expl = f"{count_lt.sum()} out of {total} farms use < 1000 kg of fertilizer."
    else:
        expl = f"Only {count_lt.sum()} out of {total} farms use < 1000 kg of fertilizer."
    return truth, expl

def stmt_5(df: pd.DataFrame):
    """5. No farm has irrigation hours less than 10."""
    condition = df["irrigation_hours_week"] >= 10
    truth = condition.all()
    if truth:
        expl = "All farms have irrigation hours >= 10."
    else:
        viol = df[~condition]
        expl = f"{len(viol)} farms violate the rule (irrigation hours: {', '.join(map(str, viol['irrigation_hours_week'].tolist()))})."
    return truth, expl

def stmt_6(df: pd.DataFrame):
    """6. If a farm is corn, then its yield is less than 430 tons."""
    corn = df[df["crop_type"] == "corn"]
    if corn.empty:
        return True, "No corn farms to evaluate."
    condition = corn["yield_tons"] < 430
    truth = condition.all()
    if truth:
        expl = f"All {len(corn)} corn farms have yield < 430 tons."
    else:
        viol = corn[~condition]
        expl = f"{len(viol)} corn farms violate the rule (yield: {', '.join(map(str, viol['yield_tons'].tolist()))})."
    return truth, expl

def stmt_7(df: pd.DataFrame):
    """7. If a farm has acreage over 120 acres, then its soil quality index is greater than 70."""
    large = df[df["acreage"] > 120]
    if large.empty:
        return True, "No farms with acreage > 120 to evaluate."
    condition = large["soil_quality_index"] > 70
    truth = condition.all()
    if truth:
        expl = f"All {len(large)} farms with acreage > 120 have soil quality index > 70."
    else:
        viol = large[~condition]
        expl = f"{len(viol)} farms violate the rule (soil quality index: {', '.join(map(str, viol['soil_quality_index'].tolist()))})."
    return truth, expl

def stmt_8(df: pd.DataFrame):
    """8. If a farm is organic, then its irrigation hours are less than 21."""
    organic = df[df["organic_bool"]]
    if organic.empty:
        return True, "No organic farms to evaluate."
    condition = organic["irrigation_hours_week"] < 21
    truth = condition.all()
    if truth:
        expl = f"All {len(organic)} organic farms have irrigation hours < 21."
    else:
        viol = organic[~condition]
        expl = f"{len(viol)} organic farms violate the rule (irrigation hours: {', '.join(map(str, viol['irrigation_hours_week'].tolist()))})."
    return truth, expl

def stmt_9(df: pd.DataFrame):
    """9. All farms with irrigation hours above 15 have yield over 350 tons."""
    high_irrig = df[df["irrigation_hours_week"] > 15]
    if high_irrig.empty:
        return True, "No farms with irrigation hours > 15 to evaluate."
    condition = high_irrig["yield_tons"] > 350
    truth = condition.all()
    if truth:
        expl = f"All {len(high_irrig)} farms with irrigation hours > 15 have yield > 350 tons."
    else:
        viol = high_irrig[~condition]
        expl = f"{len(viol)} farms violate the rule (yield: {', '.join(map(str, viol['yield_tons'].tolist()))})."
    return truth, expl

def stmt_10(df: pd.DataFrame):
    """10. All farms with irrigation hours below 13 have fertilizer usage below 800 kg."""
    low_irrig = df[df["irrigation_hours_week"] < 13]
    if low_irrig.empty:
        return True, "No farms with irrigation hours < 13 to evaluate."
    condition = low_irrig["fertilizer_kg"] < 800
    truth = condition.all()
    if truth:
        expl = f"All {len(low_irrig)} farms with irrigation hours < 13 have fertilizer < 800 kg."
    else:
        viol = low_irrig[~condition]
        expl = f"{len(viol)} farms violate the rule (fertilizer kg: {', '.join(map(str, viol['fertilizer_kg'].tolist()))})."
    return truth, expl

def stmt_11(df: pd.DataFrame):
    """11. All farms with soil quality index above 80 have fertilizer usage above 700 kg."""
    high_soil = df[df["soil_quality_index"] > 80]
    if high_soil.empty:
        return True, "No farms with soil quality index > 80 to evaluate."
    condition = high_soil["fertilizer_kg"] > 700
    truth = condition.all()
    if truth:
        expl = f"All {len(high_soil)} farms with soil quality index > 80 have fertilizer > 700 kg."
    else:
        viol = high_soil[~condition]
        expl = f"{len(viol)} farms violate the rule (fertilizer kg: {', '.join(map(str, viol['fertilizer_kg'].tolist()))})."
    return truth, expl

def stmt_12(df: pd.DataFrame):
    """12. All farms with yield over 400 tons have soil quality index above 68."""
    high_yield = df[df["yield_tons"] > 400]
    if high_yield.empty:
        return True, "No farms with yield > 400 to evaluate."
    condition = high_yield["soil_quality_index"] > 68
    truth = condition.all()
    if truth:
        expl = f"All {len(high_yield)} farms with yield > 400 have soil quality index > 68."
    else:
        viol = high_yield[~condition]
        expl = f"{len(viol)} farms violate the rule (soil quality index: {', '.join(map(str, viol['soil_quality_index'].tolist()))})."
    return truth, expl

def stmt_13(df: pd.DataFrame):
    """13. All farms with yield over 400 tons have acreage over 70 acres."""
    high_yield = df[df["yield_tons"] > 400]
    if high_yield.empty:
        return True, "No farms with yield > 400 to evaluate."
    condition = high_yield["acreage"] > 70
    truth = condition.all()
    if truth:
        expl = f"All {len(high_yield)} farms with yield > 400 have acreage > 70."
    else:
        viol = high_yield[~condition]
        expl = f"{len(viol)} farms violate the rule (acreage: {', '.join(map(str, viol['acreage'].tolist()))})."
    return truth, expl

def stmt_14(df: pd.DataFrame):
    """14. All farms with fertilizer usage above 900 kg have irrigation hours above 12."""
    high_fert = df[df["fertilizer_kg"] > 900]
    if high_fert.empty:
        return True, "No farms with fertilizer > 900 to evaluate."
    condition = high_fert["irrigation_hours_week"] > 12
    truth = condition.all()
    if truth:
        expl = f"All {len(high_fert)} farms with fertilizer > 900 have irrigation hours > 12."
    else:
        viol = high_fert[~condition]
        expl = f"{len(viol)} farms violate the rule (irrigation hours: {', '.join(map(str, viol['irrigation_hours_week'].tolist()))})."
    return truth, expl

def stmt_15(df: pd.DataFrame):
    """15. All farms with irrigation hours above 18 have yield over 350 tons."""
    high_irrig = df[df["irrigation_hours_week"] > 18]
    if high_irrig.empty:
        return True, "No farms with irrigation hours > 18 to evaluate."
    condition = high_irrig["yield_tons"] > 350
    truth = condition.all()
    if truth:
        expl = f"All {len(high_irrig)} farms with irrigation hours > 18 have yield > 350 tons."
    else:
        viol = high_irrig[~condition]
        expl = f"{len(viol)} farms violate the rule (yield: {', '.join(map(str, viol['yield_tons'].tolist()))})."
    return truth, expl

def stmt_16(df: pd.DataFrame):
    """16. All farms with irrigation hours above 18 have fertilizer usage above 600 kg."""
    high_irrig = df[df["irrigation_hours_week"] > 18]
    if high_irrig.empty:
        return True, "No farms with irrigation hours > 18 to evaluate."
    condition = high_irrig["fertilizer_kg"] > 600
    truth = condition.all()
    if truth:
        expl = f"All {len(high_irrig)} farms with irrigation hours > 18 have fertilizer > 600 kg."
    else:
        viol = high_irrig[~condition]
        expl = f"{len(viol)} farms violate the rule (fertilizer kg: {', '.join(map(str, viol['fertilizer_kg'].tolist()))})."
    return truth, expl

def stmt_17(df: pd.DataFrame):
    """17. All farms with irrigation hours above 18 have acreage less than 150 acres."""
    high_irrig = df[df["irrigation_hours_week"] > 18]
    if high_irrig.empty:
        return True, "No farms with irrigation hours > 18 to evaluate."
    condition = high_irrig["acreage"] < 150
    truth = condition.all()
    if truth:
        expl = f"All {len(high_irrig)} farms with irrigation hours > 18 have acreage < 150."
    else:
        viol = high_irrig[~condition]
        expl = f"{len(viol)} farms violate the rule (acreage: {', '.join(map(str, viol['acreage'].tolist()))})."
    return truth, expl

def stmt_18(df: pd.DataFrame):
    """18. All farms with irrigation hours above 18 have crop type wheat or rice."""
    high_irrig = df[df["irrigation_hours_week"] > 18]
    if high_irrig.empty:
        return True, "No farms with irrigation hours > 18 to evaluate."
    condition = high_irrig["crop_type"].isin(["wheat", "rice"])
    truth = condition.all()
    if truth:
        expl = f"All {len(high_irrig)} farms with irrigation hours > 18 have crop type wheat or rice."
    else:
        viol = high_irrig[~condition]
        expl = f"{len(viol)} farms violate the rule (crop types: {', '.join(map(str, viol['crop_type'].tolist()))})."
    return truth, expl

def stmt_19(df: pd.DataFrame):
    """19. There exists at least one farm that is wheat and has irrigation hours above 20."""
    exists = df[(df["crop_type"] == "wheat") & (df["irrigation_hours_week"] > 20)].shape[0] > 0
    if exists:
        expl = "At least one wheat farm has irrigation hours > 20."
    else:
        expl = "No wheat farm has irrigation hours > 20."
    return exists, expl

def stmt_20(df: pd.DataFrame):
    """20. There exists at least one farm that is corn and has fertilizer usage above 900 kg."""
    exists = df[(df["crop_type"] == "corn") & (df["fertilizer_kg"] > 900)].shape[0] > 0
    if exists:
        expl = "At least one corn farm has fertilizer usage > 900 kg."
    else:
        expl = "No corn farm has fertilizer usage > 900 kg."
    return exists, expl

def main():
    df = pd.read_csv("/content/drive/MyDrive/PhD2020/Year6/Spring2026/RA2026/July_Final_Setup_Results/GPT-3-Tables/table_28.csv")

    # Convert numeric columns safely
    for col in df.columns:
        if col not in ["crop_type", "organic"]:
            df[col] = pd.to_numeric(df[col], errors="coerce")

    # Standardize crop_type to lowercase
    df["crop_type"] = df["crop_type"].astype(str).str.lower()

    # Create boolean organic column
    if pd.api.types.is_numeric_dtype(df["organic"]):
        df["organic_bool"] = df["organic"] > 0.5
    else:
        df["organic_bool"] = df["organic"].astype(str).str.lower().isin(["true", "1", "yes", "t", "y"])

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