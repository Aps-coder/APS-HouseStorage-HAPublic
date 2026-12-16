"""Time-of-use schedule validation and service tests."""

from __future__ import annotations

import pytest
from homeassistant.components.select import DOMAIN as SELECT_DOMAIN
from homeassistant.components.select import SERVICE_SELECT_OPTION
from homeassistant.const import ATTR_ENTITY_ID, CONF_HOST, CONF_PORT
from homeassistant.exceptions import HomeAssistantError
from homeassistant.helpers import entity_registry as er
from homeassistant.helpers.aiohttp_client import async_get_clientsession
from pytest_homeassistant_custom_component.common import MockConfigEntry

from custom_components.aps_housestorage.const import DOMAIN
from custom_components.aps_housestorage.tou import TouValidationError, build_tmi

DEV_ID = "A1B2C3D4E5F6"


async def _setup(hass, server: dict) -> MockConfigEntry:
    entry = MockConfigEntry(
        domain=DOMAIN,
        title="APS test",
        data={CONF_HOST: server["host"], CONF_PORT: server["port"]},
        unique_id=DEV_ID,
    )
    entry.add_to_hass(hass)
    assert await hass.config_entries.async_setup(entry.entry_id)
    await hass.async_block_till_done()
    return entry


def _entity_id(hass, platform: str, key: str) -> str:
    registry = er.async_get(hass)
    entity_id = registry.async_get_entity_id(platform, DOMAIN, f"{DEV_ID}_{key}")
    assert entity_id, f"entity {platform}.{key} not registered"
    return entity_id


async def _mock_state(hass, server: dict) -> dict:
    session = async_get_clientsession(hass)
    async with session.get(
        f"http://{server['host']}:{server['port']}/__state"
    ) as resp:
        return await resp.json()


async def _set_tou(hass, groups: list[dict], **extra) -> None:
    await hass.services.async_call(
        DOMAIN,
        "set_tou_schedule",
        {"groups": groups, **extra},
        blocking=True,
    )
    await hass.async_block_till_done()


def test_build_tmi_maps_groups_to_wire_contract():
    groups = [
        {
            "enabled": True,
            "weekdays": [5, 1, 3, 1],
            "slots": [
                {
                    "start": "00:00",
                    "end": "08:00",
                    "mode": "charge",
                    "power": 3000,
                    "grid_charge": True,
                },
                {
                    "start": "08:00",
                    "end": "11:00",
                    "mode": "discharge",
                    "power": -1000,
                    "grid_discharge": False,
                },
                {
                    "start": "11:00",
                    "end": "24:00",
                    "mode": "self_use",
                    "grid_charge": True,
                },
            ],
        },
        {"enabled": False, "weekdays": ["6", 7], "slots": []},
    ]

    assert build_tmi(groups) == [
        {
            "E": "1",
            "W": [1, 3, 5],
            "TM": [
                {"T": "00000800", "F": "1", "FI": {"P": "3000", "GC": 1}},
                {"T": "08001100", "F": "2", "FI": {"P": "-1000", "GD": 0}},
                {"T": "11002400", "F": "3", "FI": {}},
            ],
        },
        {"E": "0", "W": [6, 7], "TM": []},
    ]


def test_build_tmi_accepts_empty_schedule():
    assert build_tmi([]) == []


def test_build_tmi_honors_reported_power_limits():
    def group(power: int) -> list[dict]:
        mode = "discharge" if power < 0 else "charge"
        return [
            {
                "enabled": True,
                "weekdays": [1],
                "slots": [
                    {
                        "start": "08:00",
                        "end": "12:00",
                        "mode": mode,
                        "power": power,
                    }
                ],
            }
        ]

    assert build_tmi(group(3680), max_charge_power=3680, max_discharge_power=3680)
    assert build_tmi(group(-3680), max_charge_power=3680, max_discharge_power=3680)
    with pytest.raises(TouValidationError):
        build_tmi(group(3681), max_charge_power=3680, max_discharge_power=3680)
    with pytest.raises(TouValidationError):
        build_tmi(group(-3681), max_charge_power=3680, max_discharge_power=3680)


