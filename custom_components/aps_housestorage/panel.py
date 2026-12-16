"""Sidebar panel for the grouped APS HouseStorage UI."""

from __future__ import annotations

from collections.abc import Iterator
from pathlib import Path
from typing import Any

import voluptuous as vol

from homeassistant.components import panel_custom, websocket_api
from homeassistant.components.http import StaticPathConfig
from homeassistant.config_entries import ConfigEntry, ConfigEntryState
from homeassistant.core import HomeAssistant, callback
from homeassistant.helpers import entity_registry as er

from .const import DOMAIN
from .entity import power_limits

PANEL_URL_PATH = DOMAIN
PANEL_STATIC_URL = f"/{DOMAIN}_static"
PANEL_JS_FILE = "aps-panel.js"
PANEL_WEBCOMPONENT = "aps-housestorage-panel"


def _field(platform: str, key: str) -> dict[str, str]:
    return {"platform": platform, "key": key}


PANEL_LAYOUT: dict[str, Any] = {
    "status": [
        _field("sensor", "system_status"),
        _field("sensor", "grid_status"),
        _field("sensor", "pcs_status"),
        _field("sensor", "bat_soc"),
        _field("sensor", "bat_temp"),
    ],
    "controls": [
        {
            "id": "energy_strategy",
            "items": [
                _field("select", "work_mode"),
                _field("switch", "eco"),
                _field("number", "dls"),
                _field("number", "bus"),
                _field("sensor", "cls"),
            ],
        },
        {
            "id": "grid_current_limit",
            "mode": "pair",
            "items": [
                _field("switch", "grid_current_limit"),
                _field("number", "grid_current"),
            ],
        },
        {
            "id": "zero_export",
            "items": [
                _field("switch", "zero_export"),
                _field("number", "ze_power"),
                _field("sensor", "zero_export_windows"),
            ],
        },
        {
            "id": "peak_shaving",
            "items": [
                _field("switch", "peak_shaving"),
                _field("number", "ps_power"),
                _field("sensor", "peak_shaving_windows"),
            ],
        },
        {
            "id": "tou_schedule",
            "kind": "tou",
            "items": [_field("sensor", "tou_schedule")],
        },
    ],
    "realtime": [
        _field("sensor", "ac_power"),
        _field("sensor", "load_power"),
        _field("sensor", "pv_power"),
        _field("sensor", "grid_frequency"),
        _field("sensor", "power_factor"),
        _field("sensor", "bat_soc"),
        _field("sensor", "bat_temp"),
        _field("sensor", "grid_status"),
        _field("sensor", "pcs_status"),
    ],
    "realtime_details": [
        _field("sensor", "soh"),
        _field("sensor", "pack_count"),
        _field("sensor", "load_phases"),
        _field("sensor", "reactive_power"),
        _field("sensor", "apparent_power"),
        _field("sensor", "grid_pv_power"),
        _field("sensor", "gen_pv_power"),
        _field("sensor", "generator_power"),
        _field("sensor", "box_power"),
        _field("sensor", "eps"),
        _field("sensor", "controller_mode"),
        _field("sensor", "dev_temp"),
        _field("sensor", "system_status"),
    ],
    "energies": [
        _field("sensor", "energy_imp"),
        _field("sensor", "energy_exp"),
        _field("sensor", "energy_charge"),
        _field("sensor", "energy_discharge"),
        _field("sensor", "energy_gpie"),
        _field("sensor", "energy_gpex"),
        _field("sensor", "energy_opie"),
        _field("sensor", "energy_opex"),
        _field("sensor", "energy_gen"),
        _field("sensor", "energy_load"),
    ],
    "diagnostics": [
        {
            "id": "system_init",
            "items": [
                _field("sensor", "system_status"),
                _field("sensor", "init_status"),
                _field("sensor", "init_step"),
            ],
        },
        {
            "id": "meter",
            "items": [
                _field("sensor", "meter_grid_type"),
                _field("sensor", "meter_pv_type"),
                _field("sensor", "meter_gen_type"),
                _field("binary_sensor", "meter_grid_online"),
                _field("binary_sensor", "meter_pv_online"),
                _field("binary_sensor", "meter_gen_online"),
            ],
        },
        {
            "id": "ems",
            "items": [
                _field("sensor", "ems_mode"),
                _field("sensor", "ems_set_power"),
                _field("sensor", "ems_charge_max"),
                _field("sensor", "ems_discharge_max"),
            ],
        },
        {
            "id": "parallel",
            "items": [
                _field("sensor", "parallel_role"),
                _field("sensor", "parallel_devices"),
            ],
        },
        {
            "id": "modbus_generator",
            "items": [
                _field("sensor", "modbus_addr"),
                _field("sensor", "modbus_method"),
                _field("sensor", "modbus_baud"),
                _field("sensor", "modbus_power"),
                _field("binary_sensor", "modbus_rs485"),
                _field("binary_sensor", "modbus_lan"),
                _field("sensor", "generator_grid_source"),
                _field("sensor", "generator_work_status"),
                _field("binary_sensor", "generator_enabled"),
            ],
        },
        {
            "id": "control_panel",
            "items": [
                _field("sensor", "panel_index"),
                _field("sensor", "panel_schedule"),
                _field("sensor", "tou_schedule"),
                _field("select", "ai_offline"),
            ],
        },
        {
            "id": "alarms",
            "kind": "alarms",
            "items": [
                _field("binary_sensor", "alarm_bat_overtemp"),
                _field("binary_sensor", "alarm_bat_undertemp"),
                _field("binary_sensor", "alarm_bat_comm_err"),
                _field("binary_sensor", "alarm_bat_overvolt"),
                _field("binary_sensor", "alarm_bat_undervolt"),
                _field("binary_sensor", "alarm_bat_overcur"),
                _field("binary_sensor", "alarm_bat_ie"),
                _field("binary_sensor", "alarm_dev_temp"),
                _field("binary_sensor", "alarm_dev_sys_err"),
                _field("binary_sensor", "alarm_bat_shutdown"),
                _field("binary_sensor", "alarm_grid_anomaly"),
                _field("binary_sensor", "alarm_offgrid_overcur"),
                _field("binary_sensor", "alarm_offgrid_shortcir"),
                _field("binary_sensor", "alarm_bat_cal"),
            ],
        },
        {
            "id": "raw_alarm_words",
            "kind": "raw_alarm",
            "items": [_field("sensor", "alarm_detail")],
        },
    ],
}


