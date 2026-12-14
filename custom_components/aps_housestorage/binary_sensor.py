"""Binary sensors for APS HouseStorage."""

from __future__ import annotations

from dataclasses import dataclass
from typing import Any

from homeassistant.components.binary_sensor import (
    BinarySensorDeviceClass,
    BinarySensorEntity,
    BinarySensorEntityDescription,
)
from homeassistant.config_entries import ConfigEntry
from homeassistant.const import EntityCategory
from homeassistant.core import HomeAssistant
from homeassistant.helpers.entity_platform import AddEntitiesCallback

from .const import ALARM_KEYS
from .coordinator import ApsCoordinator
from .entity import ApsEntity, get_value


@dataclass(frozen=True, kw_only=True)
class ApsBinarySensorDescription(BinarySensorEntityDescription):
    """Binary sensor description with a path into the coordinator payload."""

    path: tuple[str, ...]


ALARM_SENSORS: tuple[ApsBinarySensorDescription, ...] = tuple(
    ApsBinarySensorDescription(
        key=f"alarm_{alarm}",
        translation_key=f"alarm_{alarm}",
        path=("alarms", alarm),
        device_class=BinarySensorDeviceClass.PROBLEM,
    )
    for alarm in ALARM_KEYS
)

STATUS_SENSORS: tuple[ApsBinarySensorDescription, ...] = (
    ApsBinarySensorDescription(
        key="meter_grid_online",
        translation_key="meter_grid_online",
        path=("systemstatus", "meter", "grid", "online"),
        device_class=BinarySensorDeviceClass.CONNECTIVITY,
    ),
    ApsBinarySensorDescription(
        key="meter_pv_online",
        translation_key="meter_pv_online",
        path=("systemstatus", "meter", "pv", "online"),
        device_class=BinarySensorDeviceClass.CONNECTIVITY,
    ),
    ApsBinarySensorDescription(
        key="meter_gen_online",
        translation_key="meter_gen_online",
        path=("systemstatus", "meter", "gen", "online"),
        device_class=BinarySensorDeviceClass.CONNECTIVITY,
    ),
    ApsBinarySensorDescription(
        key="modbus_rs485",
        translation_key="modbus_rs485",
        path=("systemstatus", "modbus", "rs485"),
        entity_category=EntityCategory.DIAGNOSTIC,
        icon="mdi:serial-port",
    ),
    ApsBinarySensorDescription(
        key="modbus_lan",
        translation_key="modbus_lan",
        path=("systemstatus", "modbus", "lan"),
        entity_category=EntityCategory.DIAGNOSTIC,
        icon="mdi:ethernet",
    ),
    ApsBinarySensorDescription(
        key="generator_enabled",
        translation_key="generator_enabled",
        path=("systemstatus", "generator", "enable"),
        entity_category=EntityCategory.DIAGNOSTIC,
        icon="mdi:engine",
    ),
)

DESCRIPTIONS = ALARM_SENSORS + STATUS_SENSORS


class ApsBinarySensor(ApsEntity, BinarySensorEntity):
    """Binary sensor backed by a coordinator path."""

    entity_description: ApsBinarySensorDescription

    def __init__(
        self, coordinator: ApsCoordinator, description: ApsBinarySensorDescription
    ) -> None:
        super().__init__(coordinator, description.key)
        self.entity_description = description

    @property
    def is_on(self) -> bool | None:
        raw: Any = get_value(self.coordinator.data, self.entity_description.path)
        if raw is None:
            return None
        if isinstance(raw, bool):
            return raw
        if isinstance(raw, (int, float)):
            return raw != 0
        return str(raw) == "1"


async def async_setup_entry(
    hass: HomeAssistant,
    entry: ConfigEntry,
    async_add_entities: AddEntitiesCallback,
) -> None:
    coordinator: ApsCoordinator = entry.runtime_data.coordinator
    async_add_entities(
        ApsBinarySensor(coordinator, description) for description in DESCRIPTIONS
    )
