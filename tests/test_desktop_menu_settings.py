"""Desktop and Wallpaper opens Raye Settings.

The desktop's right-click menu has "Desktop and Wallpaper" (also
Ctrl+Shift+D). Upstream it opens Plasma's own settings window, so in Raye
it was the one way left to KDE's look of settings. `patches/plasma-desktop/
0006` sends it to the Background page of Raye Settings, and keeps KDE's
window for KDE Plasma (standard) or when Raye Settings is not there.
"Display Configuration" needs no patch: it starts kcm_kscreen, which
Raye Settings' systemsettings relay already opens on its own page.

    ./fetch-sources.sh && pytest tests/test_desktop_menu_settings.py
"""
import re

import pytest

from conftest import needs_source

pytestmark = needs_source

UI = "containments/desktop/package/contents/ui/"
FOLDER = "containments/desktop/plugins/folder/"


@pytest.fixture(scope="module")
def tree(patched):
    return patched("plasma-desktop")


def config_action(tree):
    main = (tree / UI / "main.qml").read_text()
    m = re.search(r"PlasmaCore\.Action \{\n\s*id: configAction\n(.*?)\n        \}\n", main, re.S)
    assert m, "the desktop's configAction moved; this test no longer reads it"
    return m.group(1)


def test_desktop_and_wallpaper_opens_the_background_page(tree):
    action = config_action(tree)
    assert "Desktop and Wallpaper" in action
    assert re.search(r"if \(Folder\.AppLauncher\.rayeSettings\)\s*\{?\s*"
                     r"Folder\.AppLauncher\.openUrl\(\"settings:personalization/background\"\)", action), (
        "Desktop and Wallpaper opens Plasma's own window, not Raye Settings")


def test_kde_window_stays_for_standard_and_without_raye_settings(tree):
    action = config_action(tree)
    assert "Plasmoid.containment.configureRequested(Plasmoid)" in action, (
        "KDE Plasma (standard) lost its own Desktop and Wallpaper window")
    header = (tree / FOLDER / "applauncher.h").read_text()
    source = (tree / FOLDER / "applauncher.cpp").read_text()
    assert re.search(r"Q_PROPERTY\(bool rayeSettings READ rayeSettings CONSTANT\)", header)
    body = re.search(r"bool AppLauncher::rayeSettings\(\) const\n\{(.*?)\n\}", source, re.S)
    assert body, "AppLauncher::rayeSettings() is gone"
    assert 'qEnvironmentVariable("RAYE_PROFILE") != QLatin1String("standard")' in body.group(1)
    assert 'QStandardPaths::findExecutable(QStringLiteral("raye-settings"))' in body.group(1)