@pytest.mark.parametrize(
    "groups",
    [
        "not-a-list",
        [{"weekdays": [1], "slots": []}] * 25,
        [{"enabled": "yes", "weekdays": [1], "slots": []}],
        [{"enabled": True, "weekdays": "1,2", "slots": []}],
        [{"enabled": True, "weekdays": [0], "slots": []}],
        [{"enabled": True, "weekdays": [8], "slots": []}],
        [{"enabled": True, "weekdays": [True], "slots": []}],
        [{"enabled": True, "weekdays": [1], "slots": {}}],
        [{"enabled": True, "weekdays": [1], "slots": [{}] * 25}],
        [{"enabled": True, "weekdays": [1], "slots": [{"end": "08:00", "mode": "charge"}]}],
        [{"enabled": True, "weekdays": [1], "slots": [{"start": "8:00", "end": "08:00", "mode": "charge"}]}],
        [{"enabled": True, "weekdays": [1], "slots": [{"start": "2400", "end": "24:00", "mode": "charge"}]}],
        [{"enabled": True, "weekdays": [1], "slots": [{"start": "08:00", "end": "24:01", "mode": "charge"}]}],
        [{"enabled": True, "weekdays": [1], "slots": [{"start": "08:00", "end": "08:00", "mode": "charge"}]}],
        [{"enabled": True, "weekdays": [1], "slots": [{"start": "12:00", "end": "08:00", "mode": "charge"}]}],
        [{"enabled": True, "weekdays": [1], "slots": [{"start": "08:60", "end": "09:00", "mode": "charge"}]}],
        [{"enabled": True, "weekdays": [1], "slots": [{"start": "08:00", "end": "12:00", "mode": "hold"}]}],
        [{"enabled": True, "weekdays": [1], "slots": [{"start": "08:00", "end": "12:00", "mode": "charge", "power": 6001}]}],
        [{"enabled": True, "weekdays": [1], "slots": [{"start": "08:00", "end": "12:00", "mode": "discharge", "power": -6001}]}],
        [{"enabled": True, "weekdays": [1], "slots": [{"start": "08:00", "end": "12:00", "mode": "charge", "power": True}]}],
        [{"enabled": True, "weekdays": [1], "slots": [{"start": "08:00", "end": "12:00", "mode": "charge", "power": 1.5}]}],
        [{"enabled": True, "weekdays": [1], "slots": [{"start": "08:00", "end": "12:00", "mode": "charge", "grid_charge": 1}]}],
        [{"enabled": True, "weekdays": [1], "slots": [{"start": "08:00", "end": "12:00", "mode": "charge", "enabeld": True}]}],
        [{"enabled": True, "weekdays": [1], "slots": [], "slot": []}],
    ],
)
def test_build_tmi_rejects_invalid_input(groups):
    with pytest.raises(TouValidationError):
        build_tmi(groups)


