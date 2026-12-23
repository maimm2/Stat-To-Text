import pandas as pd

def print_result(statement_no: int, description: str, truth: bool, explanation: str):
    status = "TRUE" if truth else "FALSE"
    print(f"\nStatement {statement_no}: {status}")
    print(f"  - {description}")
    print(f"  - Explanation: {explanation}")

def stmt_1(df: pd.DataFrame):
    """1. All corn farms have irrigation hours of at least 13.9 per week."""
    corn = df[df["crop_type"] == "corn"]
    if corn.empty:
        return True, "No corn farms present; statement vacuously true."
    condition = corn["irrigation_hours_week"] >= 13.9
    truth = condition.all()
    if truth:
        return True, f"All {len(corn)} corn farms meet the irrigation requirement."
    else:
        viol = corn[~condition]
        return False, f"{len(viol)} corn farms violate the rule (irrigation hours: {', '.join(map(str, viol['irrigation_hours_week'].tolist()))})."

def stmt_2(df: pd.DataFrame):
    """2. There exists at least one organic farm that uses less than 600 kg of fertilizer."""
    organic = df[df["organic"]]
    exists = ((organic["fertilizer_kg"] < 600)).any()
    if exists:
        count = organic[organic["fertilizer_kg"] < 600].shape[0]
        return True, f"{count} organic farm(s) use less than 600 kg of fertilizer."
    else:
        return False, "No organic farm uses less than 600 kg of fertilizer."

def stmt_3(df: pd.DataFrame):
    """3. Most farms have a soil quality index above 70."""
    total = len(df)
    above = (df["soil_quality_index"] > 70).sum()
    truth = above > total / 2
    if truth:
        return True, f"{above} out of {total} farms have soil quality index > 70."
    else:
        return False, f"Only {above} out of {total} farms have soil quality index > 70."

def stmt_4(df: pd.DataFrame):
    """4. No farm has a yield of less than 240 tons."""
    condition = df["yield_tons"] >= 240
    truth = condition.all()
    if truth:
        return True, f"All {len(df)} farms have yield >= 240 tons."
    else:
        viol = df[~condition]
        return False, f"{len(viol)} farm(s) have yield < 240 tons (yields: {', '.join(map(str, viol['yield_tons'].tolist()))})."

def stmt_5(df: pd.DataFrame):
    """5. All wheat farms have acreage less than 140 acres."""
    wheat = df[df["crop_type"] == "wheat"]
    if wheat.empty:
        return True, "No wheat farms present; statement vacuously true."
    condition = wheat["acreage"] < 140
    truth = condition.all()
    if truth:
        return True, f"All {len(wheat)} wheat farms have acreage < 140."
    else:
        viol = wheat[~condition]
        return False, f"{len(viol)} wheat farm(s) have acreage >= 140 (acres: {', '.join(map(str, viol['acreage'].tolist()))})."

def stmt_6(df: pd.DataFrame):
    """6. There exists at least one rice farm that irrigates more than 17.5 hours per week."""
    rice = df[df["crop_type"] == "rice"]
    exists = (rice["irrigation_hours_week"] > 17.5).any()
    if exists:
        count = rice[rice["irrigation_hours_week"] > 17.5].shape[0]
        return True, f"{count} rice farm(s) irrigate > 17.5 hours per week."
    else:
        return False, "No rice farm irrigates > 17.5 hours per week."

def stmt_7(df: pd.DataFrame):
    """7. All farms that use more than 950 kg of fertilizer irrigate at least 14 hours per week."""
    high_fert = df[df["fertilizer_kg"] > 950]
    if high_fert.empty:
        return True, "No farms use > 950 kg fertilizer; statement vacuously true."
    condition = high_fert["irrigation_hours_week"] >= 14
    truth = condition.all()
    if truth:
        return True, f"All {len(high_fert)} farms with > 950 kg fertilizer irrigate >= 14 hours."
    else:
        viol = high_fert[~condition]
        return False, f"{len(viol)} farm(s) with > 950 kg fertilizer irrigate < 14 hours (hours: {', '.join(map(str, viol['irrigation_hours_week'].tolist()))})."

