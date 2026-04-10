import FreeCADGui

try:
    from PySide6 import QtWidgets, QtCore
except ImportError:
    from PySide2 import QtWidgets, QtCore

from tabtabtab_freecad import TabTabTabMacroCommand
from tabtabtab_freecad_tasks import TabTabTabTasksMacroCommand

FreeCADGui.addCommand("TabTabTab", TabTabTabMacroCommand())
FreeCADGui.addCommand("TabTabTabTasks", TabTabTabTasksMacroCommand())


class TabTabTabWorkbench(FreeCADGui.Workbench):
    MenuText = "TabTabTab"
    ToolTip = "TabTabTab command palette"

    def Initialize(self):
        self.appendMenu("TabTabTab", ["TabTabTab", "TabTabTabTasks"])

    def GetClassName(self):
        return "Gui::PythonWorkbench"


FreeCADGui.addWorkbench(TabTabTabWorkbench)


def _install_shortcut():
    import FreeCADGui as _Gui
    try:
        from PySide6 import QtWidgets as _QtWidgets, QtCore as _QtCore
    except ImportError:
        from PySide2 import QtWidgets as _QtWidgets, QtCore as _QtCore

    class _Filter(_QtCore.QObject):
        def eventFilter(self, obj, event):
            if event.type() == _QtCore.QEvent.KeyPress:
                try:
                    if (event.key() == _QtCore.Qt.Key_M and
                            event.modifiers() == _QtCore.Qt.ControlModifier):
                        _Gui.runCommand("TabTabTab")
                        return True
                    if (event.key() == _QtCore.Qt.Key_M and
                            event.modifiers() == (_QtCore.Qt.ControlModifier |
                                                  _QtCore.Qt.ShiftModifier)):
                        _Gui.runCommand("TabTabTabTasks")
                        return True
                except Exception:
                    pass
            return False

    app = _QtWidgets.QApplication.instance()
    app._tabtabtab_filter = _Filter()
    app.installEventFilter(app._tabtabtab_filter)


QtCore.QTimer.singleShot(0, _install_shortcut)
