import pandas as pd

def print_result(statement_no: int, description: str, truth: bool, explanation: str):
    status = "TRUE" if truth else "FALSE"
    print(f"\nStatement {statement_no}: {status}")
    print(f"  - {description}")
    print(f"  - Explanation: {explanation}")

def stmt_1(df: pd.DataFrame):
    """1. All farms with crop_type wheat have soil quality index greater than 70."""
    wheat = df[df["crop_type"] == "wheat"]
    if wheat.empty:
        return True, "No wheat farms to evaluate."
    condition = wheat["soil_quality_index"] > 70
    truth = condition.all()
    if truth:
        expl = f"All {len(wheat)} wheat farms have soil quality index > 70."
    else:
        viol = wheat[~condition]
        expl = f"{len(viol)} wheat farms violate the rule (soil quality indices: {', '.join(map(str, viol['soil_quality_index'].tolist()))})."
    return truth, expl

def stmt_2(df: pd.DataFrame):
    """2. All farms with crop_type corn have irrigation hours greater than 10."""
    corn = df[df["crop_type"] == "corn"]
    if corn.empty:
        return True, "No corn farms to evaluate."
    condition = corn["irrigation_hours_week"] > 10
    truth = condition.all()
    if truth:
        expl = f"All {len(corn)} corn farms have irrigation hours > 10."
    else:
        viol = corn[~condition]
        expl = f"{len(viol)} corn farms violate the rule (irrigation hours: {', '.join(map(str, viol['irrigation_hours_week'].tolist()))})."
    return truth, expl

def stmt_3(df: pd.DataFrame):
    """3. All farms with crop_type soybean have fertilizer greater than 800 kg."""
    soy = df[df["crop_type"] == "soybean"]
    if soy.empty:
        return True, "No soybean farms to evaluate."
    condition = soy["fertilizer_kg"] > 800
    truth = condition.all()
    if truth:
        expl = f"All {len(soy)} soybean farms have fertilizer > 800 kg."
    else:
        viol = soy[~condition]
        expl = f"{len(viol)} soybean farms violate the rule (fertilizer: {', '.join(map(str, viol['fertilizer_kg'].tolist()))})."
    return truth, expl

def stmt_4(df: pd.DataFrame):
    """4. All farms with crop_type rice have irrigation hours less than 15."""
    rice = df[df["crop_type"] == "rice"]
    if rice.empty:
        return True, "No rice farms to evaluate."
    condition = rice["irrigation_hours_week"] < 15
    truth = condition.all()
    if truth:
        expl = f"All {len(rice)} rice farms have irrigation hours < 15."
    else:
        viol = rice[~condition]
        expl = f"{len(viol)} rice farms violate the rule (irrigation hours: {', '.join(map(str, viol['irrigation_hours_week'].tolist()))})."
    return truth, expl

def stmt_5(df: pd.DataFrame):
    """5. All farms with crop_type rice have fertilizer greater than 800 kg."""
    rice = df[df["crop_type"] == "rice"]
    if rice.empty:
        return True, "No rice farms to evaluate."
    condition = rice["fertilizer_kg"] > 800
    truth = condition.all()
    if truth:
        expl = f"All {len(rice)} rice farms have fertilizer > 800 kg."
    else:
        viol = rice[~condition]
        expl = f"{len(viol)} rice farms violate the rule (fertilizer: {', '.join(map(str, viol['fertilizer_kg'].tolist()))})."
    return truth, expl

def stmt_6(df: pd.DataFrame):
    """6. All farms with crop_type corn have yield less than 500 tons."""
    corn = df[df["crop_type"] == "corn"]
    if corn.empty:
        return True, "No corn farms to evaluate."
    condition = corn["yield_tons"] < 500
    truth = condition.all()
    if truth:
        expl = f"All {len(corn)} corn farms have yield < 500 tons."
    else:
        viol = corn[~condition]
        expl = f"{len(viol)} corn farms violate the rule (yield: {', '.join(map(str, viol['yield_tons'].tolist()))})."
    return truth, expl

def stmt_7(df: pd.DataFrame):
    """7. All farms with crop_type wheat have yield greater than 290 tons."""
    wheat = df[df["crop_type"] == "wheat"]
    if wheat.empty:
        return True, "No wheat farms to evaluate."
    condition = wheat["yield_tons"] > 290
    truth = condition.all()
    if truth:
        expl = f"All {len(wheat)} wheat farms have yield > 290 tons."
    else:
        viol = wheat[~condition]
        expl = f"{len(viol)} wheat farms violate the rule (yield: {', '.join(map(str, viol['yield_tons'].tolist()))})."
    return truth, expl

