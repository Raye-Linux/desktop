"""Signing in reloads the service manager only when that tells it something
(plasma-workspace/0009).

A rebase that drops this builds and runs fine and quietly makes every
sign-in slower again; one that drops the questions loses autostart changes.

    ./fetch-sources.sh && pytest tests/
"""
import re

import pytest

from conftest import needs_source

pytestmark = needs_source


@pytest.fixture
def startkde(patched):
    return patched("plasma-workspace") / "startkde"


def test_the_reload_is_asked_for_only_when_needed(startkde):
    source = (startkde / "startplasma.cpp").read_text()
    session = source[source.index("bool startPlasmaSession("):]
    assert re.search(r"if \(!systemdIsCurrent\(oldSystemdEnvironment\)\) \{\s+reloadSystemd\(\);", session)
    assert session.count("reloadSystemd();") == 1


def test_every_question_is_still_asked(startkde):
    source = (startkde / "startplasma.cpp").read_text()
    check = source[source.index("static bool systemdIsCurrent("):source.index("bool hasSystemdService(")]
    for question in ("startedJustNow", "sameAutostart", "nothingChanged", "unitPath.isEmpty()", "!oldEnvironment"):
        assert question in check, question


def test_the_environment_is_the_one_from_before_the_sync(startkde):
    main = (startkde / "startplasma-wayland.cpp").read_text()
    order = [main.index(text) for text in (
        "oldSystemdEnvironment = getSystemdEnvironment()", "syncDBusEnvironment()",
        "startPlasmaSession(true, oldSystemdEnvironment)")]
    assert order == sorted(order)


def test_the_questions_have_a_raye_test(startkde):
    assert "add_test(NAME rayemanagerfresh" in (startkde / "raye-autotests/CMakeLists.txt").read_text()
    assert "add_subdirectory(raye-autotests)" in (startkde / "CMakeLists.txt").read_text()
