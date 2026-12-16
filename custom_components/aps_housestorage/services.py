"""Services for APS HouseStorage."""

from __future__ import annotations

from typing import Any

import voluptuous as vol

from homeassistant.config_entries import ConfigEntryState
from homeassistant.core import HomeAssistant, ServiceCall
from homeassistant.exceptions import HomeAssistantError, ServiceValidationError
from homeassistant.helpers import config_validation as cv

from .const import DOMAIN
from .coordinator import ApsCoordinator
from .entity import async_write_mode, power_limits
from .tou import TouValidationError, build_tmi

SERVICE_SET_TOU = "set_tou_schedule"
ATTR_ENTRY_ID = "entry_id"
ATTR_GROUPS = "groups"

SERVICE_SET_TOU_SCHEMA = vol.Schema(
    {
        vol.Optional(ATTR_ENTRY_ID): cv.string,
        vol.Required(ATTR_GROUPS): list,
    }
)


def _resolve_coordinator(hass: HomeAssistant, entry_id: str | None) -> ApsCoordinator:
    entries = [
        entry
        for entry in hass.config_entries.async_entries(DOMAIN)
        if entry.state is ConfigEntryState.LOADED
        and getattr(entry, "runtime_data", None) is not None
    ]
    if entry_id is not None:
        matches = [entry for entry in entries if entry.entry_id == entry_id]
        if not matches:
            raise ServiceValidationError(
                f"Config entry {entry_id} is not a loaded APS HouseStorage device"
            )
        return matches[0].runtime_data.coordinator
    if not entries:
        raise HomeAssistantError("No loaded APS HouseStorage device")
    if len(entries) > 1:
        raise ServiceValidationError(
            "Multiple APS HouseStorage devices are loaded; specify entry_id"
        )
    return entries[0].runtime_data.coordinator


async def _async_set_tou_schedule(hass: HomeAssistant, call: ServiceCall) -> None:
    groups: Any = call.data[ATTR_GROUPS]
    coordinator = _resolve_coordinator(hass, call.data.get(ATTR_ENTRY_ID))
    max_charge, max_discharge = power_limits(coordinator.devices)
    try:
        tmi = build_tmi(
            groups,
            max_charge_power=max_charge,
            max_discharge_power=max_discharge,
        )
    except TouValidationError as err:
        raise ServiceValidationError(str(err)) from err

    await async_write_mode(coordinator, {"energyStrategy": {"TMI": tmi}})


async def async_register_services(hass: HomeAssistant) -> None:
    """Register integration services once per Home Assistant instance."""

    data = hass.data.setdefault(DOMAIN, {})
    if data.get("services_registered"):
        return

    async def handle_set_tou(call: ServiceCall) -> None:
        await _async_set_tou_schedule(hass, call)

    hass.services.async_register(
        DOMAIN,
        SERVICE_SET_TOU,
        handle_set_tou,
        schema=SERVICE_SET_TOU_SCHEMA,
    )
    data["services_registered"] = True
