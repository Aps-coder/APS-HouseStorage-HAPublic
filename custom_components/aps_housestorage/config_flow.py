"""Config flow for APS HouseStorage."""

from __future__ import annotations

from typing import Any

import voluptuous as vol

from homeassistant.config_entries import ConfigEntry, ConfigFlow, ConfigFlowResult, OptionsFlow
from homeassistant.const import CONF_HOST, CONF_PORT
from homeassistant.core import HomeAssistant
from homeassistant.helpers.aiohttp_client import async_get_clientsession

from .api import ApsClient, ApsConnectionError, ApsError, ApsResponseError
from .const import (
    CONF_ALARMDETAIL,
    CONF_ALARMDETAIL_INTERVAL,
    DEFAULT_ALARMDETAIL_INTERVAL,
    DEFAULT_PORT,
    DEFAULT_SCAN_INTERVAL,
    DOMAIN,
    MAX_SCAN_INTERVAL,
    MIN_ALARMDETAIL_INTERVAL,
    MIN_SCAN_INTERVAL,
)

CONF_SCAN_INTERVAL = "scan_interval"


def _user_schema(defaults: dict[str, Any] | None = None) -> vol.Schema:
    defaults = defaults or {}
    return vol.Schema(
        {
            vol.Required(CONF_HOST, default=defaults.get(CONF_HOST, "")): str,
            vol.Required(CONF_PORT, default=defaults.get(CONF_PORT, DEFAULT_PORT)): vol.All(
                int, vol.Range(min=1, max=65535)
            ),
            vol.Required(
                CONF_SCAN_INTERVAL,
                default=defaults.get(CONF_SCAN_INTERVAL, DEFAULT_SCAN_INTERVAL),
            ): vol.All(int, vol.Range(min=MIN_SCAN_INTERVAL, max=MAX_SCAN_INTERVAL)),
        }
    )


async def _async_validate(hass: HomeAssistant, data: dict[str, Any]) -> dict[str, Any]:
    session = async_get_clientsession(hass)
    client = ApsClient(session, data[CONF_HOST], data[CONF_PORT])
    return await client.async_validate()


class ApsConfigFlow(ConfigFlow, domain=DOMAIN):
    """Create an APS HouseStorage entry."""

    VERSION = 1

    async def async_step_user(
        self, user_input: dict[str, Any] | None = None
    ) -> ConfigFlowResult:
        errors: dict[str, str] = {}
        if user_input is not None:
            try:
                devices = await _async_validate(self.hass, user_input)
            except ApsConnectionError:
                errors["base"] = "cannot_connect"
            except ApsResponseError:
                errors["base"] = "invalid_response"
            except ApsError as err:
                errors["base"] = (
                    "unsupported_device" if err.code in (404, 405) else "unknown"
                )
            else:
                dev_id = str(devices["dev_id"])
                await self.async_set_unique_id(dev_id)
                self._abort_if_unique_id_configured()
                return self.async_create_entry(
                    title=f"{devices.get('type', 'APS')} ({dev_id})",
                    data=user_input,
                )

        return self.async_show_form(
            step_id="user",
            data_schema=_user_schema(user_input),
            errors=errors,
        )

    async def async_step_reconfigure(
        self, user_input: dict[str, Any] | None = None
    ) -> ConfigFlowResult:
        entry: ConfigEntry = self._get_reconfigure_entry()
        errors: dict[str, str] = {}
        if user_input is not None:
            try:
                devices = await _async_validate(self.hass, user_input)
            except ApsConnectionError:
                errors["base"] = "cannot_connect"
            except ApsResponseError:
                errors["base"] = "invalid_response"
            except ApsError as err:
                errors["base"] = (
                    "unsupported_device" if err.code in (404, 405) else "unknown"
                )
            else:
                if str(devices["dev_id"]) != entry.unique_id:
                    errors["base"] = "wrong_device"
                else:
                    return self.async_update_reload_and_abort(
                        entry, data=user_input
                    )

        return self.async_show_form(
            step_id="reconfigure",
            data_schema=_user_schema({**entry.data, **(user_input or {})}),
            errors=errors,
        )

    @staticmethod
    def async_get_options_flow(config_entry: ConfigEntry) -> OptionsFlow:
        return ApsOptionsFlow()


class ApsOptionsFlow(OptionsFlow):
    """Polling and diagnostics options."""

    async def async_step_init(
        self, user_input: dict[str, Any] | None = None
    ) -> ConfigFlowResult:
        if user_input is not None:
            return self.async_create_entry(title="", data=user_input)

        options = self.config_entry.options
        schema = vol.Schema(
            {
                vol.Required(
                    CONF_SCAN_INTERVAL,
                    default=options.get(
                        CONF_SCAN_INTERVAL,
                        self.config_entry.data.get(
                            CONF_SCAN_INTERVAL, DEFAULT_SCAN_INTERVAL
                        ),
                    ),
                ): vol.All(
                    int, vol.Range(min=MIN_SCAN_INTERVAL, max=MAX_SCAN_INTERVAL)
                ),
                vol.Required(
                    CONF_ALARMDETAIL,
                    default=options.get(CONF_ALARMDETAIL, True),
                ): bool,
                vol.Required(
                    CONF_ALARMDETAIL_INTERVAL,
                    default=options.get(
                        CONF_ALARMDETAIL_INTERVAL, DEFAULT_ALARMDETAIL_INTERVAL
                    ),
                ): vol.All(
                    int,
                    vol.Range(min=MIN_ALARMDETAIL_INTERVAL, max=MAX_SCAN_INTERVAL),
                ),
            }
        )
        return self.async_show_form(step_id="init", data_schema=schema)
