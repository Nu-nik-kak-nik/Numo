from numo.core.core_settings import Difficulty, GameMode
from gettext import gettext as _
from numo.core.custom_errors import StatsError


ACC_PERCENTAGE_SUCCESS = 85
ACC_PERCENTAGE_WARNING = 50
ACCURACY_ACCENT_THRESHOLD = 90.0
ACCURACY_SUCCESS_THRESHOLD = 65.0
ACCURACY_WARNING_THRESHOLD = 40.0

TICK_INTERVAL_MS = 200
FEEDBACK_DURATION_MS = 500
BONUS_FADE_MS = 400

MAX_LENGHT_ANSWER = 6

MAX_TASK_RECORDS = 1000
MAX_COUNTER_VALUE = 9999
MAX_COUNTER_VALUE_LONG = 9999999
MAX_ACCURACY_VALUE = 100.0
MAX_ACCURACY_TEXT = "100"
MAX_SUMMARY_LENGTH = 21
MAX_SECONDS = 999
MAX_MINUTES_SHORT = 5999.0
MAX_MINUTES_LONG = 59999.0
MAX_HOURS = 35999999.0


MODE_LABELS: dict[GameMode, str] = {
    GameMode.SURVIVAL: "Survival",
    GameMode.TIMER: "Timer",
    GameMode.TIMER_BONUS: "Timer + Bonus",
    GameMode.TASKS: "Task Count",
}


DIFF_LABELS: dict[Difficulty, str] = {
    Difficulty.EASY: "Easy",
    Difficulty.MEDIUM: "Medium",
    Difficulty.HARD: "Hard",
    Difficulty.CUSTOM: "Custom"
}


MODE_ICONS: dict[GameMode, str] = {
    GameMode.SURVIVAL: "input-gaming-symbolic",
    GameMode.TIMER: "document-open-recent-symbolic",
    GameMode.TIMER_BONUS: "alarm-symbolic",
    GameMode.TASKS: "view-list-symbolic",
}


MODE_COLORS: dict[GameMode, str] = {
    GameMode.SURVIVAL: "accent",
    GameMode.TIMER: "warning",
    GameMode.TIMER_BONUS: "success",
    GameMode.TASKS: "error",
}


DIFFICULTY_ICONS: dict[Difficulty, str] = {
    Difficulty.EASY: "leaves-symbolic",
    Difficulty.MEDIUM: "tree-circle-symbolic",
    Difficulty.HARD: "skull-symbolic",
    Difficulty.CUSTOM: "sliders-symbolic",
}


DIFFICULTY_COLORS: dict[Difficulty, str] = {
    Difficulty.EASY: "success",
    Difficulty.MEDIUM: "warning",
    Difficulty.HARD: "error",
    Difficulty.CUSTOM: "accent",
}


DIFF_ORDER = tuple(d.value for d in Difficulty)


def mode_label(mode: GameMode) -> str:
    return _(MODE_LABELS[mode])


def diff_label(d: Difficulty) -> str:
    return _(DIFF_LABELS[d])


def stats_error_message(error: StatsError) -> str:
    messages = {
        "stats_read_error": _("Unable to read statistics"),
        "stats_invalid_json": _("Reset statistics — file is corrupted"),
        "stats_invalid_structure": _("Statistics reset — invalid structure"),
        "stats_directory_error": _("Failed to create the statistics folder"),
        "stats_write_error": _("Unable to save statistics"),
        "export_write_error": _("Unable to export statistics"),
        "import_read_error": _("Failed to read the import file"),
        "import_invalid_json": _("The import file is not valid JSON"),
        "import_invalid_structure": _("The import file has an invalid structure"),
        "stats_init_error": _("Failed to create the statistics file"),
        "invalid_session_field": _("Session contains a field with invalid type"),
        "negative_session_field": _("Session contains a negative value"),
    }
    return messages.get(error.code, _("An unknown statistics error occurred"))


def accuracy_color(accuracy: float) -> str:
    if accuracy >= ACCURACY_ACCENT_THRESHOLD:
        return "accent"
    if accuracy >= ACCURACY_SUCCESS_THRESHOLD:
        return "success"
    if accuracy >= ACCURACY_WARNING_THRESHOLD:
        return "warning"
    return "error"
