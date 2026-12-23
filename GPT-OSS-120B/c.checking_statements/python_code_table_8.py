import pandas as pd

def is_organic(series: pd.Series) -> pd.Series:
    return series.astype(str).str.lower().isin(["yes", "true", "1", "organic"])

def print_result(statement_no: int, description: str, truth: bool, explanation: str):
    status = "TRUE" if truth else "FALSE"
    print(f"\nStatement {statement_no}: {status}")
    print(f"  - {description}")
    print(f"  - Explanation: {explanation}")

def stmt_1(df):
    """1. All corn farms are organic."""
    corn = df[df["crop_type"].str.lower() == "corn"]
    organic = is_organic(corn["organic"])
    truth = organic.all()
    if truth:
        expl = f"All {len(corn)} corn farms are organic."
    else:
        viol = corn[~organic]
        expl = f"{len(viol)} corn farms are non‑organic (ids: {', '.join(map(str, viol['farm_id'].tolist()))})."
    return truth, expl

def stmt_2(df):
    """2. All rice farms have soil quality index above 70."""
    rice = df[df["crop_type"].str.lower() == "rice"]
    condition = rice["soil_quality_index"] > 70
    truth = condition.all()
    if truth:
        expl = f"All {len(rice)} rice farms have soil_quality_index > 70."
    else:
        viol = rice[~condition]
        expl = f"{len(viol)} rice farms violate (soil_quality_index values: {', '.join(map(str, viol['soil_quality_index'].tolist()))})."
    return truth, expl

def stmt_3(df):
    """3. There exists at least one wheat farm with yield over 450 tons."""
    wheat = df[df["crop_type"].str.lower() == "wheat"]
    condition = wheat["yield_tons"] > 450
    truth = condition.any()
    if truth:
        expl = f"Found {condition.sum()} wheat farm(s) with yield > 450 tons."
    else:
        expl = "No wheat farm exceeds 450 tons yield."
    return truth, expl

def stmt_4(df):
    """4. Most rice farms have irrigation hours less than 17 hours per week."""
    rice = df[df["crop_type"].str.lower() == "rice"]
    if len(rice) == 0:
        return False, "No rice farms in data."
    condition = rice["irrigation_hours_week"] < 17
    truth = condition.mean() > 0.5
    expl = f"{condition.sum()} out of {len(rice)} rice farms ({condition.mean()*100:.1f}%) have irrigation < 17."
    return truth, expl

def stmt_5(df):
    """5. No soybean farms have soil quality index below 74."""
    soy = df[df["crop_type"].str.lower() == "soybean"]
    condition = soy["soil_quality_index"] >= 74
    truth = condition.all()
    if truth:
        expl = f"All {len(soy)} soybean farms have soil_quality_index >= 74."
    else:
        viol = soy[~condition]
        expl = f"{len(viol)} soybean farms have soil_quality_index < 74 (ids: {', '.join(map(str, viol['farm_id'].tolist()))})."
    return truth, expl

def stmt_6(df):
    """6. If a farm is organic, then its irrigation hours per week are at least 13."""
    organic = df[is_organic(df["organic"])]
    condition = organic["irrigation_hours_week"] >= 13
    truth = condition.all()
    if truth:
        expl = f"All {len(organic)} organic farms have irrigation >= 13."
    else:
        viol = organic[~condition]
        expl = f"{len(viol)} organic farms violate (irrigation values: {', '.join(map(str, viol['irrigation_hours_week'].tolist()))})."
    return truth, expl

def stmt_7(df):
    """7. If a farm is wheat and organic, then its acreage is at least 80 acres."""
    wheat_org = df[(df["crop_type"].str.lower() == "wheat") & is_organic(df["organic"])]
    condition = wheat_org["acreage"] >= 80
    truth = condition.all()
    if truth:
        expl = f"All {len(wheat_org)} wheat‑organic farms have acreage >= 80."
    else:
        viol = wheat_org[~condition]
        expl = f"{len(viol)} wheat‑organic farms violate (acreage values: {', '.join(map(str, viol['acreage'].tolist()))})."
    return truth, expl

def stmt_8(df):
    """8. All farms with fertilizer kilograms above 950 have yield less than 420 tons."""
    high_fert = df[df["fertilizer_kg"] > 950]
    condition = high_fert["yield_tons"] < 420
    truth = condition.all()
    if truth:
        expl = f"All {len(high_fert)} farms with fertilizer > 950 kg have yield < 420 tons."
    else:
        viol = high_fert[~condition]
        expl = f"{len(viol)} farms violate (yield values: {', '.join(map(str, viol['yield_tons'].tolist()))})."
    return truth, expl

def stmt_9(df):
    """9. There exists at least one farm with acreage over 140 acres."""
    condition = df["acreage"] > 140
    truth = condition.any()
    if truth:
        expl = f"{condition.sum()} farm(s) have acreage > 140."
    else:
        expl = "No farm exceeds 140 acres."
    return truth, expl

def stmt_10(df):
    """10. There exists at least one organic corn farm."""
    cond = (df["crop_type"].str.lower() == "corn") & is_organic(df["organic"])
    truth = cond.any()
    if truth:
        expl = f"{cond.sum()} organic corn farm(s) found."
    else:
        expl = "No organic corn farm present."
    return truth, expl

