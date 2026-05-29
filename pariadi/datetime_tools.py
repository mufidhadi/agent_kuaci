from datetime import date, datetime
from pytanggalmerah import TanggalMerah


def get_current_time() -> str:
    """
    Get current time in HH:MM:SS format.

    :return: Current time in HH:MM:SS format.
    :rtype: str
    """
    now = datetime.now()
    return now.strftime('%H:%M:%S')


def get_today() -> str:
    """
    Get today's date in YYYY-MM-DD format.

    :return: Today's date in YYYY-MM-DD format.
    :rtype: str
    """
    today = date.today()
    return today.strftime('%Y-%m-%d')


def get_tomorrow() -> str:
    """
    Get tomorrow's date in YYYY-MM-DD format.

    :return: Tomorrow's date in YYYY-MM-DD format.
    :rtype: str
    """
    tomorrow = date.today().replace(day=date.today().day + 1)
    return tomorrow.strftime('%Y-%m-%d')


def get_yesterday() -> str:
    """
    Get yesterday's date in YYYY-MM-DD format.

    :return: Yesterday's date in YYYY-MM-DD format.
    :rtype: str
    """
    yesterday = date.today().replace(day=date.today().day - 1)
    return yesterday.strftime('%Y-%m-%d')


def get_next_week() -> str:
    """
    Get next week's date in YYYY-MM-DD format.

    :return: Next week's date in YYYY-MM-DD format.
    :rtype: str
    """
    next_week = date.today().replace(day=date.today().day + 7)
    return next_week.strftime('%Y-%m-%d')


def get_last_week() -> str:
    """
    Get last week's date in YYYY-MM-DD format.

    :return: Last week's date in YYYY-MM-DD format.
    :rtype: str
    """
    last_week = date.today().replace(day=date.today().day - 7)
    return last_week.strftime('%Y-%m-%d')


def get_next_month() -> str:
    """
    Get next month's date in YYYY-MM-DD format.

    :return: Next month's date in YYYY-MM-DD format.
    :rtype: str
    """
    next_month = date.today().replace(day=1).replace(month=date.today().month + 1)
    return next_month.strftime('%Y-%m-%d')


def get_last_month() -> str:
    """
    Get last month's date in YYYY-MM-DD format.

    :return: Last month's date in YYYY-MM-DD format.
    :rtype: str
    """
    last_month = date.today().replace(day=1).replace(month=date.today().month - 1)
    return last_month.strftime('%Y-%m-%d')


def get_next_year() -> str:
    """
    Get next year's date in YYYY-MM-DD format.

    :return: Next year's date in YYYY-MM-DD format.
    :rtype: str
    """
    next_year = date.today().replace(year=date.today().year + 1)
    return next_year.strftime('%Y-%m-%d')


def get_last_year() -> str:
    """
    Get last year's date in YYYY-MM-DD format.

    :return: Last year's date in YYYY-MM-DD format.
    :rtype: str
    """
    last_year = date.today().replace(year=date.today().year - 1)
    return last_year.strftime('%Y-%m-%d')


def get_next_workday() -> str:
    """
    Get next workday's date in YYYY-MM-DD format.

    :return: Next workday's date in YYYY-MM-DD format.
    :rtype: str
    """
    next_workday = date.today().replace(day=date.today().day + 1)
    while is_holiday(next_workday.year, next_workday.month, next_workday.day):
        next_workday = next_workday.replace(day=next_workday.day + 1)
    return next_workday.strftime('%Y-%m-%d')


def get_last_workday() -> str:
    """
    Get last workday's date in YYYY-MM-DD format.

    :return: Last workday's date in YYYY-MM-DD format.
    :rtype: str
    """
    last_workday = date.today().replace(day=date.today().day - 1)
    while is_holiday(last_workday.year, last_workday.month, last_workday.day):
        last_workday = last_workday.replace(day=last_workday.day - 1)
    return last_workday.strftime('%Y-%m-%d')


