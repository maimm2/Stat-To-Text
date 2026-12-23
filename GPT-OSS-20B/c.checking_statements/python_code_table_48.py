import pandas as pd

def print_result(statement_no: int, description: str, truth: bool, explanation: str):
    status = "TRUE" if truth else "FALSE"
    print(f"\nStatement {statement_no}: {status}")
    print(f"  - {description}")
    print(f"  - Explanation: {explanation}")

def stmt_1(df: pd.DataFrame):
    """1. All wheat farms in the table are non-organic."""
    wheat = df[df["crop_type"] == "wheat"]
    if wheat.empty:
        return True, "No wheat farms present."
    non_organic = ~wheat["organic_bool"]
    truth = non_organic.all()
    if truth:
        expl = f"All {len(wheat)} wheat farms are non-organic."
    else:
        viol = wheat[~non_organic]
        expl = f"{len(viol)} wheat farm(s) are organic (IDs: {', '.join(map(str, viol['farm_id']))})."
    return truth, expl

def stmt_2(df: pd.DataFrame):
    """2. All organic farms in the table grow either rice, corn, or soybean."""
    organic = df[df["organic_bool"]]
    if organic.empty:
        return True, "No organic farms present."
    allowed = organic["crop_type"].isin(["rice", "corn", "soybean"])
    truth = allowed.all()
    if truth:
        expl = f"All {len(organic)} organic farms grow rice, corn, or soybean."
    else:
        viol = organic[~allowed]
        expl = f"{len(viol)} organic farm(s) grow other crops (IDs: {', '.join(map(str, viol['farm_id']))})."
    return truth, expl

def stmt_3(df: pd.DataFrame):
    """3. There exists at least one farm that uses more than 1000 kg of fertilizer."""
    truth = (df["fertilizer_kg"] > 1000).any()
    if truth:
        ids = df[df["fertilizer_kg"] > 1000]["farm_id"].tolist()
        expl = f"Farms with IDs {', '.join(map(str, ids))} use >1000 kg fertilizer."
    else:
        expl = "No farm uses more than 1000 kg fertilizer."
    return truth, expl

def stmt_4(df: pd.DataFrame):
    """4. The farm with the highest yield is a rice farm with 461.6 tons."""
    max_yield = df["yield_tons"].max()
    top = df[df["yield_tons"] == max_yield]
    truth = (len(top) == 1 and top.iloc[0]["crop_type"] == "rice" and abs(top.iloc[0]["yield_tons"] - 461.6) < 1e-6)
    if truth:
        expl = f"Farm ID {top.iloc[0]['farm_id']} has the highest yield of 461.6 tons and is a rice farm."
    else:
        expl = f"Highest yield farm(s) (IDs: {', '.join(map(str, top['farm_id']))}) do not match the statement."
    return truth, expl

def stmt_5(df: pd.DataFrame):
    """5. The farm with the lowest irrigation hours per week is a wheat farm with 10.7 hours."""
    min_irrig = df["irrigation_hours_week"].min()
    low = df[df["irrigation_hours_week"] == min_irrig]
    truth = (len(low) == 1 and low.iloc[0]["crop_type"] == "wheat" and abs(low.iloc[0]["irrigation_hours_week"] - 10.7) < 1e-6)
    if truth:
        expl = f"Farm ID {low.iloc[0]['farm_id']} has the lowest irrigation hours of 10.7 and is wheat."
    else:
        expl = f"Lowest irrigation farm(s) (IDs: {', '.join(map(str, low['farm_id']))}) do not match the statement."
    return truth, expl

def stmt_6(df: pd.DataFrame):
    """6. Most farms that grow rice have irrigation hours greater than 15."""
    rice = df[df["crop_type"] == "rice"]
    if rice.empty:
        return True, "No rice farms present."
    count_gt15 = (rice["irrigation_hours_week"] > 15).sum()
    truth = count_gt15 > len(rice) / 2
    if truth:
        expl = f"{count_gt15} out of {len(rice)} rice farms have >15 irrigation hours."
    else:
        expl = f"Only {count_gt15} out of {len(rice)} rice farms have >15 irrigation hours."
    return truth, expl

def stmt_7(df: pd.DataFrame):
    """7. No farm that grows corn has irrigation hours less than 12."""
    corn = df[df["crop_type"] == "corn"]
    if corn.empty:
        return True, "No corn farms present."
    truth = (corn["irrigation_hours_week"] >= 12).all()
    if truth:
        expl = f"All {len(corn)} corn farms have irrigation hours >=12."
    else:
        viol = corn[corn["irrigation_hours_week"] < 12]
        expl = f"{len(viol)} corn farm(s) have <12 irrigation hours (IDs: {', '.join(map(str, viol['farm_id']))})."
    return truth, expl

