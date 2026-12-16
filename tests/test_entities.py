"""Entity values created from a live mock board."""

from __future__ import annotations

import pytest
from homeassistant.components.select import DOMAIN as SELECT_DOMAIN
from homeassistant.components.select import SERVICE_SELECT_OPTION
from homeassistant.const import ATTR_ENTITY_ID, CONF_HOST, CONF_PORT
from homeassistant.helpers import device_registry as dr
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

    state = hass.states.get(_entity_id(hass, "sensor", "cls"))
    assert state is not None
    assert float(state.state) == 95.0
    assert state.attributes["unit_of_measurement"] == "%"
    assert er.async_get(hass).async_get_entity_id(
        "number", DOMAIN, f"{DEV_ID}_cls"
    ) is None

    state = hass.states.get(_entity_id(hass, "sensor", "load_power"))
    assert state is not None
    assert float(state.state) == 3041.0
    assert state.attributes["unit_of_measurement"] == "W"

    state = hass.states.get(_entity_id(hass, "sensor", "energy_charge"))
    assert float(state.state) == 357.9

    state = hass.states.get(_entity_id(hass, "sensor", "energy_discharge"))
    assert float(state.state) == 480.1

    state = hass.states.get(_entity_id(hass, "sensor", "load_phases"))
    assert state is not None
    assert float(state.state) == 3.0
    assert state.attributes["v"] == [230.5, 230.6, 230.8]
    assert state.attributes["p"] == [1012.0, 991.0, 1038.0]
    assert state.attributes["phase_labels"] == ["A", "B", "C"]

    state = hass.states.get(_entity_id(hass, "number", "ze_power"))
    assert state.attributes["max"] == 15000.0
    state = hass.states.get(_entity_id(hass, "number", "ps_power"))
    assert state.attributes["min"] == -15000.0
    assert state.attributes["max"] == 15000.0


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
async def test_single_device_grouped_entity_names(hass, mock_server):
    entry = await _setup(hass, mock_server)

    dev_reg = dr.async_get(hass)
    ent_reg = er.async_get(hass)
    root = dev_reg.async_get_device(identifiers={(DOMAIN, DEV_ID)})
    assert root is not None
    assert root.name == "APS ELT-15-380"
    assert dr.async_entries_for_config_entry(dev_reg, entry.entry_id) == [root]

    for registry_entry in er.async_entries_for_config_entry(
        ent_reg, entry.entry_id
    ):
        assert registry_entry.device_id == root.id

    assert (
        hass.states.get(_entity_id(hass, "switch", "grid_current_limit")).attributes[
            "friendly_name"
        ]
        == "Grid current limit · Enable"
    )
    assert (
        hass.states.get(_entity_id(hass, "number", "grid_current")).attributes[
            "friendly_name"
        ]
        == "Grid current limit · Value"
    )
    assert (
        hass.states.get(_entity_id(hass, "sensor", "modbus_addr")).attributes[
            "friendly_name"
        ]
        == "Modbus · Address"
    )
    assert (
        hass.states.get(_entity_id(hass, "sensor", "ac_power")).attributes[
            "friendly_name"
        ]
        == "Real-time data · AC power"
    )
    assert (
        hass.states.get(_entity_id(hass, "sensor", "energy_imp")).attributes[
            "friendly_name"
        ]
        == "Energy totals · Grid import"
    )
    assert _entity_id(hass, "select", "work_mode") == "select.work_mode"
    assert _entity_id(hass, "sensor", "bat_soc") == "sensor.bat_soc"
    assert ent_reg.async_get_entity_id("sensor", DOMAIN, f"{DEV_ID}_bat_power") is None
    assert ent_reg.async_get_entity_id("number", DOMAIN, f"{DEV_ID}_max_soc") is None
    for key in ("cell_v_max", "cell_v_min", "cell_t_max", "cell_t_min", "energy_gce"):
        assert ent_reg.async_get_entity_id("sensor", DOMAIN, f"{DEV_ID}_{key}") is None


@pytest.mark.parametrize("mock_server", [{"model": "ELT"}], indirect=True)
async def test_legacy_module_devices_and_removed_entities_cleaned(hass, mock_server):
    entry = MockConfigEntry(
        domain=DOMAIN,
        title="APS test",
        data={CONF_HOST: mock_server["host"], CONF_PORT: mock_server["port"]},
        unique_id=DEV_ID,
    )
    entry.add_to_hass(hass)
    dev_reg = dr.async_get(hass)
    legacy_device = dev_reg.async_get_or_create(
        config_entry_id=entry.entry_id,
        identifiers={(DOMAIN, f"{DEV_ID}_modbus")},
        name="ELT-15-380 Modbus",
    )
    ent_reg = er.async_get(hass)
    removed_keys = (
        ("sensor", "bat_power"),
        ("number", "max_soc"),
        ("number", "cls"),
        ("sensor", "cell_v_max"),
        ("sensor", "cell_v_min"),
        ("sensor", "cell_t_max"),
        ("sensor", "cell_t_min"),
        ("sensor", "energy_gce"),
        ("sensor", "energy_oce"),
        ("sensor", "energy_gde"),
        ("sensor", "energy_ode"),
    )
    for platform, key in removed_keys:
        ent_reg.async_get_or_create(
            platform, DOMAIN, f"{DEV_ID}_{key}", config_entry=entry
        )

    assert await hass.config_entries.async_setup(entry.entry_id)
    await hass.async_block_till_done()

    assert dev_reg.async_get(legacy_device.id) is None
    for platform, key in removed_keys:
        assert (
            ent_reg.async_get_entity_id(platform, DOMAIN, f"{DEV_ID}_{key}") is None
        ), f"{platform}.{key} should have been cleaned up"
    assert ent_reg.async_get_entity_id("sensor", DOMAIN, f"{DEV_ID}_cls") is not None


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
