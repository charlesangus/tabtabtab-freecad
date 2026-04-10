import os
import weakref
import FreeCAD
import FreeCADGui
from tabtabtab import TabTabTabPlugin, TabTabTabWidget

try:
    from PySide6 import QtWidgets
    from PySide6.QtCore import Qt
except ImportError:
    from PySide2 import QtWidgets
    from PySide2.QtCore import Qt


def _find_parent_groupbox(widget, stop_at):
    """Walk up the widget tree looking for a QGroupBox title, stopping at stop_at."""
    parent = widget.parent()
    while parent is not None and parent is not stop_at:
        if isinstance(parent, QtWidgets.QGroupBox):
            title = parent.title().strip()
            if title:
                return title
        parent = parent.parent()
    return None


def _find_tasks_panel_items(main_window):
    """Return clickable button items from the FreeCAD Tasks panel dock widget."""
    found = []
    for dock in main_window.findChildren(QtWidgets.QDockWidget):
        obj_name = dock.objectName().lower()
        title = dock.windowTitle().lower()
        if "task" not in obj_name and "task" not in title:
            continue
        for button in dock.findChildren(QtWidgets.QAbstractButton):
            if not (button.isVisible() and button.isEnabled()):
                continue
            text = button.text().replace("&", "").strip()
            if not text:
                continue
            group = _find_parent_groupbox(button, dock)
            if group:
                menupath = "Tasks/%s/%s" % (group, text)
            else:
                menupath = "Tasks/%s" % text
            found.append({'menuobj': button, 'menupath': menupath})
    return found


class FreeCADTasksPlugin(TabTabTabPlugin):
    def get_items(self):
        main_window = FreeCADGui.getMainWindow()
        return _find_tasks_panel_items(main_window)

    def get_weights_file(self):
        user_dir = FreeCAD.getUserAppDataDir()
        return os.path.join(user_dir, "tabtabtab", "tabtabtab_tasks_weights.json")

    def invoke(self, thing):
        thing['menuobj'].click()


_tasks_plugin = FreeCADTasksPlugin()
_tasks_instance = None


def launch_tasks():
    global _tasks_instance

    if _tasks_instance is not None:
        try:
            _tasks_instance.under_cursor()
            _tasks_instance.show()
            _tasks_instance.raise_()
            return
        except ReferenceError:
            _tasks_instance = None

    t = TabTabTabWidget(_tasks_plugin, winflags=Qt.FramelessWindowHint)
    t.under_cursor()
    t.show()
    t.raise_()
    _tasks_instance = weakref.proxy(t)


class TabTabTabTasksMacroCommand:
    def GetResources(self):
        return {
            "MenuText": "TabTabTab Tasks Palette",
            "ToolTip": "Invoke the TabTabTab Tasks panel palette.",
            "Accel": "Ctrl+Shift+M",
        }

    def Activated(self):
        launch_tasks()

    def IsActive(self):
        return True
