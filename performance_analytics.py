import pandas as pd
import numpy as np

import matplotlib.pyplot as plt
import seaborn as sns

from scipy.stats import linregress
from pathlib import Path

# =====================================
# Create Output Folder
# =====================================

Path("outputs").mkdir(
    parents=True,
    exist_ok=True
)

# =====================================
# Load Data
# =====================================

nav = pd.read_csv(
    "data/processed/nav_history_clean.csv"
)

perf = pd.read_csv(
    "data/processed/scheme_performance_clean.csv"
)

benchmark = pd.read_csv(
    "data/processed/benchmark_clean.csv"
)

fund = pd.read_csv(
    "data/processed/fund_master_clean.csv"
)

# =====================================
# Date Conversion
# =====================================

nav["date"] = pd.to_datetime(
    nav["date"]
)

benchmark["date"] = pd.to_datetime(
    benchmark["date"]
)

# =====================================
# Daily Returns
# =====================================

nav = nav.sort_values(
    ["amfi_code", "date"]
)

nav["daily_return"] = (
    nav.groupby("amfi_code")["nav"]
       .pct_change()
)

print(
    nav["daily_return"].describe()
)

# =====================================
# Return Distribution Chart
# =====================================

plt.figure(figsize=(10,6))

sns.histplot(
    nav["daily_return"].dropna(),
    bins=100,
    kde=True
)

plt.title(
    "Daily Return Distribution"
)

plt.savefig(
    "outputs/daily_return_distribution.png",
    bbox_inches="tight"
)

plt.show()

# =====================================
# CAGR
# =====================================

def calculate_cagr(df):

    start_nav = df.iloc[0]["nav"]
    end_nav = df.iloc[-1]["nav"]

    years = (
        (
            df.iloc[-1]["date"]
            -
            df.iloc[0]["date"]
        ).days
    ) / 365.25

    if years <= 0:
        return np.nan

    return (
        (end_nav / start_nav)
        ** (1 / years)
    ) - 1

cagr_df = (
    nav.groupby("amfi_code")
       .apply(calculate_cagr)
       .reset_index()
)

cagr_df.columns = [
    "amfi_code",
    "cagr"
]

# =====================================
# Sharpe Ratio
# =====================================

RF = 0.065

def sharpe_ratio(x):

    mean_return = (
        x.mean() * 252
    )

    vol = (
        x.std() * np.sqrt(252)
    )

    if vol == 0:
        return np.nan

    return (
        mean_return - RF
    ) / vol

sharpe = (
    nav.groupby("amfi_code")
       ["daily_return"]
       .apply(sharpe_ratio)
       .reset_index()
)

sharpe.columns = [
    "amfi_code",
    "sharpe_ratio"
]

# =====================================
# Sortino Ratio
# =====================================

def sortino_ratio(x):

    downside = x[x < 0]

    downside_std = (
        downside.std()
        * np.sqrt(252)
    )

    if downside_std == 0:
        return np.nan

    annual_return = (
        x.mean() * 252
    )

    return (
        annual_return - RF
    ) / downside_std

sortino = (
    nav.groupby("amfi_code")
       ["daily_return"]
       .apply(sortino_ratio)
       .reset_index()
)

sortino.columns = [
    "amfi_code",
    "sortino_ratio"
]

# =====================================
# Benchmark Returns
# =====================================

benchmark = benchmark.sort_values(
    "date"
)

benchmark["benchmark_return"] = (
    benchmark["close_value"]
    .pct_change()
)

# =====================================
# Alpha Beta
# =====================================

alpha_beta = []

for code in nav["amfi_code"].unique():

    temp = nav[
        nav["amfi_code"] == code
    ]

    merged = pd.merge(
        temp,
        benchmark[
            ["date",
             "benchmark_return"]
        ],
        on="date"
    )

    merged = merged.dropna()

    if len(merged) < 2:
        continue

    slope, intercept, r, p, se = (
        linregress(
            merged["benchmark_return"],
            merged["daily_return"]
        )
    )

    alpha_beta.append([
        code,
        intercept * 252,
        slope
    ])

alpha_beta = pd.DataFrame(
    alpha_beta,
    columns=[
        "amfi_code",
        "alpha",
        "beta"
    ]
)

alpha_beta.to_csv(
    "outputs/alpha_beta.csv",
    index=False
)

# =====================================
# Maximum Drawdown
# =====================================

def max_drawdown(df):

    running_max = (
        df["nav"].cummax()
    )

    drawdown = (
        df["nav"]
        /
        running_max
    ) - 1

    return drawdown.min()

mdd = (
    nav.groupby("amfi_code")
       .apply(max_drawdown)
       .reset_index()
)

mdd.columns = [
    "amfi_code",
    "max_drawdown"
]

# =====================================
# Expense Ratio
# =====================================

expense = perf[
    [
        "amfi_code",
        "expense_ratio_pct"
    ]
]

# =====================================
# Scorecard
# =====================================

scorecard = (
    cagr_df
    .merge(sharpe)
    .merge(sortino)
    .merge(alpha_beta)
    .merge(mdd)
    .merge(expense)
)

scorecard["return_rank"] = (
    scorecard["cagr"]
    .rank(pct=True)
)

scorecard["sharpe_rank"] = (
    scorecard["sharpe_ratio"]
    .rank(pct=True)
)

scorecard["alpha_rank"] = (
    scorecard["alpha"]
    .rank(pct=True)
)

scorecard["expense_rank"] = (
    -scorecard["expense_ratio_pct"]
).rank(pct=True)

scorecard["dd_rank"] = (
    -scorecard["max_drawdown"]
).rank(pct=True)

scorecard["fund_score"] = (

    scorecard["return_rank"] * 30 +

    scorecard["sharpe_rank"] * 25 +

    scorecard["alpha_rank"] * 20 +

    scorecard["expense_rank"] * 15 +

    scorecard["dd_rank"] * 10

)

scorecard = scorecard.sort_values(
    "fund_score",
    ascending=False
)

scorecard.to_csv(
    "outputs/fund_scorecard.csv",
    index=False
)

# =====================================
# Top 5 Funds
# =====================================

top5 = scorecard.head(5)

plt.figure(
    figsize=(14,8)
)

for code in top5["amfi_code"]:

    temp = nav[
        nav["amfi_code"] == code
    ]

    plt.plot(
        temp["date"],
        temp["nav"],
        label=str(code)
    )

plt.plot(
    benchmark["date"],
    benchmark["close_value"],
    linewidth=3,
    label="Benchmark"
)

plt.legend()

plt.title(
    "Top 5 Funds vs Benchmark"
)

plt.savefig(
    "outputs/benchmark_comparison.png",
    bbox_inches="tight"
)

plt.show()

# =====================================
# Final Output
# =====================================

print("="*50)
print("PERFORMANCE ANALYTICS COMPLETED")
print("="*50)

print(
    "Fund Scorecard Saved"
)

print(
    "Alpha Beta Saved"
)

print(
    "Benchmark Chart Saved"
)