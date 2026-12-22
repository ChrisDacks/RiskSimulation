from pathlib import Path

import matplotlib.pyplot as plt
import pandas as pd
import seaborn as sns

simulation_results_df = pd.read_csv(
    Path(__file__).with_name("simulation_results.csv")
)

mc_odds = simulation_results_df["victory"].mean()
failure_odds = 1 - mc_odds
median_plus_minus = simulation_results_df["plus_minus"].median()

failure_annotation = f"Odds of failure: {failure_odds:.1%}"
success_annotation = f"Odds of success: {mc_odds:.1%}"
if median_plus_minus >= 0:
    success_annotation += f"\nMedian: {median_plus_minus:g}"
else:
    failure_annotation += f"\nMedian: {median_plus_minus:g}"

fig, ax = plt.subplots(figsize=(10, 6))
sns.histplot(
    data=simulation_results_df,
    x="plus_minus",
    bins=50,
    color="#4C78A8",
    edgecolor="white",
    ax=ax,
)
ax.axvline(0, color="#D62728", linewidth=1.5)
ax.axvline(
    median_plus_minus,
    color="black",
    linestyle="--",
    linewidth=1.5,
)
ax.set(
    title="Distribution of Takeout Results",
    xlabel=(
        "Plus/minus troops\n"
        "Positive = number of attackers left after successful takeout\n"
        "Negative = number of defenders left after failed takeout"
    ),
    ylabel="Number of simulations",
)
ax.text(
    0.02,
    0.98,
    failure_annotation,
    transform=ax.transAxes,
    ha="left",
    va="top",
    bbox={"facecolor": "white", "alpha": 0.8, "edgecolor": "none"},
)
ax.text(
    0.98,
    0.98,
    success_annotation,
    transform=ax.transAxes,
    ha="right",
    va="top",
    bbox={"facecolor": "white", "alpha": 0.8, "edgecolor": "none"},
)
fig.tight_layout()
fig.savefig(Path(__file__).with_name("plus_minus_distribution.png"), dpi=150)
plt.close(fig)
