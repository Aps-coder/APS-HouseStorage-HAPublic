"""Switch entities for /mode enables."""

from __future__ import annotations

from dataclasses import dataclass
from typing import Any

from homeassistant.components.switch import SwitchEntity, SwitchEntityDescription
from homeassistant.config_entries import ConfigEntry
from homeassistant.core import HomeAssistant
from homeassistant.exceptions import HomeAssistantError
from homeassistant.helpers.entity_platform import AddEntitiesCallback

from .coordinator import ApsCoordinator
from .entity import ApsEntity, get_value


@dataclass(frozen=True, kw_only=True)
class ApsSwitchDescription(SwitchEntityDescription):
    """Switch description with a read path into /mode."""

    path: tuple[str, ...]


SWITCHES: tuple[ApsSwitchDescription, ...] = (
    ApsSwitchDescription(
        key="zero_export",
        translation_key="zero_export",
        path=("mode", "zeroExport", "ZE"),
        icon="mdi:transmission-tower-export",
    ),
    ApsSwitchDescription(
        key="peak_shaving",
        translation_key="peak_shaving",
        path=("mode", "peakShaving", "PS"),
        icon="mdi:chart-bell-curve",
    ),
    ApsSwitchDescription(
        key="grid_current_limit",
        translation_key="grid_current_limit",
        path=("mode", "gridCurrentLimit", "status"),
        icon="mdi:current-ac",
    ),
    ApsSwitchDescription(
        key="eco",
        translation_key="eco",
        path=("mode", "eco"),
        icon="mdi:leaf",
    ),
)


class ApsSwitch(ApsEntity, SwitchEntity):
    """Switch mapped onto a partial /mode payload."""

    entity_description: ApsSwitchDescription

    def __init__(
        self, coordinator: ApsCoordinator, description: ApsSwitchDescription
    ) -> None:
        super().__init__(coordinator, description.key)
        self.entity_description = description

    @property
    def is_on(self) -> bool | None:
        raw: Any = get_value(self.coordinator.data, self.entity_description.path)
        if raw is None:
            return None
        return str(raw) == "1"

    def _payload(self, enable: bool) -> dict[str, Any]:
        value = "1" if enable else "0"
        key = self.entity_description.key
        if key == "zero_export":
            return {"zeroExport": {"ZE": value}}
        if key == "peak_shaving":
            return {"peakShaving": {"PS": value}}
        if key == "grid_current_limit":
            return {"gridCurrentLimit": {"status": value}}
        return {"eco": value}

    async def async_turn_on(self, **kwargs: Any) -> None:
        if self.entity_description.key == "grid_current_limit":
            current = get_value(
                self.coordinator.data, ("mode", "gridCurrentLimit", "current")
            )
            try:
                current_v = int(current)
            except (TypeError, ValueError):
                current_v = 0
            if current_v < 1:
                raise HomeAssistantError(
                    "Set the grid current limit above 0 A before enabling it"
                )
        await self.async_send_mode(self._payload(True))

    async def async_turn_off(self, **kwargs: Any) -> None:
        await self.async_send_mode(self._payload(False))


async def async_setup_entry(
    hass: HomeAssistant,
    entry: ConfigEntry,
    async_add_entities: AddEntitiesCallback,
) -> None:
    coordinator: ApsCoordinator = entry.runtime_data.coordinator
    async_add_entities(
        ApsSwitch(coordinator, description) for description in SWITCHES
    )
