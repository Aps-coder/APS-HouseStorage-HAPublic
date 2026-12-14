"""Writable /mode entities and error mapping."""

from __future__ import annotations

import pytest
from homeassistant.components.number import DOMAIN as NUMBER_DOMAIN
from homeassistant.components.number import SERVICE_SET_VALUE
from homeassistant.components.select import DOMAIN as SELECT_DOMAIN
from homeassistant.components.select import SERVICE_SELECT_OPTION
from homeassistant.components.switch import DOMAIN as SWITCH_DOMAIN
from homeassistant.components.switch import SERVICE_TURN_ON
from homeassistant.const import ATTR_ENTITY_ID, CONF_HOST, CONF_PORT
from homeassistant.exceptions import HomeAssistantError
from homeassistant.helpers import entity_registry as er
from homeassistant.helpers.aiohttp_client import async_get_clientsession
from pytest_homeassistant_custom_component.common import MockConfigEntry

from custom_components.aps_housestorage.const import DOMAIN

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


@pytest.mark.parametrize("mock_server", [{"model": "ELT"}], indirect=True)
async def test_set_mode_payload(hass, mock_server):
    await _setup(hass, mock_server)

    await hass.services.async_call(
        SELECT_DOMAIN,
        SERVICE_SELECT_OPTION,
        {ATTR_ENTITY_ID: _entity_id(hass, "select", "work_mode"), "option": "backup"},
        blocking=True,
    )

    state = await _mock_state(hass, mock_server)
    assert state["mode"]["energyStrategy"]["mode"] == "4"
    assert hass.states.get(_entity_id(hass, "select", "work_mode")).state == "backup"


@pytest.mark.parametrize("mock_server", [{"model": "ELT"}], indirect=True)
async def test_bus_must_not_go_below_dls(hass, mock_server):
    await _setup(hass, mock_server)
    entity_id = _entity_id(hass, "number", "bus")

    with pytest.raises(HomeAssistantError):
        await hass.services.async_call(
            NUMBER_DOMAIN,
            SERVICE_SET_VALUE,
            {ATTR_ENTITY_ID: entity_id, "value": 10},
            blocking=True,
        )

    state = await _mock_state(hass, mock_server)
    assert state["mode"]["energyStrategy"]["BUS"] == "20"


@pytest.mark.parametrize("mock_server", [{"model": "ELT"}], indirect=True)
async def test_number_and_switch_payloads(hass, mock_server):
    await _setup(hass, mock_server)

    await hass.services.async_call(
        NUMBER_DOMAIN,
        SERVICE_SET_VALUE,
        {ATTR_ENTITY_ID: _entity_id(hass, "number", "bus"), "value": 30},
        blocking=True,
    )
    await hass.services.async_call(
        SWITCH_DOMAIN,
        SERVICE_TURN_ON,
        {ATTR_ENTITY_ID: _entity_id(hass, "switch", "zero_export")},
        blocking=True,
    )
    await hass.services.async_call(
        NUMBER_DOMAIN,
        SERVICE_SET_VALUE,
        {ATTR_ENTITY_ID: _entity_id(hass, "number", "ze_power"), "value": 5000},
        blocking=True,
    )

    mode = (await _mock_state(hass, mock_server))["mode"]
    assert mode["energyStrategy"]["BUS"] == "30"
    assert mode["zeroExport"]["ZE"] == "1"
    assert mode["zeroExport"]["ZEI"]["P"] == "5000"


@pytest.mark.parametrize("mock_server", [{"model": "ELT", "busy": True}], indirect=True)
async def test_busy_set_raises_and_keeps_state(hass, mock_server):
    await _setup(hass, mock_server)

    with pytest.raises(HomeAssistantError):
        await hass.services.async_call(
            SELECT_DOMAIN,
            SERVICE_SELECT_OPTION,
            {
                ATTR_ENTITY_ID: _entity_id(hass, "select", "work_mode"),
                "option": "ai",
            },
            blocking=True,
        )

    assert (await _mock_state(hass, mock_server))["mode"]["energyStrategy"][
        "mode"
    ] == "2"


@pytest.mark.parametrize(
    "mock_server", [{"model": "ELT", "fail-write": True}], indirect=True
)
async def test_persist_failure_raises(hass, mock_server):
    await _setup(hass, mock_server)

    with pytest.raises(HomeAssistantError):
        await hass.services.async_call(
            SWITCH_DOMAIN,
            SERVICE_TURN_ON,
            {ATTR_ENTITY_ID: _entity_id(hass, "switch", "eco")},
            blocking=True,
        )
