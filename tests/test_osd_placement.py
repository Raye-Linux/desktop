"""The on-screen displays sit against the panel (plasma-workspace/0007).

On Wayland KWin puts an OSD in the middle of the screen, two thirds down,
unless its Plasma surface carries a position, and Dialog never sends one
for an OSD. A rebase that drops the placement builds and runs fine and the
volume shows over the windows again, so the source is read. Where it goes
for each panel edge and screen size is checked by the package's own test
(shell/raye-autotests/tst_rayeosdplacement.cpp).

    ./fetch-sources.sh && pytest tests/
"""
import re

import pytest

from conftest import needs_source

pytestmark = needs_source


@pytest.fixture
def tree(patched):
    return patched("plasma-workspace")


def body(source, signature):
    """The text of a function, from its signature to the closing brace at
    the start of a line."""
    start = source.index(signature)
    end = source.index("\n}\n", start)
    return source[start:end]


def test_every_show_places_the_display(tree):
    osd = (tree / "shell/osd.cpp").read_text()
    show = body(osd, "void Osd::showOsd()")
    # before the window is shown, so it maps where it belongs
    assert show.index("placeOsd();") < show.index('setProperty("visible", true)')


def test_the_position_reaches_the_plasma_surface(tree):
    place = body((tree / "shell/osd.cpp").read_text(), "void Osd::placeOsd()")
    assert "PlasmaShellWaylandIntegration::get(window)->setPosition(at);" in place
    # and the window, for X11
    assert "window->setPosition(at);" in place


def test_it_goes_on_the_free_part_of_the_active_screen(tree):
    osd = (tree / "shell/osd.cpp").read_text()
    place = body(osd, "void Osd::placeOsd()")
    assert "activeScreen()" in place
    assert "availableScreenRect(id)" in place
    assert re.search(r"OsdPlacement::forLook\(corner, screen->geometry\(\), available,", place)
    header = (tree / "shell/osdplacement.h").read_text()
    assert ": position(screen, available, size, gap, inset)" in header
    assert '"activeOutputName"' in body(osd, "QScreen *Osd::activeScreen() const")


def test_a_display_that_grows_is_placed_again(tree):
    init = body((tree / "shell/osd.cpp").read_text(), "bool Osd::init()")
    assert "&QWindow::heightChanged" in init
    assert "&QWindow::widthChanged" in init


def test_plasmashell_has_the_plasma_surface_header(tree):
    # qwayland-plasma-shell.h comes from plasmashell_osd, in the same folder:
    # generating it a second time for plasmashell makes CMake refuse the tree
    cml = (tree / "shell/CMakeLists.txt").read_text()
    assert "add_dependencies(plasmashell plasmashell_osd)" in cml
    block = cml[cml.index("qt6_generate_wayland_protocol_client_sources(plasmashell\n"):]
    block = block[:block.index(")")]
    assert "plasma-shell.xml" not in block


def test_the_placement_has_a_raye_test(tree):
    cml = (tree / "shell/raye-autotests/CMakeLists.txt").read_text()
    assert "add_test(NAME rayeosdplacement" in cml
    assert (tree / "shell/raye-autotests/tst_rayeosdplacement.cpp").exists()
    assert "namespace OsdPlacement" in (tree / "shell/osdplacement.h").read_text()
