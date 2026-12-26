"""The entities: which exist, and what they say. Review of 2026-11-18.

Built by each platform's own `async_setup_entry` on the stand-ins of hastub,
fed by a coordinator whose data the test sets.
"""

from __future__ import annotations

import asyncio
from types import SimpleNamespace

import hastub  # noqa: F401  (before custom_components)

from custom_components.terrier import (
    binary_sensor,
    button,
    coordinator,
    light,
    number,
    select,
    sensor,
    switch,
    update,
)
from custom_components.terrier.const import COLOURS

A, B = "0019dbdeadbe", "0019dbfeed11"


def _rabbit(**extra):
    return {"name": "Nabi", "online": True, "config": {}, **extra}


class Entry:
    def __init__(self, data):
        client = SimpleNamespace(base_url="https://example.com")
        self.runtime_data = coordinator.TerrierCoordinator(None, None, client)
        self.runtime_data.data = data
        self.unloads = []

    def async_on_unload(self, fn):
        self.unloads.append(fn)


def _setup(platform, data):
    entry = Entry(data)
    added: list = []
    asyncio.run(platform.async_setup_entry(None, entry, added.extend))
    return entry, added


# --- M7 ---------------------------------------------------------------------
def test_a_rabbit_adopted_later_gets_its_entities():
    entry, added = _setup(binary_sensor, {A: _rabbit()})
    assert [e.unique_id for e in added] == [f"{A}_breathing"]
    entry.runtime_data.data = {A: _rabbit(), B: _rabbit()}
    entry.runtime_data.async_update_listeners()
    assert [e.unique_id for e in added] == [f"{A}_breathing", f"{B}_breathing"]
    entry.runtime_data.async_update_listeners()
    assert len(added) == 2, "nothing is added twice"


def test_the_mood_sensor_appears_when_the_mood_is_turned_on():
    entry, added = _setup(sensor, {A: _rabbit(mood={"enabled": False})})
    assert f"{A}_mood" not in {e.unique_id for e in added}
    entry.runtime_data.data = {A: _rabbit(mood={"enabled": True, "mood": 60})}
    entry.runtime_data.async_update_listeners()
    assert f"{A}_mood" in {e.unique_id for e in added}


def test_every_platform_adds_through_the_listener():
    for platform in (switch, select, light):
        entry, added = _setup(platform, {})
        assert added == []
        entry.runtime_data.data = {A: _rabbit()}
        entry.runtime_data.async_update_listeners()
        assert added, platform.__name__


# --- M1 ---------------------------------------------------------------------
def _light(colour):
    _entry, added = _setup(light, {A: _rabbit(config={"nightlight_colour": colour})})
    return added[0]


def test_the_light_shows_every_colour_the_belly_has():
    for name, rgb in COLOURS.items():
        assert _light(name).rgb_color == rgb, name


def test_the_light_shows_an_older_name_as_what_the_belly_shows():
    assert _light("warm").rgb_color == COLOURS["red"]
    assert _light("sky").rgb_color == COLOURS["cyan"]
    assert _light("orange").extra_state_attributes["colour"] == "red"


def test_the_colour_select_shows_a_stored_cyan():
    _entry, added = _setup(select, {A: _rabbit(config={"nightlight_colour": "cyan"})})
    colour = next(e for e in added if e.unique_id == f"{A}_nightlight_colour")
    assert colour.current_option == "cyan"
    assert "sky" not in colour._attr_options
    assert "orange" not in colour._attr_options


# --- L3 ---------------------------------------------------------------------
def test_the_breathing_sensor_does_not_record_the_address():
    _entry, added = _setup(binary_sensor, {A: _rabbit(last_ip="81.2.69.142")})
    assert "81.2.69.142" not in str(added[0].extra_state_attributes)


# --- L9 ---------------------------------------------------------------------
def test_the_device_carries_its_mac_as_the_registry_writes_it():
    _entry, added = _setup(binary_sensor, {A: _rabbit()})
    assert added[0].device_info["connections"] == {("mac", "00:19:db:de:ad:be")}