@pytest.mark.parametrize("mock_server", [{"model": "ELT"}], indirect=True)
async def test_set_tou_schedule_service_replaces_schedule(hass, mock_server):
    await _setup(hass, mock_server)

    await hass.services.async_call(
        SELECT_DOMAIN,
        SERVICE_SELECT_OPTION,
        {
            ATTR_ENTITY_ID: _entity_id(hass, "select", "work_mode"),
            "option": "time_of_use",
        },
        blocking=True,
    )

    groups = [
        {
            "enabled": True,
            "weekdays": [1, 2, 3, 4, 5],
            "slots": [
                {
                    "start": "00:00",
                    "end": "08:00",
                    "mode": "charge",
                    "power": 3000,
                    "grid_charge": True,
                },
                {
                    "start": "08:00",
                    "end": "11:00",
                    "mode": "discharge",
                    "power": -1000,
                    "grid_discharge": False,
                },
                {
                    "start": "11:00",
                    "end": "24:00",
                    "mode": "self_use",
                },
            ],
        },
        {
            "enabled": True,
            "weekdays": [6, 7],
            "slots": [
                {
                    "start": "18:00",
                    "end": "22:00",
                    "mode": "charge",
                    "power": 1200,
                    "grid_charge": False,
                }
            ],
        },
    ]
    expected = build_tmi(groups)

    await _set_tou(hass, groups)
    state = await _mock_state(hass, mock_server)
    assert state["mode"]["energyStrategy"]["mode"] == "3"
    assert state["mode"]["energyStrategy"]["TMI"] == expected
    sensor_id = _entity_id(hass, "sensor", "tou_schedule")
    sensor = hass.states.get(sensor_id)
    assert sensor.state == "2"
    assert sensor.attributes["groups"] == expected

    one_group = [groups[1]]
    await _set_tou(hass, one_group)
    state = await _mock_state(hass, mock_server)
    assert state["mode"]["energyStrategy"]["TMI"] == build_tmi(one_group)
    assert hass.states.get(sensor_id).state == "1"

    await _set_tou(hass, [])
    state = await _mock_state(hass, mock_server)
    assert state["mode"]["energyStrategy"]["TMI"] == []
    sensor = hass.states.get(sensor_id)
    assert sensor.state == "0"
    assert sensor.attributes["groups"] == []


@pytest.mark.parametrize("mock_server", [{"model": "ELT"}], indirect=True)
async def test_set_tou_schedule_validation_error_keeps_device_state(
    hass, mock_server
):
    await _setup(hass, mock_server)
    before = (await _mock_state(hass, mock_server))["mode"]["energyStrategy"]["TMI"]
    sensor_id = _entity_id(hass, "sensor", "tou_schedule")
    before_count = hass.states.get(sensor_id).state

    with pytest.raises(HomeAssistantError):
        await _set_tou(
            hass,
            [
                {
                    "enabled": True,
                    "weekdays": [1],
                    "slots": [
                        {
                            "start": "12:00",
                            "end": "08:00",
                            "mode": "charge",
                            "power": 1000,
                        }
                    ],
                }
            ],
        )

    assert (await _mock_state(hass, mock_server))["mode"]["energyStrategy"]["TMI"] == before
    assert hass.states.get(sensor_id).state == before_count


@pytest.mark.parametrize("mock_server", [{"model": "ELT", "busy": True}], indirect=True)
async def test_set_tou_schedule_busy_maps_to_error(hass, mock_server):
    await _setup(hass, mock_server)
    before = (await _mock_state(hass, mock_server))["mode"]["energyStrategy"]["TMI"]

    with pytest.raises(HomeAssistantError, match="busy"):
        await _set_tou(
            hass,
            [
                {
                    "enabled": True,
                    "weekdays": [1],
                    "slots": [
                        {
                            "start": "08:00",
                            "end": "12:00",
                            "mode": "self_use",
                        }
                    ],
                }
            ],
        )

    assert (await _mock_state(hass, mock_server))["mode"]["energyStrategy"]["TMI"] == before


@pytest.mark.parametrize("mock_server", [{"model": "ELT"}], indirect=True)
async def test_set_tou_schedule_uses_device_power_limits(hass, mock_server):
    entry = await _setup(hass, mock_server)
    max_power = entry.runtime_data.devices["max_charge_power"]
    assert max_power == 15000

    def groups(power: int) -> list[dict]:
        return [
            {
                "enabled": True,
                "weekdays": [1],
                "slots": [
                    {
                        "start": "08:00",
                        "end": "12:00",
                        "mode": "charge",
                        "power": power,
                    }
                ],
            }
        ]

    with pytest.raises(HomeAssistantError):
        await _set_tou(hass, groups(max_power + 1))

    await _set_tou(hass, groups(max_power))
    state = await _mock_state(hass, mock_server)
    assert state["mode"]["energyStrategy"]["TMI"][0]["TM"][0]["FI"]["P"] == "15000"
