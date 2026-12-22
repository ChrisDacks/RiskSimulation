# Some functions to simulate Risk gameplay with standard rules

import random

##################################
# Single roll                    #
##################################

def single_roll(
    attackers: int,
    defenders: int,
    validate: bool = True,
    print_log: bool = False
) -> tuple[list[int], list[int], int, int]:
    """Simulate one round of dice rolls in a Risk battle.

    Simulates a standard Risk attack and returns the sorted
    dice rolls and number of attackers and defenders lost.

    Args:
        attackers: Number of attacking dice to roll, from 1 through 3. Required.
        defenders: Number of defending dice to roll, from 1 through 2. Required.
        validate: If ``True``, validate the input values. Optional, defaults to ``True``.
        print_log: If ``True``, print the rolls and losses. Optional, defaults to ``False``.

    Returns:
        A tuple of ``(attacker_roll, defender_roll, attacker_loss,
        defender_loss)``. Losses are non-positive integers representing
        the number of lost troops.

    Raises:
        ValueError: If ``attackers`` or ``defenders`` is not an integer
        or is outside its valid range.
    """

    # Validation
    if validate:
        if type(attackers) is not int or not (1 <= attackers <= 3):
            raise ValueError("attackers must be an integer between 1 and 3")
        if type(defenders) is not int or not (1 <= defenders <= 2):
            raise ValueError("defenders must be an integer between 1 and 2")

    # Roll and sort attacker and defender dice
    attacker_roll = sorted((random.randint(1, 6) for _ in range(attackers)), reverse=True)
    defender_roll = sorted((random.randint(1, 6) for _ in range(defenders)), reverse=True)

    # Start with zeroes
    attacker_loss = 0
    defender_loss = 0

    # Go through dice pairs 
    # Determine how many troops are lost 
    for attacker_die, defender_die in zip(attacker_roll, defender_roll):
        if attacker_die <= defender_die:
            attacker_loss -= 1
        else:
            defender_loss -= 1

    # Optionally print to terminal
    if print_log:
        print(
            f"({','.join(map(str, attacker_roll))}) "
            f"({','.join(map(str, defender_roll))}) -> "
            f"({attacker_loss},{defender_loss})"
        )

    # Return results
    return attacker_roll, defender_roll, attacker_loss, defender_loss

##################################
# Territory attack               #
##################################

def territory_attack(
    attackers: int,
    defenders: int,
    validate: bool = True,
    print_log: bool = False,
    ) -> tuple[int, int]:
    """Simulates one territory attacking another according to Risk rules.

    Attacks continue until the defender is eliminated or the attacker can no longer
    attack. Note that in Risk rules, the attacker must always leave one troop behind
    when conquering a territory, so the attack ends if they are reduced to fewer than 
    two troops. Both attackers and defenders roll the maximum dice available to them.
    
    Args:
        attackers: Attacking troops, at least 2. Required.
        defenders: Defending troops, at least 1. Required.
        validate: If ``True``, validate the input values. Optional, defaults to ``True``.
        print_log: If ``True``, print the initial troops and each roll. Optional, defaults to ``False``.

    Returns:
        A tuple of ``(attackers_remaining, defenders_remaining)``. If
        ``defenders`` remaining is zero, the attacker has won and conquered
        the territory. If ``attackers_remaining`` is one, the attack has failed.

    Raises:
        ValueError: If the troop counts are invalid.
    """

    # Validate
    if validate:
        if type(attackers) is not int or (attackers < 2):
            raise ValueError("attackers must be an integer greater than or equal to 2")
        if type(defenders) is not int or (defenders < 1):
            raise ValueError("defenders must be an integer greater than or equal to 1")

    # Optionally print to terminal
    if print_log:
        print(f"Start: ({attackers},{defenders})")

    # Repeat single rolls until one of the attackers or defenders hits zero.
    # Note that attackers need at least two troops to attack because they
    # must leave one behind.
    while attackers > 1 and defenders > 0:

        # Attackers always attack with maximum available troops
        # Defenders defend with maximum available troops
        attacker_dice = min(attackers-1, 3)
        defender_dice = min(defenders, 2)
        
        # Run a single roll
        attacker_roll, defender_roll, attacker_loss, defender_loss = single_roll(
            attackers=attacker_dice,
            defenders=defender_dice,
            validate=False
        )
        attackers += attacker_loss
        defenders += defender_loss

        # Optionall print to terminal
        if print_log:
            print(
                f"({','.join(map(str, attacker_roll))}) "
                f"({','.join(map(str, defender_roll))}) -> "
                f"({attackers},{defenders})"
            )

    # Return the left over troops. Ends when attacker only has one troop left
    # or defender has zero.
    return (attackers, defenders)



