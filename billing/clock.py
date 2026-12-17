"""Instants and calendar months."""
from datetime import datetime, timedelta, timezone


def parse_instant(instant: str) -> datetime:
    parsed = datetime.fromisoformat(instant.replace("Z", "+00:00"))
    if parsed.tzinfo is None:
        raise ValueError("An explicit offset is required")
    return parsed


def utc_month(instant: str) -> str:
    return parse_instant(instant).astimezone(timezone.utc).strftime("%Y-%m")


def parse_offset(offset: str) -> timezone:
    sign = -1 if offset.startswith("-") else 1
    hours, minutes = offset.lstrip("+-").split(":")
    return timezone(sign * timedelta(hours=int(hours), minutes=int(minutes)))


def month_at_offset(instant: str, offset: str) -> str:
    return parse_instant(instant).astimezone(parse_offset(offset)).strftime("%Y-%m")
