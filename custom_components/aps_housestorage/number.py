"""Number entities for writable /mode scalars."""

from __future__ import annotations

from dataclasses import dataclass
from typing import Any

from homeassistant.components.number import (
    NumberDeviceClass,
    NumberEntity,
    NumberEntityDescription,
    NumberMode,
)
from homeassistant.config_entries import ConfigEntry
from homeassistant.const import (
    PERCENTAGE,
    UnitOfElectricCurrent,
    UnitOfPower,
)
from homeassistant.core import HomeAssistant
from homeassistant.exceptions import HomeAssistantError
from homeassistant.helpers.entity_platform import AddEntitiesCallback

from .const import MAX_GRID_CURRENT, MAX_SET_POWER
from .coordinator import ApsCoordinator
from .entity import ApsEntity, get_value


@dataclass(frozen=True, kw_only=True)
class ApsNumberDescription(NumberEntityDescription):
    """Number description with a read path into /mode."""

    path: tuple[str, ...]


NUMBERS: tuple[ApsNumberDescription, ...] = (
    ApsNumberDescription(
        key="dls",
        translation_key="dls",
        path=("mode", "energyStrategy", "DLS"),
        native_min_value=0,
        native_max_value=100,
        native_step=1,
        native_unit_of_measurement=PERCENTAGE,
        mode=NumberMode.BOX,
        icon="mdi:battery-arrow-down",
    ),
    ApsNumberDescription(
        key="bus",
        translation_key="bus",
        path=("mode", "energyStrategy", "BUS"),
        native_min_value=0,
        native_max_value=100,
        native_step=1,
        native_unit_of_measurement=PERCENTAGE,
        mode=NumberMode.BOX,
        icon="mdi:battery-lock",
    ),
    ApsNumberDescription(
        key="cls",
        translation_key="cls",
        path=("mode", "energyStrategy", "CLS"),
        native_min_value=0,
        native_max_value=100,
        native_step=1,
        native_unit_of_measurement=PERCENTAGE,
        mode=NumberMode.BOX,
        icon="mdi:battery-arrow-up",
    ),
    ApsNumberDescription(
        key="max_soc",
        translation_key="max_soc",
        path=("mode", "energyStrategy", "maxSOC"),
        native_min_value=0,
        native_max_value=100,
        native_step=1,
        native_unit_of_measurement=PERCENTAGE,
        mode=NumberMode.BOX,
        icon="mdi:battery-charging-100",
    ),
    ApsNumberDescription(
        key="ze_power",
        translation_key="ze_power",
        path=("mode", "zeroExport", "ZEI", "P"),
        native_min_value=0,
        native_max_value=MAX_SET_POWER,
        native_step=1,
        native_unit_of_measurement=UnitOfPower.WATT,
        device_class=NumberDeviceClass.POWER,
        mode=NumberMode.BOX,
        icon="mdi:transmission-tower-export",
    ),
    ApsNumberDescription(
        key="ps_power",
        translation_key="ps_power",
        path=("mode", "peakShaving", "PSI", "P"),
        native_min_value=-MAX_SET_POWER,
        native_max_value=MAX_SET_POWER,
        native_step=1,
        native_unit_of_measurement=UnitOfPower.WATT,
        device_class=NumberDeviceClass.POWER,
        mode=NumberMode.BOX,
        icon="mdi:chart-bell-curve-cumulative",
    ),
    ApsNumberDescription(
        key="grid_current",
        translation_key="grid_current",
        path=("mode", "gridCurrentLimit", "current"),
        native_min_value=1,
        native_max_value=MAX_GRID_CURRENT,
        native_step=1,
        native_unit_of_measurement=UnitOfElectricCurrent.AMPERE,
        device_class=NumberDeviceClass.CURRENT,
        mode=NumberMode.BOX,
        icon="mdi:current-ac",
    ),
)


class ApsNumber(ApsEntity, NumberEntity):
    """Writable scalar mapped onto a partial /mode payload."""

    entity_description: ApsNumberDescription

    def __init__(
        self, coordinator: ApsCoordinator, description: ApsNumberDescription
    ) -> None:
        super().__init__(coordinator, description.key)
        self.entity_description = description

    @property
    def native_value(self) -> float | None:
        raw = get_value(self.coordinator.data, self.entity_description.path)
        if raw is None:
            return None
        try:
            return float(raw)
        except (TypeError, ValueError):
            return None

    def _payload(self, value: int) -> dict[str, Any]:
        key = self.entity_description.key
        if key == "dls":
            return {"energyStrategy": {"DLS": str(value)}}
        if key == "bus":
            return {"energyStrategy": {"BUS": str(value)}}
        if key == "cls":
            return {"energyStrategy": {"CLS": str(value)}}
        if key == "max_soc":
            return {"energyStrategy": {"maxSOC": str(value)}}
        if key == "ze_power":
            return {"zeroExport": {"ZEI": {"P": str(value)}}}
        if key == "ps_power":
            return {"peakShaving": {"PSI": {"P": str(value)}}}
        return {"gridCurrentLimit": {"current": str(value)}}

    async def async_set_native_value(self, value: float) -> None:
        key = self.entity_description.key
        rounded = int(round(value))
        if key in ("dls", "bus"):
            dls = get_value(self.coordinator.data, ("mode", "energyStrategy", "DLS"))
            bus = get_value(self.coordinator.data, ("mode", "energyStrategy", "BUS"))
            try:
                dls_v = int(dls)
                bus_v = int(bus)
            except (TypeError, ValueError):
                dls_v = bus_v = None
            if dls_v is not None and bus_v is not None:
                if key == "dls" and rounded > bus_v:
                    raise HomeAssistantError(
                        "Discharge limit SOC cannot exceed backup SOC"
                    )
                if key == "bus" and rounded < dls_v:
                    raise HomeAssistantError(
                        "Backup SOC cannot be lower than discharge limit SOC"
                    )
        await self.async_send_mode(self._payload(rounded))


async def async_setup_entry(
    hass: HomeAssistant,
    entry: ConfigEntry,
    async_add_entities: AddEntitiesCallback,
) -> None:
    coordinator: ApsCoordinator = entry.runtime_data.coordinator
    async_add_entities(
        ApsNumber(coordinator, description) for description in NUMBERS
    )
