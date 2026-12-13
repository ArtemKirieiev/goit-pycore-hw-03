"""Task 3: normalize phone numbers to a standard format for SMS sending."""

import re

UKRAINE_CODE = "38"
# Valid result: '+' followed by 10-15 digits (international E.164 limit)
VALID_PHONE_PATTERN = r"\+\d{10,15}"


def normalize_phone(phone_number: str) -> str:
    """
    Normalize a phone number to the '+380XXXXXXXXX' format.

    All characters except digits are removed (a leading '+' is kept).
    If the number has no international code, the Ukrainian code is added:
    '+' for numbers starting with '380', '+38' for all other numbers.

    Parameters
    ----------
    phone_number : str
        Phone number in any format, e.g. '    +38(050)123-32-34'.

    Returns
    -------
    str
        Normalized phone number, e.g. '+380501233234'.
        Empty string if the number cannot be normalized.
    """
    try:
        # Remember whether the number had a '+' before any cleaning
        has_plus = phone_number.strip().startswith("+")
        # \D means "any character that is NOT a digit" -> replace with ''
        digits = re.sub(r"\D", "", phone_number)
    except AttributeError:
        # Input is not a string, e.g. None or 380501234567 as int
        return ""

    # Add the missing part of the international code
    if has_plus:
        normalized = "+" + digits
    elif digits.startswith("380"):
        normalized = "+" + digits
    else:
        normalized = "+" + UKRAINE_CODE + digits

    # Too short / too long / empty numbers can't be used for SMS
    if not re.fullmatch(VALID_PHONE_PATTERN, normalized):
        return ""

    return normalized


def main() -> None:
    """Run a demo of normalize_phone on numbers in different formats."""
    raw_numbers = [
        "067\t123 4567",
        "(095) 234-5678\n",
        "+380 44 123 4567",
        "380501234567",
        "    +38(050)123-32-34",
        "     0503451234",
        "(050)8889900",
        "38050-111-22-22",
        "38050 111 22 11   ",
    ]

    sanitized_numbers = [normalize_phone(num) for num in raw_numbers]
    print("Normalized phone numbers for SMS:", sanitized_numbers)

    # Invalid inputs -> empty string
    invalid_numbers = ["", "abc", "123", "+38 050 123", None]
    for num in invalid_numbers:
        print(f"{num!r:>14} -> {normalize_phone(num)!r}")


if __name__ == "__main__":
    main()