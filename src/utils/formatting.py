from datetime import datetime
from gettext import gettext as _
from gi.repository import GLib
from numo.core.ui_constants import (
    MAX_COUNTER_VALUE,
    MAX_ACCURACY_VALUE,
    MAX_ACCURACY_TEXT,
    MAX_DURATION_LONG_LENGTH,
    MAX_DURATION_LONG,
    MAX_DURATION_SHORT,
    MAX_TASK_SECONDS,
)


def format_duration(seconds: float) -> str:
    total = int(seconds)
    minutes, secs = divmod(total, 60)
    return f"{minutes}:{secs:02d}"


def format_duration_with_hours(seconds: float) -> str:
    total = int(seconds)
    hours, remainder = divmod(total, 3600)
    minutes, secs = divmod(remainder, 60)
    return f"{hours}:{minutes:02d}:{secs:02d}"


def format_timestamp(dt: datetime) -> str:
    g_dt = GLib.DateTime.new_from_iso8601(
        dt.isoformat(), GLib.TimeZone.new_local()
    )
    if g_dt is None:
        return dt.strftime("%Y-%m-%d %H:%M")

    now = GLib.DateTime.new_now_local()

    if _day_key(g_dt) == _day_key(now):
        return _("Today %s") % g_dt.format("%H:%M")

    if _day_key(g_dt) == _day_key(now.add_days(-1)):
        return _("Yesterday %s") % g_dt.format("%H:%M")
    return g_dt.format("%x %H:%M")


def _day_key(dt: GLib.DateTime) -> str:
    return dt.format("%Y-%m-%d")


def datetime_from_iso(timestamp: str) -> datetime:
        return datetime.fromisoformat(timestamp)


def date_with_seconds() -> str:
    return datetime.now().isoformat(timespec="seconds")


def clamp_counter(value: int) -> str:
    if value > MAX_COUNTER_VALUE:
        return f"+{MAX_COUNTER_VALUE}"
    return str(value)


def clamp_duration(text: str, budget: int) -> str:
    if len(text) <= budget:
        return text
    if budget >= MAX_DURATION_LONG_LENGTH:
        return MAX_DURATION_LONG
    return MAX_DURATION_SHORT


def clamp_accuracy(accuracy: float) -> str:
    if accuracy == MAX_ACCURACY_VALUE:
        return MAX_ACCURACY_TEXT
    return accuracy


def clamp_long_duration(time: str) -> str:
    if len(time) > MAX_DURATION_LONG_LENGTH:
        return f"+{MAX_DURATION_LONG}"
    return time

def clamp_task_seconds(time: int) -> str:
    if time > MAX_TASK_SECONDS:
        return f"+{MAX_TASK_SECONDS}"
    return str(time)