def iter_layout_fields(layout: dict[str, Any] | None = None) -> Iterator[tuple[str, str]]:
    """Yield every (platform, key) referenced by the panel layout."""

    layout = PANEL_LAYOUT if layout is None else layout
    for item in layout["status"]:
        yield item["platform"], item["key"]
    for group in layout["controls"]:
        for item in group["items"]:
            yield item["platform"], item["key"]
    for section in ("realtime", "realtime_details", "energies"):
        for item in layout[section]:
            yield item["platform"], item["key"]
    for group in layout["diagnostics"]:
        for item in group["items"]:
            yield item["platform"], item["key"]


def _device_payload(devices: dict[str, Any]) -> dict[str, str]:
    dev_id = str(devices.get("dev_id", "unknown"))
    versions = devices.get("versions") or {}
    model = str(devices.get("type") or "")
    return {
        "name": f"APS {model or dev_id}",
        "manufacturer": str(devices.get("manufacturer") or "APsystems"),
        "model": model,
        "sw_version": str(versions.get("model1") or devices.get("dev_ver") or ""),
        "hw_version": str(devices.get("hw_version") or ""),
        "serial_number": dev_id,
    }


def _entry_entities(
    hass: HomeAssistant, entry: ConfigEntry, dev_id: str
) -> dict[str, dict[str, str]]:
    entities: dict[str, dict[str, str]] = {}
    prefix = f"{dev_id}_"
    ent_reg = er.async_get(hass)
    for registry_entry in er.async_entries_for_config_entry(ent_reg, entry.entry_id):
        unique_id = registry_entry.unique_id
        if not unique_id.startswith(prefix):
            continue
        entities.setdefault(registry_entry.domain, {})[unique_id[len(prefix) :]] = (
            registry_entry.entity_id
        )
    return entities


def build_panel_info(hass: HomeAssistant) -> dict[str, Any]:
    """Return the device and entity map consumed by the sidebar panel."""

    entries: list[dict[str, Any]] = []
    for entry in hass.config_entries.async_entries(DOMAIN):
        if entry.state is not ConfigEntryState.LOADED:
            continue
        runtime_data = getattr(entry, "runtime_data", None)
        if runtime_data is None:
            continue
        devices = runtime_data.devices or {}
        dev_id = str(devices.get("dev_id", "unknown"))
        max_charge, max_discharge = power_limits(devices)
        entries.append(
            {
                "entry_id": entry.entry_id,
                "title": entry.title,
                "device": _device_payload(devices),
                "entities": _entry_entities(hass, entry, dev_id),
                "limits": {
                    "max_charge_power": max_charge,
                    "max_discharge_power": max_discharge,
                },
            }
        )
    return {"layout": PANEL_LAYOUT, "entries": entries}


@websocket_api.websocket_command(
    {vol.Required("type"): f"{DOMAIN}/panel_info"}
)
@callback
def websocket_panel_info(
    hass: HomeAssistant,
    connection: websocket_api.ActiveConnection,
    msg: dict[str, Any],
) -> None:
    connection.send_result(msg["id"], build_panel_info(hass))


async def async_register_panel(hass: HomeAssistant) -> None:
    """Register the sidebar panel and its static frontend once."""

    data = hass.data.setdefault(DOMAIN, {})
    if not data.get("panel_ws_registered"):
        websocket_api.async_register_command(hass, websocket_panel_info)
        data["panel_ws_registered"] = True

    if data.get("panel_registered") or hass.http is None:
        return

    frontend_dir = Path(__file__).parent / "frontend"
    await hass.http.async_register_static_paths(
        [StaticPathConfig(PANEL_STATIC_URL, str(frontend_dir), cache_headers=False)]
    )
    await panel_custom.async_register_panel(
        hass,
        frontend_url_path=PANEL_URL_PATH,
        webcomponent_name=PANEL_WEBCOMPONENT,
        sidebar_title="APS HouseStorage",
        sidebar_icon="mdi:home-battery",
        module_url=f"{PANEL_STATIC_URL}/{PANEL_JS_FILE}",
        embed_iframe=False,
    )
    data["panel_registered"] = True
