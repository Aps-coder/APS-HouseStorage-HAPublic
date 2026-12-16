"""Shared entity helpers for APS HouseStorage."""

from __future__ import annotations

from typing import Any

from homeassistant.core import HomeAssistant
from homeassistant.exceptions import HomeAssistantError
from homeassistant.helpers.device_registry import DeviceInfo
from homeassistant.helpers.network import get_url
from homeassistant.helpers.update_coordinator import CoordinatorEntity

from .api import ApsError
from .const import DOMAIN, MAX_SET_POWER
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


def power_limits(devices: dict[str, Any]) -> tuple[float, float]:
    """(max charge, max discharge) in W reported by the board."""

    def _limit(key: str) -> float:
        try:
            value = float(devices.get(key))
        except (TypeError, ValueError):
            return float(MAX_SET_POWER)
        return value if value > 0 else float(MAX_SET_POWER)

    return _limit("max_charge_power"), _limit("max_discharge_power")


def panel_configuration_url(hass: HomeAssistant) -> str | None:
    try:
        base_url = get_url(hass, allow_cloud=False)
    except Exception:
        return None
    return f"{base_url.rstrip('/')}/{DOMAIN}"


def root_device_info(
    devices: dict[str, Any], configuration_url: str | None = None
) -> DeviceInfo:
    """Device info for the communication board itself."""

    dev_id = str(devices.get("dev_id", "unknown"))
    versions = devices.get("versions") or {}
    return DeviceInfo(
        identifiers={(DOMAIN, dev_id)},
        serial_number=dev_id,
        manufacturer=devices.get("manufacturer") or "APsystems",
        model=devices.get("type"),
        name=f"APS {devices.get('type', dev_id)}",
        sw_version=versions.get("model1") or devices.get("dev_ver"),
        hw_version=devices.get("hw_version"),
        configuration_url=configuration_url,
    )


async def async_write_mode(
    coordinator: ApsCoordinator, payload: dict[str, Any]
) -> None:
    """Write a partial /mode payload and refresh cached state."""

    try:
        await coordinator.client.async_set_mode(payload)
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
    await coordinator.async_refresh()


class ApsEntity(CoordinatorEntity[ApsCoordinator]):
    """Coordinator entity bound to the board device."""

    _attr_has_entity_name = False

    def __init__(self, coordinator: ApsCoordinator, key: str) -> None:
        super().__init__(coordinator)
        devices = coordinator.devices
        dev_id = str(devices.get("dev_id", "unknown"))
        self._key = key
        self._attr_unique_id = f"{dev_id}_{key}"
        self._attr_device_info = root_device_info(
            devices, panel_configuration_url(self.coordinator.hass)
        )

    @property
    def suggested_object_id(self) -> str | None:
        return self._key

    @property
    def name(self) -> str | None:
        platform = self.platform
        if platform is not None:
            translation_key = self._name_translation_key
            translations_host = getattr(platform, "platform_data", platform)
            translations = getattr(translations_host, "platform_translations", None)
            if translation_key and translations:
                translated = translations.get(translation_key)
                if translated:
                    return self._substitute_name_placeholders(translated)
        return self._key.replace("_", " ").title()

    @property
    def _cached_friendly_name(self) -> tuple[str | None, str | None] | None:
        # HA 2026.11 prepends the device name to every device-linked entity's
        # friendly name; keep our already-qualified short name instead.
        return (self.name, self.name)

    @_cached_friendly_name.setter
    def _cached_friendly_name(self, value: tuple[str | None, str | None] | None) -> None:
        pass

    async def async_send_mode(self, payload: dict[str, Any]) -> None:
        """Write a partial /mode payload and refresh cached state."""

        await async_write_mode(self.coordinator, payload)
