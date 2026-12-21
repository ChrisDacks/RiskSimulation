import csv
from RiskSimulator import monte_carlo_takeout

# Joe's chances

raw_simulations, summary_rows, percentile_rows = monte_carlo_takeout(
    defenders=[5]+[1]*74,
    attackers=106,
    simulations=1000,
    seed=42,
)



# raw_simulations, summary_rows, percentile_rows = monte_carlo_takeout(
#     defenders=[143]+[1]*31+[746]+[89]+[6]+[3]+[3]+[2]+[2]+[142],
#     attackers=910,
#     simulations=1000,
#     seed=42,
# )


with open("takeout_mc_results.csv", "w", newline="") as file:
    writer = csv.DictWriter(
        file,
        fieldnames=[
            "simulation_number",
            "total_territories",
            "territories_conquered",
            "all_defeated",
            "plus_minus",
        ],
    )
    writer.writeheader()
    writer.writerows(summary_rows)

with open("takeout_mc_percentiles.csv", "w", newline="") as file:
    writer = csv.DictWriter(file, fieldnames=["percentile", "plus_minus"])
    writer.writeheader()
    writer.writerows(percentile_rows)