"""Shared entity helpers for APS HouseStorage."""

from __future__ import annotations

from typing import Any

from homeassistant.exceptions import HomeAssistantError
from homeassistant.helpers.device_registry import DeviceInfo
from homeassistant.helpers.update_coordinator import CoordinatorEntity

from .api import ApsError
from .const import DOMAIN
from .coordinator import ApsCoordinator


def get_value(data: Any, path: tuple[str, ...]) -> Any:
    """Return a nested value or None when any segment is missing."""

    current = data
    for segment in path:
        if not isinstance(current, dict):
            return None
        current = current.get(segment)
        if current is None:
            return None
    return current


class ApsEntity(CoordinatorEntity[ApsCoordinator]):
    """Coordinator entity bound to the board device."""

    _attr_has_entity_name = True

    def __init__(self, coordinator: ApsCoordinator, key: str) -> None:
        super().__init__(coordinator)
        devices = coordinator.devices
        dev_id = str(devices.get("dev_id", "unknown"))
        versions = devices.get("versions") or {}
        self._attr_unique_id = f"{dev_id}_{key}"
        self._attr_device_info = DeviceInfo(
            identifiers={(DOMAIN, dev_id)},
            serial_number=dev_id,
            manufacturer=devices.get("manufacturer") or "APsystems",
            model=devices.get("type"),
            name=f"APS {devices.get('type', dev_id)}",
            sw_version=versions.get("model1") or devices.get("dev_ver"),
            hw_version=devices.get("hw_version"),
        )

    async def async_send_mode(self, payload: dict[str, Any]) -> None:
        """Write a partial /mode payload and refresh cached state."""

        try:
            await self.coordinator.client.async_set_mode(payload)
        except ApsError as err:
            if err.code == 409:
                raise HomeAssistantError(
                    "APS is busy with another configuration write; retry shortly"
                ) from err
            if err.code == 503:
                raise HomeAssistantError(
                    "APS could not persist the configuration; value unchanged"
                ) from err
            raise HomeAssistantError(f"APS rejected the write: {err}") from err
        await self.coordinator.async_request_refresh()
