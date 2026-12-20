from BattleSim import compound_risk_battle, risk_battle, takeout_simulation
import csv

# Single attack tests

print("1v1:", [risk_battle(1, 1) for _ in range(10)])
print("1v2:", [risk_battle(1, 2) for _ in range(10)])
print("2v1:", [risk_battle(2, 1) for _ in range(10)])
print("2v2:", [risk_battle(2, 2) for _ in range(10)])
print("3v1:", [risk_battle(3, 1) for _ in range(10)])
print("3v2:", [risk_battle(3, 2) for _ in range(10)])

print("(50, 50) 3v2:", compound_risk_battle(50, 50, 2))
print("(50, 50) 3v1:", compound_risk_battle(50, 50, 1))
print("(100, 100) 3v2:", compound_risk_battle(100, 100, 2))
print("(100, 100) 3v1:", compound_risk_battle(100, 100, 1))
print("(50, 100) 3v2:", compound_risk_battle(50, 100, 2))
print("(50, 100) 3v1:", compound_risk_battle(50, 100, 1))
print("(100, 50) 3v2:", compound_risk_battle(100, 50, 2))
print("(100, 50) 3v1:", compound_risk_battle(100, 50, 1))

# MC Simulation

def mc_summary(def_roll: int, runs: int = 1000) -> None:
    # Net remaining armies: > 0 means attacker won, < 0 means defender won
    net = sorted(
        atk - dfn
        for atk, dfn in (compound_risk_battle(100, 100, def_roll) for _ in range(runs))
    )
    print(f"\nMC (100, 100) 3v{def_roll}, n={runs} (positive = attacker left, negative = defender left):")
    print(f"  median (50th): {net[runs // 2]}")
    for p in range(0, 101, 5):
        idx = min(int(round(p / 100 * (runs - 1))), runs - 1)
        print(f"  p{p:02d}: {net[idx]}")


mc_summary(1)
mc_summary(2)


# Takeout simulation

def save_territory_log(path: str, territory_log: list[tuple[int, int]]) -> None:
    with open(path, "w", newline="") as file:
        writer = csv.writer(file)
        writer.writerow(["territory_index", "rounds_to_conquer", "attackers_remaining"])
        for territory_index, (rounds, attackers_remaining) in enumerate(territory_log):
            writer.writerow([territory_index, rounds, attackers_remaining])


attackers = 100

roll_log_1, territory_log_1, plus_minus_1 = takeout_simulation([1] * 50 + [50], attackers)
roll_log_2, territory_log_2, plus_minus_2 = takeout_simulation([50] + [1] * 50, attackers)
roll_log_3, territory_log_3, plus_minus_3 = takeout_simulation([100], attackers)

save_territory_log("test_1_territories.csv", territory_log_1)
save_territory_log("test_2_territories.csv", territory_log_2)
save_territory_log("test_3_territories.csv", territory_log_3)