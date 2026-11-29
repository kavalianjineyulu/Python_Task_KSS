"""
IGN Game Reviews - Q2 Analytics Project
Pandas + NumPy + Matplotlib
Run:  python ign_analysis.py   (ign.csv in same folder)
Graphs are saved in the ./graphs folder.
"""
import os
import numpy as np
import pandas as pd
import matplotlib
matplotlib.use("Agg")           # remove this line if you want plt.show() windows
import matplotlib.pyplot as plt

os.makedirs("graphs", exist_ok=True)

# ---------------------------------------------------------------
# SCENARIO 1: Data Loading & Preprocessing
# ---------------------------------------------------------------
df = pd.read_csv("ign.csv")

print("=== First 5 rows ===")
print(df.head())
print("\n=== Last 5 rows ===")
print(df.tail())
print("\nShape:", df.shape)

# Remove the unnecessary index column
df = df.drop(columns=["Unnamed: 0"])

print("\n=== Missing values (score, genre, platform) ===")
print(df[["score", "genre", "platform"]].isnull().sum())

# Fill missing values
df["score"] = df["score"].fillna(df["score"].mean())
df["genre"] = df["genre"].fillna(df["genre"].mode()[0])

# Correct data types
df["score"] = df["score"].astype(float)
for col in ["release_year", "release_month", "release_day"]:
    df[col] = df[col].astype(int)

print("\n=== Data types after cleaning ===")
print(df.dtypes)
print("\nMissing after cleaning:\n", df[["score", "genre", "platform"]].isnull().sum())

# ---------------------------------------------------------------
# SCENARIO 2: Line Graph (Score Trend)
# ---------------------------------------------------------------
yearly_avg = df.groupby("release_year")["score"].mean()
years = yearly_avg.index.to_numpy()
avg_scores = yearly_avg.to_numpy()

plt.figure(figsize=(10, 5))
plt.plot(years, avg_scores, marker="o", color="tab:blue")
plt.title("Average Game Score Over Years")
plt.xlabel("Release Year")
plt.ylabel("Average Score")
plt.grid(True, alpha=0.3)
plt.tight_layout()
plt.savefig("graphs/avg_score_trend.png", dpi=150)
plt.close()

# ---------------------------------------------------------------
# SCENARIO 3: Filtering + Bar Chart (Top Platforms, score > 7)
# ---------------------------------------------------------------
high = df[df["score"] > 7]
platform_counts = high["platform"].value_counts().head(10)
plat_labels = platform_counts.index.to_numpy()
plat_values = platform_counts.to_numpy()

plt.figure(figsize=(10, 6))
plt.bar(plat_labels, plat_values, color="tab:green")
plt.title("Top 10 Platforms by Number of High-Rated Games (score > 7)")
plt.xlabel("Platform")
plt.ylabel("Count of Games")
plt.xticks(rotation=45, ha="right")
plt.tight_layout()
plt.savefig("graphs/top_platforms_bar.png", dpi=150)
plt.close()

# ---------------------------------------------------------------
# SCENARIO 4: Aggregation + Pie Chart (Top 5 genres)
# ---------------------------------------------------------------
genre_counts = df["genre"].value_counts().head(5)
g_labels = genre_counts.index.to_numpy()
g_values = genre_counts.to_numpy()

plt.figure(figsize=(8, 8))
plt.pie(g_values, labels=g_labels, autopct="%1.1f%%", startangle=90)
plt.title("Top 5 Genres Distribution")
plt.tight_layout()
plt.savefig("graphs/genre_distribution.png", dpi=150)
plt.close()

# ---------------------------------------------------------------
# SCENARIO 5: Advanced Analysis
# ---------------------------------------------------------------
# Part 1: Feature engineering
def categorize(s):
    if s >= 9:
        return "Excellent"
    elif s >= 7:
        return "Good"
    return "Average"

df["score_category"] = df["score"].apply(categorize)
df["editors_choice"] = df["editors_choice"].map({"Y": 1, "N": 0})

# Part 2: NumPy yearly growth
growth = np.diff(avg_scores)
growth_years = years[1:]
print("\n=== Yearly score growth (np.diff) ===")
for y, g in zip(growth_years, growth):
    print(f"{y}: {g:+.3f}")

# Part 3a: Line graph (with growth highlighted)
plt.figure(figsize=(10, 5))
plt.plot(years, avg_scores, marker="o", color="tab:purple", label="Average score")
best_growth_year = growth_years[np.argmax(growth)]
plt.axvline(best_growth_year, color="red", linestyle="--", alpha=0.6,
            label=f"Biggest jump ({best_growth_year})")
plt.title("Average Score per Release Year")
plt.xlabel("Release Year")
plt.ylabel("Average Score")
plt.legend()
plt.grid(True, alpha=0.3)
plt.tight_layout()
plt.savefig("graphs/score_trend.png", dpi=150)
plt.close()

# Part 3b: Stacked bar chart
cat_year = (df.groupby(["release_year", "score_category"]).size()
              .unstack(fill_value=0)
              .reindex(columns=["Average", "Good", "Excellent"], fill_value=0))
cat_year.plot(kind="bar", stacked=True, figsize=(12, 6),
              color=["tab:orange", "tab:blue", "tab:green"])
plt.title("Score Category Count per Release Year")
plt.xlabel("Release Year")
plt.ylabel("Number of Games")
plt.legend(title="Score Category")
plt.xticks(rotation=45)
plt.tight_layout()
plt.savefig("graphs/score_category_stacked.png", dpi=150)
plt.close()

# Part 3c: Histogram
plt.figure(figsize=(9, 5))
plt.hist(df["score"].to_numpy(), bins=20, color="tab:cyan", edgecolor="black")
plt.title("Distribution of Review Scores")
plt.xlabel("Score")
plt.ylabel("Frequency")
plt.tight_layout()
plt.savefig("graphs/score_distribution.png", dpi=150)
plt.close()

# Part 5: Insights
print("\n=========== INSIGHTS ===========")
top_years = yearly_avg.sort_values(ascending=False).head(3)
print("Years with highest average scores:")
print(top_years.round(3).to_string())

excellent_share = (df.groupby("release_year")["score_category"]
                     .apply(lambda s: (s == "Excellent").mean() * 100))
first, last = excellent_share.index[0], excellent_share.index[-1]
print(f"\n% Excellent games: {first}: {excellent_share.iloc[0]:.1f}%  ->  "
      f"{last}: {excellent_share.iloc[-1]:.1f}%")
slope = np.polyfit(excellent_share.index.to_numpy(), excellent_share.to_numpy(), 1)[0]
print("Trend of high scores over time:",
      "increasing" if slope > 0 else "decreasing", f"(slope {slope:+.3f} %/year)")

corr = df["editors_choice"].corr(df["score"])
print(f"\nCorrelation editors_choice vs score: {corr:.3f}")
print("Avg score editors_choice=1:", round(df[df.editors_choice == 1]["score"].mean(), 2),
      "| =0:", round(df[df.editors_choice == 0]["score"].mean(), 2))
print("\nAll graphs saved in ./graphs")
