from gettext import gettext as _

from gi.repository import Adw, Gtk

from numo.core.ui_constants import stats_error_message


class ToastMixin:
    @staticmethod
    def _build_toast(message: str, timeout: int = 3) -> Adw.Toast:
        toast = Adw.Toast(title=message)
        toast.set_timeout(timeout)
        return toast

    def show_toast(self, message: str, timeout: int = 3) -> None:
        self._add_toast(self._build_toast(message, timeout))

    def show_detailed_toast(
        self,
        message: str,
        details: str,
        timeout: int = 5,
    ) -> None:
        toast = self._build_toast(message, timeout)
        toast.set_button_label(_("Details"))
        toast.connect(
            "button-clicked",
            lambda *_: self._on_details(message, details)
        )
        self._add_toast(toast)

    def _add_toast(self, toast: Adw.Toast) -> None:
        """subclasses must override this method"""
        raise NotImplementedError

    def _on_details(self, message: str, details: str) -> None:
        """subclasses must override this method"""
        dialog = Adw.AlertDialog(
            heading=message,
            body=details,
        )
        dialog.add_response("close", _("Close"))
        dialog.set_default_response("close")
        dialog.set_close_response("close")
        dialog.present(self)
