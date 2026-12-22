# Risk Simulation Example

This walkthrough runs dice rolls, territory attacks, and repeated takeout
simulations. Add your explanations and paste the corresponding results into the
spaces below.

## Imports and random seed

Import the simulation functions and pandas, then set a seed for repeatable
random results.

```python
import pandas as pd
from RiskSimulator import single_roll, territory_attack, takeout_simulation

import random
random.seed(60)
```

## Single dice rolls

Run a dice roll for each attacker and defender combination, then print one
result without the detailed log.

```python
single_roll(attackers=3, defenders=2, print_log=True)
single_roll(attackers=3, defenders=1, print_log=True)
single_roll(attackers=2, defenders=2, print_log=True)
single_roll(attackers=2, defenders=1, print_log=True)
single_roll(attackers=1, defenders=2, print_log=True)
single_roll(attackers=1, defenders=1, print_log=True)

roll_result = single_roll(3,2)
print(roll_result)
```

**Results**

> Paste the dice-roll output here.

## Territory attacks

Compare an attack against a smaller defending force with an attack against a
larger one.

```python
territory_attack(attackers=10, defenders=4, print_log = True)
territory_attack(attackers=5, defenders=20, print_log = True)
```

**Results**

> Paste the territory-attack output here.

Save and print a territory-attack result separately.

```python
attack_result = territory_attack(50,40)
print(attack_result)
```

**Result**

> Paste the result here.

## Takeout attempts

Run a takeout attempt with a strong attacking force.

```python
takeout_simulation(
    attackers=50,
    defender_territories=[10,1,1,5],
    print_log = True
)
```

**Results**

> Paste the output here.

Run another attempt with fewer attackers to see a failed takeout.

```python
takeout_simulation(
    attackers=5,
    defender_territories=[1]*7,
    print_log = True
)
```

**Results**

> Paste the output here.

## Monte Carlo simulation

Run 1,000 takeout simulations and organize their results in a DataFrame.

```python
simulation_result = takeout_simulation(
    attackers=400,
    defender_territories=[100,100,100,100,100],
    simulations = 1000
)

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
```

Print the first 10 results, then calculate the success odds and median
plus/minus.

```python
print(df.head(10).to_string(index=False))

mc_odds = df["victory"].mean()
median_plus_minus = df["plus_minus"].median()
print(f"Likelihood of successful takeout: {mc_odds:.1%}")
print(f"Median plus/minus: {median_plus_minus:.2f}")
```

**Results**

> Paste the first 10 rows and summary output here.

Save the simulation results to a CSV file for further analysis.

```python
df.to_csv("example/simulation_results.csv", index=False)
```

## Distribution of plus/minus results

The plot below shows the distribution of the simulation results.

![Distribution of takeout results](./plus_minus_distribution.png)
