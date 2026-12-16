#!/usr/bin/env python3
"""Local mock of the APS V1.1 HTTP contract for development and demos.

This server is NOT part of the Home Assistant integration. It only exists so a
developer can exercise the config flow, entities and /mode writes without a
physical board.
"""

from __future__ import annotations

import argparse
import json
import math
import re
import sys
import threading
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer
from typing import Any

ALARMS = (
    "bat_overtemp",
    "bat_undertemp",
    "bat_comm_err",
    "bat_overvolt",
    "bat_undervolt",
    "bat_overcur",
    "bat_ie",
    "dev_temp",
    "dev_sys_err",
    "bat_shutdown",
    "grid_anomaly",
    "offgrid_overcur",
    "offgrid_shortcir",
    "bat_cal",
)

SPAN = re.compile(r"^\d{8}$")


def _devices(model: str, phases: int) -> dict[str, Any]:
    if model == "els":
        type_name = "ELS-9.6"
        rated = 9600
    else:
        type_name = "ELT-15-380"
        rated = 15000
    return {
        "dev_id": "A1B2C3D4E5F6",
        "type": type_name,
        "manufacturer": "APsystems",
        "device_type": "energy_storage",
        "dev_ver": "2.0.0.10",
        "hw_version": "1.0.2.0",
        "api_version": "1.0.0.0",
        "bat_cap": 20.0,
        "bat_manuf": "42",
        "bat_model": "BAT-20",
        "max_charge_power": rated,
        "max_discharge_power": rated,
        "phase_count": phases,
        "capabilities": {
            "battery": True,
            "three_phase": phases == 3,
            "mode": True,
            "tmi": True,
            "zero_export": True,
            "peak_shaving": True,
            "grid_current_limit": True,
            "meter": True,
            "eco": True,
            "generator": model == "elt",
            "parallel": model == "elt",
        },
        "versions": {
            "model1": "1.4.0.2",
            "model2": "1.4.0.2" if model == "elt" else "",
            "model3": "2.0.0.10",
            "bms": "3.1.0.4",
            "dsp_hw": "1.0.2.0",
            "bms_hw": "2.0.1.1",
            "bms_packs": ["3.1.0.4", "3.1.0.4"],
        },
        "battery_count": 2,
    }


def _alarms() -> dict[str, str]:
    return {key: "0" for key in ALARMS}


def _alarmdetail(model: str) -> dict[str, Any]:
    if model == "elt":
        return {
            "model": "ELT",
            "layout": [64, 64, 64],
            "words": [
                "0000000000000001",
                "0000000000000000",
                "0000000000000000",
            ],
        }
    return {
        "model": "ELS",
        "layout": [64, 32, 64],
        "words": ["0000000000000001", "00000000", "0000000000000000"],
    }


def _monitor(phases: int, model: str, mode: dict[str, Any]) -> dict[str, Any]:
    p = [400.0, 410.0, 424.5][:phases]
    q = [40.0, 40.0, 40.0][:phases]
    p_sum = round(sum(p), 2)
    q_sum = round(sum(q), 2)
    s_sum = round(math.hypot(p_sum, q_sum), 2)
    pf = round(p_sum / s_sum, 2) if s_sum > 0.5 else 0.0
    labels = ["A", "B", "C"][:phases]
    zeros = [0.0] * phases
    load_p = [1012.0, 991.0, 1038.0][:phases]
    return {
        "bat_soc": 55.0,
        "bat_temp": 28.0,
        "dev_temp": 35.5,
        "bat_status": "discharging",
        "phase_count": phases,
        "status": {
            "work_mode": mode["energyStrategy"]["mode"],
            "controller_mode": "3" if model == "elt" else "7",
            "pcs_status": 0,
            "grid_status": 0,
            "eps": 0,
            "relay_status": {
                "grid": 1,
                "inside": 1,
                "gnd": 1,
                "load": 1,
                "vbus": 1,
                "gen": 0,
                "gen_vdc": 0,
            },
        },
        "bms": {
            "soh": 98,
            "cycles": None,
            "pack_count": 2,
        },
        "total": {
            "ac_power": p_sum,
            "load_power": round(sum(load_p), 2),
            "pv_power": 2100.0,
            "grid_pv_power": 1500.0,
            "gen_pv_power": 600.0,
            "generator_power": 0.0,
            "box_power": 800.0,
            "reactive_power": q_sum,
            "apparent_power": s_sum,
            "power_factor": pf,
            "grid_frequency": 50.01,
        },
        "phases": {
            "phase_labels": labels,
            "grid": {
                "v": [230.1, 230.4, 231.0][:phases],
                "i": [5.2, 5.1, 5.3][:phases],
                "f": [50.01] * phases,
            },
            "backup": {
                "v": [230.0, 230.2, 230.7][:phases],
                "i": [2.0, 1.8, 2.1][:phases],
                "p": p,
            },
            "pcs": {
                "v": [229.9, 230.1, 230.6][:phases],
                "i": [1.8, 1.7, 1.9][:phases],
                "p": p,
                "q": q,
            },
            "pv": {
                "grid_v": [380.0] * phases,
                "grid_i": [1.3, 1.3, 1.4][:phases],
                "grid_p": [500.0] * phases,
                "gen_v": [300.0] * phases,
                "gen_i": [0.6, 0.6, 0.6][:phases],
                "gen_p": [200.0] * phases,
            },
            "generator": {"v": zeros, "i": zeros, "p": zeros},
            "box": {"v": zeros, "i": zeros, "p": zeros},
            "load": {
                "v": [230.5, 230.6, 230.8][:phases],
                "i": [4.4, 4.3, 4.5][:phases],
                "p": load_p,
            },
        },
    }


