# Single dice roll

# Import the functions
import pandas as pd
from RiskSimulator import single_roll, territory_attack, takeout_simulation

# Set a seed
import random
random.seed(60)

# Run set of dice roll for every combination
single_roll(attackers=3, defenders=2, print_log=True)
single_roll(attackers=3, defenders=1, print_log=True)
single_roll(attackers=2, defenders=2, print_log=True)
single_roll(attackers=2, defenders=1, print_log=True)
single_roll(attackers=1, defenders=2, print_log=True)
single_roll(attackers=1, defenders=1, print_log=True)

# No log, just the results
roll_result = single_roll(3,2)
print(roll_result)

# Territory attacks
territory_attack(attackers=10, defenders=4, print_log = True)
territory_attack(attackers=5, defenders=20, print_log = True)

# Territory attack, result saved
attack_result = territory_attack(50,40)
print(attack_result)

# Takeout simulations
takeout_simulation(
    attackers=50,
    defender_territories=[10,1,1,5],
    print_log = True
)

# Failed takeout simultation
takeout_simulation(
    attackers=5,
    defender_territories=[1]*7,
    print_log = True
)

# Large attack with multiple trials
simulation_result = takeout_simulation(
    attackers=400,
    defender_territories=[100,100,100,100,100],
    simulations = 1000
)

# Save as a pandas dataframe for analysis
df = pd.DataFrame(
    simulation_result,
    columns=[
        "simulation",
        "territories_conquered",
        "territories_remaining",
        "attackers_remaining",
        "defenders_remaining",
        "plus_minus",
        "victory",
    ],
)

# Print first 10 results of 1000 trials
print(df.head(10).to_string(index=False))

#Calculate odds of victory and median plus minus
mc_odds = df["victory"].mean()
median_plus_minus = df["plus_minus"].median()
print(f"Likelihood of successful takeout: {mc_odds:.1%}")
print(f"Median plus/minus: {median_plus_minus:.2f}")

# Save as cvs for further analysis if desired
df.to_csv("example/simulation_results.csv", index=False)
