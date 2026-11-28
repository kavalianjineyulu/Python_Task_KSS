"""Railway Gauges Analysis - Scenarios 1 to 5"""

import pandas as pd
import numpy as np
import os
import matplotlib.pyplot as plt
# Step 1: Get current folder path
BASE_DIR = os.path.dirname(os.path.abspath(__file__))

# Step 2: Correct Excel file name
FILE = os.path.join(BASE_DIR, "railway_gauges_1.csv.xlsx")

# Step 3: Check file
print("File path:", FILE)
print("File exists:", os.path.exists(FILE))

# Step 4: Read Excel file
df = pd.read_excel(FILE)

# Step 5: Display first 5 rows
print("\nFirst 5 Rows:")
print(df.head())

# Step 6: Dataset information
print("\nDataset Information:")
df.info()

# ---------------- Scenario 1: Loading & Cleaning ----------------
print("=== SCENARIO 1 ===")
df = pd.read_excel(FILE) if FILE.endswith("xlsx") else pd.read_csv(FILE)
print(df.head(), "\n")
print("Columns:", list(df.columns), "\n")
print("Missing values:\n", df.isnull().sum(), "\n")
df = df.fillna(0)
GAUGES = ["Broad Gauge", "Metre Gauge", "Narrow Gauge"]
for c in GAUGES + ["Total"]:
    df[c] = pd.to_numeric(df[c], errors="coerce").fillna(0)
print(df.dtypes, "\n")
plt.figure(figsize=(12, 6))

plt.plot(df["Year"], df["Total"], marker="o",
         label="Total Railway Track")

plt.title("Total Railway Track Growth")
plt.xlabel("Year")
plt.ylabel("Track Length")
plt.xticks(rotation=90)
plt.legend()
plt.tight_layout()

plt.savefig(os.path.join(BASE_DIR, "graphs", "scenario1.png"))
plt.show()

# Numeric start year from '1964-65' -> 1964
df["Start_Year"] = df["Year"].astype(str).str[:4].astype(int)

# ---------------- Scenario 2: Line graph ----------------
print("=== SCENARIO 2 ===")
s2 = df[["Year", "Total"]]
plt.figure(figsize=(12, 5))
plt.plot(s2["Year"], s2["Total"], marker="o", color="navy")
plt.title("Total Railway Track Over the Years")
plt.xlabel("Year")
plt.ylabel("Total Track")
plt.xticks(s2["Year"][::4], rotation=45)
plt.grid(alpha=.3)
plt.tight_layout()
plt.savefig("graphs/scenario2_total_line.png", dpi=150)
plt.close()
slope = np.polyfit(df["Start_Year"], df["Total"], 1)[0]
print(f"Total went {df['Total'].iloc[0]} -> {df['Total'].iloc[-1]}; slope = {slope:.1f}/yr")
print("Trend:", "INCREASING" if df['Total'].iloc[-1] > df['Total'].iloc[0] else "DECREASING", "\n")

# ---------------- Scenario 3: Grouped bar (after 2000) ----------------
print("=== SCENARIO 3 ===")
# SCENARIO 3

import numpy as np
import matplotlib.pyplot as plt

# Select recent 10 years
recent = df.tail(10)

# Gauge columns
GAUGES = ["Broad Gauge", "Metre Gauge", "Narrow Gauge"]

# Define colors
COLORS = {
    "Broad Gauge": "blue",
    "Metre Gauge": "orange",
    "Narrow Gauge": "green"
}

x = np.arange(len(recent))
w = 0.25

plt.figure(figsize=(14, 6))

for i, g in enumerate(GAUGES):
    plt.bar(
        x + (i - 1) * w,
        recent[g],
        w,
        label=g,
        color=COLORS[g]
    )

plt.xlabel("Year")
plt.ylabel("Track Length")
plt.title("Railway Gauge Comparison - Recent 10 Years")

plt.xticks(x, recent["Year"], rotation=45)
plt.legend()
plt.tight_layout()

plt.savefig(os.path.join(BASE_DIR, "graphs", "scenario3.png"))
plt.show()
# ---------------- Scenario 4: Pie chart ----------------
print("=== SCENARIO 4 ===")
totals = df[GAUGES].sum()
print(totals, "\n")
plt.figure(figsize=(7, 7))
plt.pie(totals, labels=totals.index, autopct="%1.1f%%", startangle=90,
        colors=[COLORS[g] for g in totals.index])
plt.title("Contribution of Each Gauge (All Years)")
plt.tight_layout()
plt.savefig("graphs/scenario4_pie.png", dpi=150)
plt.close()
print("Largest contributor:", totals.idxmax(), f"({totals.max()/totals.sum()*100:.1f}%)\n")

# ---------------- Scenario 5: Advanced ----------------
print("=== SCENARIO 5 ===")
for g in GAUGES:
    df[f"% {g}"] = df[g] / df["Total"] * 100

growth = np.diff(df["Total"].values)
df["Yearly_Growth"] = np.concatenate([[np.nan], growth])
top = df.nlargest(3, "Yearly_Growth")[["Year", "Yearly_Growth"]]
print("Top 3 growth years:\n", top, "\n")
# SCENARIO 5 - Top 3 Growth Years Graph

top3 = df.nlargest(3, "Yearly_Growth")

plt.figure(figsize=(10, 5))

plt.bar(top3["Year"], top3["Yearly_Growth"])

plt.title("Top 3 Railway Growth Years")
plt.xlabel("Year")
plt.ylabel("Yearly Growth")

plt.tight_layout()

plt.savefig(os.path.join(BASE_DIR, "graphs", "scenario5.png"))
plt.show()
