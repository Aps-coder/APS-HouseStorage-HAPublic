"""Select entities for APS HouseStorage."""

from __future__ import annotations

from homeassistant.components.select import SelectEntity
from homeassistant.config_entries import ConfigEntry
from homeassistant.const import EntityCategory
from homeassistant.core import HomeAssistant
from homeassistant.helpers.entity_platform import AddEntitiesCallback

from .const import (
    AI_OFFLINE_TO_OPTION,
    MODE_TO_OPTION,
    OPTION_TO_AI_OFFLINE,
    OPTION_TO_MODE,
)
from .coordinator import ApsCoordinator
from .entity import ApsEntity, get_value


class ApsModeSelect(ApsEntity, SelectEntity):
    """Energy strategy mode."""

    _attr_translation_key = "work_mode"
    _attr_options = list(OPTION_TO_MODE)
    _attr_icon = "mdi:cog-transfer"

    def __init__(self, coordinator: ApsCoordinator) -> None:
        super().__init__(coordinator, "work_mode")

    @property
    def current_option(self) -> str | None:
        raw = get_value(self.coordinator.data, ("mode", "energyStrategy", "mode"))
        return MODE_TO_OPTION.get(str(raw)) if raw is not None else None

    async def async_select_option(self, option: str) -> None:
        mode = OPTION_TO_MODE.get(option)
        if mode is None:
            return
        await self.async_send_mode({"energyStrategy": {"mode": mode}})


class ApsAiOfflineSelect(ApsEntity, SelectEntity):
    """Behaviour when the AI cloud link is offline."""

    _attr_translation_key = "ai_offline"
    _attr_options = list(OPTION_TO_AI_OFFLINE)
    _attr_icon = "mdi:cloud-off-outline"
    _attr_entity_category = EntityCategory.DIAGNOSTIC

    def __init__(self, coordinator: ApsCoordinator) -> None:
        super().__init__(coordinator, "ai_offline")

    @property
    def current_option(self) -> str | None:
        raw = get_value(
            self.coordinator.data, ("mode", "energyStrategy", "AMI", "status")
        )
        return AI_OFFLINE_TO_OPTION.get(str(raw)) if raw is not None else None

    async def async_select_option(self, option: str) -> None:
        status = OPTION_TO_AI_OFFLINE.get(option)
        if status is None:
            return
        await self.async_send_mode({"energyStrategy": {"AMI": {"status": status}}})


async def async_setup_entry(
    hass: HomeAssistant,
    entry: ConfigEntry,
    async_add_entities: AddEntitiesCallback,
) -> None:
    coordinator: ApsCoordinator = entry.runtime_data.coordinator
    async_add_entities([ApsModeSelect(coordinator), ApsAiOfflineSelect(coordinator)])