def get_next_x_workday(x: int) -> str:
    """
    Get next x workday's date in YYYY-MM-DD format.

    :param x: The number of workdays to add.
    :type x: int
    :return: Next x workday's date in YYYY-MM-DD format.
    :rtype: str
    """
    next_workday = date.today().replace(day=date.today().day + 1)
    for _ in range(x):
        while is_holiday(next_workday.year, next_workday.month, next_workday.day):
            next_workday = next_workday.replace(day=next_workday.day + 1)
    return next_workday.strftime('%Y-%m-%d')


def get_last_x_workday(x: int) -> str:
    """
    Get last x workday's date in YYYY-MM-DD format.

    :param x: The number of workdays to subtract.
    :type x: int
    :return: Last x workday's date in YYYY-MM-DD format.
    :rtype: str
    """
    last_workday = date.today().replace(day=date.today().day - 1)
    for _ in range(x):
        while is_holiday(last_workday.year, last_workday.month, last_workday.day):
            last_workday = last_workday.replace(day=last_workday.day - 1)
    return last_workday.strftime('%Y-%m-%d')


def get_next_x_workday_by_date(date: str, x: int) -> str:
    """
    Get next x workday's date in YYYY-MM-DD format from a given date.

    :param date: The date to start from in YYYY-MM-DD format.
    :type date: str
    :param x: The number of workdays to add.
    :type x: int
    :return: Next x workday's date in YYYY-MM-DD format.
    :rtype: str
    """
    next_workday = date.replace(day=date.day + 1)
    for _ in range(x):
        while is_holiday(next_workday.year, next_workday.month, next_workday.day):
            next_workday = next_workday.replace(day=next_workday.day + 1)
    return next_workday.strftime('%Y-%m-%d')


def get_last_x_workday_by_date(date: str, x: int) -> str:
    """
    Get last x workday's date in YYYY-MM-DD format from a given date.

    :param date: The date to start from in YYYY-MM-DD format.
    :type date: str
    :param x: The number of workdays to subtract.
    :type x: int
    :return: Last x workday's date in YYYY-MM-DD format.
    :rtype: str
    """
    last_workday = date.replace(day=date.day - 1)
    for _ in range(x):
        while is_holiday(last_workday.year, last_workday.month, last_workday.day):
            last_workday = last_workday.replace(day=last_workday.day - 1)
    return last_workday.strftime('%Y-%m-%d')

# get holidays


def get_holidays(year: int) -> list:
    """
    Get list of holidays in a given year.

    :param year: The year to get holidays for.
    :type year: int
    :return: List of holidays in the given year.
    :rtype: list
    """
    holidays = []
    month_list = range(1, 13)
    date_list = range(1, 32)
    for month in month_list:
        for date in date_list:
            # cache_path = None berarti directory cache automatis
            t = TanggalMerah(cache_path=None, cache_time=600)
            try:
                t.set_date(year, month, date)
            except:
                continue
            if t.is_holiday():
                holidays.append({
                    'date': f'{year}-{month:02d}-{date:02d}',
                    'name': t.get_event()
                })
    return holidays


def get_holidays_by_month(year: int, month: int) -> list:
    """
    Get list of holidays in a given year and month.

    :param year: The year to get holidays for.
    :type year: int
    :param month: The month to get holidays for.
    :type month: int
    :return: List of holidays in the given year and month.
    :rtype: list
    """
    holidays = []
    date_list = range(1, 32)

    for date in date_list:
        # cache_path = None berarti directory cache automatis
        t = TanggalMerah(cache_path=None, cache_time=600)
        try:
            t.set_date(year, month, date)
        except:
            continue
        if t.is_holiday():
            holidays.append({
                'date': f'{year}-{month:02d}-{date:02d}',
                'name': t.get_event()
            })
    return holidays


def is_holiday(year: int, month: int, day: int) -> bool:
    """
    Check if a given date is a holiday.

    :param year: The year to check.
    :type year: int
    :param month: The month to check.
    :type month: int
    :param day: The day to check.
    :type day: int
    :return: True if the date is a holiday, False otherwise.
    :rtype: bool
    """
    t = TanggalMerah(
        cache_path=None, cache_time=600)  # cache_path = None berarti directory cache automatis
    try:
        t.set_date(year, month, day)
    except:
        return False
    return t.is_holiday()

# get cuti bersama


