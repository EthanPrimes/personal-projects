"""
Given a date, determines the day of the week that day fell on.
Uses Conway's doomsday algorithm.
"""

import argparse

WEEKDAYS = [
    "sunday",
    "monday",
    "tuesday",
    "wednesday",
    "thursday",
    "friday",
    "saturday",
]


def is_leap_year(year):
    return ((year % 4 == 0) and not (year % 100 == 0)) or (year % 400 == 0)


def date_to_weekday(year: int, month: int, day: int) -> str:
    """
    Uses Conway's doomsday algorithm to compute the weekday.
    """
    cent_to_doomsday = {0: 2, 1: 0, 2: 5, 3: 3}
    year_doomsday = (
        cent_to_doomsday[(year // 100) % 4]
        + (year % 100) // 12
        + ((year % 100) % 12)
        + ((year % 100) % 12) // 4
    ) % 7

    year_doomsdays = {
        # month: day
        1: 3 + is_leap_year(year),
        2: 28 + is_leap_year(year),
        3: 14,
        4: 4,
        5: 9,
        6: 6,
        7: 11,
        8: 8,
        9: 5,
        10: 10,
        11: 7,
        12: 12,
    }

    doomsday = (day - year_doomsdays[month] + year_doomsday) % 7

    return WEEKDAYS[doomsday]


def main() -> int:
    """
    Parses arguments and prints the weekday.
    """
    parser = argparse.ArgumentParser(
        prog="date_to_weekday",
        description="Pass in a date in YYYYMMDD format and the weekday is returned.",
    )
    parser.add_argument(
        "date",
        help="A date in YYYYMMDD format",
        type=str,
    )
    args = parser.parse_args()
    y, m, d = map(int, [
        args.date[:4],
        args.date[4:6],
        args.date[6:],
    ])

    weekday = date_to_weekday(y, m, d)

    print(weekday)
    return 0


if __name__ == "__main__":
    main()
