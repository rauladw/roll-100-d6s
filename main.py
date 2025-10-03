import random


def roll_n_dice_and_count_results_minus_ones(
    n: int = 100, num_dice_sides: int = 6
) -> int:
    """Simulate rolling a given number of dice with each dice having a given
    number of sides. Return the number of dice with a resulting value greater
    than one.

    Args:
        n (int): The number of dice to roll. Default is 100.
        num_dice_sides (int): The number of sides each dice has. Default is 6.

    Returns:
        int: The number of resulting dice with a value greater than one.
    """
    population: list[int] = range(1, num_dice_sides + 1)
    dice: list[int] = random.choices(population, k=n)
    dice_minus_ones: list[int] = [d for d in dice if d > 1]

    # # FIXME: comment print statements
    # print("Dice minus ones:")
    # print(dice_minus_ones)

    return len(dice_minus_ones)


def roll_n_dice_and_count_results_minus_ones_until_none_remain(
    n: int = 100, num_dice_sides: int = 6
):
    """Simulate rolling a given number of dice with each dice having a given
    number of sides. Return the number of dice with a resulting value greater
    than one. Repeat until no dice remain. Return the count of dice rolls.

    Args:
        n (int): The number of dice to roll. Default is 100.
        num_dice_sides (int): The number of sides each dice has. Default is 6.

    Returns:
        int: The total count of dice rolls.
    """
    count_rolls: int = 0
    num_dice_remaining: int = n
    while num_dice_remaining > 0:
        num_dice_returned_this_roll: int = roll_n_dice_and_count_results_minus_ones(
            num_dice_remaining, num_dice_sides
        )
        num_dice_remaining = num_dice_returned_this_roll
        print(f"Number of dice remaining: {num_dice_remaining}")
        count_rolls += 1

    return count_rolls


def main():
    print(f"Number of dice remaining: {roll_n_dice_and_count_results_minus_ones()}")
    # print(
    #     f"Count of dice rolls: {roll_n_dice_and_count_results_minus_ones_until_none_remain()}"
    # )


if __name__ == "__main__":
    main()