def stmt_8(df: pd.DataFrame):
    """8. At least half of the organic farms use less than 800 kg of fertilizer."""
    organic = df[df["organic"]]
    total = len(organic)
    if total == 0:
        return True, "No organic farms present; statement vacuously true."
    count = (organic["fertilizer_kg"] < 800).sum()
    truth = count >= total / 2
    if truth:
        return True, f"{count} out of {total} organic farms use < 800 kg fertilizer."
    else:
        return False, f"Only {count} out of {total} organic farms use < 800 kg fertilizer."

def stmt_9(df: pd.DataFrame):
    """9. No corn farm has a soil quality index below 70."""
    corn = df[df["crop_type"] == "corn"]
    if corn.empty:
        return True, "No corn farms present; statement vacuously true."
    condition = corn["soil_quality_index"] >= 70
    truth = condition.all()
    if truth:
        return True, f"All {len(corn)} corn farms have soil quality index >= 70."
    else:
        viol = corn[~condition]
        return False, f"{len(viol)} corn farm(s) have soil quality index < 70 (indices: {', '.join(map(str, viol['soil_quality_index'].tolist()))})."

def stmt_10(df: pd.DataFrame):
    """10. All soybean farms produce at least 337 tons of yield."""
    soy = df[df["crop_type"] == "soybean"]
    if soy.empty:
        return True, "No soybean farms present; statement vacuously true."
    condition = soy["yield_tons"] >= 337
    truth = condition.all()
    if truth:
        return True, f"All {len(soy)} soybean farms produce >= 337 tons."
    else:
        viol = soy[~condition]
        return False, f"{len(viol)} soybean farm(s) produce < 337 tons (yields: {', '.join(map(str, viol['yield_tons'].tolist()))})."

def stmt_11(df: pd.DataFrame):
    """11. There exists at least one farm that irrigates less than 10 hours per week."""
    exists = (df["irrigation_hours_week"] < 10).any()
    if exists:
        count = df[df["irrigation_hours_week"] < 10].shape[0]
        return True, f"{count} farm(s) irrigate < 10 hours per week."
    else:
        return False, "No farm irrigates < 10 hours per week."

def stmt_12(df: pd.DataFrame):
    """12. All farms with acreage over 120 acres irrigate at least 14 hours per week."""
    large = df[df["acreage"] > 120]
    if large.empty:
        return True, "No farms with acreage > 120; statement vacuously true."
    condition = large["irrigation_hours_week"] >= 14
    truth = condition.all()
    if truth:
        return True, f"All {len(large)} farms with acreage > 120 irrigate >= 14 hours."
    else:
        viol = large[~condition]
        return False, f"{len(viol)} farm(s) with acreage > 120 irrigate < 14 hours (hours: {', '.join(map(str, viol['irrigation_hours_week'].tolist()))})."

def stmt_13(df: pd.DataFrame):
    """13. Most farms that irrigate more than 15 hours per week use less than 800 kg of fertilizer."""
    irrig = df[df["irrigation_hours_week"] > 15]
    total = len(irrig)
    if total == 0:
        return True, "No farms irrigate > 15 hours; statement vacuously true."
    count = (irrig["fertilizer_kg"] < 800).sum()
    truth = count > total / 2
    if truth:
        return True, f"{count} out of {total} farms irrigating > 15 hours use < 800 kg fertilizer."
    else:
        return False, f"Only {count} out of {total} farms irrigating > 15 hours use < 800 kg fertilizer."

def stmt_14(df: pd.DataFrame):
    """14. No farm irrigates more than 20 hours per week while using less than 600 kg of fertilizer."""
    viol = df[(df["irrigation_hours_week"] > 20) & (df["fertilizer_kg"] < 600)]
    truth = viol.empty
    if truth:
        return True, "No farm violates the rule."
    else:
        return False, f"{len(viol)} farm(s) irrigate > 20 hours and use < 600 kg fertilizer (ids: {', '.join(map(str, viol['farm_id'].tolist()))})."

