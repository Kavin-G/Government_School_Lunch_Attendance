from datetime import date

def get_holidays(year):
    """
    Tamil Nadu Government Holidays
    Update this list every year if required.
    """

    holidays = {
        # January
        date(year, 1, 1),     # New Year
        date(year, 1, 14),    # Pongal
        date(year, 1, 15),    # Thiruvalluvar Day
        date(year, 1, 16),    # Uzhavar Thirunal
        date(year, 1, 26),    # Republic Day

        # May
        date(year, 5, 1),     # Labour Day

        # August
        date(year, 8, 15),    # Independence Day

        # October
        date(year, 10, 2),    # Gandhi Jayanthi

        # December
        date(year, 12, 25),   # Christmas
    }

    return holidays