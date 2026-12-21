# Some functions to simulate risk battles with standard rules

import random

# Single roll

def single_roll(
    attackers: int, defenders: int, print_log: bool = False
) -> tuple[list[int], list[int], int, int]:
    """Simulate one round of dice rolls in a Risk battle.

    Simulates a standard Risk attack and returns the sorted
    dice rolls and number of attackers and defenders lost.

    Args:
        attackers: Number of attacking dice to roll, from 1 through 3.
        defenders: Number of defending dice to roll, from 1 through 2.
        print_log: If ``True``, print the rolls and losses.

    Returns:
        A tuple of ``(attacker_roll, defender_roll, attacker_loss,
        defender_loss)``. Losses are non-positive integers representing
        the number of lost troops.

    Raises:
        ValueError: If ``attackers`` or ``defenders`` is not an integer
        or is outside its valid range.
    """

    # Validation
    if type(attackers) is not int or not (1 <= attackers <= 3):
        raise ValueError("attackers must be an integer between 1 and 3")
    if type(defenders) is not int or not (1 <= defenders <= 2):
        raise ValueError("defenders must be an integer between 1 and 2")

    # Roll and sort attacker and defender dice
    attacker_roll = sorted((random.randint(1, 6) for _ in range(attackers)), reverse=True)
    defender_roll = sorted((random.randint(1, 6) for _ in range(defenders)), reverse=True)

    # Default
    attacker_loss = 0
    defender_loss = 0

    # Go through dice pairs 
    # Determine how many troops are lost 
    for attacker_die, defender_die in zip(attacker_roll, defender_roll):
        if attacker_die <= defender_die:
            attacker_loss -= 1
        else:
            defender_loss -= 1

    if print_log:
        print(
            f"({','.join(map(str, attacker_roll))}) "
            f"({','.join(map(str, defender_roll))}) -> "
            f"({attacker_loss},{defender_loss})"
        )

    return attacker_roll, defender_roll, attacker_loss, defender_loss

# Territory attack

def territory_attack(
    attackers: int, defenders: int, print_log: bool = False
    ) -> tuple[int, int]:
    """Simulates one territory attacking another according to Risk rules.

    ``attackers`` is the number of troops in the attacking territory, and
    ``defenders`` the number of troops in the defending territory. The attacker
    attacks until the defender is eliminated or the attacker can no longer attack.
    (Note that in Risk rules, the attacker must always leave one troop behind,
    and so the attack ends if they are reduced to fewer than 2 troops.) Both
    attackers and defenders roll the maximum dice avaiable to them.
 
    Args:
        attackers: Attacking troops, at least 2.
        defenders: Defending troops, at least 1.
        print_log: If ``True``, print the initial troops and each roll.

    Returns:
        A tuple of ``(attackers_remaining, defenders_remaining)``. If
        ``defenders`` remaining is zero, the attacker has won and conquered
        the territory. If ``attackers_remaining`` is one, the attack has failed.

    Raises:
        ValueError: If the troop counts are invalid.
    """

    # Validation
    if type(attackers) is not int or (attackers < 2):
        raise ValueError("attackers must be an integer greater than or equal to 2")
    if type(defenders) is not int or (defenders < 1):
        raise ValueError("defenders must be an integer greater than or equal to 1")

    if print_log:
        print(f"Start: ({attackers},{defenders})")

    # Repeat single rolls until one of the attackers or defenders hits zero.
    # Note that attackers need at least two troops to attack because they
    # must leave one behind.
    while attackers > 1 and defenders > 0:

        # Attackers always attack with maximum available troops
        # Defenders attack with specified value (default 2)
        attacker_dice = min(attackers-1, 3)
        defender_dice = min(defenders, 2)
        
        # Run a single roll
        attacker_roll, defender_roll, attacker_loss, defender_loss = single_roll(
            attacker_dice, defender_dice
        )
        attackers += attacker_loss
        defenders += defender_loss
        if print_log:
            print(
                f"({','.join(map(str, attacker_roll))}) "
                f"({','.join(map(str, defender_roll))}) -> "
                f"({attackers},{defenders})"
            )

    # Return the left over troops. Ends when attacker only has one troop left
    # or defender has zero.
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