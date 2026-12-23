import pandas as pd

def print_result(statement_no: int, description: str, truth: bool, explanation: str):
    status = "TRUE" if truth else "FALSE"
    print(f"\nStatement {statement_no}: {status}")
    print(f"  - {description}")
    print(f"  - Explanation: {explanation}")

def stmt_1(df: pd.DataFrame):
    """1. All rural households have at most five members."""
    rural = df[df["region"] == "rural"]
    condition = rural["household_size"] <= 5
    truth = condition.all()
    if truth:
        expl = f"All {len(rural)} rural households have ≤5 members."
    else:
        viol = rural[~condition]
        expl = f"{len(viol)} rural households exceed 5 members (sizes: {viol['household_size'].tolist()})."
    return truth, expl

def stmt_2(df: pd.DataFrame):
    """2. No urban household has a rent greater than 2.8 k."""
    urban = df[df["region"] == "urban"]
    condition = urban["rent_k"] <= 2.8
    truth = condition.all()
    if truth:
        expl = f"All {len(urban)} urban households have rent ≤2.8 k."
    else:
        viol = urban[~condition]
        expl = f"{len(viol)} urban households have rent >2.8 k (rents: {viol['rent_k'].tolist()})."
    return truth, expl

def stmt_3(df: pd.DataFrame):
    """3. Most households have a monthly income of at least 5 k."""
    total = len(df)
    meet = (df["monthly_income_k"] >= 5).sum()
    truth = meet > total / 2
    expl = f"{meet}/{total} households ({meet/total:.1%}) have income ≥5 k."
    return truth, expl

def stmt_4(df: pd.DataFrame):
    """4. All households with cable internet have a utility cost less than 210 k."""
    cable = df[df["internet_type"] == "cable"]
    condition = cable["utility_cost"] < 210
    truth = condition.all()
    if truth:
        expl = f"All {len(cable)} cable‑internet households have utility cost <210 k."
    else:
        viol = cable[~condition]
        expl = f"{len(viol)} cable‑internet households have utility cost ≥210 k (costs: {viol['utility_cost'].tolist()})."
    return truth, expl

def stmt_5(df: pd.DataFrame):
    """5. There exists at least one suburban household with exactly four members and two vehicles."""
    cond = (df["region"] == "suburban") & (df["household_size"] == 4) & (df["vehicle_count"] == 2)
    truth = cond.any()
    expl = "Found such a household." if truth else "No suburban household matches size 4 and 2 vehicles."
    return truth, expl

def stmt_6(df: pd.DataFrame):
    """6. If a household’s rent is 0.7 k, then it is rural and uses DSL internet."""
    rent07 = df[df["rent_k"] == 0.7]
    if rent07.empty:
        truth = True
        expl = "No household has rent exactly 0.7 k, so the implication holds vacuously."
    else:
        cond_region = rent07["region"] == "rural"
        cond_inet = rent07["internet_type"] == "DSL"
        truth = cond_region.all() and cond_inet.all()
        if truth:
            expl = f"All {len(rent07)} households with rent 0.7 k are rural and use DSL."
        else:
            viol = rent07[~(cond_region & cond_inet)]
            expl = f"{len(viol)} households with rent 0.7 k violate the rule (region/internet: {list(zip(viol['region'], viol['internet_type']))})."
    return truth, expl

def stmt_7(df: pd.DataFrame):
    """7. No household with a utility cost below 100 k has any vehicles."""
    low_util = df[df["utility_cost"] < 100]
    condition = low_util["vehicle_count"] == 0
    truth = condition.all()
    if truth:
        expl = f"All {len(low_util)} households with utility cost <100 k have zero vehicles."
    else:
        viol = low_util[~condition]
        expl = f"{len(viol)} households have utility <100 k but own {viol['vehicle_count'].tolist()} vehicles."
    return truth, expl

def stmt_8(df: pd.DataFrame):
    """8. All households with three vehicles are located in either urban or rural regions."""
    three_veh = df[df["vehicle_count"] == 3]
    condition = three_veh["region"].isin(["urban", "rural"])
    truth = condition.all()
    if truth:
        expl = f"All {len(three_veh)} three‑vehicle households are in urban or rural regions."
    else:
        viol = three_veh[~condition]
        expl = f"{len(viol)} three‑vehicle households are in other regions ({viol['region'].tolist()})."
    return truth, expl

def stmt_9(df: pd.DataFrame):
    """9. The highest utility cost (203.5 k) belongs to an urban household that uses cable internet."""
    max_cost = df["utility_cost"].max()
    truth = max_cost == 203.5
    if not truth:
        expl = f"The maximum utility cost is {max_cost}, not 203.5 k."
        return False, expl
    row = df[df["utility_cost"] == max_cost].iloc[0]
    cond_region = row["region"] == "urban"
    cond_inet = row["internet_type"] == "cable"
    truth = cond_region and cond_inet
    if truth:
        expl = "The household with utility cost 203.5 k is urban and uses cable internet."
    else:
        expl = f"The household with utility cost 203.5 k is region={row['region']}, internet={row['internet_type']}."
    return truth, expl

