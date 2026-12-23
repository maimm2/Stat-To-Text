import pandas as pd

def print_result(statement_no: int, description: str, truth: bool, explanation: str):
    status = "TRUE" if truth else "FALSE"
    print(f"\nStatement {statement_no}: {status}")
    print(f"  - {description}")
    print(f"  - Explanation: {explanation}")

def stmt_1(df: pd.DataFrame):
    """1. All corn farms have soil quality index of at least 72.3."""
    corn = df[df["crop_type"] == "corn"]
    condition = corn["soil_quality_index"] >= 72.3
    truth = condition.all()
    if truth:
        expl = f"All {len(corn)} corn farms have soil quality index >= 72.3."
    else:
        viol = corn[~condition]
        expl = f"{len(viol)} corn farms violate the rule (soil quality index: {', '.join(map(str, viol['soil_quality_index'].tolist()))})."
    return truth, expl

def stmt_2(df: pd.DataFrame):
    """2. All soybean farms have irrigation hours per week of no more than 15.5."""
    soy = df[df["crop_type"] == "soybean"]
    condition = soy["irrigation_hours_week"] <= 15.5
    truth = condition.all()
    if truth:
        expl = f"All {len(soy)} soybean farms have irrigation hours <= 15.5."
    else:
        viol = soy[~condition]
        expl = f"{len(viol)} soybean farms violate the rule (irrigation hours: {', '.join(map(str, viol['irrigation_hours_week'].tolist()))})."
    return truth, expl

def stmt_3(df: pd.DataFrame):
    """3. All wheat farms have irrigation hours per week of at least 12.6."""
    wheat = df[df["crop_type"] == "wheat"]
    condition = wheat["irrigation_hours_week"] >= 12.6
    truth = condition.all()
    if truth:
        expl = f"All {len(wheat)} wheat farms have irrigation hours >= 12.6."
    else:
        viol = wheat[~condition]
        expl = f"{len(viol)} wheat farms violate the rule (irrigation hours: {', '.join(map(str, viol['irrigation_hours_week'].tolist()))})."
    return truth, expl

def stmt_4(df: pd.DataFrame):
    """4. All rice farms have irrigation hours per week of at least 14.8."""
    rice = df[df["crop_type"] == "rice"]
    condition = rice["irrigation_hours_week"] >= 14.8
    truth = condition.all()
    if truth:
        expl = f"All {len(rice)} rice farms have irrigation hours >= 14.8."
    else:
        viol = rice[~condition]
        expl = f"{len(viol)} rice farms violate the rule (irrigation hours: {', '.join(map(str, viol['irrigation_hours_week'].tolist()))})."
    return truth, expl

def stmt_5(df: pd.DataFrame):
    """5. All farms with organic certification have soil quality index of at least 72.4."""
    organic = df[df["organic"] == True]
    condition = organic["soil_quality_index"] >= 72.4
    truth = condition.all()
    if truth:
        expl = f"All {len(organic)} organic farms have soil quality index >= 72.4."
    else:
        viol = organic[~condition]
        expl = f"{len(viol)} organic farms violate the rule (soil quality index: {', '.join(map(str, viol['soil_quality_index'].tolist()))})."
    return truth, expl

def stmt_6(df: pd.DataFrame):
    """6. All farms without organic certification have soil quality index of no more than 81.6."""
    non_organic = df[df["organic"] == False]
    condition = non_organic["soil_quality_index"] <= 81.6
    truth = condition.all()
    if truth:
        expl = f"All {len(non_organic)} non‑organic farms have soil quality index <= 81.6."
    else:
        viol = non_organic[~condition]
        expl = f"{len(viol)} non‑organic farms violate the rule (soil quality index: {', '.join(map(str, viol['soil_quality_index'].tolist()))})."
    return truth, expl