def _energies(phases: int) -> dict[str, Any]:
    base = {
        "IMP": 1234.567,
        "EXP": 234.5,
        "Charge": 357.9,
        "Discharge": 480.1,
        "GPIE": 111.1,
        "GPEX": 222.2,
        "OPIE": 33.3,
        "OPEX": 44.4,
        "GEN": 5.5,
        "LOAD": 678.9,
    }
    phases_block = {
        "imp": [100.1, 200.2, 300.3][:phases],
        "exp": [10.0, 20.0, 30.0][:phases],
        "charge": [34.1, 34.1, 34.1][:phases],
        "discharge": [47.8, 47.8, 47.8][:phases],
        "gpie": [9.0, 9.0, 9.0][:phases],
        "gpex": [18.0, 18.0, 18.0][:phases],
        "opie": [1.0, 1.0, 1.0][:phases],
        "opex": [2.0, 2.0, 2.0][:phases],
        "gen": [0.0] * phases,
        "load": [50.0, 60.0, 70.0][:phases],
    }
    return {
        "phase_count": phases,
        "IMP": base["IMP"],
        "EXP": base["EXP"],
        "Charge": base["Charge"],
        "Discharge": base["Discharge"],
        "total": base,
        "phases": phases_block,
    }


def _systemstatus(mode: dict[str, Any]) -> dict[str, Any]:
    return {
        "status": "ems",
        "init": {"status": "0", "step": "0"},
        "meter": {
            "grid": {"enable": "1", "type": "1", "online": 1},
            "pv": {"enable": "1", "type": "1", "online": 1},
            "gen": {"enable": "0", "type": "0", "online": 1},
        },
        "ems": {
            "mode": mode["energyStrategy"]["mode"],
            "aiOffline": mode["energyStrategy"]["AMI"]["status"],
            "eco": mode["eco"],
            "unbalance": "0",
            "setPower": "400",
            "chargeMax": "9600",
            "dischargeMax": "9600",
        },
        "panel": {"enable": "0", "index": "-1", "power": [], "time": []},
        "parallel": {"role": "single", "devices": "1"},
        "modbus": {
            "rs485": "0",
            "lan": "0",
            "addr": "1",
            "method": "0",
            "baud": "9600",
            "power": "0",
        },
        "generator": {"enable": "0", "gridSource": "1", "workStatus": "0"},
    }


def _default_mode() -> dict[str, Any]:
    return {
        "energyStrategy": {
            "mode": "2",
            "AMI": {"status": "0"},
            "TMI": [
                {
                    "E": "1",
                    "W": [1, 2, 3, 4, 5],
                    "TM": [
                        {"T": "08001200", "F": "1", "FI": {"P": "1000", "GC": 1}},
                        {"T": "18002200", "F": "2", "FI": {"P": "-1000", "GD": 1}},
                    ],
                }
            ],
            "DLS": "15",
            "BUS": "20",
            "CLS": "95",
            "maxSOC": "100",
        },
        "zeroExport": {"ZE": "0", "ZEI": {"P": "0", "ZET": []}},
        "peakShaving": {"PS": "0", "PSI": {"P": "0", "PST": []}},
        "gridCurrentLimit": {"status": "0", "current": "63"},
        "eco": "0",
    }


