"""A Raye look may paint the taskbar itself.

Plasma draws the panel with the desktop theme's picture, in the colour
scheme's colour. The Windows 7 look needs blue glass with a light line,
and the theme repository must not put look code in the desktop theme.
`patches/plasma-desktop/0007` lets the panel view load RayeBar.qml, which
asks Raye's shell library (org.raye.shell) whether the look paints the
bar and, if so, draws its BarBackground.

What must hold, whatever the look:

- the panel view itself never imports Raye's library: a system without
  it (or with an older one) still gets its panel;
- the theme's pictures stay in the view, with their masks, and are only
  made invisible while the look's bar is really drawn;
- no look is named in the desktop's code: which look paints the bar is
  decided in the theme repository.

    ./fetch-sources.sh && pytest tests/test_bar_painted_by_the_look.py
"""
import re

import pytest

from conftest import needs_source

pytestmark = needs_source

VIEWS = "desktoppackage/contents/views/"
FRAMES = ("translucentItem", "floatingTranslucentItem", "floatingOpaqueItem", "opaqueItem")


@pytest.fixture(scope="module")
def tree(patched):
    return patched("plasma-desktop")


@pytest.fixture(scope="module")
def panel(tree):
    return (tree / VIEWS / "Panel.qml").read_text()


def frame(panel, name):
    m = re.search(r"KSvg\.FrameSvgItem \{\n\s*id: %s\n(.*?)\n    \}\n" % name, panel, re.S)
    assert m, f"{name} moved in Panel.qml; this test no longer reads it"
    return m.group(1)


def test_the_panel_loads_the_looks_bar(panel):
    m = re.search(r"Loader \{\n\s*id: rayeBar\n(.*?)\n    \}\n", panel, re.S)
    assert m, "the panel does not load RayeBar.qml: every look gets the theme's picture"
    loader = m.group(1)
    assert 'source: "RayeBar.qml"' in loader
    # the same rectangle as the theme's picture, floating or not
    assert "anchors.fill: floatingTranslucentItem" in loader
    assert "item.edge" in loader and "item.translucent" in loader


def test_the_panel_view_does_not_need_rayes_library(panel):
    assert "org.raye" not in panel, (
        "Panel.qml imports Raye's library: without it there is no panel at all")


def test_the_themes_pictures_stay_and_only_hide_behind_a_drawn_bar(panel):
    shown = re.search(r"readonly property bool rayeBarShown: (.*?)\n\n", panel, re.S)
    assert shown, "rayeBarShown is gone"
    rule = shown.group(1)
    # loaded without error AND the look asks: a missing file is not "shown"
    assert "rayeBar.status === Loader.Ready" in rule
    assert "rayeBar.item.painted" in rule
    assert "NoBackground" in rule
    for name in FRAMES:
        body = frame(panel, name)
        assert "widgets/panel-background" in body, f"{name} lost the theme's picture"
        assert "root.rayeBarShown ? 0 :" in body, f"{name} is drawn under the look's bar"
        assert "visible: root.floatingness" in body or "visible: root.panelOpacity" in body, (
            f"{name}: upstream's visibility rule changed")
    # the panel's shape still comes from the theme's pictures
    assert re.search(r"property var panelMask: .*opaqueItem\.mask.*translucentItem\.mask", panel)


def test_raye_bar_asks_the_library_and_names_no_look(tree, panel):
    bar = (tree / VIEWS / "RayeBar.qml").read_text()
    assert "import org.raye.shell" in bar
    assert "readonly property bool painted: ShellTokens.barPainted" in bar
    assert re.search(r"active: bar\.painted\s*\n\s*sourceComponent: BarBackground \{", bar), (
        "the bar is made even when the look does not ask for it")
    # see-through only when the panel is, and when blur can be had
    assert "frosted: bar.translucent && blur.available" in bar
    for text in (bar, panel):
        assert not re.search(r"windows(7|10|11)", text, re.I), "a look is named in the desktop's code"