def stmt_7(df: pd.DataFrame):
    """7. All soybean farms have fertilizer application of no more than 1009 kg."""
    soy = df[df["crop_type"] == "soybean"]
    condition = soy["fertilizer_kg"] <= 1009
    truth = condition.all()
    if truth:
        expl = f"All {len(soy)} soybean farms have fertilizer <= 1009 kg."
    else:
        viol = soy[~condition]
        expl = f"{len(viol)} soybean farms violate the rule (fertilizer: {', '.join(map(str, viol['fertilizer_kg'].tolist()))})."
    return truth, expl

def stmt_8(df: pd.DataFrame):
    """8. All farms with yield greater than 400 tons have fertilizer application of at least 575 kg."""
    high_yield = df[df["yield_tons"] > 400]
    condition = high_yield["fertilizer_kg"] >= 575
    truth = condition.all()
    if truth:
        expl = f"All {len(high_yield)} farms with yield > 400 tons have fertilizer >= 575 kg."
    else:
        viol = high_yield[~condition]
        expl = f"{len(viol)} farms with yield > 400 tons violate the rule (fertilizer: {', '.join(map(str, viol['fertilizer_kg'].tolist()))})."
    return truth, expl

def stmt_9(df: pd.DataFrame):
    """9. All farms with irrigation hours per week of at least 12 have fertilizer application of at least 567 kg."""
    irrig = df[df["irrigation_hours_week"] >= 12]
    condition = irrig["fertilizer_kg"] >= 567
    truth = condition.all()
    if truth:
        expl = f"All {len(irrig)} farms with irrigation >= 12 have fertilizer >= 567 kg."
    else:
        viol = irrig[~condition]
        expl = f"{len(viol)} farms with irrigation >= 12 violate the rule (fertilizer: {', '.join(map(str, viol['fertilizer_kg'].tolist()))})."
    return truth, expl

def stmt_10(df: pd.DataFrame):
    """10. Most farms have soil quality index of at least 75."""
    condition = df["soil_quality_index"] >= 75
    proportion = condition.mean()
    truth = proportion > 0.5
    if truth:
        expl = f"{proportion*100:.1f}% of farms have soil quality index >= 75."
    else:
        expl = f"Only {proportion*100:.1f}% of farms have soil quality index >= 75."
    return truth, expl

def stmt_11(df: pd.DataFrame):
    """11. Most farms have irrigation hours per week of no more than 15."""
    condition = df["irrigation_hours_week"] <= 15
    proportion = condition.mean()
    truth = proportion > 0.5
    if truth:
        expl = f"{proportion*100:.1f}% of farms have irrigation hours <= 15."
    else:
        expl = f"Only {proportion*100:.1f}% of farms have irrigation hours <= 15."
    return truth, expl

def stmt_12(df: pd.DataFrame):
    """12. There exists at least one corn farm with irrigation hours per week of 16.6."""
    corn = df[df["crop_type"] == "corn"]
    exists = corn["irrigation_hours_week"].abs().sub(16.6).abs().lt(1e-6).any()
    truth = exists
    if truth:
        expl = "At least one corn farm has irrigation hours of 16.6."
    else:
        expl = "No corn farm has irrigation hours of 16.6."
    return truth, expl

def stmt_13(df: pd.DataFrame):
    """13. There exists at least one soybean farm with fertilizer application of 1009 kg."""
    soy = df[df["crop_type"] == "soybean"]
    exists = soy["fertilizer_kg"].abs().sub(1009).abs().lt(1e-6).any()
    truth = exists
    if truth:
        expl = "At least one soybean farm has fertilizer application of 1009 kg."
    else:
        expl = "No soybean farm has fertilizer application of 1009 kg."
    return truth, expl

def stmt_14(df: pd.DataFrame):
    """14. If a farm is organic certified, then its irrigation hours per week are no more than 18.7."""
    organic = df[df["organic"] == True]
    condition = organic["irrigation_hours_week"] <= 18.7
    truth = condition.all()
    if truth:
        expl = f"All {len(organic)} organic farms have irrigation hours <= 18.7."
    else:
        viol = organic[~condition]
        expl = f"{len(viol)} organic farms violate the rule (irrigation hours: {', '.join(map(str, viol['irrigation_hours_week'].tolist()))})."
    return truth, expl

