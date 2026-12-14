"""Entity values created from a live mock board."""

from __future__ import annotations

import pytest
from homeassistant.components.select import DOMAIN as SELECT_DOMAIN
from homeassistant.components.select import SERVICE_SELECT_OPTION
from homeassistant.const import ATTR_ENTITY_ID, CONF_HOST, CONF_PORT
from homeassistant.helpers import entity_registry as er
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


@pytest.mark.parametrize("mock_server", [{"model": "ELT"}], indirect=True)
async def test_sensor_states(hass, mock_server):
    await _setup(hass, mock_server)

    state = hass.states.get(_entity_id(hass, "sensor", "ac_power"))
    assert state is not None
    assert float(state.state) == 1234.5
    assert state.attributes["unit_of_measurement"] == "W"

    state = hass.states.get(_entity_id(hass, "sensor", "grid_frequency"))
    assert float(state.state) == 50.01

    state = hass.states.get(_entity_id(hass, "sensor", "energy_imp"))
    assert float(state.state) == 1234.567

    state = hass.states.get(_entity_id(hass, "sensor", "pv_power"))
    assert float(state.state) == 2100.0

    state = hass.states.get(_entity_id(hass, "sensor", "parallel_role"))
    assert state.state in ("single", "master", "slave")


@pytest.mark.parametrize("mock_server", [{"model": "ELS"}], indirect=True)
async def test_binary_and_select_states(hass, mock_server):
    await _setup(hass, mock_server)

    state = hass.states.get(_entity_id(hass, "binary_sensor", "alarm_bat_overtemp"))
    assert state is not None and state.state == "off"

    state = hass.states.get(_entity_id(hass, "binary_sensor", "meter_grid_online"))
    assert state is not None

    select = _entity_id(hass, "select", "work_mode")
    state = hass.states.get(select)
    assert state is not None
    assert state.state == "self_consumption"


@pytest.mark.parametrize("mock_server", [{"model": "ELS"}], indirect=True)
async def test_els_alarm_layout_not_padded_to_elt(hass, mock_server):
    """ELS keeps its 64/32/64 layout; padding it to ELT would shift bits."""

    entry = await _setup(hass, mock_server)
    detail = entry.runtime_data.coordinator.data["alarmdetail"]
    assert detail["layout"] == [64, 32, 64]
    assert [len(word) for word in detail["words"]] == [16, 8, 16]


@pytest.mark.parametrize("mock_server", [{"model": "ELT"}], indirect=True)
async def test_select_mode_writes_and_refreshes(hass, mock_server):
    await _setup(hass, mock_server)
    select = _entity_id(hass, "select", "work_mode")

    await hass.services.async_call(
        SELECT_DOMAIN,
        SERVICE_SELECT_OPTION,
        {ATTR_ENTITY_ID: select, "option": "time_of_use"},
        blocking=True,
    )

    assert hass.states.get(select).state == "time_of_use"
    state = hass.states.get(_entity_id(hass, "sensor", "system_status"))
    assert state.state != "unknown"
