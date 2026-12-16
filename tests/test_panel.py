"""Tests for the grouped sidebar panel metadata and entity coverage."""

from __future__ import annotations

import pytest
from homeassistant.const import CONF_HOST, CONF_PORT
from homeassistant.helpers import entity_registry as er
from pytest_homeassistant_custom_component.common import MockConfigEntry

from custom_components.aps_housestorage.const import DOMAIN
from custom_components.aps_housestorage.panel import (
    PANEL_LAYOUT,
    build_panel_info,
    iter_layout_fields,
)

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
async def test_panel_layout_covers_every_registered_entity(hass, mock_server):
    entry = await _setup(hass, mock_server)
    ent_reg = er.async_get(hass)
    prefix = f"{DEV_ID}_"
    registered: set[tuple[str, str]] = set()
    for registry_entry in er.async_entries_for_config_entry(ent_reg, entry.entry_id):
        assert registry_entry.unique_id.startswith(prefix)
        registered.add(
            (registry_entry.domain, registry_entry.unique_id[len(prefix) :])
        )

    layout_keys = set(iter_layout_fields(PANEL_LAYOUT))
    assert layout_keys == registered


@pytest.mark.parametrize("mock_server", [{"model": "ELT"}], indirect=True)
async def test_panel_info_groups_entities_and_grid_current_pair(hass, mock_server):
    await _setup(hass, mock_server)
    info = build_panel_info(hass)

    assert info["layout"]["controls"][0]["id"] == "energy_strategy"
    assert len(info["entries"]) == 1
    entry = info["entries"][0]
    assert entry["device"]["name"] == "APS ELT-15-380"
    assert entry["device"]["manufacturer"] == "APsystems"
    assert entry["device"]["serial_number"] == DEV_ID
    assert entry["limits"] == {
        "max_charge_power": 15000.0,
        "max_discharge_power": 15000.0,
    }

    entities = entry["entities"]
    assert entities["switch"]["grid_current_limit"] == _entity_id(
        hass, "switch", "grid_current_limit"
    )
    assert entities["number"]["grid_current"] == _entity_id(
        hass, "number", "grid_current"
    )
    assert entities["sensor"]["ac_power"] == _entity_id(hass, "sensor", "ac_power")
    assert entities["sensor"]["cls"] == _entity_id(hass, "sensor", "cls")
    assert "cls" not in entities.get("number", {})
    assert entities["sensor"]["alarm_detail"] == _entity_id(
        hass, "sensor", "alarm_detail"
    )

    pair = next(
        group
        for group in info["layout"]["controls"]
        if group["id"] == "grid_current_limit"
    )
    assert pair["mode"] == "pair"
    assert {(item["platform"], item["key"]) for item in pair["items"]} == {
        ("switch", "grid_current_limit"),
        ("number", "grid_current"),
    }

    diagnostics = {group["id"]: group for group in info["layout"]["diagnostics"]}
    assert diagnostics["alarms"]["kind"] == "alarms"
    assert len(diagnostics["alarms"]["items"]) == 14
    assert diagnostics["raw_alarm_words"]["kind"] == "raw_alarm"

    tou = next(
        group
        for group in info["layout"]["controls"]
        if group["id"] == "tou_schedule"
    )
    assert tou["kind"] == "tou"
    assert tou["items"] == [{"platform": "sensor", "key": "tou_schedule"}]
