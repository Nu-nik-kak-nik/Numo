from datetime import datetime
from gettext import gettext as _, ngettext
from gi.repository import GLib
from numo.core.ui_constants import (
    MAX_COUNTER_VALUE,
    MAX_ACCURACY_VALUE,
    MAX_ACCURACY_TEXT,
    MAX_MINUTES_SHORT,
    MAX_SECONDS,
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

    if g_dt.compare(now) > 0:
        return _("In the future")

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


def seconds_to_minutes(seconds: float | int) -> int:
    return int(seconds) // 60


def format_seconds(seconds: int | str) -> str:
    return _("%(seconds)s s") % {"seconds": seconds}


def format_minutes(minutes: int) -> str:
    return _("%(minutes)d min") % {"minutes": minutes}


def format_bonus_time(initial: int | None, bonus: int | None) -> str:
    return _("%(initial)d s + %(bonus)d s") % {"initial": initial or 0, "bonus": bonus or 0}


def format_lives(count: int) -> str:
    return ngettext("%(count)d life", "%(count)d lives", count) % {"count": count}


def format_tasks_count(count: int) -> str:
    return ngettext("%(count)d task", "%(count)d tasks", count) % {"count": count}


def clamp_counter(value: int, counter: int = MAX_COUNTER_VALUE) -> str:
    if value > counter:
        return f"+{counter}"
    return str(value)


def clamp_duration(seconds: float | int, limit: float = MAX_MINUTES_SHORT) -> float:
    if seconds > limit:
        return limit
    return seconds


def clamp_task_seconds(time: int) -> str:
    if time > MAX_SECONDS:
        return f"+{MAX_SECONDS}"
    return str(time)


def clamp_accuracy(accuracy: float) -> str:
    if accuracy == MAX_ACCURACY_VALUE:
        return MAX_ACCURACY_TEXT
    return str(accuracy)
