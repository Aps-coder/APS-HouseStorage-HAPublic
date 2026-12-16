"""APS HouseStorage integration setup."""

from __future__ import annotations

from dataclasses import dataclass
from typing import Any

from homeassistant.config_entries import ConfigEntry
from homeassistant.const import CONF_HOST, CONF_PORT
from homeassistant.core import HomeAssistant
from homeassistant.exceptions import ConfigEntryNotReady
from homeassistant.helpers import device_registry as dr
from homeassistant.helpers import entity_registry as er
from homeassistant.helpers.aiohttp_client import async_get_clientsession

from .api import ApsClient, ApsError
from .const import DOMAIN, PLATFORMS
from .coordinator import ApsCoordinator
from .entity import panel_configuration_url, root_device_info
from .panel import async_register_panel
from .services import async_register_services


@dataclass
class ApsRuntimeData:
    """Objects shared by the platforms."""

    client: ApsClient
    coordinator: ApsCoordinator
    devices: dict[str, Any]


ApsConfigEntry = ConfigEntry[ApsRuntimeData]


async def async_setup_entry(hass: HomeAssistant, entry: ApsConfigEntry) -> bool:
    client = ApsClient(
        async_get_clientsession(hass),
        entry.data[CONF_HOST],
        int(entry.data[CONF_PORT]),
    )
    try:
        devices = await client.async_get_devices()
    except ApsError as err:
        raise ConfigEntryNotReady(f"Cannot read /devices: {err}") from err

    coordinator = ApsCoordinator(hass, entry, client, devices)
    await coordinator.async_config_entry_first_refresh()

    root_device = dr.async_get(hass).async_get_or_create(
        config_entry_id=entry.entry_id,
        **root_device_info(devices, panel_configuration_url(hass)),
    )

    entry.runtime_data = ApsRuntimeData(
        client=client, coordinator=coordinator, devices=devices
    )
    _shorten_entity_ids(hass, entry, devices)
    await hass.config_entries.async_forward_entry_setups(entry, PLATFORMS)
    _cleanup_legacy_registry(hass, entry, devices, root_device.id)
    await async_register_panel(hass)
    await async_register_services(hass)
    entry.async_on_unload(entry.add_update_listener(_async_options_updated))
    return True


def _shorten_entity_ids(
    hass: HomeAssistant, entry: ApsConfigEntry, devices: dict[str, Any]
) -> None:
    """Move legacy device-name-prefixed entity IDs onto short key-based IDs."""

    prefix = f"{devices.get('dev_id', 'unknown')}_"
    ent_reg = er.async_get(hass)
    for registry_entry in er.async_entries_for_config_entry(ent_reg, entry.entry_id):
        unique_id = registry_entry.unique_id
        if not unique_id.startswith(prefix):
            continue
        key = unique_id[len(prefix) :]
        desired = f"{registry_entry.domain}.{key}"
        updates: dict[str, Any] = {}
        if registry_entry.entity_id != desired:
            existing = ent_reg.async_get(desired)
            if existing is not None and existing.entity_id != registry_entry.entity_id:
                continue
            updates["new_entity_id"] = desired
        if registry_entry.has_entity_name:
            updates["has_entity_name"] = False
        if updates:
            ent_reg.async_update_entity(registry_entry.entity_id, **updates)


def _cleanup_legacy_registry(
    hass: HomeAssistant,
    entry: ApsConfigEntry,
    devices: dict[str, Any],
    root_device_id: str,
) -> None:
    """Drop module sub-devices and entities removed from older releases."""

    dev_id = str(devices.get("dev_id", "unknown"))
    ent_reg = er.async_get(hass)
    for platform, key in (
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
    ):
        entity_id = ent_reg.async_get_entity_id(platform, DOMAIN, f"{dev_id}_{key}")
        if entity_id:
            ent_reg.async_remove(entity_id)

    dev_reg = dr.async_get(hass)
    for device in dr.async_entries_for_config_entry(dev_reg, entry.entry_id):
        if device.id != root_device_id:
            dev_reg.async_remove_device(device.id)


async def async_unload_entry(hass: HomeAssistant, entry: ApsConfigEntry) -> bool:
    return await hass.config_entries.async_unload_platforms(entry, PLATFORMS)


async def _async_options_updated(hass: HomeAssistant, entry: ApsConfigEntry) -> None:
    await hass.config_entries.async_reload(entry.entry_id)