def _as_int(value: Any) -> int | None:
    try:
        return int(value)
    except (TypeError, ValueError):
        return None


def _apply_mode(mode: dict[str, Any], body: dict[str, Any], rated: int) -> str | None:
    """Apply a partial update. Return an error string when invalid."""

    es = body.get("energyStrategy")
    if es is not None:
        if not isinstance(es, dict):
            return "energyStrategy must be an object"
        if "mode" in es:
            value = _as_int(es["mode"])
            if value is None or not 1 <= value <= 4:
                return "mode must be 1..4"
            mode["energyStrategy"]["mode"] = str(value)
        ami = es.get("AMI")
        if ami is not None:
            if not isinstance(ami, dict):
                return "AMI must be an object"
            if "status" in ami:
                value = _as_int(ami["status"])
                if value not in (0, 1):
                    return "AMI.status must be 0/1"
                mode["energyStrategy"]["AMI"]["status"] = str(value)
        if "TMI" in es:
            tmi = es["TMI"]
            if not isinstance(tmi, list) or len(tmi) > 24:
                return "TMI must be an array of at most 24 groups"
            for group in tmi:
                if not isinstance(group, dict):
                    return "TMI group must be an object"
                if _as_int(group.get("E")) not in (0, 1):
                    return "TMI.E must be 0/1"
                week = group.get("W")
                if not isinstance(week, list) or len(week) > 7:
                    return "TMI.W must be a week array"
                if any(_as_int(day) not in range(1, 8) for day in week):
                    return "TMI.W entries must be 1..7"
                slots = group.get("TM")
                if not isinstance(slots, list) or len(slots) > 24:
                    return "TMI.TM must be an array of at most 24 slots"
                for slot in slots:
                    if not isinstance(slot, dict):
                        return "TMI slot must be an object"
                    span = slot.get("T")
                    if not isinstance(span, str) or not SPAN.match(span):
                        return "TMI.T must be HHMMHHMM"
                    sh, sm = int(span[:2]), int(span[2:4])
                    eh, em = int(span[4:6]), int(span[6:8])
                    if sm > 59 or em > 59 or eh > 24:
                        return "TMI.T must be HHMMHHMM"
                    start_min = sh * 60 + sm
                    end_min = eh * 60 + em
                    if sh > 23 or not 0 <= start_min < end_min <= 24 * 60:
                        return "TMI.T start must be earlier than end"
                    function = _as_int(slot.get("F"))
                    if function not in (1, 2, 3):
                        return "TMI.F must be 1/2/3"
                    fi = slot.get("FI")
                    if not isinstance(fi, dict):
                        return "TMI.FI must be an object"
                    if function in (1, 2):
                        power = _as_int(fi.get("P"))
                        if power is None or abs(power) > rated:
                            return f"TMI power must be within +/-{rated} W"
                        flag = fi.get("GC" if function == 1 else "GD")
                        if _as_int(flag) not in (0, 1):
                            return "TMI grid flag must be 0/1"
            mode["energyStrategy"]["TMI"] = tmi
        for key, low, high in (
            ("DLS", 0, 100),
            ("BUS", 0, 100),
            ("CLS", 0, 100),
            ("maxSOC", 0, 100),
        ):
            if key in es:
                value = _as_int(es[key])
                if value is None or not low <= value <= high:
                    return f"{key} must be 0..100"
                mode["energyStrategy"][key] = str(value)
        if int(mode["energyStrategy"]["BUS"]) < int(mode["energyStrategy"]["DLS"]):
            return "BUS must be >= DLS"

    ze = body.get("zeroExport")
    if ze is not None:
        if not isinstance(ze, dict):
            return "zeroExport must be an object"
        if "ZE" in ze:
            value = _as_int(ze["ZE"])
            if value not in (0, 1):
                return "ZE must be 0/1"
            mode["zeroExport"]["ZE"] = str(value)
        zei = ze.get("ZEI")
        if zei is not None:
            if not isinstance(zei, dict):
                return "ZEI must be an object"
            if "P" in zei:
                value = _as_int(zei["P"])
                if value is None or not 0 <= value <= rated:
                    return f"ZEI.P must be 0..{rated}"
                mode["zeroExport"]["ZEI"]["P"] = str(value)
            if "ZET" in zei:
                if not isinstance(zei["ZET"], list) or len(zei["ZET"]) > 24:
                    return "ZET must be at most 24 windows"
                if any(not isinstance(s, str) or not SPAN.match(s) for s in zei["ZET"]):
                    return "ZET must be HHMMHHMM"
                mode["zeroExport"]["ZEI"]["ZET"] = zei["ZET"]

    ps = body.get("peakShaving")
    if ps is not None:
        if not isinstance(ps, dict):
            return "peakShaving must be an object"
        if "PS" in ps:
            value = _as_int(ps["PS"])
            if value not in (0, 1):
                return "PS must be 0/1"
            mode["peakShaving"]["PS"] = str(value)
        psi = ps.get("PSI")
        if psi is not None:
            if not isinstance(psi, dict):
                return "PSI must be an object"
            if "P" in psi:
                value = _as_int(psi["P"])
                if value is None or not -rated <= value <= rated:
                    return f"PSI.P must be within +/-{rated}"
                mode["peakShaving"]["PSI"]["P"] = str(value)
            if "PST" in psi:
                if not isinstance(psi["PST"], list) or len(psi["PST"]) > 24:
                    return "PST must be at most 24 windows"
                if any(not isinstance(s, str) or not SPAN.match(s) for s in psi["PST"]):
                    return "PST must be HHMMHHMM"
                mode["peakShaving"]["PSI"]["PST"] = psi["PST"]

    cl = body.get("gridCurrentLimit")
    if cl is not None:
        if not isinstance(cl, dict):
            return "gridCurrentLimit must be an object"
        if "status" in cl:
            value = _as_int(cl["status"])
            if value not in (0, 1):
                return "status must be 0/1"
            mode["gridCurrentLimit"]["status"] = str(value)
        if "current" in cl:
            value = _as_int(cl["current"])
            if value is None or not 1 <= value <= 200:
                return "current must be 1..200"
            mode["gridCurrentLimit"]["current"] = str(value)

    if "eco" in body:
        value = _as_int(body["eco"])
        if value not in (0, 1):
            return "eco must be 0/1"
        mode["eco"] = str(value)
    return None


