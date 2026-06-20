import pandas as pd

nav = pd.read_csv("data/raw/02_nav_history.csv")

print(nav.columns)
print(nav.head())

nav["date"] = pd.to_datetime(nav["date"])

nav["nav"] = pd.to_numeric(
    nav["nav"],
    errors="coerce"
)

nav = nav.sort_values(
    ["amfi_code","date"]
)

nav = nav.drop_duplicates()

nav["nav"] = (
    nav.groupby("amfi_code")["nav"]
       .ffill()
)

invalid_nav = nav[nav["nav"] <= 0]

print(
    "Invalid NAV Records:",
    len(invalid_nav)
)

nav.to_csv(
    "data/processed/nav_history_clean.csv",
    index=False
)

txn = pd.read_csv(
    "data/raw/08_investor_transactions.csv"
)

print(txn.columns)

txn["transaction_date"] = pd.to_datetime(
    txn["transaction_date"]
)

txn["transaction_type"] = (
    txn["transaction_type"]
      .str.strip()
      .str.upper()
)

mapping = {
    "SIP":"SIP",
    "LUMP SUM":"LUMPSUM",
    "LUMPSUM":"LUMPSUM",
    "REDEMPTION":"REDEMPTION"
}

txn["transaction_type"] = (
    txn["transaction_type"]
      .replace(mapping)
)
txn = txn[
    txn["amount_inr"] > 0
]

print(
    txn["kyc_status"].unique()
)

valid_kyc = [
    "FULL",
    "PARTIAL",
    "PENDING"
]

invalid_kyc = txn[
    ~txn["kyc_status"]
      .isin(valid_kyc)
]

print(len(invalid_kyc))

txn.to_csv(
    "data/processed/investor_transactions_clean.csv",
    index=False
)

perf = pd.read_csv(
    "data/raw/07_scheme_performance.csv"
)

return_cols = [
    "return_1yr_pct",
    "return_3yr_pct",
    "return_5yr_pct"
]

for col in return_cols:

    perf[col] = pd.to_numeric(
        perf[col],
        errors="coerce"
    )

    anomaly = perf[
    (perf["return_1yr_pct"] < -100)
]
    
    bad_expense = perf[
    (perf["expense_ratio_pct"] < 0.1)
    |
    (perf["expense_ratio_pct"] > 2.5)
]

print(
    bad_expense
)

perf.to_csv(
    "data/processed/scheme_performance_clean.csv",
    index=False
)