def stmt_8(df: pd.DataFrame):
    """8. All farms with crop_type soybean have yield greater than 240 tons."""
    soy = df[df["crop_type"] == "soybean"]
    if soy.empty:
        return True, "No soybean farms to evaluate."
    condition = soy["yield_tons"] > 240
    truth = condition.all()
    if truth:
        expl = f"All {len(soy)} soybean farms have yield > 240 tons."
    else:
        viol = soy[~condition]
        expl = f"{len(viol)} soybean farms violate the rule (yield: {', '.join(map(str, viol['yield_tons'].tolist()))})."
    return truth, expl

def stmt_9(df: pd.DataFrame):
    """9. All farms with organic = yes have fertilizer greater than 600 kg."""
    yes = df[df["organic"] == "yes"]
    if yes.empty:
        return True, "No organic=yes farms to evaluate."
    condition = yes["fertilizer_kg"] > 600
    truth = condition.all()
    if truth:
        expl = f"All {len(yes)} organic=yes farms have fertilizer > 600 kg."
    else:
        viol = yes[~condition]
        expl = f"{len(viol)} organic=yes farms violate the rule (fertilizer: {', '.join(map(str, viol['fertilizer_kg'].tolist()))})."
    return truth, expl

def stmt_10(df: pd.DataFrame):
    """10. All farms with organic = no have fertilizer greater than 600 kg."""
    no = df[df["organic"] == "no"]
    if no.empty:
        return True, "No organic=no farms to evaluate."
    condition = no["fertilizer_kg"] > 600
    truth = condition.all()
    if truth:
        expl = f"All {len(no)} organic=no farms have fertilizer > 600 kg."
    else:
        viol = no[~condition]
        expl = f"{len(viol)} organic=no farms violate the rule (fertilizer: {', '.join(map(str, viol['fertilizer_kg'].tolist()))})."
    return truth, expl

def stmt_11(df: pd.DataFrame):
    """11. All farms with irrigation hours greater than 15 have fertilizer greater than 600 kg."""
    high_irrig = df[df["irrigation_hours_week"] > 15]
    if high_irrig.empty:
        return True, "No farms with irrigation hours > 15 to evaluate."
    condition = high_irrig["fertilizer_kg"] > 600
    truth = condition.all()
    if truth:
        expl = f"All {len(high_irrig)} farms with irrigation > 15 have fertilizer > 600 kg."
    else:
        viol = high_irrig[~condition]
        expl = f"{len(viol)} farms with irrigation > 15 violate the rule (fertilizer: {', '.join(map(str, viol['fertilizer_kg'].tolist()))})."
    return truth, expl

def stmt_12(df: pd.DataFrame):
    """12. All farms with irrigation hours greater than 15 have yield greater than 290 tons."""
    high_irrig = df[df["irrigation_hours_week"] > 15]
    if high_irrig.empty:
        return True, "No farms with irrigation hours > 15 to evaluate."
    condition = high_irrig["yield_tons"] > 290
    truth = condition.all()
    if truth:
        expl = f"All {len(high_irrig)} farms with irrigation > 15 have yield > 290 tons."
    else:
        viol = high_irrig[~condition]
        expl = f"{len(viol)} farms with irrigation > 15 violate the rule (yield: {', '.join(map(str, viol['yield_tons'].tolist()))})."
    return truth, expl

def stmt_13(df: pd.DataFrame):
    """13. All farms with irrigation hours greater than 15 have crop_type not soybean."""
    high_irrig = df[df["irrigation_hours_week"] > 15]
    if high_irrig.empty:
        return True, "No farms with irrigation hours > 15 to evaluate."
    condition = high_irrig["crop_type"] != "soybean"
    truth = condition.all()
    if truth:
        expl = f"All {len(high_irrig)} farms with irrigation > 15 are not soybean."
    else:
        viol = high_irrig[~condition]
        expl = f"{len(viol)} farms with irrigation > 15 are soybean (crop_type: {', '.join(map(str, viol['crop_type'].tolist()))})."
    return truth, expl

