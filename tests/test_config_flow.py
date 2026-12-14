"""Config flow behaviour."""

from __future__ import annotations

import pytest

from homeassistant import config_entries
from homeassistant.data_entry_flow import FlowResultType
from pytest_homeassistant_custom_component.common import MockConfigEntry

from custom_components.aps_housestorage.const import DOMAIN


@pytest.mark.parametrize("mock_server", [{"model": "ELT"}], indirect=True)
async def test_user_flow_creates_entry(hass, mock_server):
    result = await hass.config_entries.flow.async_init(
        DOMAIN, context={"source": config_entries.SOURCE_USER}
    )
    assert result["type"] is FlowResultType.FORM
    assert result["step_id"] == "user"

    result = await hass.config_entries.flow.async_configure(
        result["flow_id"],
        {"host": mock_server["host"], "port": mock_server["port"]},
    )
    assert result["type"] is FlowResultType.CREATE_ENTRY
    assert result["data"]["host"] == mock_server["host"]
    assert "ELT" in result["title"]
    assert result["result"].unique_id == "A1B2C3D4E5F6"


@pytest.mark.parametrize("mock_server", [{"model": "ELS"}], indirect=True)
async def test_cannot_connect(hass, mock_server):
    result = await hass.config_entries.flow.async_init(
        DOMAIN, context={"source": config_entries.SOURCE_USER}
    )
    # The mock host is used only to obtain a definitely-closed port.
    result = await hass.config_entries.flow.async_configure(
        result["flow_id"],
        {"host": mock_server["host"], "port": mock_server["port"] + 1},
    )
    assert result["type"] is FlowResultType.FORM
    assert result["errors"] == {"base": "cannot_connect"}


@pytest.mark.parametrize("mock_server", [{"model": "ELT"}], indirect=True)
async def test_duplicate_aborts(hass, mock_server):
    entry = MockConfigEntry(
        domain=DOMAIN,
        title="APS ELT-15-380",
        data={"host": mock_server["host"], "port": mock_server["port"]},
        source=config_entries.SOURCE_USER,
        unique_id="A1B2C3D4E5F6",
    )
    entry.add_to_hass(hass)

    result = await hass.config_entries.flow.async_init(
        DOMAIN, context={"source": config_entries.SOURCE_USER}
    )
    result = await hass.config_entries.flow.async_configure(
        result["flow_id"],
        {"host": mock_server["host"], "port": mock_server["port"]},
    )
    assert result["type"] is FlowResultType.ABORT
    assert result["reason"] == "already_configured"
