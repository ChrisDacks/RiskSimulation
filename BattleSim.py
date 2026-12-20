# Some functions to simulate risk battles with standard rules

import random

# Single battle

def risk_battle(attackers: int, defenders: int) -> tuple[int, int]:
    if not (1 <= attackers <= 3):
        raise ValueError("attackers must be between 1 and 3")
    if not (1 <= defenders <= 2):
        raise ValueError("defenders must be between 1 and 2")

    atk_rolls = sorted((random.randint(1, 6) for _ in range(attackers)), reverse=True)
    def_rolls = sorted((random.randint(1, 6) for _ in range(defenders)), reverse=True)

    atk_loss = 0
    def_loss = 0

    for atk, dfn in zip(atk_rolls, def_rolls):
        if atk <= dfn:
            atk_loss -= 1
        else:
            def_loss -= 1

    return (atk_loss, def_loss)

# Compound battle

def compound_risk_battle(
    attackers: int, defenders: int, defender_roll: int = 2
) -> tuple[int, int]:
    if attackers < 3:
        raise ValueError("attackers must be >= 3")
    if defenders < 1:
        raise ValueError("defenders must be >= 1")
    if defender_roll not in (1, 2):
        raise ValueError("defender_roll must be 1 or 2")

    while attackers > 0 and defenders > 0:
        atk_dice = min(attackers, 3)
        def_dice = min(defenders, defender_roll)

        atk_loss, def_loss = risk_battle(atk_dice, def_dice)
        attackers += atk_loss
        defenders += def_loss

    return (attackers, defenders)


def takeout_simulation(
    defenders: list[int], attackers: int
) -> tuple[list[tuple[int, int, int, int, int, int, int]], list[tuple[int, int]], int]:
    if not defenders or any(defender_count < 1 for defender_count in defenders):
        raise ValueError("defenders must be a non-empty list of integers >= 1")
    if attackers < 1:
        raise ValueError("attackers must be >= 1")

    remaining_defenders = defenders.copy()
    roll_log = []
    territory_log = []

    for territory_index, defenders_left in enumerate(remaining_defenders):
        if attackers == 0:
            break

        rounds = 0
        while attackers > 0 and defenders_left > 0:
            attacker_dice = min(attackers, 3)
            defender_dice = min(defenders_left, 2)
            attacker_loss, defender_loss = risk_battle(attacker_dice, defender_dice)

            attackers += attacker_loss
            defenders_left += defender_loss
            rounds += 1

            roll_log.append((
                territory_index,
                attacker_dice,
                defender_dice,
                attacker_loss,
                defender_loss,
                attackers,
                defenders_left,
            ))

        remaining_defenders[territory_index] = defenders_left

        if defenders_left == 0:
            attackers -= 1
            territory_log.append((rounds, attackers))
        else:
            territory_log.append((rounds, 0))

    plus_minus = attackers - sum(remaining_defenders)
    return roll_log, territory_log, plus_minus

# Monte Carlo takeout simulation function

def monte_carlo_takeout(
    defenders: list[int],
    attackers: int,
    simulations: int,
    seed: int,
) -> tuple[list[tuple[list, list, int]], list[dict], list[dict]]:
    random.seed(seed)

    total_territories = len(defenders)
    raw_simulations = []
    summary_rows = []
    plus_minus_values = []

    for simulation_number in range(1, simulations + 1):
        roll_log, territory_log, plus_minus = takeout_simulation(defenders, attackers)
        raw_simulations.append((roll_log, territory_log, plus_minus))

        all_enemies_defeated = plus_minus >= 0
        if all_enemies_defeated:
            territories_conquered = total_territories
        else:
            territories_conquered = len(territory_log) - 1

        summary_rows.append({
            "simulation_number": simulation_number,
            "total_territories": total_territories,
            "territories_conquered": territories_conquered,
            "all_defeated": "TRUE" if all_enemies_defeated else "FALSE",
            "plus_minus": plus_minus,
        })
        plus_minus_values.append(plus_minus)

    sorted_plus_minus = sorted(plus_minus_values)
    percentile_rows = []
    for percentile in range(0, 101, 5):
        index = min(int(round(percentile / 100 * (simulations - 1))), simulations - 1)
        percentile_rows.append({
            "percentile": percentile,
            "plus_minus": sorted_plus_minus[index],
        })

    return raw_simulations, summary_rows, percentile_rows