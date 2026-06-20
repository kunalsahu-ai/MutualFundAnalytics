import pandas as pd
import numpy as np

import matplotlib.pyplot as plt
import seaborn as sns
import plotly.express as px
import plotly.graph_objects as go

plt.style.use("default")

pd.set_option("display.max_columns", None)

fund = pd.read_csv("data/processed/fund_master_clean.csv")

nav = pd.read_csv("data/processed/nav_history_clean.csv")

perf = pd.read_csv("data/processed/scheme_performance_clean.csv")

aum = pd.read_csv("data/processed/aum_clean.csv")

sip = pd.read_csv("data/processed/sip_clean.csv")

txn = pd.read_csv("data/processed/transactions_clean.csv")

folio = pd.read_csv("data/processed/folio_clean.csv")

cat = pd.read_csv("data/processed/category_inflows_clean.csv")

holdings = pd.read_csv("data/processed/holdings_clean.csv")

nav["date"] = pd.to_datetime(nav["date"])

aum["date"] = pd.to_datetime(aum["date"])

sip["month"] = pd.to_datetime(sip["month"])

txn["transaction_date"] = pd.to_datetime(
    txn["transaction_date"]
)

nav_plot = nav.merge(
    fund[["amfi_code","scheme_name"]],
    on="amfi_code"
)

fig = px.line(
    nav_plot,
    x="date",
    y="nav",
    color="scheme_name",
    title="Daily NAV Trend (2022-2026)"
)

fig.show()

fig.add_vrect(
    x0="2023-01-01",
    x1="2023-12-31",
    annotation_text="Bull Run",
    fillcolor="green",
    opacity=0.2
)

fig.show()

fig.add_vrect(
    x0="2024-04-01",
    x1="2024-09-30",
    annotation_text="Market Correction",
    fillcolor="red",
    opacity=0.2
)

fig.show()

aum["year"] = aum["date"].dt.year

plt.figure(figsize=(14,7))

sns.barplot(
    data=aum,
    x="year",
    y="aum_crore",
    hue="fund_house"
)

plt.title("AUM Growth by Fund House")
plt.show()

fig = px.line(
    sip,
    x="month",
    y="sip_inflow_crore",
    title="Monthly SIP Inflows"
)

fig.show()

peak = sip.loc[
    sip["sip_inflow_crore"].idxmax()
]

peak

fig.add_annotation(
    x=peak["month"],
    y=peak["sip_inflow_crore"],
    text="₹31,002 Cr"
)

fig.show()

heat = cat.pivot_table(
    values="net_inflow_crore",
    index="category",
    columns="month"
)

plt.figure(figsize=(16,8))

sns.heatmap(
    heat,
    cmap="YlGnBu"
)

plt.title("Category Inflows Heatmap")
plt.show()

txn["age_group"].value_counts().plot.pie(
    autopct="%1.1f%%"
)

plt.title("Investor Age Distribution")
plt.show()


plt.figure(figsize=(10,6))

sns.boxplot(
    data=txn,
    x="age_group",
    y="amount_inr"
)

plt.show()

sns.countplot(
    data=txn,
    x="gender"
)

plt.show()

state_amt = txn.groupby(
    "state"
)["amount_inr"].sum().sort_values()

state_amt.plot.barh(
    figsize=(10,8)
)

plt.show()

txn["city_tier"].value_counts().plot.pie(
    autopct="%1.1f%%"
)

plt.title("T30 vs B30 Cities")
plt.show()

print(folio.columns.tolist())

plt.figure(figsize=(12,6))

plt.plot(
    folio["month"],
    folio["total_folios_crore"]
)

plt.title("Folio Growth")
plt.show()


top10 = (
    perf.sort_values(
        "aum_crore",
        ascending=False
    )
    .head(10)
)["amfi_code"]

corr_df = nav[
    nav["amfi_code"].isin(top10)
]

pivot = corr_df.pivot(
    index="date",
    columns="amfi_code",
    values="nav"
)

returns = pivot.pct_change()

corr = returns.corr()


plt.figure(figsize=(10,8))

sns.heatmap(
    corr,
    annot=True
)

plt.show()


sector = holdings.groupby(
    "sector"
)["weight_pct"].sum()


fig = px.pie(
    names=sector.index,
    values=sector.values,
    hole=0.5
)

fig.show()

from pathlib import Path

Path("reports/charts").mkdir(
    parents=True,
    exist_ok=True
)

plt.savefig(
    "reports/charts/chart_1.png",
    bbox_inches="tight"
)

plt.savefig(
    "reports/charts/chart_1.png",
    bbox_inches="tight"
)

import kaleido


import sys
print(sys.executable)


import sys

# !{sys.executable} -m pip install --upgrade pip
# !{sys.executable} -m pip install --upgrade kaleido


from pathlib import Path

Path("reports/charts").mkdir(
    parents=True,
    exist_ok=True
)

fig.write_image(
    "reports/charts/chart_2.png"
)

fig.write_image(
    "reports/charts/chart_2.png"
)








