import re

MULTIPLIERS = {"h": 60, "m": 1}


def convert_to_minutes(data):
    if not data:
        return None
    parts = re.findall(r"(\d+)\s*([hm])", str(data).lower())
    return sum(int(val) * MULTIPLIERS[unit] for val, unit in parts) if parts else None


def convert_to_readable_time(data: int) -> str:
    sign = "-" if data < 0 else ""
    hours, minutes = divmod(abs(data), 60)
    return f"{sign}{hours}h {minutes:02d}m"