def stmt_15(df: pd.DataFrame):
    """15. There exists at least one rice farm with yield below 250 tons."""
    rice = df[df["crop_type"] == "rice"]
    exists = (rice["yield_tons"] < 250).any()
    if exists:
        count = rice[rice["yield_tons"] < 250].shape[0]
        return True, f"{count} rice farm(s) have yield < 250 tons."
    else:
        return False, "No rice farm has yield < 250 tons."

def stmt_16(df: pd.DataFrame):
    """16. All farms with soil quality index above 80 irrigate less than 21 hours per week."""
    high_soil = df[df["soil_quality_index"] > 80]
    if high_soil.empty:
        return True, "No farms with soil quality index > 80; statement vacuously true."
    condition = high_soil["irrigation_hours_week"] < 21
    truth = condition.all()
    if truth:
        return True, f"All {len(high_soil)} farms with soil quality index > 80 irrigate < 21 hours."
    else:
        viol = high_soil[~condition]
        return False, f"{len(viol)} farm(s) with soil quality index > 80 irrigate >= 21 hours (hours: {', '.join(map(str, viol['irrigation_hours_week'].tolist()))})."

def stmt_17(df: pd.DataFrame):
    """17. There exists at least one farm that uses between 700 and 800 kg of fertilizer and irrigates between 13 and 15 hours per week."""
    cond = (
        (df["fertilizer_kg"] >= 700) & (df["fertilizer_kg"] <= 800) &
        (df["irrigation_hours_week"] >= 13) & (df["irrigation_hours_week"] <= 15)
    )
    exists = cond.any()
    if exists:
        count = df[cond].shape[0]
        return True, f"{count} farm(s) satisfy the fertilizer and irrigation range."
    else:
        return False, "No farm satisfies the fertilizer and irrigation range."

def stmt_18(df: pd.DataFrame):
    """18. All farms with acreage below 90 acres produce less than 400 tons of yield."""
    small = df[df["acreage"] < 90]
    if small.empty:
        return True, "No farms with acreage < 90; statement vacuously true."
    condition = small["yield_tons"] < 400
    truth = condition.all()
    if truth:
        return True, f"All {len(small)} farms with acreage < 90 produce < 400 tons."
    else:
        viol = small[~condition]
        return False, f"{len(viol)} farm(s) with acreage < 90 produce >= 400 tons (yields: {', '.join(map(str, viol['yield_tons'].tolist()))})."

def stmt_19(df: pd.DataFrame):
    """19. No farm uses more than 950 kg of fertilizer while irrigating less than 14 hours per week."""
    viol = df[(df["fertilizer_kg"] > 950) & (df["irrigation_hours_week"] < 14)]
    truth = viol.empty
    if truth:
        return True, "No farm violates the rule."
    else:
        return False, f"{len(viol)} farm(s) use > 950 kg fertilizer and irrigate < 14 hours (ids: {', '.join(map(str, viol['farm_id'].tolist()))})."

def stmt_20(df: pd.DataFrame):
    """20. Most farms that are not organic use more than 700 kg of fertilizer."""
    non_organic = df[df["organic"] == False]
    total = len(non_organic)
    if total == 0:
        return True, "No non-organic farms; statement vacuously true."
    count = (non_organic["fertilizer_kg"] > 700).sum()
    truth = count > total / 2
    if truth:
        return True, f"{count} out of {total} non-organic farms use > 700 kg fertilizer."
    else:
        return False, f"Only {count} out of {total} non-organic farms use > 700 kg fertilizer."

def main():
    path = "/content/drive/MyDrive/PhD2020/Year6/Spring2026/RA2026/July_Final_Setup_Results/GPT-3-Tables/table_68.csv"
    df = pd.read_csv(path)

    # Convert numeric columns
    numeric_cols = ["acreage", "yield_tons", "irrigation_hours_week", "fertilizer_kg", "soil_quality_index"]
    for col in numeric_cols:
        df[col] = pd.to_numeric(df[col], errors="coerce")

    # Convert organic to boolean
    df["organic"] = df["organic"].astype(str).str.lower().isin(["true", "1", "yes", "y", "t"])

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