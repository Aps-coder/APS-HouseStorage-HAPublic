"""APS HouseStorage integration setup."""

from __future__ import annotations

from dataclasses import dataclass
from typing import Any

from homeassistant.config_entries import ConfigEntry
from homeassistant.const import CONF_HOST, CONF_PORT
from homeassistant.core import HomeAssistant
from homeassistant.exceptions import ConfigEntryNotReady
from homeassistant.helpers.aiohttp_client import async_get_clientsession

from .api import ApsClient, ApsError
from .const import DOMAIN, PLATFORMS
from .coordinator import ApsCoordinator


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

    entry.runtime_data = ApsRuntimeData(
        client=client, coordinator=coordinator, devices=devices
    )
    await hass.config_entries.async_forward_entry_setups(entry, PLATFORMS)
    entry.async_on_unload(entry.add_update_listener(_async_options_updated))
    return True


async def async_unload_entry(hass: HomeAssistant, entry: ApsConfigEntry) -> bool:
    return await hass.config_entries.async_unload_platforms(entry, PLATFORMS)


async def _async_options_updated(hass: HomeAssistant, entry: ApsConfigEntry) -> None:
    await hass.config_entries.async_reload(entry.entry_id)