def stmt_8(df: pd.DataFrame):
    """8. If a farm grows wheat, then its soil quality index is at most 82.3."""
    wheat = df[df["crop_type"] == "wheat"]
    if wheat.empty:
        return True, "No wheat farms present."
    truth = (wheat["soil_quality_index"] <= 82.3).all()
    if truth:
        expl = f"All {len(wheat)} wheat farms have soil quality index <= 82.3."
    else:
        viol = wheat[wheat["soil_quality_index"] > 82.3]
        expl = f"{len(viol)} wheat farm(s) exceed 82.3 (IDs: {', '.join(map(str, viol['farm_id']))})."
    return truth, expl

def stmt_9(df: pd.DataFrame):
    """9. All soybean farms have soil quality index between 69.7 and 78.5."""
    soy = df[df["crop_type"] == "soybean"]
    if soy.empty:
        return True, "No soybean farms present."
    in_range = soy["soil_quality_index"].between(69.7, 78.5, inclusive="both")
    truth = in_range.all()
    if truth:
        expl = f"All {len(soy)} soybean farms have soil quality index between 69.7 and 78.5."
    else:
        viol = soy[~in_range]
        expl = f"{len(viol)} soybean farm(s) outside range (IDs: {', '.join(map(str, viol['farm_id']))})."
    return truth, expl

def stmt_10(df: pd.DataFrame):
    """10. There exists at least one farm with a soil quality index above 80."""
    truth = (df["soil_quality_index"] > 80).any()
    if truth:
        ids = df[df["soil_quality_index"] > 80]["farm_id"].tolist()
        expl = f"Farms with IDs {', '.join(map(str, ids))} have soil quality index >80."
    else:
        expl = "No farm has soil quality index >80."
    return truth, expl

def stmt_11(df: pd.DataFrame):
    """11. The farm with the lowest fertilizer usage is a rice farm with 584 kg."""
    min_fert = df["fertilizer_kg"].min()
    low = df[df["fertilizer_kg"] == min_fert]
    truth = (len(low) == 1 and low.iloc[0]["crop_type"] == "rice" and abs(low.iloc[0]["fertilizer_kg"] - 584) < 1e-6)
    if truth:
        expl = f"Farm ID {low.iloc[0]['farm_id']} has the lowest fertilizer usage of 584 kg and is rice."
    else:
        expl = f"Lowest fertilizer farm(s) (IDs: {', '.join(map(str, low['farm_id']))}) do not match the statement."
    return truth, expl

def stmt_12(df: pd.DataFrame):
    """12. The farm with the largest acreage is a corn farm with 140 acres."""
    max_acre = df["acreage"].max()
    large = df[df["acreage"] == max_acre]
    truth = (len(large) == 1 and large.iloc[0]["crop_type"] == "corn" and abs(large.iloc[0]["acreage"] - 140) < 1e-6)
    if truth:
        expl = f"Farm ID {large.iloc[0]['farm_id']} has the largest acreage of 140 and is corn."
    else:
        expl = f"Largest acreage farm(s) (IDs: {', '.join(map(str, large['farm_id']))}) do not match the statement."
    return truth, expl

def stmt_13(df: pd.DataFrame):
    """13. All farms with acreage over 120 acres have irrigation hours greater than 10."""
    large = df[df["acreage"] > 120]
    if large.empty:
        return True, "No farms with acreage over 120 acres."
    truth = (large["irrigation_hours_week"] > 10).all()
    if truth:
        expl = f"All {len(large)} farms with >120 acres have irrigation hours >10."
    else:
        viol = large[large["irrigation_hours_week"] <= 10]
        expl = f"{len(viol)} farm(s) with >120 acres have irrigation hours <=10 (IDs: {', '.join(map(str, viol['farm_id']))})."
    return truth, expl

def stmt_14(df: pd.DataFrame):
    """14. No farm with acreage less than 90 acres has soil quality index above 80.5."""
    small = df[df["acreage"] < 90]
    if small.empty:
        return True, "No farms with acreage less than 90 acres."
    truth = (small["soil_quality_index"] <= 80.5).all()
    if truth:
        expl = f"All {len(small)} farms with <90 acres have soil quality index <=80.5."
    else:
        viol = small[small["soil_quality_index"] > 80.5]
        expl = f"{len(viol)} farm(s) with <90 acres have soil quality index >80.5 (IDs: {', '.join(map(str, viol['farm_id']))})."
    return truth, expl

