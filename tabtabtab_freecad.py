import os
import FreeCAD
import FreeCADGui
from tabtabtab import TabTabTabPlugin, launch, find_qt_menu_items, _normalize_qt_item_name

try:
    from PySide6 import QtWidgets
except ImportError:
    from PySide2 import QtWidgets


def _find_toolbar_items(main_window):
    """Return items from all toolbars."""
    found = []
    for toolbar in main_window.findChildren(QtWidgets.QToolBar):
        toolbar_name = toolbar.windowTitle() or toolbar.objectName()
        for action in toolbar.actions():
            if not (action.isVisible() and action.isEnabled()):
                continue
            if action.isSeparator():
                continue
            item_name = _normalize_qt_item_name(action)
            if not item_name:
                continue
            menupath = "%s/%s" % (toolbar_name, item_name)
            found.append({'menuobj': action, 'menupath': menupath})
    return found


class FreeCADPlugin(TabTabTabPlugin):
    def get_items(self):
        main_window = FreeCADGui.getMainWindow()
        all_items = find_qt_menu_items(main_window.menuBar()) + _find_toolbar_items(main_window)
        seen_actions = set()
        seen_paths = set()
        result = []
        for item in all_items:
            if item['menuobj'] in seen_actions or item['menupath'] in seen_paths:
                continue
            seen_actions.add(item['menuobj'])
            seen_paths.add(item['menupath'])
            result.append(item)
        return result

    def get_weights_file(self):
        user_dir = FreeCAD.getUserAppDataDir()
        return os.path.join(user_dir, "tabtabtab", "tabtabtab_weights.json")

    def invoke(self, thing):
        thing['menuobj'].trigger()


_plugin = FreeCADPlugin()


class TabTabTabMacroCommand:
    def GetResources(self):
        return {
            "MenuText": "TabTabTab Command Palette",
            "ToolTip": "Invoke the TabTabTab command palette.",
            "Accel": "Ctrl+M",
        }

    def Activated(self):
        launch(_plugin)

    def IsActive(self):
        return True