def test_the_volume_and_the_tai_chi_are_there_but_no_volume_on_a_karotz():
    _, added = _setup(number, {A: _rabbit(), B: _rabbit(config={"hw": "karotz"})})
    ids = {e.unique_id for e in added}
    assert f"{A}_volume" in ids and f"{B}_volume" not in ids
    vol = next(e for e in added if e.unique_id == f"{A}_volume")
    assert vol.native_value == 100.0  # never set: the loudest
    _, added = _setup(button, {A: _rabbit()})
    assert f"{A}_taichi" in {e.unique_id for e in added}


def test_a_rabbit_gets_only_what_its_kind_can_do():
    """The Terrier lists it under "unavailable" (2026-11-27)."""
    v1 = _rabbit(
        unavailable=[
            "api_nose",
            "api_counter",
            "api_volume",
            "api_nightlight",
            "api_now",
            "api_radio",
            "api_compliment",
        ]
    )
    kz = _rabbit(unavailable=["api_nose", "api_counter", "api_volume"])
    ids = set()
    for platform in (select, number, light, button):
        _, added = _setup(platform, {A: v1, B: kz})
        ids |= {e.unique_id for e in added}
    assert (
        f"{A}_nose" not in ids
        and f"{A}_nightlight" not in ids
        and f"{A}_taichi" not in ids
    )
    assert f"{A}_wake" in ids  # sleep: every kind
    assert (
        f"{B}_nose" not in ids
        and f"{B}_counter" not in ids
        and f"{B}_nightlight" in ids
    )


def test_an_older_terrier_that_says_nothing_offers_everything():
    _, added = _setup(select, {A: _rabbit()})
    assert f"{A}_nose" in {e.unique_id for e in added}


# --- updates (a user, 2026-12-20: « pouvoir la faire depuis HA ») ----------
def _fw(**extra):
    return {
        "updatable": True,
        "version": "1.2.1.0",
        "os": None,
        "offer": {"ok": True, "name": "1.2.2.0", "label": "Naboot 1.2.2.0"},
        **extra,
    }


def test_an_update_shows_with_its_versions():
    _, added = _setup(update, {A: _rabbit(firmware=_fw()), B: _rabbit(firmware=None)})
    assert [e.unique_id for e in added] == [f"{A}_firmware"]
    fw = added[0]
    assert (fw.installed_version, fw.latest_version) == ("1.2.1.0", "1.2.2.0")
    assert fw.release_url == f"https://example.com/rabbit/{A}"


def test_up_to_date_when_nothing_is_offered():
    _, added = _setup(update, {A: _rabbit(firmware=_fw(offer={"ok": False}))})
    assert added[0].latest_version == added[0].installed_version


def test_the_install_button_needs_the_tokens_update_box():
    entry, added = _setup(update, {A: _rabbit(firmware=_fw())})
    assert not added[0].supported_features
    entry.runtime_data.acts = ["read", "update"]
    assert added[0].supported_features == update.UpdateEntityFeature.INSTALL


def test_a_karotz_has_its_system_apart():
    _, added = _setup(update, {A: _rabbit(firmware=_fw(os="1.0.1", os_offer="1.0.2"))})
    os_ = next(e for e in added if e.unique_id == f"{A}_terrier_os")
    assert (os_.installed_version, os_.latest_version) == ("1.0.1", "1.0.2")


def test_installing_presses_the_terriers_button():
    pressed = []

    async def press(mac):
        pressed.append(mac)
        return {"ok": True}

    entry, added = _setup(update, {A: _rabbit(firmware=_fw())})
    entry.runtime_data.client.update = press
    asyncio.run(added[0].async_install(None, False))
    assert pressed == [A]


def test_the_ears_show_where_they_are():
    # A member, 2026-12-26: see the ears in Home Assistant, not only move them.
    _entry, added = _setup(
        sensor, {A: _rabbit(ears={"left": 10, "right": 3, "at": 1798290000})}
    )
    by = {e.unique_id: e for e in added}
    assert by[f"{A}_ear_left"].native_value == 10
    assert by[f"{A}_ear_right"].native_value == 3
    assert by[f"{A}_ear_left"].extra_state_attributes == {
        "moved_at": "2026-12-26T13:00:00+00:00"
    }


def test_ears_never_moved_are_unknown():
    _entry, added = _setup(sensor, {A: _rabbit(ears=None)})
    by = {e.unique_id: e for e in added}
    assert by[f"{A}_ear_left"].native_value is None
    assert by[f"{A}_ear_right"].extra_state_attributes == {"moved_at": None}
