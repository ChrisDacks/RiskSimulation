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


