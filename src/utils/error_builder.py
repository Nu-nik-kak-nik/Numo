from numo.core.custom_errors import StatsError
from numo.core.ui_constants import stats_error_message
from numo.ui.error_dialog import NumoErrorDialog
from numo.utils.toast_builder import ToastMixin

class ErrorMixin(ToastMixin):
    def _on_details(self, message: str, details: str) -> None:
        dialog = NumoErrorDialog(short_message=message, details=details)
        dialog.present(self)

    def show_stats_error(self, error: StatsError, timeout: int = 5) -> None:
        message = stats_error_message(error)
        details = f"{error.code}: {error.details}" if error.details else error.code
        self.show_detailed_toast(message, details, timeout)
