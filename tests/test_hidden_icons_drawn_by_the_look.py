"""A Raye look draws the arrow and the popup of the hidden icons.

`patches/plasma-workspace/0010` lets the notification area load
RayeTray.qml, which asks Raye's shell library for the look's sizes and
drawings. What must hold, whatever the look:

- only RayeTray.qml imports Raye's library, through a Loader: a system
  without it keeps Plasma's popup;
- every change is undone where there is no look: Plasma's sizes, names,
  highlight and arrow are still there;
- no look is named in the desktop's code.

    ./fetch-sources.sh && pytest tests/test_hidden_icons_drawn_by_the_look.py
"""
import re

import pytest

from conftest import needs_source

pytestmark = needs_source

QML = "applets/systemtray/qml"


@pytest.fixture(scope="module")
def applet(patched):
    folder = patched("plasma-workspace") / QML
    return {p.name: p.read_text() for p in folder.glob("*.qml")}


def test_only_one_file_needs_rayes_library(applet):
    assert [n for n, t in applet.items() if "import org.raye" in t] == ["RayeTray.qml"]
    assert re.search(r'Loader \{\n\s*id: rayeTrayLoader\n\s*source: "RayeTray.qml"', applet["main.qml"])


def test_the_file_is_built_into_the_applet(patched):
    cmake = (patched("plasma-workspace") / "applets/systemtray/CMakeLists.txt").read_text()
    assert "qml/RayeTray.qml" in cmake


def test_plasmas_own_popup_is_still_there_without_a_look(applet):
    popup, grid = applet["ExpandedRepresentation.qml"], applet["HiddenItemsView.qml"]
    assert "iconsOnly: root.rayeTray !== null" in popup
    assert popup.count(": Kirigami.Units.gridUnit * 24") == 2
    assert "cell: root.rayeTray?.cellSize ?? 0" in grid
    assert "root.rayeTray?.highlight ?? plasmaHighlight" in grid
    assert applet["ExpanderArrow.qml"].count("visible: rayeArrow.item === null") == 2
    assert "abstractItem.inHiddenLayout && !root.rayeTray" in applet["AbstractItem.qml"]


def test_an_opened_applet_keeps_its_heading(applet):
    assert "!systemTrayState.activeApplet" in re.search(r"iconsOnly: .*", applet["ExpandedRepresentation.qml"]).group(0)


def test_nothing_lies_over_the_open_popup(applet):
    arrow = applet["ExpanderArrow.qml"]
    assert "    active: !systemTrayState.expanded\n" in arrow
    assert "Accessible.name: subText" in arrow
    assert "visible: root.rayeTray?.themeLine ?? true" in applet["main.qml"]


def test_no_look_is_named(applet):
    for name in ("main.qml", "RayeTray.qml", "ExpandedRepresentation.qml", "HiddenItemsView.qml", "ExpanderArrow.qml"):
        assert not re.search(r"windows ?(7|10|11)", applet[name], re.I), name