def stmt_15(df: pd.DataFrame):
    """15. If a farm has soil quality index of at least 80, then its irrigation hours per week are at least 11.7."""
    high_soil = df[df["soil_quality_index"] >= 80]
    condition = high_soil["irrigation_hours_week"] >= 11.7
    truth = condition.all()
    if truth:
        expl = f"All {len(high_soil)} farms with soil quality >= 80 have irrigation hours >= 11.7."
    else:
        viol = high_soil[~condition]
        expl = f"{len(viol)} farms with soil quality >= 80 violate the rule (irrigation hours: {', '.join(map(str, viol['irrigation_hours_week'].tolist()))})."
    return truth, expl

def stmt_16(df: pd.DataFrame):
    """16. All farms with crop type soybean have acreage of no more than 142 acres."""
    soy = df[df["crop_type"] == "soybean"]
    condition = soy["acreage"] <= 142
    truth = condition.all()
    if truth:
        expl = f"All {len(soy)} soybean farms have acreage <= 142."
    else:
        viol = soy[~condition]
        expl = f"{len(viol)} soybean farms violate the rule (acreage: {', '.join(map(str, viol['acreage'].tolist()))})."
    return truth, expl

def stmt_17(df: pd.DataFrame):
    """17. All farms with crop type corn have acreage of no more than 143 acres."""
    corn = df[df["crop_type"] == "corn"]
    condition = corn["acreage"] <= 143
    truth = condition.all()
    if truth:
        expl = f"All {len(corn)} corn farms have acreage <= 143."
    else:
        viol = corn[~condition]
        expl = f"{len(viol)} corn farms violate the rule (acreage: {', '.join(map(str, viol['acreage'].tolist()))})."
    return truth, expl

def stmt_18(df: pd.DataFrame):
    """18. All farms with crop type wheat have acreage of no more than 126 acres."""
    wheat = df[df["crop_type"] == "wheat"]
    condition = wheat["acreage"] <= 126
    truth = condition.all()
    if truth:
        expl = f"All {len(wheat)} wheat farms have acreage <= 126."
    else:
        viol = wheat[~condition]
        expl = f"{len(viol)} wheat farms violate the rule (acreage: {', '.join(map(str, viol['acreage'].tolist()))})."
    return truth, expl

def stmt_19(df: pd.DataFrame):
    """19. All farms with crop type rice have acreage of no more than 138 acres."""
    rice = df[df["crop_type"] == "rice"]
    condition = rice["acreage"] <= 138
    truth = condition.all()
    if truth:
        expl = f"All {len(rice)} rice farms have acreage <= 138."
    else:
        viol = rice[~condition]
        expl = f"{len(viol)} rice farms violate the rule (acreage: {', '.join(map(str, viol['acreage'].tolist()))})."
    return truth, expl

def stmt_20(df: pd.DataFrame):
    """20. All farms with fertilizer application of 800 kg or less have soil quality index of at least 67.8."""
    low_fert = df[df["fertilizer_kg"] <= 800]
    condition = low_fert["soil_quality_index"] >= 67.8
    truth = condition.all()
    if truth:
        expl = f"All {len(low_fert)} farms with fertilizer <= 800 kg have soil quality index >= 67.8."
    else:
        viol = low_fert[~condition]
        expl = f"{len(viol)} farms with fertilizer <= 800 kg violate the rule (soil quality index: {', '.join(map(str, viol['soil_quality_index'].tolist()))})."
    return truth, expl

def main():
    df = pd.read_csv("/content/drive/MyDrive/PhD2020/Year6/Spring2026/RA2026/July_Final_Setup_Results/GPT-3-Tables/table_58.csv")

    # Convert numeric columns safely
    numeric_cols = ["acreage", "yield_tons", "irrigation_hours_week", "fertilizer_kg", "soil_quality_index"]
    for col in numeric_cols:
        df[col] = pd.to_numeric(df[col], errors="coerce")

    # Convert organic to boolean
    df["organic"] = df["organic"].astype(str).str.lower().isin(["true", "1", "yes", "y", "t"])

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