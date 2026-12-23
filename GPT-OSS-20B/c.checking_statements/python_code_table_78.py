import pandas as pd

def print_result(statement_no: int, description: str, truth: bool, explanation: str):
    status = "TRUE" if truth else "FALSE"
    print(f"\nStatement {statement_no}: {status}")
    print(f"  - {description}")
    print(f"  - Explanation: {explanation}")

def stmt_1(df: pd.DataFrame):
    """1. All wheat farms have soil quality index values that are at least 72.9."""
    wheat = df[df["crop_type"] == "wheat"]
    if wheat.empty:
        return True, "No wheat farms present; vacuously true."
    condition = wheat["soil_quality_index"] >= 72.9
    truth = condition.all()
    if truth:
        expl = f"All {len(wheat)} wheat farms have soil quality index >= 72.9."
    else:
        viol = wheat[~condition]
        expl = f"{len(viol)} wheat farms violate the rule (indices: {', '.join(map(str, viol['soil_quality_index'].tolist()))})."
    return truth, expl

def stmt_2(df: pd.DataFrame):
    """2. There exists at least one soybean farm with irrigation hours per week greater than 18."""
    soybean = df[df["crop_type"] == "soybean"]
    exists = (soybean["irrigation_hours_week"] > 18).any()
    if exists:
        viol = soybean[soybean["irrigation_hours_week"] > 18]
        expl = f"Found {len(viol)} soybean farm(s) with irrigation > 18 hours/week."
    else:
        expl = "No soybean farm has irrigation > 18 hours/week."
    return exists, expl

def stmt_3(df: pd.DataFrame):
    """3. Most farms apply more than 600 kg of fertilizer."""
    total = len(df)
    if total == 0:
        return True, "No farms present; vacuously true."
    count = (df["fertilizer_kg"] > 600).sum()
    proportion = count / total
    truth = proportion > 0.5
    if truth:
        expl = f"{count} out of {total} farms ({proportion:.2%}) use >600 kg fertilizer."
    else:
        expl = f"Only {count} out of {total} farms ({proportion:.2%}) use >600 kg fertilizer."
    return truth, expl

def stmt_4(df: pd.DataFrame):
    """4. No rice farm has irrigation hours per week less than 16.5."""
    rice = df[df["crop_type"] == "rice"]
    if rice.empty:
        return True, "No rice farms present; vacuously true."
    condition = rice["irrigation_hours_week"] >= 16.5
    truth = condition.all()
    if truth:
        expl = f"All {len(rice)} rice farms have irrigation >= 16.5 hours/week."
    else:
        viol = rice[~condition]
        expl = f"{len(viol)} rice farm(s) have irrigation < 16.5 hours/week."
    return truth, expl

def stmt_5(df: pd.DataFrame):
    """5. All organic farms grow crops other than rice."""
    organic = df[df["organic"] == True]
    if organic.empty:
        return True, "No organic farms present; vacuously true."
    condition = organic["crop_type"] != "rice"
    truth = condition.all()
    if truth:
        expl = f"All {len(organic)} organic farms grow crops other than rice."
    else:
        viol = organic[~condition]
        expl = f"{len(viol)} organic farm(s) grow rice."
    return truth, expl

def stmt_6(df: pd.DataFrame):
    """6. There exists at least one corn farm with yield less than 300 tons."""
    corn = df[df["crop_type"] == "corn"]
    exists = (corn["yield_tons"] < 300).any()
    if exists:
        viol = corn[corn["yield_tons"] < 300]
        expl = f"Found {len(viol)} corn farm(s) with yield < 300 tons."
    else:
        expl = "No corn farm has yield < 300 tons."
    return exists, expl

def stmt_7(df: pd.DataFrame):
    """7. The average yield of wheat farms is higher than the average yield of soybean farms."""
    wheat = df[df["crop_type"] == "wheat"]
    soybean = df[df["crop_type"] == "soybean"]
    if wheat.empty or soybean.empty:
        return True, "Insufficient data; vacuously true."
    avg_wheat = wheat["yield_tons"].mean()
    avg_soybean = soybean["yield_tons"].mean()
    truth = avg_wheat > avg_soybean
    if truth:
        expl = f"Avg yield wheat ({avg_wheat:.2f}) > avg yield soybean ({avg_soybean:.2f})."
    else:
        expl = f"Avg yield wheat ({avg_wheat:.2f}) <= avg yield soybean ({avg_soybean:.2f})."
    return truth, expl