def stmt_11(df):
    """11. Most farms have soil quality index above 75."""
    condition = df["soil_quality_index"] > 75
    truth = condition.mean() > 0.5
    expl = f"{condition.sum()} out of {len(df)} farms ({condition.mean()*100:.1f}%) have soil_quality_index > 75."
    return truth, expl

def stmt_12(df):
    """12. No wheat farm has irrigation hours above 18."""
    wheat = df[df["crop_type"].str.lower() == "wheat"]
    condition = wheat["irrigation_hours_week"] <= 18
    truth = condition.all()
    if truth:
        expl = f"All {len(wheat)} wheat farms have irrigation <= 18."
    else:
        viol = wheat[~condition]
        expl = f"{len(viol)} wheat farms exceed 18 hours (values: {', '.join(map(str, viol['irrigation_hours_week'].tolist()))})."
    return truth, expl

def stmt_13(df):
    """13. There exists at least one non-organic farm with fertilizer less than 700 kg."""
    cond = (~is_organic(df["organic"])) & (df["fertilizer_kg"] < 700)
    truth = cond.any()
    if truth:
        expl = f"{cond.sum()} non‑organic farm(s) have fertilizer < 700 kg."
    else:
        expl = "No non‑organic farm meets the fertilizer < 700 kg condition."
    return truth, expl

def stmt_14(df):
    """14. All soybean farms have yield per acre greater than 1.5 tons."""
    soy = df[df["crop_type"].str.lower() == "soybean"]
    if len(soy) == 0:
        return False, "No soybean farms in data."
    ypa = soy["yield_tons"] / soy["acreage"]
    condition = ypa > 1.5
    truth = condition.all()
    if truth:
        expl = f"All {len(soy)} soybean farms have yield/acre > 1.5."
    else:
        viol = soy[~condition]
        expl = f"{len(viol)} soybean farms violate (yield/acre values: {', '.join(map(str, (viol['yield_tons']/viol['acreage']).tolist()))})."
    return truth, expl

def stmt_15(df):
    """15. If a farm is non-organic and has soil quality index above 80, then its crop type is rice or wheat."""
    subset = df[(~is_organic(df["organic"])) & (df["soil_quality_index"] > 80)]
    if len(subset) == 0:
        return True, "No non‑organic farms with soil_quality_index > 80 to test."
    condition = subset["crop_type"].str.lower().isin(["rice", "wheat"])
    truth = condition.all()
    if truth:
        expl = f"All {len(subset)} qualifying farms are rice or wheat."
    else:
        viol = subset[~condition]
        expl = f"{len(viol)} farms violate (crop types: {', '.join(map(str, viol['crop_type'].tolist()))})."
    return truth, expl

def stmt_16(df):
    """16. Most farms have irrigation hours per week between 13 and 17 inclusive."""
    condition = df["irrigation_hours_week"].between(13, 17, inclusive="both")
    truth = condition.mean() > 0.5
    expl = f"{condition.sum()} out of {len(df)} farms ({condition.mean()*100:.1f}%) have irrigation between 13‑17."
    return truth, expl

def stmt_17(df):
    """17. There exists at least one farm with soil quality index exactly 81.6."""
    condition = df["soil_quality_index"] == 81.6
    truth = condition.any()
    if truth:
        expl = f"{condition.sum()} farm(s) have soil_quality_index exactly 81.6."
    else:
        expl = "No farm has soil_quality_index exactly 81.6."
    return truth, expl

def stmt_18(df):
    """18. There exists at least one rice farm with fertilizer amount above 1000 kg."""
    cond = (df["crop_type"].str.lower() == "rice") & (df["fertilizer_kg"] > 1000)
    truth = cond.any()
    if truth:
        expl = f"{cond.sum()} rice farm(s) have fertilizer > 1000 kg."
    else:
        expl = "No rice farm exceeds 1000 kg fertilizer."
    return truth, expl

def stmt_19(df):
    """19. Most organic farms have irrigation hours greater than 14 hours per week."""
    organic = df[is_organic(df["organic"])]
    if len(organic) == 0:
        return False, "No organic farms in data."
    condition = organic["irrigation_hours_week"] > 14
    truth = condition.mean() > 0.5
    expl = f"{condition.sum()} out of {len(organic)} organic farms ({condition.mean()*100:.1f}%) have irrigation > 14."
    return truth, expl

def stmt_20(df):
    """20. If a farm's yield is below 300 tons, then its soil quality index is below 80."""
    low_yield = df[df["yield_tons"] < 300]
    if len(low_yield) == 0:
        return True, "No farm with yield < 300 to test."
    condition = low_yield["soil_quality_index"] < 80
    truth = condition.all()
    if truth:
        expl = f"All {len(low_yield)} low‑yield farms have soil_quality_index < 80."
    else:
        viol = low_yield[~condition]
        expl = f"{len(viol)} low‑yield farms violate (soil_quality_index values: {', '.join(map(str, viol['soil_quality_index'].tolist()))})."
    return truth, expl

def main():
    df = pd.read_csv("./GPT-3-Tables/table_8.csv")
    # Convert numeric columns safely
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