def stmt_10(df: pd.DataFrame):
    """10. All households with a monthly income of 9.7 k have at least two vehicles."""
    inc = df[df["monthly_income_k"] == 9.7]
    if inc.empty:
        truth = True
        expl = "No household has income exactly 9.7 k; implication holds vacuously."
    else:
        condition = inc["vehicle_count"] >= 2
        truth = condition.all()
        if truth:
            expl = f"All {len(inc)} households with income 9.7 k have ≥2 vehicles."
        else:
            viol = inc[~condition]
            expl = f"{len(viol)} such households have fewer than 2 vehicles (counts: {viol['vehicle_count'].tolist()})."
    return truth, expl

def stmt_11(df: pd.DataFrame):
    """11. There exists at least one rural household with three vehicles."""
    cond = (df["region"] == "rural") & (df["vehicle_count"] == 3)
    truth = cond.any()
    expl = "Found such a household." if truth else "No rural household has three vehicles."
    return truth, expl

def stmt_12(df: pd.DataFrame):
    """12. If a household uses satellite internet, then its rent is at least 2.1 k."""
    sat = df[df["internet_type"] == "satellite"]
    if sat.empty:
        truth = True
        expl = "No household uses satellite internet; implication holds vacuously."
    else:
        condition = sat["rent_k"] >= 2.1
        truth = condition.all()
        if truth:
            expl = f"All {len(sat)} satellite‑internet households have rent ≥2.1 k."
        else:
            viol = sat[~condition]
            expl = f"{len(viol)} satellite households have rent <2.1 k (rents: {viol['rent_k'].tolist()})."
    return truth, expl

def stmt_13(df: pd.DataFrame):
    """13. No household with fiber internet has a rent below 1.0 k."""
    fiber = df[df["internet_type"] == "fiber"]
    condition = fiber["rent_k"] >= 1.0
    truth = condition.all()
    if truth:
        expl = f"All {len(fiber)} fiber‑internet households have rent ≥1.0 k."
    else:
        viol = fiber[~condition]
        expl = f"{len(viol)} fiber households have rent <1.0 k (rents: {viol['rent_k'].tolist()})."
    return truth, expl

def stmt_14(df: pd.DataFrame):
    """14. All households with a size of five have a monthly income above 5 k."""
    size5 = df[df["household_size"] == 5]
    condition = size5["monthly_income_k"] > 5
    truth = condition.all()
    if truth:
        expl = f"All {len(size5)} size‑5 households have income >5 k."
    else:
        viol = size5[~condition]
        expl = f"{len(viol)} size‑5 households have income ≤5 k (incomes: {viol['monthly_income_k'].tolist()})."
    return truth, expl

def stmt_15(df: pd.DataFrame):
    """15. Most households with zero vehicles have a utility cost below 150 k."""
    zero_veh = df[df["vehicle_count"] == 0]
    total = len(zero_veh)
    if total == 0:
        truth = True
        expl = "No households have zero vehicles; statement considered vacuously true."
    else:
        meet = (zero_veh["utility_cost"] < 150).sum()
        truth = meet > total / 2
        expl = f"{meet}/{total} ({meet/total:.1%}) zero‑vehicle households have utility <150 k."
    return truth, expl

def stmt_16(df: pd.DataFrame):
    """16. Every urban household has internet type fiber, cable, or DSL (none have satellite)."""
    urban = df[df["region"] == "urban"]
    allowed = {"fiber", "cable", "DSL"}
    condition = urban["internet_type"].isin(allowed)
    truth = condition.all()
    if truth:
        expl = f"All {len(urban)} urban households use allowed internet types."
    else:
        viol = urban[~condition]
        expl = f"{len(viol)} urban households use disallowed types ({viol['internet_type'].tolist()})."
    return truth, expl

def stmt_17(df: pd.DataFrame):
    """17. There exists at least one suburban household with a rent of exactly 2.1 k."""
    cond = (df["region"] == "suburban") & (df["rent_k"] == 2.1)
    truth = cond.any()
    expl = "Found such a household." if truth else "No suburban household has rent exactly 2.1 k."
    return truth, expl

def stmt_18(df: pd.DataFrame):
    """18. If a household’s utility cost exceeds 190 k, then the household is not rural."""
    high_util = df[df["utility_cost"] > 190]
    if high_util.empty:
        truth = True
        expl = "No household exceeds 190 k utility cost; implication holds vacuously."
    else:
        condition = high_util["region"] != "rural"
        truth = condition.all()
        if truth:
            expl = f"All {len(high_util)} high‑utility households are non‑rural."
        else:
            viol = high_util[~condition]
            expl = f"{len(viol)} high‑utility households are rural (ids: {viol['household_id'].tolist()})."
    return truth, expl

def stmt_19(df: pd.DataFrame):
    """19. All households with a rent less than 1.0 k are either rural or urban."""
    low_rent = df[df["rent_k"] < 1.0]
    condition = low_rent["region"].isin(["rural", "urban"])
    truth = condition.all()
    if truth:
        expl = f"All {len(low_rent)} low‑rent households are rural or urban."
    else:
        viol = low_rent[~condition]
        expl = f"{len(viol)} low‑rent households are in other regions ({viol['region'].tolist()})."
    return truth, expl

def main():
    df = pd.read_csv("./GPT-3-Tables/table_84.csv")
    # Convert numeric columns safely
    numeric_cols = ["household_size", "monthly_income_k", "rent_k", "utility_cost", "vehicle_count"]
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
    ]
    for num, func in checks:
        truth, explanation = func(df)
        print_result(num, func.__doc__.strip(), truth, explanation)

if __name__ == "__main__":
    main()