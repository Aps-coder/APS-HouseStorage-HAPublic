"""Minimal async client for the APS HouseStorage local HTTP contract."""

from __future__ import annotations

import asyncio
import json
from typing import Any

from aiohttp import ClientError, ClientSession, ClientTimeout

REQUEST_TIMEOUT = ClientTimeout(total=10)
USER_AGENT = "aps-housestorage-ha/0.1.0"


class ApsError(Exception):
    """Base error carrying the board business code when available."""

    def __init__(self, message: str, code: int | None = None) -> None:
        super().__init__(message)
        self.code = code


class ApsConnectionError(ApsError):
    """Transport failure or timeout."""


class ApsResponseError(ApsError):
    """Malformed or unexpected response."""


def _base_url(host: str, port: int) -> str:
    if ":" in host and not host.startswith("["):
        host = f"[{host}]"
    return f"http://{host}:{port}"


class ApsClient:
    """Client for GET endpoints and POST /mode."""

    def __init__(self, session: ClientSession, host: str, port: int) -> None:
        self._session = session
        self._base = _base_url(host, port)

    async def _request(
        self, method: str, endpoint: str, payload: dict[str, Any] | None = None
    ) -> Any:
        url = f"{self._base}/{endpoint}"
        try:
            async with self._session.request(
                method,
                url,
                json=payload,
                headers={"User-Agent": USER_AGENT},
                timeout=REQUEST_TIMEOUT,
            ) as response:
                text = await response.text()
                status = response.status
        except (ClientError, asyncio.TimeoutError) as err:
            raise ApsConnectionError(str(err)) from err

        try:
            body = json.loads(text)
        except ValueError as err:
            raise ApsResponseError(
                f"Non-JSON response from /{endpoint} (HTTP {status})"
            ) from err

        if isinstance(body, dict) and "code" in body:
            try:
                code = int(body["code"])
            except (TypeError, ValueError) as err:
                raise ApsResponseError(f"Invalid code from /{endpoint}") from err
            if code != 200:
                raise ApsError(str(body.get("msg", "error")), code)
            if "data" not in body:
                raise ApsResponseError(f"Missing data from /{endpoint}")
            return body["data"]

        if status >= 400:
            raise ApsError(f"HTTP {status} from /{endpoint}", status)
        return body

    async def async_get_devices(self) -> dict[str, Any]:
        data = await self._request("GET", "devices")
        if not isinstance(data, dict):
            raise ApsResponseError("/devices did not return an object")
        return data

    async def async_get_alarms(self) -> dict[str, Any]:
        return await self._request("GET", "alarms")

    async def async_get_alarmdetail(self) -> dict[str, Any]:
        return await self._request("GET", "alarmdetail")

    async def async_get_monitor(self) -> dict[str, Any]:
        return await self._request("GET", "monitor")

    async def async_get_energies(self) -> dict[str, Any]:
        return await self._request("GET", "energies")

    async def async_get_mode(self) -> dict[str, Any]:
        return await self._request("GET", "mode")

    async def async_get_systemstatus(self) -> dict[str, Any]:
        return await self._request("GET", "systemstatus")

    async def async_set_mode(self, payload: dict[str, Any]) -> dict[str, Any]:
        data = await self._request("POST", "mode", payload)
        if not isinstance(data, dict):
            raise ApsResponseError("/mode did not return an object")
        return data

    async def async_validate(self) -> dict[str, Any]:
        """Check that the endpoint speaks the V1.1 board contract."""

        devices = await self.async_get_devices()
        missing = [
            key
            for key in ("dev_id", "type", "phase_count", "capabilities")
            if key not in devices
        ]
        if missing:
            raise ApsResponseError(
                "Object does not look like a supported board: missing "
                + ", ".join(missing)
            )
        await self.async_get_systemstatus()
        return devices

    async def async_get_snapshot(self, include_alarmdetail: bool) -> dict[str, Any]:
        requests = [
            self.async_get_alarms(),
            self.async_get_monitor(),
            self.async_get_energies(),
            self.async_get_mode(),
            self.async_get_systemstatus(),
        ]
        if include_alarmdetail:
            requests.append(self.async_get_alarmdetail())
        results = await asyncio.gather(*requests)
        snapshot = {
            "alarms": results[0],
            "monitor": results[1],
            "energies": results[2],
            "mode": results[3],
            "systemstatus": results[4],
        }
        if include_alarmdetail:
            snapshot["alarmdetail"] = results[5]
        return snapshot