def get_cuti_bersama(year: int) -> list:
    """
    Get list of cuti bersama in a given year.

    :param year: The year to get cuti bersama for.
    :type year: int
    :return: List of cuti bersama in the given year.
    :rtype: list
    """
    cuti_bersama = []
    month_list = range(1, 13)
    date_list = range(1, 32)
    for month in month_list:
        for date in date_list:
            # cache_path = None berarti directory cache automatis
            t = TanggalMerah(cache_path=None, cache_time=600)
            try:
                t.set_date(year, month, date)
            except:
                continue
            if t.is_holiday():
                # if event name includes "Cuti Bersama"
                for event in t.get_event():
                    if 'cuti bersama' in event.lower():
                        cuti_bersama.append({
                            'date': f'{year}-{month:02d}-{date:02d}',
                            'name': event
                        })
                        break
    return cuti_bersama


def get_cuti_bersama_by_month(year: int, month: int) -> list:
    """
    Get list of cuti bersama in a given year and month.

    :param year: The year to get cuti bersama for.
    :type year: int
    :param month: The month to get cuti bersama for.
    :type month: int
    :return: List of cuti bersama in the given year and month.
    :rtype: list
    """
    cuti_bersama = []
    date_list = range(1, 32)

    for date in date_list:
        # cache_path = None berarti directory cache automatis
        t = TanggalMerah(cache_path=None, cache_time=600)
        try:
            t.set_date(year, month, date)
        except:
            continue
        if t.is_holiday():
            # if event name includes "Cuti Bersama"
            for event in t.get_event():
                if 'cuti bersama' in event.lower():
                    cuti_bersama.append({
                        'date': f'{year}-{month:02d}-{date:02d}',
                        'name': event
                    })
                    break
    return cuti_bersama


def is_cuti_bersama(year: int, month: int, day: int) -> bool:
    """
    Check if a given date is a cuti bersama.

    :param year: The year to check.
    :type year: int
    :param month: The month to check.
    :type month: int
    :param day: The day to check.
    :type day: int
    :return: True if the date is a cuti bersama, False otherwise.
    :rtype: bool
    """
    t = TanggalMerah(
        cache_path=None, cache_time=600)  # cache_path = None berarti directory cache automatis
    try:
        t.set_date(year, month, day)
    except:
        return False
    result = False
    if t.is_holiday():
        # if event name includes "Cuti Bersama"
        for event in t.get_event():
            if 'cuti bersama' in event.lower():
                result = True
                break
    return result

# Example usage
# print('get_today() 👉', get_today())
# print('get_tomorrow() 👉', get_tomorrow())
# print('get_yesterday() 👉', get_yesterday())
# print('get_next_week() 👉', get_next_week())
# print('get_last_week() 👉', get_last_week())
# print('get_next_month() 👉', get_next_month())
# print('get_last_month() 👉', get_last_month())
# print('get_next_year() 👉', get_next_year())
# print('get_last_year() 👉', get_last_year())
# print('get_next_workday() 👉', get_next_workday())
# print('get_last_workday() 👉', get_last_workday())
# print('get_next_x_workday(5) 👉', get_next_x_workday(5))
# print('get_last_x_workday(5) 👉', get_last_x_workday(5))
# print('get_next_x_workday_by_date("2025-05-13", 5) 👉', get_next_x_workday_by_date(date(2025, 5, 13), 5))
# print('get_last_x_workday_by_date("2025-05-13", 5) 👉', get_last_x_workday_by_date(date(2025, 5, 13), 5))
# print('get_holidays(2025) 👉', json.dumps(get_holidays(2025), indent=2))
# print('get_holidays_by_month(2025, 5) 👉', json.dumps(get_holidays_by_month(2025, 5), indent=2))
# print('is_holiday(2025, 5, 13) 👉', is_holiday(2025, 5, 13))
# print('get_cuti_bersama(2025) 👉', json.dumps(get_cuti_bersama(2025), indent=2))
# print('get_cuti_bersama_by_month(2025, 5) 👉', json.dumps(get_cuti_bersama_by_month(2025, 5), indent=2))
# print('is_cuti_bersama(2025, 5, 13) 👉', is_cuti_bersama(2025, 5, 13))
