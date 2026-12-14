"""Polling coordinator for APS HouseStorage."""

from __future__ import annotations

import logging
import time
from datetime import timedelta
from typing import Any

from homeassistant.config_entries import ConfigEntry
from homeassistant.core import HomeAssistant
from homeassistant.helpers.update_coordinator import DataUpdateCoordinator, UpdateFailed

from .api import ApsClient, ApsError
from .const import (
    CONF_ALARMDETAIL,
    CONF_ALARMDETAIL_INTERVAL,
    DEFAULT_ALARMDETAIL_INTERVAL,
    DEFAULT_SCAN_INTERVAL,
)

_LOGGER = logging.getLogger(__name__)


class ApsCoordinator(DataUpdateCoordinator[dict[str, Any]]):
    """Poll the five live endpoints and keep devices/alarm detail cached."""

    def __init__(
        self,
        hass: HomeAssistant,
        entry: ConfigEntry,
        client: ApsClient,
        devices: dict[str, Any],
    ) -> None:
        scan_interval = int(
            entry.options.get(
                "scan_interval",
                entry.data.get("scan_interval", DEFAULT_SCAN_INTERVAL),
            )
        )
        super().__init__(
            hass,
            _LOGGER,
            name="aps_housestorage",
            update_interval=timedelta(seconds=scan_interval),
        )
        self.client = client
        self.devices = devices
        self._alarmdetail_enabled = bool(entry.options.get(CONF_ALARMDETAIL, True))
        self._alarmdetail_interval = int(
            entry.options.get(
                CONF_ALARMDETAIL_INTERVAL, DEFAULT_ALARMDETAIL_INTERVAL
            )
        )
        self._last_alarmdetail: dict[str, Any] | None = None
        self._next_alarmdetail = 0.0

    async def _async_update_data(self) -> dict[str, Any]:
        now = time.monotonic()
        fetch_detail = self._alarmdetail_enabled and now >= self._next_alarmdetail

        try:
            data = await self.client.async_get_snapshot(include_alarmdetail=False)
        except ApsError as err:
            raise UpdateFailed(f"Board poll failed: {err}") from err

        if fetch_detail:
            try:
                self._last_alarmdetail = await self.client.async_get_alarmdetail()
                self._next_alarmdetail = now + self._alarmdetail_interval
            except ApsError as err:
                _LOGGER.debug("alarmdetail poll failed, keeping previous: %s", err)
                if self._next_alarmdetail == 0.0:
                    self._next_alarmdetail = now + self._alarmdetail_interval

        if self._last_alarmdetail is not None:
            data["alarmdetail"] = self._last_alarmdetail
        return data
