"""Validation and conversion for the time-of-use schedule (TMI)."""

from __future__ import annotations

from typing import Any

MAX_TOU_GROUPS = 24
MAX_TOU_SLOTS = 24
MAX_TOU_POWER = 6000
WEEKDAYS = tuple(range(1, 8))
MODE_TO_F = {"charge": "1", "discharge": "2", "self_use": "3"}

_GROUP_KEYS = {"enabled", "weekdays", "slots"}
_SLOT_KEYS = {"start", "end", "mode", "power", "grid_charge", "grid_discharge"}


class TouValidationError(ValueError):
    """A TOU schedule cannot be sent to the board."""


def _reject_unknown_keys(value: dict[str, Any], allowed: set[str], where: str) -> None:
    extra = sorted(set(value) - allowed)
    if extra:
        raise TouValidationError(f"{where}: unknown field(s) {', '.join(extra)}")


def _parse_bool(value: Any, where: str) -> bool:
    if not isinstance(value, bool):
        raise TouValidationError(f"{where} must be true or false")
    return value


def _parse_int(value: Any, where: str) -> int:
    if isinstance(value, bool):
        raise TouValidationError(f"{where} must be an integer")
    if isinstance(value, int):
        return value
    if isinstance(value, float) and value.is_integer():
        return int(value)
    if isinstance(value, str):
        text = value.strip()
        if text and (text.isdigit() or (text[0] in "+-" and text[1:].isdigit())):
            return int(text)
    raise TouValidationError(f"{where} must be an integer")


def _parse_time(value: Any, where: str, *, is_end: bool) -> tuple[int, str]:
    if not isinstance(value, str):
        raise TouValidationError(f"{where} must be a string like HH:MM")
    text = value.strip()
    if ":" in text:
        parts = text.split(":")
        if len(parts) != 2:
            raise TouValidationError(f"{where} must be HH:MM")
        hour_text, minute_text = parts
    else:
        if len(text) != 4:
            raise TouValidationError(f"{where} must be HH:MM")
        hour_text, minute_text = text[:2], text[2:]
    if not (hour_text.isdigit() and minute_text.isdigit()):
        raise TouValidationError(f"{where} must be HH:MM")
    if len(hour_text) != 2 or len(minute_text) != 2:
        raise TouValidationError(f"{where} must be HH:MM")
    hour = int(hour_text)
    minute = int(minute_text)
    if minute > 59:
        raise TouValidationError(f"{where} must be HH:MM")
    minutes = hour * 60 + minute
    if is_end:
        if not 1 <= minutes <= 24 * 60:
            raise TouValidationError(f"{where} must be between 00:01 and 24:00")
    elif not 0 <= minutes <= 23 * 60 + 59:
        raise TouValidationError(f"{where} must be between 00:00 and 23:59")
    return minutes, f"{hour:02d}{minute:02d}"


def _normalize_weekdays(value: Any, where: str) -> list[int]:
    if not isinstance(value, list):
        raise TouValidationError(f"{where} must be a list of weekday numbers")
    days: set[int] = set()
    for item in value:
        day = _parse_int(item, f"{where} entries")
        if day not in WEEKDAYS:
            raise TouValidationError(f"{where} entries must be 1..7 (Monday=1)")
        days.add(day)
    return sorted(days)


def _normalize_slot(
    slot: Any,
    where: str,
    max_charge_power: float,
    max_discharge_power: float,
) -> dict[str, Any]:
    if not isinstance(slot, dict):
        raise TouValidationError(f"{where} must be an object")
    _reject_unknown_keys(slot, _SLOT_KEYS, where)
    if "start" not in slot or "end" not in slot:
        raise TouValidationError(f"{where} requires start and end")
    start_min, start_text = _parse_time(slot["start"], f"{where}.start", is_end=False)
    end_min, end_text = _parse_time(slot["end"], f"{where}.end", is_end=True)
    if start_min >= end_min:
        raise TouValidationError(f"{where} start must be earlier than end")

    mode = slot.get("mode")
    if mode not in MODE_TO_F:
        raise TouValidationError(
            f"{where}.mode must be charge, discharge or self_use"
        )
    function = MODE_TO_F[mode]
    fi: dict[str, Any] = {}
    if mode in ("charge", "discharge"):
        raw_power = slot.get("power", 0)
        power = _parse_int(raw_power, f"{where}.power")
        if not -max_discharge_power <= power <= max_charge_power:
            raise TouValidationError(
                f"{where}.power must be between -{max_discharge_power:g} "
                f"and {max_charge_power:g} W"
            )
        fi["P"] = str(power)
        flag_key = "grid_charge" if mode == "charge" else "grid_discharge"
        flag = _parse_bool(slot.get(flag_key, False), f"{where}.{flag_key}")
        fi["GC" if mode == "charge" else "GD"] = 1 if flag else 0

    return {"T": start_text + end_text, "F": function, "FI": fi}


def build_tmi(
    groups: Any,
    max_charge_power: float = MAX_TOU_POWER,
    max_discharge_power: float = MAX_TOU_POWER,
) -> list[dict[str, Any]]:
    """Convert HA-friendly TOU groups into the /mode TMI array.

    The board replaces the entire TMI array whenever it is present, so the
    returned list is always the complete replacement schedule.
    """

    if not isinstance(groups, list):
        raise TouValidationError("groups must be a list")
    if len(groups) > MAX_TOU_GROUPS:
        raise TouValidationError(f"groups supports at most {MAX_TOU_GROUPS} groups")

    tmi: list[dict[str, Any]] = []
    for group_index, group in enumerate(groups, start=1):
        where = f"groups[{group_index}]"
        if not isinstance(group, dict):
            raise TouValidationError(f"{where} must be an object")
        _reject_unknown_keys(group, _GROUP_KEYS, where)
        enabled = _parse_bool(group.get("enabled", True), f"{where}.enabled")
        weekdays = _normalize_weekdays(group.get("weekdays", []), f"{where}.weekdays")
        raw_slots = group.get("slots", [])
        if not isinstance(raw_slots, list):
            raise TouValidationError(f"{where}.slots must be a list")
        if len(raw_slots) > MAX_TOU_SLOTS:
            raise TouValidationError(
                f"{where}.slots supports at most {MAX_TOU_SLOTS} slots"
            )
        slots = [
            _normalize_slot(
                slot,
                f"{where}.slots[{slot_index}]",
                max_charge_power,
                max_discharge_power,
            )
            for slot_index, slot in enumerate(raw_slots, start=1)
        ]
        tmi.append(
            {
                "E": "1" if enabled else "0",
                "W": weekdays,
                "TM": slots,
            }
        )
    return tmi