def stmt_14(df: pd.DataFrame):
    """14. All farms with irrigation hours greater than 15 have acreage greater than 80."""
    high_irrig = df[df["irrigation_hours_week"] > 15]
    if high_irrig.empty:
        return True, "No farms with irrigation hours > 15 to evaluate."
    condition = high_irrig["acreage"] > 80
    truth = condition.all()
    if truth:
        expl = f"All {len(high_irrig)} farms with irrigation > 15 have acreage > 80."
    else:
        viol = high_irrig[~condition]
        expl = f"{len(viol)} farms with irrigation > 15 violate the rule (acreage: {', '.join(map(str, viol['acreage'].tolist()))})."
    return truth, expl

def stmt_15(df: pd.DataFrame):
    """15. There exists at least one farm with irrigation hours greater than 19."""
    exists = (df["irrigation_hours_week"] > 19).any()
    if exists:
        count = df[df["irrigation_hours_week"] > 19].shape[0]
        expl = f"{count} farm(s) have irrigation hours > 19."
    else:
        expl = "No farms have irrigation hours > 19."
    return exists, expl

def stmt_16(df: pd.DataFrame):
    """16. There exists at least one farm with yield per acre less than 2.5."""
    df = df.copy()
    df["yield_per_acre"] = df["yield_tons"] / df["acreage"]
    exists = (df["yield_per_acre"] < 2.5).any()
    if exists:
        count = df[df["yield_per_acre"] < 2.5].shape[0]
        expl = f"{count} farm(s) have yield per acre < 2.5."
    else:
        expl = "No farms have yield per acre < 2.5."
    return exists, expl

def stmt_17(df: pd.DataFrame):
    """17. Most farms have yield per acre greater than 2.5."""
    df = df.copy()
    df["yield_per_acre"] = df["yield_tons"] / df["acreage"]
    total = len(df)
    if total == 0:
        return True, "No farms to evaluate."
    count = (df["yield_per_acre"] > 2.5).sum()
    proportion = count / total
    truth = proportion > 0.5
    if truth:
        expl = f"{count}/{total} farms ({proportion:.2%}) have yield per acre > 2.5."
    else:
        expl = f"{count}/{total} farms ({proportion:.2%}) have yield per acre > 2.5, which is not a majority."
    return truth, expl

def stmt_18(df: pd.DataFrame):
    """18. No farm has soil quality index less than 68.5."""
    condition = df["soil_quality_index"] >= 68.5
    truth = condition.all()
    if truth:
        expl = "All farms have soil quality index >= 68.5."
    else:
        viol = df[~condition]
        expl = f"{len(viol)} farm(s) have soil quality index < 68.5 (values: {', '.join(map(str, viol['soil_quality_index'].tolist()))})."
    return truth, expl

def stmt_19(df: pd.DataFrame):
    """19. If a farm has irrigation hours greater than 15, then its yield is greater than 290 tons."""
    high_irrig = df[df["irrigation_hours_week"] > 15]
    if high_irrig.empty:
        return True, "No farms with irrigation hours > 15 to evaluate."
    condition = high_irrig["yield_tons"] > 290
    truth = condition.all()
    if truth:
        expl = f"All {len(high_irrig)} farms with irrigation > 15 have yield > 290 tons."
    else:
        viol = high_irrig[~condition]
        expl = f"{len(viol)} farms with irrigation > 15 violate the rule (yield: {', '.join(map(str, viol['yield_tons'].tolist()))})."
    return truth, expl

def stmt_20(df: pd.DataFrame):
    """20. If a farm has soil quality index greater than 80, then its yield is greater than 300 tons."""
    high_soil = df[df["soil_quality_index"] > 80]
    if high_soil.empty:
        return True, "No farms with soil quality index > 80 to evaluate."
    condition = high_soil["yield_tons"] > 300
    truth = condition.all()
    if truth:
        expl = f"All {len(high_soil)} farms with soil quality index > 80 have yield > 300 tons."
    else:
        viol = high_soil[~condition]
        expl = f"{len(viol)} farms with soil quality index > 80 violate the rule (yield: {', '.join(map(str, viol['yield_tons'].tolist()))})."
    return truth, expl

def main():
    df = pd.read_csv("/content/drive/MyDrive/PhD2020/Year6/Spring2026/RA2026/July_Final_Setup_Results/GPT-3-Tables/table_38.csv")

    # Convert numeric columns safely
    for col in df.columns:
        try:
            df[col] = pd.to_numeric(df[col])
        except Exception:
            pass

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