def stmt_15(df: pd.DataFrame):
    """15. If a farm uses more than 900 kg fertilizer, then it is not a rice farm."""
    high_fert = df[df["fertilizer_kg"] > 900]
    if high_fert.empty:
        return True, "No farms use >900 kg fertilizer."
    truth = (high_fert["crop_type"] != "rice").all()
    if truth:
        expl = f"All {len(high_fert)} farms with >900 kg fertilizer are not rice."
    else:
        viol = high_fert[high_fert["crop_type"] == "rice"]
        expl = f"{len(viol)} farm(s) with >900 kg fertilizer are rice (IDs: {', '.join(map(str, viol['farm_id']))})."
    return truth, expl

def stmt_16(df: pd.DataFrame):
    """16. The majority of farms have a soil quality index below 75."""
    below_75 = (df["soil_quality_index"] < 75).sum()
    truth = below_75 > len(df) / 2
    if truth:
        expl = f"{below_75} out of {len(df)} farms have soil quality index <75."
    else:
        expl = f"Only {below_75} out of {len(df)} farms have soil quality index <75."
    return truth, expl

def stmt_17(df: pd.DataFrame):
    """17. There exists at least one farm that is both organic and has irrigation hours above 18."""
    truth = ((df["organic_bool"]) & (df["irrigation_hours_week"] > 18)).any()
    if truth:
        ids = df[(df["organic_bool"]) & (df["irrigation_hours_week"] > 18)]["farm_id"].tolist()
        expl = f"Farm(s) with IDs {', '.join(map(str, ids))} are organic and have >18 irrigation hours."
    else:
        expl = "No farm is both organic and has >18 irrigation hours."
    return truth, expl

def stmt_18(df: pd.DataFrame):
    """18. All farms that are organic have irrigation hours of at least 10.9."""
    organic = df[df["organic_bool"]]
    if organic.empty:
        return True, "No organic farms present."
    truth = (organic["irrigation_hours_week"] >= 10.9).all()
    if truth:
        expl = f"All {len(organic)} organic farms have irrigation hours >=10.9."
    else:
        viol = organic[organic["irrigation_hours_week"] < 10.9]
        expl = f"{len(viol)} organic farm(s) have <10.9 irrigation hours (IDs: {', '.join(map(str, viol['farm_id']))})."
    return truth, expl

def stmt_19(df: pd.DataFrame):
    """19. The farm with the lowest yield is a rice farm with 283.9 tons."""
    min_yield = df["yield_tons"].min()
    low = df[df["yield_tons"] == min_yield]
    truth = (len(low) == 1 and low.iloc[0]["crop_type"] == "rice" and abs(low.iloc[0]["yield_tons"] - 283.9) < 1e-6)
    if truth:
        expl = f"Farm ID {low.iloc[0]['farm_id']} has the lowest yield of 283.9 tons and is rice."
    else:
        expl = f"Lowest yield farm(s) (IDs: {', '.join(map(str, low['farm_id']))}) do not match the statement."
    return truth, expl

def stmt_20(df: pd.DataFrame):
    """20. No farm that grows corn has a soil quality index below 70."""
    corn = df[df["crop_type"] == "corn"]
    if corn.empty:
        return True, "No corn farms present."
    truth = (corn["soil_quality_index"] >= 70).all()
    if truth:
        expl = f"All {len(corn)} corn farms have soil quality index >=70."
    else:
        viol = corn[corn["soil_quality_index"] < 70]
        expl = f"{len(viol)} corn farm(s) have soil quality index <70 (IDs: {', '.join(map(str, viol['farm_id']))})."
    return truth, expl

def main():
    df = pd.read_csv("/content/drive/MyDrive/PhD2020/Year6/Spring2026/RA2026/July_Final_Setup_Results/GPT-3-Tables/table_48.csv")

    # Convert numeric columns safely
    for col in ["acreage", "yield_tons", "irrigation_hours_week", "fertilizer_kg", "soil_quality_index"]:
        df[col] = pd.to_numeric(df[col], errors="coerce")

    # Convert organic to boolean
    df["organic_bool"] = df["organic"].astype(str).str.lower().isin(["true", "1", "yes", "y"])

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