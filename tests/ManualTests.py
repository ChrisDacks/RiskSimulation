# A set of manual tests to inspect the logs and verify the behavior of the RiskSimulator functions.

from RiskSimulator import single_roll, territory_attack, takeout_simulation

# Set a seed
import random
random.seed(60)

# Header helper
def print_test_header(title: str) -> None:
    print(f"\n{'=' * 60}\n{title}\n{'=' * 60}")

#################################################
# Single roll tests                             #
#################################################
print_test_header("single_roll tests")

print_test_header("3v2")
for _ in range(5): single_roll(attackers=3, defenders=2, print_log=True)
print_test_header("3v1")
for _ in range(5): single_roll(attackers=3, defenders=1, print_log=True)
print_test_header("2v2")
for _ in range(5): single_roll(attackers=2, defenders=2, print_log=True)
print_test_header("2v1")
for _ in range(5): single_roll(attackers=2, defenders=1, print_log=True)
print_test_header("1v2")
for _ in range(5): single_roll(attackers=1, defenders=2, print_log=True)
print_test_header("1v1")
for _ in range(5): single_roll(attackers=1, defenders=1, print_log=True)

#################################################
# Territory attack tests                        #
#################################################
print_test_header("territory_attack tests")

print_test_header("20v10")
result_1 = territory_attack(attackers=20, defenders=10, print_log=True)
print(f"\nResult: {result_1}")

print_test_header("20v20")
result_2 = territory_attack(attackers=20, defenders=20, print_log=True)
print(f"\nResult: {result_2}")

print_test_header("10v20")
result_3 = territory_attack(attackers=10, defenders=20, print_log=True)
print(f"\nResult: {result_3}")



#################################################
# Takeout simulation tests                      #
#################################################
print_test_header("takeout_simulation tests")

print_test_header("Test 1")
result_1 = takeout_simulation(attackers=50, defender_territories=[10, 1, 1, 1], print_log=True)
print(f"\nResult: {result_1}")

print_test_header("Test 2")
result_2 = takeout_simulation(attackers=10, defender_territories=[1] * 10, print_log=True)
print(f"\nResult: {result_2}")

print_test_header("Test 3")
result_3 = takeout_simulation(attackers=50, defender_territories=[50], simulations=2, print_log=True)
print(f"\nResult: {result_3}")



