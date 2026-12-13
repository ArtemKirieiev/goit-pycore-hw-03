"""Task 2: generate a set of unique random numbers for a lottery ticket."""

import random

LOWEST_ALLOWED = 1
HIGHEST_ALLOWED = 1000


def get_ticket_numbers(min_num: int, max_num: int, quantity: int) -> list[int]:
    """
    Generate a sorted list of unique random numbers for a lottery ticket.

    Parameters
    ----------
    min_num : int
        Smallest possible number in the set (not less than 1).
    max_num : int
        Largest possible number in the set (not greater than 1000).
    quantity : int
        How many numbers to pick. Must be at least 1 and not greater
        than the amount of numbers in the range [min_num, max_num].

    Returns
    -------
    list[int]
        Sorted list of `quantity` unique numbers from [min_num, max_num].
        Empty list if the parameters are invalid.
    """
    try:
        # Chained comparison: 1 <= min_num AND min_num <= max_num AND ...
        range_is_valid = LOWEST_ALLOWED <= min_num <= max_num <= HIGHEST_ALLOWED
        # We can't pick more unique numbers than the range contains
        range_size = max_num - min_num + 1
        quantity_is_valid = 1 <= quantity <= range_size
    except TypeError:
        # Non-numeric input, e.g. None or "49"
        return []

    if not range_is_valid or not quantity_is_valid:
        return []

    # random.sample picks `quantity` DIFFERENT elements from the range,
    # so the numbers are unique by design
    numbers = random.sample(range(min_num, max_num + 1), quantity)

    return sorted(numbers)


def main() -> None:
    """Run a demo of get_ticket_numbers with valid and invalid parameters."""
    lottery_numbers = get_ticket_numbers(1, 49, 6)
    print("Your lottery numbers:", lottery_numbers)

    test_cases = [
        (1, 36, 5),      # valid: 5 of 36
        (1, 10, 10),     # valid: all numbers of the range
        (0, 49, 6),      # min_num < 1
        (1, 1001, 6),    # max_num > 1000
        (49, 1, 6),      # min_num > max_num
        (1, 5, 6),       # quantity bigger than the range
        (1, 49, 0),      # quantity < 1
        (None, 49, 6),   # wrong type
    ]

    for min_num, max_num, quantity in test_cases:
        result = get_ticket_numbers(min_num, max_num, quantity)
        print(f"({min_num}, {max_num}, {quantity}) -> {result}")


if __name__ == "__main__":
    main()