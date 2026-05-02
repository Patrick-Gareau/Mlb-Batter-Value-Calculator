import matplotlib.pyplot as plt
import pandas as pd
import os

# Ensure that an output directory exists to hold visualizations, if not, create one
os.makedirs("output", exist_ok=True)

# These figures give a simple visualization of my model, and allow me to practice with matplotlib

def plot_top_undervalued(df):
    df = df.sort_values("value_score", ascending=True)
    labels = [f"{row['name']} ({int(row['year'])})" for _, row in df.iterrows()]
    scores = df["value_score"].tolist()

    fig, ax = plt.subplots(figsize=(12, 7))
    fig.patch.set_facecolor("#f8f9fa")  # light gray background
    ax.set_facecolor("#f8f9fa")

    bars = ax.barh(labels, scores, color="#2ecc71", edgecolor="white", height=0.6)

    # add value labels on each bar
    for i, score in enumerate(scores):
        ax.text(score + 0.001, i, f"{score:.3f}", va="center", fontsize=9, color="#2c3e50")

    ax.set_title("Top 10 Most Undervalued MLB Players (1985-2016)",
                 fontsize=14, fontweight="bold", pad=15, color="#2c3e50")
    ax.set_xlabel("Value Score", fontsize=11, color="#2c3e50")
    ax.set_ylabel("Player (Season)", fontsize=11, color="#2c3e50")
    ax.grid(axis="x", alpha=0.3, linestyle="--")
    ax.spines["top"].set_visible(False)    # remove top border
    ax.spines["right"].set_visible(False)  # remove right border

    plt.tight_layout()
    plt.savefig("output/top_undervalued.png", dpi=150, bbox_inches="tight")
    plt.close()

def plot_top_overpaid(df): # Nearly identiacal to top_underpaid
    
    df = df.sort_values("value_score", ascending=True)
    labels = [f"{row['name']} ({int(row['year'])})" for _, row in df.iterrows()]
    scores = df["value_score"].tolist()

    fig, ax = plt.subplots(figsize=(12, 7))
    fig.patch.set_facecolor("#f8f9fa")
    ax.set_facecolor("#f8f9fa")

    ax.barh(labels, scores, color="#e74c3c", edgecolor="white", height=0.6)

    # add value labels on each bar
    for i, score in enumerate(scores):
        ax.text(score + 0.0005, i, f"{score:.3f}", va="center", fontsize=9, color="#2c3e50")

    ax.set_title("Top 10 Most Overpaid MLB Players (1985-2016)",
                 fontsize=14, fontweight="bold", pad=15, color="#2c3e50")
    ax.set_xlabel("Value Score", fontsize=11, color="#2c3e50")
    ax.set_ylabel("Player (Season)", fontsize=11, color="#2c3e50")
    ax.grid(axis="x", alpha=0.3, linestyle="--")
    ax.spines["top"].set_visible(False)
    ax.spines["right"].set_visible(False)

    plt.tight_layout()
    plt.savefig("output/top_overpaid.png", dpi=150, bbox_inches="tight")
    plt.close()


def plot_salary_vs_value(df):

    """
    Heatmap of average value score by salary bracket and decade.
    """
    fig, ax = plt.subplots(figsize=(12, 7))
    fig.patch.set_facecolor("#f8f9fa")

    # create salary brackets and decades
    bins = [0, 1000000, 5000000, 10000000, 15000000, 40000000]
    salary_labels = ["<$1M", "$1M-$5M", "$5M-$10M", "$10M-$15M", "$15M+"]
    df["salary_bracket"] = pd.cut(df["salary"], bins=bins, labels=salary_labels)
    df["decade"] = (df["year"] // 10 * 10).astype(int).astype(str) + "s"

    # pivot table — rows = salary bracket, columns = decade, values = avg value score
    pivot = df.pivot_table(
        values="value_score",
        index="salary_bracket",
        columns="decade",
        aggfunc="mean",
        observed=True
    )

    # draw heatmap
    im = ax.imshow(pivot.values, cmap="RdYlGn", aspect="auto") # cmap="RdYlGn" means color map = red yellow green

    # set axis labels
    ax.set_xticks(range(len(pivot.columns)))
    ax.set_xticklabels(pivot.columns, fontsize=11)
    ax.set_yticks(range(len(pivot.index)))
    ax.set_yticklabels(pivot.index, fontsize=11)

    # add value annotations
    for i in range(len(pivot.index)):
        for j in range(len(pivot.columns)):
            val = pivot.values[i][j]
            if not pd.isna(val):
                ax.text(j, i, f"{val:.3f}", ha="center", va="center",
                        fontsize=10, color="black", fontweight="bold")

    plt.colorbar(im, ax=ax, label="Avg Value Score")
    ax.set_title("Average Value Score by Salary Bracket & Decade",
                 fontsize=14, fontweight="bold", pad=15, color="#2c3e50")
    ax.set_xlabel("Decade", fontsize=11)
    ax.set_ylabel("Salary Bracket", fontsize=11)

    plt.tight_layout()
    plt.savefig("output/salary_vs_value.png", dpi=150, bbox_inches="tight")
    plt.close()


def plot_player_career(df, player_name):

    df = df.sort_values("year")
    years = df["year"].tolist()
    ops = df["ops"].tolist()
    value_scores = df["value_score"].tolist()

    fig, ax = plt.subplots(figsize=(12, 7))
    fig.patch.set_facecolor("#f8f9fa")
    ax.set_facecolor("#f8f9fa")

    # plot OPS
    ax.plot(years, ops, color="#5391e2", linewidth=2.5,
            marker="o", markersize=6, label="OPS")
    ax.set_ylabel("OPS", fontsize=11, color="#5391e2")
    ax.tick_params(axis="y", labelcolor="#5391e2")

    # create second y-axis for value score
    ax2 = ax.twinx()
    ax2.plot(years, value_scores, color="#2ecc71", linewidth=2.5,
             marker="o", markersize=6, label="Value Score")
    ax2.set_ylabel("Value Score", fontsize=11, color="#2ecc71")
    ax2.tick_params(axis="y", labelcolor="#2ecc71")

    # combine legends from both axes
    lines1, labels1 = ax.get_legend_handles_labels()
    lines2, labels2 = ax2.get_legend_handles_labels()
    ax.legend(lines1 + lines2, labels1 + labels2, loc="upper right")

    ax.set_title(f"{player_name} — Career OPS & Value Score",
                 fontsize=14, fontweight="bold", pad=15, color="#2c3e50")
    ax.set_xlabel("Year", fontsize=11, color="#2c3e50")
    ax.grid(alpha=0.3, linestyle="--")
    ax.spines["top"].set_visible(False)

    plt.tight_layout()
    plt.savefig(f"output/career_{player_name.replace(' ', '_')}.png",
                dpi=150, bbox_inches="tight")
    plt.close()

if __name__ == "__main__":
    import sys
    sys.path.append("src")
    from loader import load_data
    from metrics import run_all_metrics
    from ranking import get_top_undervalued, get_top_overpaid, build_player_lookup, lookup_player

    df = load_data()
    df = run_all_metrics(df)

    plot_top_undervalued(get_top_undervalued(df))
    plot_top_overpaid(get_top_overpaid(df))
    plot_salary_vs_value(df)
    
    # test player career chart
    lookup = build_player_lookup(df)
    player_df = lookup_player(lookup, "Mike Piazza")
    if player_df is not None:
        plot_player_career(player_df, "Mike Piazza")
        print("Career chart saved!")
    else:
        print("Player not found")
