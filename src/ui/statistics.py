import gi

gi.require_version("Gtk", "4.0")
gi.require_version("Adw", "1")
gi.require_version("Gio", "2.0")

from gettext import gettext as _, ngettext

from gi.repository import Adw, Gtk, Gio, GLib

from numo.core.core_settings import GameMode, Difficulty, RESOURCE_PATH_PREFIX
from numo.core.stats_schema import Session
from numo.core.custom_errors import StatsError
from numo.ui.error_dialog import NumoErrorDialog
from numo.ui.session_dialog import NumoSessionDetailsDialog
from numo.utils.error_builder import ErrorMixin
from numo.core.settings_manager import SettingsManager
from numo.core.ui_constants import (
    MAX_COUNTER_VALUE_LONG,
    MAX_MINUTES_LONG,
    MAX_HOURS,
    MODE_ICONS,
    MODE_COLORS,
    mode_label,
    diff_label,
    stats_error_message,
    accuracy_color,
)
from numo.utils.formatting import (
    format_duration,
    format_duration_with_hours,
    format_timestamp,
    clamp_counter,
    clamp_duration,
    clamp_accuracy,
)
from numo.utils.stats_manager import StatsManager


@Gtk.Template(resource_path=f"{RESOURCE_PATH_PREFIX}/ui/statistics.ui")
class NumoStatsWindow(Adw.Dialog, ErrorMixin):
    __gtype_name__ = "NumoStatsWindow"

    toast_overlay = Gtk.Template.Child()

    sessions_label = Gtk.Template.Child()
    game_time_label = Gtk.Template.Child()
    avg_solve_label = Gtk.Template.Child()
    solved_label = Gtk.Template.Child()
    failed_label = Gtk.Template.Child()
    accuracy_label = Gtk.Template.Child()
    accuracy_icon = Gtk.Template.Child()

    best_survival_easy = Gtk.Template.Child()
    best_survival_medium = Gtk.Template.Child()
    best_survival_hard = Gtk.Template.Child()
    best_survival_custom = Gtk.Template.Child()

    best_timer_easy = Gtk.Template.Child()
    best_timer_medium = Gtk.Template.Child()
    best_timer_hard = Gtk.Template.Child()
    best_timer_custom = Gtk.Template.Child()

    best_bonus_easy = Gtk.Template.Child()
    best_bonus_medium = Gtk.Template.Child()
    best_bonus_hard = Gtk.Template.Child()
    best_bonus_custom = Gtk.Template.Child()

    best_tasks_easy = Gtk.Template.Child()
    best_tasks_medium = Gtk.Template.Child()
    best_tasks_hard = Gtk.Template.Child()
    best_tasks_custom = Gtk.Template.Child()

    best_survival_easy_row = Gtk.Template.Child()
    best_survival_medium_row = Gtk.Template.Child()
    best_survival_hard_row = Gtk.Template.Child()
    best_survival_custom_row = Gtk.Template.Child()

    best_timer_easy_row = Gtk.Template.Child()
    best_timer_medium_row = Gtk.Template.Child()
    best_timer_hard_row = Gtk.Template.Child()
    best_timer_custom_row = Gtk.Template.Child()

    best_bonus_easy_row = Gtk.Template.Child()
    best_bonus_medium_row = Gtk.Template.Child()
    best_bonus_hard_row = Gtk.Template.Child()
    best_bonus_custom_row = Gtk.Template.Child()

    best_tasks_easy_row = Gtk.Template.Child()
    best_tasks_medium_row = Gtk.Template.Child()
    best_tasks_hard_row = Gtk.Template.Child()
    best_tasks_custom_row = Gtk.Template.Child()

    export_stats_row = Gtk.Template.Child()
    import_stats_row = Gtk.Template.Child()
    delete_stats_row = Gtk.Template.Child()

    recent_list = Gtk.Template.Child()

    compact_breakpoint = Gtk.Template.Child()


    def __init__(self, stats_manager: StatsManager, settings: SettingsManager, **kwargs):
        super().__init__(**kwargs)
        self._stats = stats_manager
        self._settings = settings
        self._recent_rows: list[tuple[Adw.ActionRow, Session]] = []
        self._best_entries: dict[
            tuple[GameMode, Difficulty], tuple[Gtk.Label, Adw.ActionRow]
        ] = {
            (GameMode.SURVIVAL, Difficulty.EASY):
                (self.best_survival_easy, self.best_survival_easy_row),
            (GameMode.SURVIVAL, Difficulty.MEDIUM):
                (self.best_survival_medium, self.best_survival_medium_row),
            (GameMode.SURVIVAL, Difficulty.HARD):
                (self.best_survival_hard, self.best_survival_hard_row),
            (GameMode.SURVIVAL, Difficulty.CUSTOM):
                (self.best_survival_custom, self.best_survival_custom_row),

            (GameMode.TIMER, Difficulty.EASY):
                (self.best_timer_easy, self.best_timer_easy_row),
            (GameMode.TIMER, Difficulty.MEDIUM):
                (self.best_timer_medium, self.best_timer_medium_row),
            (GameMode.TIMER, Difficulty.HARD):
                (self.best_timer_hard, self.best_timer_hard_row),
            (GameMode.TIMER, Difficulty.CUSTOM):
                (self.best_timer_custom, self.best_timer_custom_row),

            (GameMode.TIMER_BONUS, Difficulty.EASY):
                (self.best_bonus_easy, self.best_bonus_easy_row),
            (GameMode.TIMER_BONUS, Difficulty.MEDIUM):
                (self.best_bonus_medium, self.best_bonus_medium_row),
            (GameMode.TIMER_BONUS, Difficulty.HARD):
                (self.best_bonus_hard, self.best_bonus_hard_row),
            (GameMode.TIMER_BONUS, Difficulty.CUSTOM):
                (self.best_bonus_custom, self.best_bonus_custom_row),

            (GameMode.TASKS, Difficulty.EASY):
                (self.best_tasks_easy, self.best_tasks_easy_row),
            (GameMode.TASKS, Difficulty.MEDIUM):
                (self.best_tasks_medium, self.best_tasks_medium_row),
            (GameMode.TASKS, Difficulty.HARD):
                (self.best_tasks_hard, self.best_tasks_hard_row),
            (GameMode.TASKS, Difficulty.CUSTOM):
                (self.best_tasks_custom, self.best_tasks_custom_row),
        }

        self._connect_signals()
        self._populate()

    def _connect_signals(self) -> None:
        self._connect_data_signals()
        self._connect_best_signals()
        self._connect_layout_signals()

    def _connect_data_signals(self) -> None:
        self.delete_stats_row.connect("activated", self._on_delete_activated)
        self.export_stats_row.connect("activated", self._on_export_activated)
        self.import_stats_row.connect("activated", self._on_import_activated)

    def _connect_layout_signals(self) -> None:
        self.compact_breakpoint.connect("apply", self._on_compact_mode)
        self.compact_breakpoint.connect("unapply", self._on_wide_mode)

    def _connect_best_signals(self) -> None:
        for _label, row in self._best_entries.values():
            row.connect("activated", self._on_row_activated)

    def _add_toast(self, toast: Adw.Toast) -> None:
        self.toast_overlay.add_toast(toast)

    def _on_compact_mode(self, *args) -> None:
        for row, session in self._recent_rows:
            base = f"{mode_label(session.mode)} · {diff_label(session.difficulty)}"
            summary = self._format_session_summary(session)
            row.set_subtitle(f"{base}\n{summary}")
            if hasattr(row, "_suffix_label"):
                row._suffix_label.set_visible(False)

    def _on_wide_mode(self, *args) -> None:
        for row, session in self._recent_rows:
            base = f"{mode_label(session.mode)} · {diff_label(session.difficulty)}"
            row.set_subtitle(base)
            if hasattr(row, "_suffix_label"):
                row._suffix_label.set_visible(True)

    def _populate(self) -> None:
        self._populate_overview()
        self._populate_best()
        self._populate_recent()

    def _populate_overview(self) -> None:
        overview = self._stats.overview()
        self.sessions_label.set_label(str(overview["sessions"]))
        self.game_time_label.set_label(
            format_duration_with_hours(
                clamp_duration(overview["total_time"], MAX_MINUTES_LONG)
            )
        )
        self.avg_solve_label.set_label(
            format_duration(clamp_duration(overview["time_to_task"], MAX_HOURS))
        )
        self.solved_label.set_label(
            clamp_counter(overview["correct"], MAX_COUNTER_VALUE_LONG)
        )
        self.failed_label.set_label(
            clamp_counter(overview["wrong"], MAX_COUNTER_VALUE_LONG)
        )

        self._populate_accuracy(overview["accuracy"])

    def _populate_accuracy(self, accuracy: float | None) -> None:
        for css in ("success", "warning", "error", "dim-label"):
            self.accuracy_label.remove_css_class(css)
            self.accuracy_icon.remove_css_class(css)

        if accuracy is None:
            self.accuracy_label.set_label("—")
            self.accuracy_label.add_css_class("dim-label")
            self.accuracy_icon.add_css_class("dim-label")
            return

        self.accuracy_label.set_label(f"{accuracy}%")
        color = accuracy_color(accuracy)
        self.accuracy_label.add_css_class(color)
        self.accuracy_icon.add_css_class(color)

    def _populate_best(self) -> None:
        best = self._stats.best_sessions()
        for (mode, diff), (label, row) in self._best_entries.items():
            self._fill_best_label(label, row, best[mode][diff])

    def _fill_best_label(
        self,
        label: Gtk.Label,
        row: Adw.ActionRow,
        session: Session | None,
    ) -> None:
        if session is None:
            label.set_label("—")
            row._session = None
            row.set_activatable(False)
        else:
            label.set_label(self._format_session_summary(session))
            row._session = session
            row.set_activatable(True)

    def _populate_recent(self) -> None:
        self.recent_list.remove_all()
        self._recent_rows.clear()

        limit = self._settings.get_recent_sessions()
        sessions = self._stats.recent(limit)
        if not sessions:
            row = Adw.ActionRow(
                title=_("No sessions yet"),
                subtitle=_("Play a game to see statistics here"),
            )
            self.recent_list.append(row)
            return

        for s in sessions:
            row = self._format_recent_sessions(s)
            self.recent_list.append(row)
            self._recent_rows.append((row, s))

        if len(sessions) < limit:
            row = Adw.ActionRow(
                title=_("No more sessions"),
                subtitle=ngettext(
                    "You have fewer than %(limit)d recorded session",
                    "You have fewer than %(limit)d recorded sessions",
                    limit,
                ) % {"limit": limit},
            )
            self.recent_list.append(row)

    def _format_recent_sessions(self, s: Session) -> Adw.ActionRow:
        subtitle_base = f"{mode_label(s.mode)} · {diff_label(s.difficulty)}"

        row = Adw.ActionRow(
            title=format_timestamp(s.dt),
            subtitle=subtitle_base,
            activatable=True,
        )
        row.set_title_lines(2)
        row.set_subtitle_lines(2)

        icon = Gtk.Image.new_from_icon_name(MODE_ICONS[s.mode])
        icon.add_css_class(MODE_COLORS[s.mode])
        row.add_prefix(icon)

        summary = self._format_session_summary(s)
        suffix_label = Gtk.Label(
            label=summary,
            css_classes=["dim-label", "numeric"],
        )
        row.add_suffix(suffix_label)
        row._suffix_label = suffix_label

        row._session = s
        row.connect("activated", self._on_row_activated)
        return row

    def _format_session_summary(self, s: Session) -> str:
        count = clamp_counter(s.correct)
        acc = clamp_accuracy(s.accuracy) if s.accuracy is not None else "0"
        duration = format_duration(clamp_duration(s.elapsed_sec))
        summary = f"{count} · {acc}% · {duration}"
        return summary

    def _on_row_activated(self, row: Adw.ActionRow) -> None:
        session: Session | None = getattr(row, "_session", None)
        if session is None:
            return
        dialog = NumoSessionDetailsDialog(session=session)
        dialog.present(self)

    def _on_delete_activated(self, _row: Adw.ActionRow) -> None:
        dialog = Adw.AlertDialog(
            heading=_("Delete all statistics?"),
            body=_("This action cannot be undone."),
        )
        dialog.add_response("cancel", _("Cancel"))
        dialog.add_response("delete", _("Delete"))
        dialog.set_response_appearance("delete", Adw.ResponseAppearance.DESTRUCTIVE)
        dialog.set_default_response("cancel")
        dialog.set_close_response("cancel")
        dialog.connect("response", self._on_delete_response)
        dialog.present(self)

    def _on_delete_response(self, _dialog: Adw.AlertDialog, response: str) -> None:
        if response != "delete":
            return

        try:
            self._stats.clear()
        except StatsError as e:
            self.show_stats_error(e)
            return
        self._populate()

    def _on_export_activated(self, _row: Adw.ActionRow) -> None:
        dialog = self._create_json_file_dialog(
            title=_("Export statistics"),
            initial_name="stats.json",
        )
        dialog.save(self.get_root(), None, self._on_export_finish)

    def _on_export_finish(self, dialog, result) -> None:
        file = self._finish_file_dialog(dialog.save_finish, result)
        if file is None:
            return
        try:
            self._stats.export_to(file)
            self.show_toast(_("Statistics exported"))
        except StatsError as e:
            self.show_stats_error(e)

    def _on_import_activated(self, _row: Adw.ActionRow) -> None:
        dialog = self._create_json_file_dialog(
            title=_("Import statistics"),
        )
        dialog.open(self.get_root(), None, self._on_import_finish)

    def _on_import_finish(self, dialog, result) -> None:
        file = self._finish_file_dialog(dialog.open_finish, result)
        if file is None:
            return
        try:
            self._stats.import_from(file)
            self.show_toast(_("Statistics imported"))
        except StatsError as e:
            self.show_stats_error(e)
            return
        self._populate()


    def _create_json_file_dialog(
        self,
        title: str,
        initial_name: str | None = None,
    ) -> Gtk.FileDialog:
        dialog = Gtk.FileDialog()
        dialog.set_title(title)

        if initial_name is not None:
            dialog.set_initial_name(initial_name)

        json_filter = self._create_json_filter()
        filters = Gio.ListStore.new(Gtk.FileFilter)
        filters.append(json_filter)

        dialog.set_filters(filters)
        dialog.set_default_filter(json_filter)

        return dialog

    @staticmethod
    def _finish_file_dialog(finish_func, result) -> Gio.File | None:
        try:
            return finish_func(result)
        except GLib.Error:
            return None

    @staticmethod
    def _create_json_filter() -> Gtk.FileFilter:
        file_filter = Gtk.FileFilter()
        file_filter.set_name(_("JSON files"))
        file_filter.add_mime_type("application/json")
        file_filter.add_pattern("*.json")
        return file_filter