class State:
    def __init__(self, model: str, phases: int, busy: bool, fail_write: bool) -> None:
        self.model = model
        self.phases = phases
        self.busy = busy
        self.fail_write = fail_write
        self.devices = _devices(model, phases)
        self.rated = int(self.devices["max_charge_power"])
        self.alarms = _alarms()
        self.mode = _default_mode()
        self.lock = threading.Lock()

    def envelope(
        self,
        identifier: str,
        data: Any | None,
        code: int = 200,
        request: dict[str, Any] | None = None,
    ) -> dict[str, Any]:
        request = request or {}
        body: dict[str, Any] = {
            "id": request.get("id", "mock"),
            "type": request.get("type", "property"),
            "identifier": identifier,
            "sendType": request.get("sendType", 8),
            "code": code,
            "msg": "ok" if code == 200 else "error",
        }
        if data is not None and code == 200:
            body["data"] = data
        return body


class Handler(BaseHTTPRequestHandler):
    server_version = "ApsMock/0.1"
    state: State

    def log_message(self, format: str, *args: Any) -> None:
        sys.stderr.write("%s - %s\n" % (self.address_string(), format % args))

    def _send(self, status: int, payload: dict[str, Any]) -> None:
        raw = json.dumps(payload, separators=(",", ":")).encode("utf-8")
        self.send_response(status)
        self.send_header("Content-Type", "application/json")
        self.send_header("Content-Length", str(len(raw)))
        self.end_headers()
        self.wfile.write(raw)

    def _identifier(self) -> str:
        return self.path.lstrip("/").split("?", 1)[0]

    def _read_data(self, endpoint: str) -> Any | None:
        state = self.state
        with state.lock:
            return {
                "devices": state.devices,
                "alarms": state.alarms,
                "alarmdetail": _alarmdetail(state.model),
                "monitor": _monitor(state.phases, state.model, state.mode),
                "energies": _energies(state.phases),
                "mode": json.loads(json.dumps(state.mode)),
                "systemstatus": _systemstatus(state.mode),
            }.get(endpoint)

    def _handle_rpc(self, frame: Any) -> None:
        state = self.state
        if not isinstance(frame, dict):
            self._send(200, state.envelope("rpc", None, 400))
            return
        raw_identifier = frame.get("path") or frame.get("identifier")
        if not isinstance(raw_identifier, str) or not raw_identifier:
            self._send(200, state.envelope("rpc", None, 400, frame))
            return
        endpoint = raw_identifier.lstrip("/").split("?", 1)[0]
        method = frame.get("method")
        if method == "get":
            data = self._read_data(endpoint)
            if data is None:
                self._send(200, state.envelope(endpoint, None, 404, frame))
            else:
                self._send(200, state.envelope(endpoint, data, 200, frame))
            return
        if method == "set":
            if endpoint != "mode":
                code = 405 if endpoint in {
                    "devices",
                    "alarms",
                    "alarmdetail",
                    "monitor",
                    "energies",
                    "systemstatus",
                } else 404
                self._send(200, state.envelope(endpoint, None, code, frame))
                return
            body = frame.get("data")
            if isinstance(body, str):
                try:
                    body = json.loads(body)
                except ValueError:
                    body = None
            if not isinstance(body, dict):
                self._send(200, state.envelope(endpoint, None, 400, frame))
                return
            with state.lock:
                if state.busy:
                    self._send(200, state.envelope(endpoint, None, 409, frame))
                    return
                if state.fail_write:
                    self._send(200, state.envelope(endpoint, None, 503, frame))
                    return
                error = _apply_mode(state.mode, body, state.rated)
                if error is not None:
                    self._send(
                        200, state.envelope(endpoint, {"error": error}, 400, frame)
                    )
                    return
                self._send(
                    200,
                    state.envelope(
                        endpoint, json.loads(json.dumps(state.mode)), 200, frame
                    ),
                )
            return
        self._send(200, state.envelope(endpoint, None, 405, frame))

    def do_GET(self) -> None:  # noqa: N802
        state = self.state
        endpoint = self._identifier()
        if endpoint == "__state":
            self._send(
                200,
                {"mode": state.mode, "alarms": state.alarms, "model": state.model},
            )
            return
        data = self._read_data(endpoint)
        if data is None:
            self._send(200, state.envelope(endpoint, None, 404))
            return
        self._send(200, state.envelope(endpoint, data))

    def do_POST(self) -> None:  # noqa: N802
        state = self.state
        endpoint = self._identifier()
        length = int(self.headers.get("Content-Length", "0"))
        raw = self.rfile.read(length) if length else b""
        try:
            body = json.loads(raw) if raw else None
        except ValueError:
            self._send(200, state.envelope(endpoint, None, 400))
            return

        if endpoint == "rpc":
            self._handle_rpc(body)
            return

        if endpoint != "mode":
            code = 405 if endpoint in {
                "devices",
                "alarms",
                "alarmdetail",
                "monitor",
                "energies",
                "systemstatus",
            } else 404
            self._send(200, state.envelope(endpoint, None, code))
            return
        if not isinstance(body, dict):
            self._send(200, state.envelope(endpoint, None, 400))
            return

        with state.lock:
            if state.busy:
                self._send(200, state.envelope(endpoint, None, 409))
                return
            if state.fail_write:
                self._send(200, state.envelope(endpoint, None, 503))
                return
            error = _apply_mode(state.mode, body, state.rated)
            if error is not None:
                self._send(200, state.envelope(endpoint, {"error": error}, 400))
                return
            self._send(
                200, state.envelope(endpoint, json.loads(json.dumps(state.mode)))
            )


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--host", default="127.0.0.1")
    parser.add_argument("--port", type=int, default=18080)
    parser.add_argument("--model", type=str.lower, choices=("elt", "els"), default="elt")
    parser.add_argument("--els-phases", type=int, choices=(1, 2), default=2)
    parser.add_argument("--busy", action="store_true", help="always answer 409 to SET")
    parser.add_argument(
        "--fail-write", action="store_true", help="always answer 503 to SET"
    )
    args = parser.parse_args()

    phases = 3 if args.model == "elt" else args.els_phases
    Handler.state = State(args.model, phases, args.busy, args.fail_write)
    server = ThreadingHTTPServer((args.host, args.port), Handler)
    print(
        f"READY http://{args.host}:{args.port} model={args.model.upper()} "
        f"phases={phases}",
        flush=True,
    )
    try:
        server.serve_forever()
    except KeyboardInterrupt:
        pass
    finally:
        server.server_close()
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
