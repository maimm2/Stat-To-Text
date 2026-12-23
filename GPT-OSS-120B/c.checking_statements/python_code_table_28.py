import pandas as pd

def print_result(statement_no: int, description: str, truth: bool, explanation: str):
    status = "TRUE" if truth else "FALSE"
    print(f"\nStatement {statement_no}: {status}")
    print(f"  - {description}")
    print(f"  - Explanation: {explanation}")

def stmt_1(df: pd.DataFrame):
    """1. Most farms in the table are non‑organic."""
    total = len(df)
    non_org = df[df["organic"] != "True"]
    truth = len(non_org) > total / 2
    expl = f"{len(non_org)} out of {total} farms are non‑organic."
    return truth, expl

def stmt_2(df: pd.DataFrame):
    """2. All organic farms have a soil quality index of at least 68.7."""
    org = df[df["organic"] == "True"]
    condition = org["soil_quality_index"] >= 68.7
    truth = condition.all()
    if truth:
        expl = f"All {len(org)} organic farms meet the threshold."
    else:
        viol = org[~condition]
        expl = f"{len(viol)} organic farms violate (soil_quality_index: {viol['soil_quality_index'].tolist()})."
    return truth, expl

def stmt_3(df: pd.DataFrame):
    """3. All organic farms have acreage between 70 and 130 acres."""
    org = df[df["organic"] == "True"]
    condition = org["acreage"].between(70, 130, inclusive="both")
    truth = condition.all()
    if truth:
        expl = f"All {len(org)} organic farms have acreage in [70,130]."
    else:
        viol = org[~condition]
        expl = f"{len(viol)} organic farms violate (acreage: {viol['acreage'].tolist()})."
    return truth, expl

def stmt_4(df: pd.DataFrame):
    """4. All corn farms use between 665 and 984 kg of fertilizer."""
    corn = df[df["crop_type"] == "corn"]
    condition = corn["fertilizer_kg"].between(665, 984, inclusive="both")
    truth = condition.all()
    if truth:
        expl = f"All {len(corn)} corn farms use fertilizer in the range."
    else:
        viol = corn[~condition]
        expl = f"{len(viol)} corn farms violate (fertilizer_kg: {viol['fertilizer_kg'].tolist()})."
    return truth, expl

def stmt_5(df: pd.DataFrame):
    """5. All wheat farms irrigate more than 12 hours per week."""
    wheat = df[df["crop_type"] == "wheat"]
    condition = wheat["irrigation_hours_week"] > 12
    truth = condition.all()
    if truth:
        expl = f"All {len(wheat)} wheat farms irrigate >12 hrs/week."
    else:
        viol = wheat[~condition]
        expl = f"{len(viol)} wheat farms violate (irrigation_hours_week: {viol['irrigation_hours_week'].tolist()})."
    return truth, expl

def stmt_6(df: pd.DataFrame):
    """6. All soybean farms have a soil quality index of at least 68.8."""
    soy = df[df["crop_type"] == "soybean"]
    condition = soy["soil_quality_index"] >= 68.8
    truth = condition.all()
    if truth:
        expl = f"All {len(soy)} soybean farms meet the threshold."
    else:
        viol = soy[~condition]
        expl = f"{len(viol)} soybean farms violate (soil_quality_index: {viol['soil_quality_index'].tolist()})."
    return truth, expl

def stmt_7(df: pd.DataFrame):
    """7. There exists at least one rice farm with a yield over 400 tons."""
    rice = df[df["crop_type"] == "rice"]
    condition = rice["yield_tons"] > 400
    truth = condition.any()
    if truth:
        count = condition.sum()
        expl = f"{count} rice farm(s) have yield >400 tons."
    else:
        expl = "No rice farm exceeds 400 tons."
    return truth, expl

def stmt_8(df: pd.DataFrame):
    """8. There exists at least one corn farm with a soil quality index above 80."""
    corn = df[df["crop_type"] == "corn"]
    condition = corn["soil_quality_index"] > 80
    truth = condition.any()
    if truth:
        expl = f"{condition.sum()} corn farm(s) have soil_quality_index >80."
    else:
        expl = "No corn farm exceeds soil_quality_index of 80."
    return truth, expl

def stmt_9(df: pd.DataFrame):
    """9. There exists at least one wheat farm with fertilizer usage above 1000 kg."""
    wheat = df[df["crop_type"] == "wheat"]
    condition = wheat["fertilizer_kg"] > 1000
    truth = condition.any()
    if truth:
        expl = f"{condition.sum()} wheat farm(s) use >1000 kg fertilizer."
    else:
        expl = "No wheat farm uses >1000 kg fertilizer."
    return truth, expl

def stmt_10(df: pd.DataFrame):
    """10. There exists at least one organic farm with irrigation hours less than 13 per week."""
    org = df[df["organic"] == "True"]
    condition = org["irrigation_hours_week"] < 13
    truth = condition.any()
    if truth:
        expl = f"{condition.sum()} organic farm(s) irrigate <13 hrs/week."
    else:
        expl = "No organic farm irrigates less than 13 hrs/week."
    return truth, expl