##################################
# Takeout simulator              #
##################################

def takeout_simulation(
    attackers: int,
    defender_territories: list[int],
    simulations: int = 1,
    validate: bool = True,
    print_log: bool = False,
    seed: int | None = None,
) -> list[tuple[int, int, int, int, int, bool]]:
    """Simulate a takeout attempt over one or more territories

    The attacks continue until all listed territories have been conquered (and defenders defeated)
    or the attacker has only one troop remaining and can no longer attack. Users can specify a number of simulations
    to produce a distrubtion of outcomes, and a seed to control reproducibility.

    Args:
        attackers: Starting number of troops in the attacking territory. Required.
        defender_territories: Number of defending troops in each territory, in attack order. Required.
        simulations: Number of simulations to run. Optional, defaults to one.
        validate: If ``True``, validate the input values. Optional, defaults to ``True``.
        print_log: If ``True``, print each territory attack and its result. Optional, defaults to ``False``.
        seed: Random seed for repeatable results. Optional.

    Returns:
        One tuple per simulation, containing:
            simulation_number: Simulation index (1 to N)
            territories_conquered: Total number of territories conquered by the attacker
            territories_remaining: Total number of remaining unconquered territories
            attackers_remaining: Total number of remaining available attackers (ignoring those left behind)
            defenders_remaining: Total number of remaining defenders
            plus_minus: Difference. Positive indicates a succesful takeout, negative a failure.
            victory: True (takeout success) or False (takeout failure)

    Raises:
        ValueError: If defender_territories are empty or invalid, attackers are
            below one, or simulations is not a positive integer.
    """

    # Validation
    if validate:
        if not defender_territories or any(
            defender_count < 1 for defender_count in defender_territories
        ):
            raise ValueError("defender_territories must be a non-empty list of integers >= 1")
        if attackers < 1:
            raise ValueError("attackers must be >= 1")
        if type(simulations) is not int or simulations < 1:
            raise ValueError("simulations must be an integer greater than or equal to 1")

    # Seed the random number generator when a seed is provided.
    if seed is not None:
        random.seed(seed)

    # Intitialize
    results = []

    # Run each simulation independently
    for simulation_number in range(1, simulations + 1):
        attackers_remaining = attackers
        defenders_by_territory = defender_territories.copy()
        territories_conquered = 0

        # Optionally print to terminal the simultation number
        if print_log:
            print(f"Simulation {simulation_number}/{simulations}")

        # Attack territories in the specified order.
        for territory_index, territory_defenders in enumerate(defender_territories):

            # Stop if there is only one attacker remaining
            if attackers_remaining < 2:
                break

            # Account for zero-indexing in python list
            territory_number = territory_index + 1

            # Optionally print to terminal the territory being attacked
            if print_log:
                print(f"Territory {territory_number}/{len(defender_territories)}")

            # Run territory attack function
            attackers_remaining, territory_defenders = territory_attack(
                attackers=attackers_remaining,
                defenders=territory_defenders,
                print_log=print_log,
                validate=False,
            )

            # Update the list of territory defenders
            defenders_by_territory[territory_index] = territory_defenders

            # Stop if the territory was not conquered
            if territory_defenders > 0:
                if print_log:
                    print(
                        f"Territory {territory_number}/{len(defender_territories)}: "
                        "NOT CONQUERED"
                    )
                break

            # If next territory was succesfully conquered, update count
            # Leave one attacker behind
            territories_conquered += 1
            attackers_remaining -= 1

            # Optionally print to terminal
            if print_log:
                print(
                    f"Territory {territory_number}/{len(defender_territories)}: CONQUERED; "
                    f"{attackers_remaining} attackers advance."
                )

        # Once the attack is done (success or failure):
        territories_remaining = len(defender_territories) - territories_conquered
        defenders_remaining = sum(defenders_by_territory)
        plus_minus = attackers_remaining - defenders_remaining
        victory = (territories_remaining == 0)

        # Optionally print to terminal
        if print_log:
            print("Takeout attempt: SUCCESS!" if victory else "Takeout attempt: FAILURE!")

        # Save results in a list
        # Can be exported to excel for further analysis
        results.append((
            simulation_number,
            territories_conquered,
            territories_remaining,
            attackers_remaining,
            defenders_remaining,
            plus_minus,
            victory,
        ))

    return results