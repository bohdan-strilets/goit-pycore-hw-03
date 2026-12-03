from datetime import date


def get_days_from_today(date_str: str) -> int | None:
    try:
        now_date = date.today()
        formatted_date = date.strptime(date_str, "%Y-%m-%d")
        return (now_date - formatted_date).days
    except ValueError:
        return None


print(get_days_from_today("2027-12-03"))
print(get_days_from_today("2026-12-03"))
print(get_days_from_today("2025-12-03"))