def stmt_11(df: pd.DataFrame):
    """11. Most farms have a soil quality index above 70."""
    total = len(df)
    condition = df["soil_quality_index"] > 70
    truth = condition.sum() > total / 2
    expl = f"{condition.sum()} out of {total} farms have soil_quality_index >70."
    return truth, expl

def stmt_12(df: pd.DataFrame):
    """12. Most farms have irrigation hours per week between 12 and 20 inclusive."""
    total = len(df)
    condition = df["irrigation_hours_week"].between(12, 20, inclusive="both")
    truth = condition.sum() > total / 2
    expl = f"{condition.sum()} out of {total} farms have irrigation_hours_week in [12,20]."
    return truth, expl

def stmt_13(df: pd.DataFrame):
    """13. No organic farm has a fertilizer amount exceeding 1000 kg."""
    org = df[df["organic"] == "True"]
    condition = org["fertilizer_kg"] <= 1000
    truth = condition.all()
    if truth:
        expl = f"All {len(org)} organic farms have fertilizer <=1000 kg."
    else:
        viol = org[~condition]
        expl = f"{len(viol)} organic farms violate (fertilizer_kg: {viol['fertilizer_kg'].tolist()})."
    return truth, expl

def stmt_14(df: pd.DataFrame):
    """14. No corn farm has a yield below 250 tons."""
    corn = df[df["crop_type"] == "corn"]
    condition = corn["yield_tons"] >= 250
    truth = condition.all()
    if truth:
        expl = f"All {len(corn)} corn farms have yield >=250 tons."
    else:
        viol = corn[~condition]
        expl = f"{len(viol)} corn farms violate (yield_tons: {viol['yield_tons'].tolist()})."
    return truth, expl

def stmt_15(df: pd.DataFrame):
    """15. If a farm is organic, then its soil quality index is at least 68.7."""
    # Same logic as stmt_2
    return stmt_2(df)

def stmt_16(df: pd.DataFrame):
    """16. If a farm's fertilizer usage is above 1000 kg, then it grows wheat."""
    high_fert = df[df["fertilizer_kg"] > 1000]
    condition = high_fert["crop_type"] == "wheat"
    truth = condition.all()
    if truth:
        expl = f"All {len(high_fert)} farms with >1000 kg fertilizer grow wheat."
    else:
        viol = high_fert[~condition]
        expl = f"{len(viol)} farms violate (crop_type: {viol['crop_type'].tolist()}, fertilizer_kg: {viol['fertilizer_kg'].tolist()})."
    return truth, expl

def stmt_17(df: pd.DataFrame):
    """17. If a farm grows soybean, then its yield is at least 340 tons."""
    soy = df[df["crop_type"] == "soybean"]
    condition = soy["yield_tons"] >= 340
    truth = condition.all()
    if truth:
        expl = f"All {len(soy)} soybean farms have yield >=340 tons."
    else:
        viol = soy[~condition]
        expl = f"{len(viol)} soybean farms violate (yield_tons: {viol['yield_tons'].tolist()})."
    return truth, expl

def stmt_18(df: pd.DataFrame):
    """18. The rice farm with the highest yield (401.2 tons) irrigates 14.6 hours per week."""
    rice = df[df["crop_type"] == "rice"]
    if rice.empty:
        return False, "No rice farms in data."
    max_yield = rice["yield_tons"].max()
    top_farm = rice[rice["yield_tons"] == max_yield].iloc[0]
    truth = (abs(max_yield - 401.2) < 1e-6) and (abs(top_farm["irrigation_hours_week"] - 14.6) < 1e-6)
    expl = f"Highest rice yield = {max_yield} (expected 401.2). Irrigation = {top_farm['irrigation_hours_week']} (expected 14.6)."
    return truth, expl

def stmt_19(df: pd.DataFrame):
    """19. Among corn farms, the one with the smallest acreage (86 acres) has a yield of 299.9 tons."""
    corn = df[df["crop_type"] == "corn"]
    if corn.empty:
        return False, "No corn farms in data."
    min_acreage = corn["acreage"].min()
    smallest = corn[corn["acreage"] == min_acreage].iloc[0]
    truth = (abs(min_acreage - 86) < 1e-6) and (abs(smallest["yield_tons"] - 299.9) < 1e-6)
    expl = f"Smallest corn acreage = {min_acreage} (expected 86). Yield = {smallest['yield_tons']} (expected 299.9)."
    return truth, expl

def stmt_20(df: pd.DataFrame):
    """20. Wheat farms have the highest average soil quality index among all crop types."""
    avg_by_crop = df.groupby("crop_type")["soil_quality_index"].mean()
    wheat_avg = avg_by_crop.get("wheat", float("-inf"))
    max_avg = avg_by_crop.max()
    truth = wheat_avg == max_avg
    expl = f"Wheat avg = {wheat_avg:.2f}, max avg across crops = {max_avg:.2f}."
    return truth, expl

def main():
    df = pd.read_csv("./GPT-3-Tables/table_28.csv")
    # Convert numeric columns
    numeric_cols = ["acreage", "yield_tons", "irrigation_hours_week", "fertilizer_kg", "soil_quality_index"]
    for col in numeric_cols:
        df[col] = pd.to_numeric(df[col], errors="coerce")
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