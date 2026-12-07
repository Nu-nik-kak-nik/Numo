import gi

gi.require_version("Gtk", "4.0")
gi.require_version("Adw", "1")

from gi.repository import Adw, Gtk

from numo.core.core_settings import GameMode, Difficulty, RESOURCE_PATH_PREFIX
from numo.core.stats_schema import Session
from numo.core.ui_constants import (
    MAX_COUNTER_VALUE_LONG,
    MAX_MINUTES_LONG,
    mode_label,
    MODE_ICONS,
    MODE_COLORS,
    DIFFICULTY_ICONS,
    DIFFICULTY_COLORS,
    diff_label,
    accuracy_color,
)
from numo.utils.formatting import (
    format_duration,
    format_timestamp,
    format_seconds,
    format_minutes,
    seconds_to_minutes,
    clamp_counter,
    clamp_duration,
)
from numo.utils.toast_builder import ToastMixin


@Gtk.Template(resource_path=f"{RESOURCE_PATH_PREFIX}/ui/session_dialog.ui")
class NumoSessionDetailsDialog(Adw.Dialog, ToastMixin):
    __gtype_name__ = "NumoSessionDetailsDialog"

    toast_overlay = Gtk.Template.Child()

    date_label = Gtk.Template.Child()
    mode_icon = Gtk.Template.Child()
    mode_label = Gtk.Template.Child()
    difficulty_icon = Gtk.Template.Child()
    difficulty_label = Gtk.Template.Child()

    correct_label = Gtk.Template.Child()
    wrong_label = Gtk.Template.Child()
    accuracy_row = Gtk.Template.Child()
    accuracy_icon = Gtk.Template.Child()
    accuracy_label = Gtk.Template.Child()
    time_label = Gtk.Template.Child()

    mode_details_group = Gtk.Template.Child()
    survival_row = Gtk.Template.Child()
    survival_label = Gtk.Template.Child()
    timer_row = Gtk.Template.Child()
    timer_label = Gtk.Template.Child()
    bonus_initial_row = Gtk.Template.Child()
    bonus_initial_label = Gtk.Template.Child()
    bonus_extra_row = Gtk.Template.Child()
    bonus_extra_label = Gtk.Template.Child()
    tasks_row = Gtk.Template.Child()
    tasks_label = Gtk.Template.Child()

    def __init__(self, session: Session, **kwargs) -> None:
        super().__init__(**kwargs)
        self._session = session
        self._populate()

    def _populate(self) -> None:
        self._populate_overview()
        self._populate_results()
        self._populate_mode_details()

    def _add_toast(self, toast: Adw.Toast) -> None:
        self.toast_overlay.add_toast(toast)

    def _populate_overview(self) -> None:
        session = self._session
        self.date_label.set_label(format_timestamp(session.dt))

        self.mode_icon.set_from_icon_name(MODE_ICONS[session.mode])
        self.mode_icon.add_css_class(MODE_COLORS[session.mode])
        self.mode_label.set_label(mode_label(session.mode))

        self.difficulty_icon.set_from_icon_name(DIFFICULTY_ICONS[session.difficulty])
        self.difficulty_icon.add_css_class(DIFFICULTY_COLORS[session.difficulty])
        self.difficulty_label.set_label(diff_label(session.difficulty))

    def _populate_results(self) -> None:
        session = self._session
        self.time_label.set_label(
            format_duration(clamp_duration(session.elapsed_sec, MAX_MINUTES_LONG))
        )
        self.correct_label.set_label(clamp_counter(session.correct, MAX_COUNTER_VALUE_LONG))
        self.wrong_label.set_label(clamp_counter(session.wrong, MAX_COUNTER_VALUE_LONG))

        if session.accuracy is None:
            self.accuracy_row.set_visible(False)
            return

        self.accuracy_label.set_label(f"{session.accuracy}%")
        color = accuracy_color(session.accuracy)
        self.accuracy_label.add_css_class(color)
        self.accuracy_icon.add_css_class(color)

    def _populate_mode_details(self) -> None:
        session = self._session
        if session.max_mistakes is not None:
            self.survival_row.set_visible(True)
            self.survival_label.set_label(str(session.max_mistakes))
        else:
            self.survival_row.set_visible(False)

        if session.duration_sec is not None:
            self.timer_row.set_visible(True)
            self.timer_label.set_label(
                format_minutes(seconds_to_minutes(session.duration_sec))
            )
        else:
            self.timer_row.set_visible(False)

        if session.initial_time_sec is not None:
            self.bonus_initial_row.set_visible(True)
            self.bonus_initial_label.set_label(
                format_seconds(session.initial_time_sec)
            )
        else:
            self.bonus_initial_row.set_visible(False)

        if session.bonus_sec is not None:
            self.bonus_extra_row.set_visible(True)
            self.bonus_extra_label.set_label(format_seconds(session.bonus_sec))
        else:
            self.bonus_extra_row.set_visible(False)

        if session.target_tasks is not None:
            self.tasks_row.set_visible(True)
            self.tasks_label.set_label(str(session.target_tasks))
        else:
            self.tasks_row.set_visible(False)

        has_any = any(row.get_visible() for row in (
            self.survival_row,
            self.timer_row,
            self.bonus_initial_row,
            self.bonus_extra_row,
            self.tasks_row,
        ))
        self.mode_details_group.set_visible(has_any)