def stmt_8(df: pd.DataFrame):
    """8. The farm with the largest acreage is a corn farm."""
    if df.empty:
        return True, "No farms present; vacuously true."
    max_row = df.loc[df["acreage"].idxmax()]
    truth = max_row["crop_type"] == "corn"
    if truth:
        expl = f"Farm with largest acreage ({max_row['acreage']}) is a corn farm."
    else:
        expl = f"Farm with largest acreage ({max_row['acreage']}) is a {max_row['crop_type']} farm."
    return truth, expl

def stmt_9(df: pd.DataFrame):
    """9. No farm has irrigation hours per week greater than 19 and fertilizer less than 600 kg."""
    condition = (df["irrigation_hours_week"] > 19) & (df["fertilizer_kg"] < 600)
    truth = not condition.any()
    if truth:
        expl = "No farm satisfies both irrigation > 19 and fertilizer < 600 kg."
    else:
        viol = df[condition]
        expl = f"{len(viol)} farm(s) have irrigation > 19 and fertilizer < 600 kg."
    return truth, expl

def stmt_10(df: pd.DataFrame):
    """10. The average irrigation hours per week for rice farms is higher than for corn farms."""
    rice = df[df["crop_type"] == "rice"]
    corn = df[df["crop_type"] == "corn"]
    if rice.empty or corn.empty:
        return True, "Insufficient data; vacuously true."
    avg_rice = rice["irrigation_hours_week"].mean()
    avg_corn = corn["irrigation_hours_week"].mean()
    truth = avg_rice > avg_corn
    if truth:
        expl = f"Avg irrigation rice ({avg_rice:.2f}) > avg irrigation corn ({avg_corn:.2f})."
    else:
        expl = f"Avg irrigation rice ({avg_rice:.2f}) <= avg irrigation corn ({avg_corn:.2f})."
    return truth, expl

def stmt_11(df: pd.DataFrame):
    """11. There exists at least one soybean farm with soil quality index below 70."""
    soybean = df[df["crop_type"] == "soybean"]
    exists = (soybean["soil_quality_index"] < 70).any()
    if exists:
        viol = soybean[soybean["soil_quality_index"] < 70]
        expl = f"Found {len(viol)} soybean farm(s) with soil quality index < 70."
    else:
        expl = "No soybean farm has soil quality index < 70."
    return exists, expl

def stmt_12(df: pd.DataFrame):
    """12. There exists at least one farm with yield greater than 400 tons that is not organic."""
    condition = (df["yield_tons"] > 400) & (df["organic"] == False)
    exists = condition.any()
    if exists:
        viol = df[condition]
        expl = f"Found {len(viol)} farm(s) with yield > 400 tons and not organic."
    else:
        expl = "No farm has yield > 400 tons and is not organic."
    return exists, expl

def stmt_13(df: pd.DataFrame):
    """13. The average fertilizer usage of soybean farms is higher than that of corn farms."""
    soybean = df[df["crop_type"] == "soybean"]
    corn = df[df["crop_type"] == "corn"]
    if soybean.empty or corn.empty:
        return True, "Insufficient data; vacuously true."
    avg_soybean = soybean["fertilizer_kg"].mean()
    avg_corn = corn["fertilizer_kg"].mean()
    truth = avg_soybean > avg_corn
    if truth:
        expl = f"Avg fertilizer soybean ({avg_soybean:.2f}) > avg fertilizer corn ({avg_corn:.2f})."
    else:
        expl = f"Avg fertilizer soybean ({avg_soybean:.2f}) <= avg fertilizer corn ({avg_corn:.2f})."
    return truth, expl

def stmt_14(df: pd.DataFrame):
    """14. The farm with the lowest soil quality index is a soybean farm."""
    if df.empty:
        return True, "No farms present; vacuously true."
    min_row = df.loc[df["soil_quality_index"].idxmin()]
    truth = min_row["crop_type"] == "soybean"
    if truth:
        expl = f"Farm with lowest soil quality index ({min_row['soil_quality_index']}) is a soybean farm."
    else:
        expl = f"Farm with lowest soil quality index ({min_row['soil_quality_index']}) is a {min_row['crop_type']} farm."
    return truth, expl

