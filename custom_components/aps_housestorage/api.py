"""Minimal async client for the APS HouseStorage local HTTP contract.

Requests are sent as DCM /rpc forwarding frames because DCM currently exposes
only /rpc for forwarding to the communication board.
"""

from __future__ import annotations

import asyncio
import json
from typing import Any

from aiohttp import ClientError, ClientSession, ClientTimeout

REQUEST_TIMEOUT = ClientTimeout(total=10)
REQUEST_ATTEMPTS = 3
RETRY_DELAY = 0.5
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
    """Client for board endpoints reached through DCM's /rpc frame endpoint."""

    def __init__(self, session: ClientSession, host: str, port: int) -> None:
        self._session = session
        self._base = _base_url(host, port)
        self._request_id = 0
        self._lock = asyncio.Lock()

    async def _request(
        self, method: str, endpoint: str, payload: dict[str, Any] | None = None
    ) -> Any:
        self._request_id += 1
        frame: dict[str, Any] = {
            "id": str(self._request_id),
            "type": "property",
            "identifier": endpoint,
            "method": "set" if method == "POST" else "get",
            "sendType": 8,
            "data": payload if payload is not None else {},
        }
        url = f"{self._base}/rpc"
        # DCM serves one /rpc connection at a time and can reset a stale
        # keep-alive socket; serialize requests and retry transport failures.
        async with self._lock:
            for attempt in range(REQUEST_ATTEMPTS):
                try:
                    async with self._session.request(
                        "POST",
                        url,
                        json=frame,
                        headers={"User-Agent": USER_AGENT},
                        timeout=REQUEST_TIMEOUT,
                    ) as response:
                        text = await response.text()
                        status = response.status
                    break
                except (ClientError, asyncio.TimeoutError) as err:
                    if attempt == REQUEST_ATTEMPTS - 1:
                        raise ApsConnectionError(str(err)) from err
                    await asyncio.sleep(RETRY_DELAY)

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
        # DCM resets concurrent /rpc connections; keep requests sequential.
        snapshot: dict[str, Any] = {
            "alarms": await self.async_get_alarms(),
            "monitor": await self.async_get_monitor(),
            "energies": await self.async_get_energies(),
            "mode": await self.async_get_mode(),
            "systemstatus": await self.async_get_systemstatus(),
        }
        if include_alarmdetail:
            snapshot["alarmdetail"] = await self.async_get_alarmdetail()
        return snapshot
