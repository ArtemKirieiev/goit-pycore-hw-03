"""Task 1: calculate the number of days between a given date and today."""

from datetime import datetime

DATE_FORMAT = "%Y-%m-%d"


def get_days_from_today(date_str: str) -> int | None:
    """
    Calculate the number of days from a given date to today.

    Only calendar days are taken into account: the time part
    (hours, minutes, seconds) is ignored.

    Parameters
    ----------
    date_str : str
        Date in 'YYYY-MM-DD' format, e.g. '2020-10-09'.

    Returns
    -------
    int or None
        Number of days from `date_str` to today. Positive if the date
        is in the past, negative if it is in the future, 0 for today.
        Returns None if `date_str` has an invalid format or type.
    """
    try:
        # Parse the string and keep only the date part (drop the time)
        given_date = datetime.strptime(date_str, DATE_FORMAT).date()
    except ValueError:
        # Wrong format or non-existent date, e.g. '2021-02-30'
        print(f"Error: '{date_str}' is not a valid date in 'YYYY-MM-DD' format.")
        return None
    except TypeError:
        # Input is not a string at all, e.g. None or 20201009
        print(f"Error: expected a string, got {type(date_str).__name__}.")
        return None

    today = datetime.today().date()

    # Subtracting two date objects gives a timedelta; .days is an int
    return (today - given_date).days


def main() -> None:
    """Run a demo of get_days_from_today with valid and invalid inputs."""
    test_inputs = [
        "2020-10-09",   # past date -> positive
        "2030-01-01",   # future date -> negative
        datetime.today().strftime(DATE_FORMAT),  # today -> 0
        "09.10.2020",   # wrong format
        "2021-02-30",   # non-existent date
        None,           # wrong type
    ]

    for value in test_inputs:
        result = get_days_from_today(value)
        print(f"{value!r:>16} -> {result}")


if __name__ == "__main__":
    main()