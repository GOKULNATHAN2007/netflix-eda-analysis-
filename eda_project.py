"""
Netflix-themed Exploratory Data Analysis (EDA)
Beginner-friendly project for Tirunex Task 3.

IMPORTANT:
This is a synthetic teaching dataset, not official Netflix data.
The audience_score and engagement_index columns are simulated examples.
Do not present the results as facts about Netflix's real catalogue or viewers.
"""

from pathlib import Path
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

ROOT = Path(__file__).resolve().parent
DATA_PATH = ROOT / "data" / "netflix_sample_dataset.csv"
OUTPUT_DIR = ROOT / "outputs"
FIGURE_DIR = OUTPUT_DIR / "figures"
OUTPUT_DIR.mkdir(exist_ok=True)
FIGURE_DIR.mkdir(exist_ok=True)

def main():
    # 1. Load data
    df = pd.read_csv(DATA_PATH)
    print("\\n--- ORIGINAL DATA ---")
    print(df.head())
    print("Shape:", df.shape)

    # 2. Inspect and clean data
    print("\\n--- DATA INFORMATION ---")
    print(df.info())
    print("\\nMissing values before cleaning:\\n", df.isnull().sum())
    print("Duplicate rows before cleaning:", df.duplicated().sum())

    df = df.drop_duplicates().copy()
    for column in ["genre", "country", "rating"]:
        df[column] = df[column].fillna("Unknown")

    # Runtime is relevant to movies; seasons are relevant to TV shows.
    # Missing values in the other content type are expected, not errors.
    df["release_year"] = pd.to_numeric(df["release_year"], errors="coerce")
    df["year_added"] = pd.to_numeric(df["year_added"], errors="coerce")

    print("\\nMissing values after cleaning:\\n", df.isnull().sum())
    df.to_csv(OUTPUT_DIR / "cleaned_dataset.csv", index=False)

    # 3. Statistical summaries
    numeric_summary = df.select_dtypes(include="number").describe().T
    numeric_summary.to_csv(OUTPUT_DIR / "statistical_summary.csv")
    print("\\n--- STATISTICAL SUMMARY ---\\n", numeric_summary)

    # 4. Frequency summaries
    df["type"].value_counts().rename_axis("type").reset_index(name="count").to_csv(
        OUTPUT_DIR / "content_type_counts.csv", index=False)
    df["genre"].value_counts().rename_axis("genre").reset_index(name="count").to_csv(
        OUTPUT_DIR / "genre_counts.csv", index=False)
    df["country"].value_counts().rename_axis("country").reset_index(name="count").to_csv(
        OUTPUT_DIR / "country_counts.csv", index=False)
    df["rating"].value_counts().rename_axis("rating").reset_index(name="count").to_csv(
        OUTPUT_DIR / "rating_counts.csv", index=False)

    # 5. Correlation analysis (numeric variables only)
    corr_cols = ["release_year", "year_added", "audience_score", "engagement_index"]
    corr = df[corr_cols].corr(numeric_only=True)
    corr.to_csv(OUTPUT_DIR / "correlation_matrix.csv")

    # 6. Visualizations
    plt.rcParams.update({"axes.grid": True, "grid.alpha": 0.25})

    plt.figure(figsize=(8, 5))
    df["type"].value_counts().plot(kind="bar")
    plt.title("Number of Movies and TV Shows")
    plt.xlabel("Content type"); plt.ylabel("Number of titles")
    plt.xticks(rotation=0); plt.tight_layout()
    plt.savefig(FIGURE_DIR / "01_content_type.png", dpi=150); plt.close()

    plt.figure(figsize=(10, 5))
    df["genre"].value_counts().plot(kind="bar")
    plt.title("Titles by Genre"); plt.xlabel("Genre"); plt.ylabel("Number of titles")
    plt.xticks(rotation=35, ha="right"); plt.tight_layout()
    plt.savefig(FIGURE_DIR / "02_genre_distribution.png", dpi=150); plt.close()

    plt.figure(figsize=(10, 5))
    df["country"].value_counts().head(10).plot(kind="bar")
    plt.title("Top Countries in Sample Dataset"); plt.xlabel("Country"); plt.ylabel("Number of titles")
    plt.xticks(rotation=35, ha="right"); plt.tight_layout()
    plt.savefig(FIGURE_DIR / "03_country_distribution.png", dpi=150); plt.close()

    plt.figure(figsize=(9, 5))
    df["release_year"].dropna().astype(int).plot(kind="hist", bins=18, edgecolor="black")
    plt.title("Distribution of Release Years"); plt.xlabel("Release year"); plt.ylabel("Frequency")
    plt.tight_layout(); plt.savefig(FIGURE_DIR / "04_release_years.png", dpi=150); plt.close()

    plt.figure(figsize=(9, 5))
    df["rating"].value_counts().plot(kind="bar")
    plt.title("Content Rating Distribution"); plt.xlabel("Rating"); plt.ylabel("Number of titles")
    plt.xticks(rotation=30, ha="right"); plt.tight_layout()
    plt.savefig(FIGURE_DIR / "05_ratings.png", dpi=150); plt.close()

    movies = df.loc[df["type"] == "Movie", "runtime_minutes"].dropna()
    plt.figure(figsize=(8, 5))
    plt.hist(movies, bins=18, edgecolor="black")
    plt.title("Movie Runtime Distribution"); plt.xlabel("Runtime (minutes)"); plt.ylabel("Number of movies")
    plt.tight_layout(); plt.savefig(FIGURE_DIR / "06_movie_runtime.png", dpi=150); plt.close()

    shows = df.loc[df["type"] == "TV Show", "seasons"].dropna()
    plt.figure(figsize=(8, 5))
    shows.astype(int).value_counts().sort_index().plot(kind="bar")
    plt.title("Number of Seasons in TV Shows"); plt.xlabel("Seasons"); plt.ylabel("Number of shows")
    plt.xticks(rotation=0); plt.tight_layout()
    plt.savefig(FIGURE_DIR / "07_tv_seasons.png", dpi=150); plt.close()

    plt.figure(figsize=(8, 6))
    plt.imshow(corr, cmap="coolwarm", vmin=-1, vmax=1)
    plt.colorbar(label="Correlation")
    plt.xticks(range(len(corr.columns)), corr.columns, rotation=35, ha="right")
    plt.yticks(range(len(corr.index)), corr.index)
    for i in range(len(corr.index)):
        for j in range(len(corr.columns)):
            plt.text(j, i, f"{corr.iloc[i, j]:.2f}", ha="center", va="center")
    plt.title("Correlation Heatmap")
    plt.tight_layout(); plt.savefig(FIGURE_DIR / "08_correlation_heatmap.png", dpi=150); plt.close()

    plt.figure(figsize=(9, 5))
    groups = [df.loc[df["type"] == t, "audience_score"].values for t in ["Movie", "TV Show"]]
    plt.boxplot(groups, labels=["Movie", "TV Show"])
    plt.title("Simulated Audience Score by Content Type")
    plt.xlabel("Content type"); plt.ylabel("Simulated audience score")
    plt.tight_layout(); plt.savefig(FIGURE_DIR / "09_score_by_type.png", dpi=150); plt.close()

    # 7. Group analysis
    genre_analysis = df.groupby("genre", dropna=False).agg(
        title_count=("show_id", "count"),
        average_audience_score=("audience_score", "mean"),
        average_engagement_index=("engagement_index", "mean")
    ).sort_values("title_count", ascending=False)
    genre_analysis.to_csv(OUTPUT_DIR / "genre_analysis.csv")

    country_analysis = df.groupby("country").size().sort_values(ascending=False).rename("title_count")
    country_analysis.to_csv(OUTPUT_DIR / "country_analysis.csv")

    # 8. Text report with actual results from this sample
    type_counts = df["type"].value_counts()
    top_genre = df["genre"].value_counts().idxmax()
    top_country = df["country"].value_counts().idxmax()
    avg_score = df["audience_score"].mean()
    avg_engagement = df["engagement_index"].mean()
    score_corr = corr.loc["audience_score", "engagement_index"]
    report = f"""NETFLIX-THEMED EDA: AUTOMATED FINDINGS
======================================
Dataset rows after duplicate removal: {len(df)}
Movies: {type_counts.get('Movie', 0)}
TV Shows: {type_counts.get('TV Show', 0)}
Most common genre in sample: {top_genre}
Most common country in sample: {top_country}
Average simulated audience score: {avg_score:.2f}
Average simulated engagement index: {avg_engagement:.2f}
Correlation between simulated audience score and engagement index: {score_corr:.2f}

Interpretation:
- The content-type count shows the mix of movies and TV shows in this sample.
- Genre and country counts identify the most represented categories in this sample.
- The correlation coefficient describes a linear association between two simulated numeric fields.
- Correlation does not prove causation.
- These findings describe only this synthetic teaching dataset, not actual Netflix content or audience behaviour.
"""
    (OUTPUT_DIR / "eda_findings.txt").write_text(report, encoding="utf-8")
    print("\\n" + report)
    print("EDA completed. Check the outputs folder.")

if __name__ == "__main__":
    main()