def stmt_15(df: pd.DataFrame):
    """15. No wheat farm uses less than 600 kg of fertilizer."""
    wheat = df[df["crop_type"] == "wheat"]
    if wheat.empty:
        return True, "No wheat farms present; vacuously true."
    condition = wheat["fertilizer_kg"] >= 600
    truth = condition.all()
    if truth:
        expl = f"All {len(wheat)} wheat farms use >= 600 kg fertilizer."
    else:
        viol = wheat[~condition]
        expl = f"{len(viol)} wheat farm(s) use < 600 kg fertilizer."
    return truth, expl

def stmt_16(df: pd.DataFrame):
    """16. The average acreage of wheat farms is less than the average acreage of corn farms."""
    wheat = df[df["crop_type"] == "wheat"]
    corn = df[df["crop_type"] == "corn"]
    if wheat.empty or corn.empty:
        return True, "Insufficient data; vacuously true."
    avg_wheat = wheat["acreage"].mean()
    avg_corn = corn["acreage"].mean()
    truth = avg_wheat < avg_corn
    if truth:
        expl = f"Avg acreage wheat ({avg_wheat:.2f}) < avg acreage corn ({avg_corn:.2f})."
    else:
        expl = f"Avg acreage wheat ({avg_wheat:.2f}) >= avg acreage corn ({avg_corn:.2f})."
    return truth, expl

def stmt_17(df: pd.DataFrame):
    """17. There exists at least one farm with soil quality index above 80."""
    exists = (df["soil_quality_index"] > 80).any()
    if exists:
        viol = df[df["soil_quality_index"] > 80]
        expl = f"Found {len(viol)} farm(s) with soil quality index > 80."
    else:
        expl = "No farm has soil quality index > 80."
    return exists, expl

def stmt_18(df: pd.DataFrame):
    """18. All farms with irrigation hours per week greater than 17 have fertilizer greater than 600 kg."""
    condition = df["irrigation_hours_week"] > 17
    if not condition.any():
        return True, "No farms with irrigation > 17; vacuously true."
    sub = df[condition]
    truth = (sub["fertilizer_kg"] > 600).all()
    if truth:
        expl = f"All {len(sub)} farms with irrigation > 17 hours/week have fertilizer > 600 kg."
    else:
        viol = sub[sub["fertilizer_kg"] <= 600]
        expl = f"{len(viol)} farm(s) with irrigation > 17 hours/week have fertilizer <= 600 kg."
    return truth, expl

def stmt_19(df: pd.DataFrame):
    """19. No farm has both yield less than 250 tons and soil quality index above 80."""
    condition = (df["yield_tons"] < 250) & (df["soil_quality_index"] > 80)
    truth = not condition.any()
    if truth:
        expl = "No farm satisfies both yield < 250 tons and soil quality index > 80."
    else:
        viol = df[condition]
        expl = f"{len(viol)} farm(s) have yield < 250 tons and soil quality index > 80."
    return truth, expl

def stmt_20(df: pd.DataFrame):
    """20. The farm with the lowest irrigation hours per week is a wheat farm."""
    if df.empty:
        return True, "No farms present; vacuously true."
    min_row = df.loc[df["irrigation_hours_week"].idxmin()]
    truth = min_row["crop_type"] == "wheat"
    if truth:
        expl = f"Farm with lowest irrigation hours/week ({min_row['irrigation_hours_week']}) is a wheat farm."
    else:
        expl = f"Farm with lowest irrigation hours/week ({min_row['irrigation_hours_week']}) is a {min_row['crop_type']} farm."
    return truth, expl

def main():
    df = pd.read_csv("/content/drive/MyDrive/PhD2020/Year6/Spring2026/RA2026/July_Final_Setup_Results/GPT-3-Tables/table_78.csv")

    # Convert numeric columns safely
    for col in df.columns:
        if col not in ["crop_type", "organic"]:
            df[col] = pd.to_numeric(df[col], errors="coerce")

    # Convert organic to boolean if needed
    if df["organic"].dtype == object:
        df["organic"] = df["organic"].str.lower().map({"true": True, "false": False})
    df["organic"] = df["organic"].astype(bool)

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