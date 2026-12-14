"""Sensors for APS HouseStorage."""

from __future__ import annotations

from dataclasses import dataclass, field
from typing import Any

from homeassistant.components.sensor import (
    SensorDeviceClass,
    SensorEntity,
    SensorEntityDescription,
    SensorStateClass,
)
from homeassistant.config_entries import ConfigEntry
from homeassistant.const import (
    PERCENTAGE,
    UnitOfElectricPotential,
    UnitOfEnergy,
    UnitOfFrequency,
    UnitOfPower,
    UnitOfTemperature,
)
from homeassistant.core import HomeAssistant
from homeassistant.helpers.entity import EntityCategory
from homeassistant.helpers.entity_platform import AddEntitiesCallback

from .const import (
    EPS_TO_OPTION,
    GRID_SOURCE_TO_OPTION,
    GRID_STATUS_TO_OPTION,
    PCS_STATUS_TO_OPTION,
    PLATFORMS,
)
from .coordinator import ApsCoordinator
from .entity import ApsEntity, get_value


@dataclass(frozen=True, kw_only=True)
class ApsSensorDescription(SensorEntityDescription):
    """Sensor description with a path into the coordinator payload."""

    path: tuple[str, ...]
    value_map: dict[str, str] = field(default_factory=dict)


SENSORS: tuple[ApsSensorDescription, ...] = (
    ApsSensorDescription(
        key="bat_soc",
        translation_key="bat_soc",
        path=("monitor", "bat_soc"),
        native_unit_of_measurement=PERCENTAGE,
        device_class=SensorDeviceClass.BATTERY,
        state_class=SensorStateClass.MEASUREMENT,
        suggested_display_precision=1,
    ),
    ApsSensorDescription(
        key="bat_temp",
        translation_key="bat_temp",
        path=("monitor", "bat_temp"),
        native_unit_of_measurement=UnitOfTemperature.CELSIUS,
        device_class=SensorDeviceClass.TEMPERATURE,
        state_class=SensorStateClass.MEASUREMENT,
        suggested_display_precision=1,
    ),
    ApsSensorDescription(
        key="dev_temp",
        translation_key="dev_temp",
        path=("monitor", "dev_temp"),
        native_unit_of_measurement=UnitOfTemperature.CELSIUS,
        device_class=SensorDeviceClass.TEMPERATURE,
        state_class=SensorStateClass.MEASUREMENT,
        suggested_display_precision=1,
    ),
    ApsSensorDescription(
        key="ac_power",
        translation_key="ac_power",
        path=("monitor", "total", "ac_power"),
        native_unit_of_measurement=UnitOfPower.WATT,
        device_class=SensorDeviceClass.POWER,
        state_class=SensorStateClass.MEASUREMENT,
        suggested_display_precision=1,
    ),
    ApsSensorDescription(
        key="bat_power",
        translation_key="bat_power",
        path=("monitor", "total", "bat_power"),
        native_unit_of_measurement=UnitOfPower.WATT,
        device_class=SensorDeviceClass.POWER,
        state_class=SensorStateClass.MEASUREMENT,
        suggested_display_precision=1,
    ),
    ApsSensorDescription(
        key="pv_power",
        translation_key="pv_power",
        path=("monitor", "total", "pv_power"),
        native_unit_of_measurement=UnitOfPower.WATT,
        device_class=SensorDeviceClass.POWER,
        state_class=SensorStateClass.MEASUREMENT,
        suggested_display_precision=1,
    ),
    ApsSensorDescription(
        key="grid_pv_power",
        translation_key="grid_pv_power",
        path=("monitor", "total", "grid_pv_power"),
        native_unit_of_measurement=UnitOfPower.WATT,
        device_class=SensorDeviceClass.POWER,
        state_class=SensorStateClass.MEASUREMENT,
        suggested_display_precision=1,
    ),
    ApsSensorDescription(
        key="gen_pv_power",
        translation_key="gen_pv_power",
        path=("monitor", "total", "gen_pv_power"),
        native_unit_of_measurement=UnitOfPower.WATT,
        device_class=SensorDeviceClass.POWER,
        state_class=SensorStateClass.MEASUREMENT,
        suggested_display_precision=1,
    ),
    ApsSensorDescription(
        key="generator_power",
        translation_key="generator_power",
        path=("monitor", "total", "generator_power"),
        native_unit_of_measurement=UnitOfPower.WATT,
        device_class=SensorDeviceClass.POWER,
        state_class=SensorStateClass.MEASUREMENT,
        suggested_display_precision=1,
    ),
    ApsSensorDescription(
        key="box_power",
        translation_key="box_power",
        path=("monitor", "total", "box_power"),
        native_unit_of_measurement=UnitOfPower.WATT,
        device_class=SensorDeviceClass.POWER,
        state_class=SensorStateClass.MEASUREMENT,
        suggested_display_precision=1,
    ),
    ApsSensorDescription(
        key="reactive_power",
        translation_key="reactive_power",
        path=("monitor", "total", "reactive_power"),
        native_unit_of_measurement="var",
        device_class=SensorDeviceClass.REACTIVE_POWER,
        state_class=SensorStateClass.MEASUREMENT,
        suggested_display_precision=1,
    ),
    ApsSensorDescription(
        key="apparent_power",
        translation_key="apparent_power",
        path=("monitor", "total", "apparent_power"),
        native_unit_of_measurement="VA",
        device_class=SensorDeviceClass.APPARENT_POWER,
        state_class=SensorStateClass.MEASUREMENT,
        suggested_display_precision=1,
    ),
    ApsSensorDescription(
        key="power_factor",
        translation_key="power_factor",
        path=("monitor", "total", "power_factor"),
        device_class=SensorDeviceClass.POWER_FACTOR,
        state_class=SensorStateClass.MEASUREMENT,
        suggested_display_precision=2,
    ),
    ApsSensorDescription(
        key="grid_frequency",
        translation_key="grid_frequency",
        path=("monitor", "total", "grid_frequency"),
        native_unit_of_measurement=UnitOfFrequency.HERTZ,
        device_class=SensorDeviceClass.FREQUENCY,
        state_class=SensorStateClass.MEASUREMENT,
        suggested_display_precision=2,
    ),
    ApsSensorDescription(
        key="soh",
        translation_key="soh",
        path=("monitor", "bms", "soh"),
        native_unit_of_measurement=PERCENTAGE,
        state_class=SensorStateClass.MEASUREMENT,
        suggested_display_precision=0,
    ),
    ApsSensorDescription(
        key="pack_count",
        translation_key="pack_count",
        path=("monitor", "bms", "pack_count"),
        entity_category=EntityCategory.DIAGNOSTIC,
    ),
    ApsSensorDescription(
        key="cell_v_max",
        translation_key="cell_v_max",
        path=("monitor", "bms", "cell_v_max"),
        native_unit_of_measurement=UnitOfElectricPotential.VOLT,
        device_class=SensorDeviceClass.VOLTAGE,
        state_class=SensorStateClass.MEASUREMENT,
        suggested_display_precision=3,
    ),
    ApsSensorDescription(
        key="cell_v_min",
        translation_key="cell_v_min",
        path=("monitor", "bms", "cell_v_min"),
        native_unit_of_measurement=UnitOfElectricPotential.VOLT,
        device_class=SensorDeviceClass.VOLTAGE,
        state_class=SensorStateClass.MEASUREMENT,
        suggested_display_precision=3,
    ),
    ApsSensorDescription(
        key="cell_t_max",
        translation_key="cell_t_max",
        path=("monitor", "bms", "cell_t_max"),
        native_unit_of_measurement=UnitOfTemperature.CELSIUS,
        device_class=SensorDeviceClass.TEMPERATURE,
        state_class=SensorStateClass.MEASUREMENT,
        suggested_display_precision=1,
    ),
    ApsSensorDescription(
        key="cell_t_min",
        translation_key="cell_t_min",
        path=("monitor", "bms", "cell_t_min"),
        native_unit_of_measurement=UnitOfTemperature.CELSIUS,
        device_class=SensorDeviceClass.TEMPERATURE,
        state_class=SensorStateClass.MEASUREMENT,
        suggested_display_precision=1,
    ),
    ApsSensorDescription(
        key="controller_mode",
        translation_key="controller_mode",
        path=("monitor", "status", "controller_mode"),
        entity_category=EntityCategory.DIAGNOSTIC,
    ),
    ApsSensorDescription(
        key="pcs_status",
        translation_key="pcs_status",
        path=("monitor", "status", "pcs_status"),
        device_class=SensorDeviceClass.ENUM,
        options=["normal", "sleep", "fault"],
        value_map=PCS_STATUS_TO_OPTION,
        icon="mdi:power-settings",
    ),
    ApsSensorDescription(
        key="grid_status",
        translation_key="grid_status",
        path=("monitor", "status", "grid_status"),
        device_class=SensorDeviceClass.ENUM,
        options=["on_grid", "off_grid"],
        value_map=GRID_STATUS_TO_OPTION,
        icon="mdi:transmission-tower",
    ),
    ApsSensorDescription(
        key="eps",
        translation_key="eps",
        path=("monitor", "status", "eps"),
        device_class=SensorDeviceClass.ENUM,
        options=["off", "on"],
        value_map=EPS_TO_OPTION,
        icon="mdi:home-battery",
    ),
    ApsSensorDescription(
        key="energy_imp",
        translation_key="energy_imp",
        path=("energies", "IMP"),
        native_unit_of_measurement=UnitOfEnergy.KILO_WATT_HOUR,
        device_class=SensorDeviceClass.ENERGY,
        state_class=SensorStateClass.TOTAL_INCREASING,
        suggested_display_precision=3,
    ),
    ApsSensorDescription(
        key="energy_exp",
        translation_key="energy_exp",
        path=("energies", "EXP"),
        native_unit_of_measurement=UnitOfEnergy.KILO_WATT_HOUR,
        device_class=SensorDeviceClass.ENERGY,
        state_class=SensorStateClass.TOTAL_INCREASING,
        suggested_display_precision=3,
    ),
    ApsSensorDescription(
        key="energy_gce",
        translation_key="energy_gce",
        path=("energies", "GCE"),
        native_unit_of_measurement=UnitOfEnergy.KILO_WATT_HOUR,
        device_class=SensorDeviceClass.ENERGY,
        state_class=SensorStateClass.TOTAL_INCREASING,
        suggested_display_precision=3,
    ),
    ApsSensorDescription(
        key="energy_oce",
        translation_key="energy_oce",
        path=("energies", "OCE"),
        native_unit_of_measurement=UnitOfEnergy.KILO_WATT_HOUR,
        device_class=SensorDeviceClass.ENERGY,
        state_class=SensorStateClass.TOTAL_INCREASING,
        suggested_display_precision=3,
    ),
    ApsSensorDescription(
        key="energy_gde",
        translation_key="energy_gde",
        path=("energies", "GDE"),
        native_unit_of_measurement=UnitOfEnergy.KILO_WATT_HOUR,
        device_class=SensorDeviceClass.ENERGY,
        state_class=SensorStateClass.TOTAL_INCREASING,
        suggested_display_precision=3,
    ),
    ApsSensorDescription(
        key="energy_ode",
        translation_key="energy_ode",
        path=("energies", "ODE"),
        native_unit_of_measurement=UnitOfEnergy.KILO_WATT_HOUR,
        device_class=SensorDeviceClass.ENERGY,
        state_class=SensorStateClass.TOTAL_INCREASING,
        suggested_display_precision=3,
    ),
    ApsSensorDescription(
        key="energy_gpie",
        translation_key="energy_gpie",
        path=("energies", "total", "GPIE"),
        native_unit_of_measurement=UnitOfEnergy.KILO_WATT_HOUR,
        device_class=SensorDeviceClass.ENERGY,
        state_class=SensorStateClass.TOTAL_INCREASING,
        suggested_display_precision=3,
    ),
    ApsSensorDescription(
        key="energy_gpex",
        translation_key="energy_gpex",
        path=("energies", "total", "GPEX"),
        native_unit_of_measurement=UnitOfEnergy.KILO_WATT_HOUR,
        device_class=SensorDeviceClass.ENERGY,
        state_class=SensorStateClass.TOTAL_INCREASING,
        suggested_display_precision=3,
    ),
    ApsSensorDescription(
        key="energy_opie",
        translation_key="energy_opie",
        path=("energies", "total", "OPIE"),
        native_unit_of_measurement=UnitOfEnergy.KILO_WATT_HOUR,
        device_class=SensorDeviceClass.ENERGY,
        state_class=SensorStateClass.TOTAL_INCREASING,
        suggested_display_precision=3,
    ),
    ApsSensorDescription(
        key="energy_opex",
        translation_key="energy_opex",
        path=("energies", "total", "OPEX"),
        native_unit_of_measurement=UnitOfEnergy.KILO_WATT_HOUR,
        device_class=SensorDeviceClass.ENERGY,
        state_class=SensorStateClass.TOTAL_INCREASING,
        suggested_display_precision=3,
    ),
    ApsSensorDescription(
        key="energy_gen",
        translation_key="energy_gen",
        path=("energies", "total", "GEN"),
        native_unit_of_measurement=UnitOfEnergy.KILO_WATT_HOUR,
        device_class=SensorDeviceClass.ENERGY,
        state_class=SensorStateClass.TOTAL_INCREASING,
        suggested_display_precision=3,
    ),
    ApsSensorDescription(
        key="energy_load",
        translation_key="energy_load",
        path=("energies", "total", "LOAD"),
        native_unit_of_measurement=UnitOfEnergy.KILO_WATT_HOUR,
        device_class=SensorDeviceClass.ENERGY,
        state_class=SensorStateClass.TOTAL_INCREASING,
        suggested_display_precision=3,
    ),
    ApsSensorDescription(
        key="system_status",
        translation_key="system_status",
        path=("systemstatus", "status"),
        device_class=SensorDeviceClass.ENUM,
        options=[
            "parallel",
            "modbus",
            "init",
            "selfcheck",
            "gencheck",
            "generator",
            "panel",
            "ems",
        ],
        icon="mdi:state-machine",
    ),
    ApsSensorDescription(
        key="init_status",
        translation_key="init_status",
        path=("systemstatus", "init", "status"),
        entity_category=EntityCategory.DIAGNOSTIC,
    ),
    ApsSensorDescription(
        key="init_step",
        translation_key="init_step",
        path=("systemstatus", "init", "step"),
        entity_category=EntityCategory.DIAGNOSTIC,
    ),
    ApsSensorDescription(
        key="meter_grid_type",
        translation_key="meter_grid_type",
        path=("systemstatus", "meter", "grid", "type"),
        entity_category=EntityCategory.DIAGNOSTIC,
    ),
    ApsSensorDescription(
        key="meter_pv_type",
        translation_key="meter_pv_type",
        path=("systemstatus", "meter", "pv", "type"),
        entity_category=EntityCategory.DIAGNOSTIC,
    ),
    ApsSensorDescription(
        key="meter_gen_type",
        translation_key="meter_gen_type",
        path=("systemstatus", "meter", "gen", "type"),
        entity_category=EntityCategory.DIAGNOSTIC,
    ),
    ApsSensorDescription(
        key="ems_mode",
        translation_key="ems_mode",
        path=("systemstatus", "ems", "mode"),
        entity_category=EntityCategory.DIAGNOSTIC,
    ),
    ApsSensorDescription(
        key="ems_set_power",
        translation_key="ems_set_power",
        path=("systemstatus", "ems", "setPower"),
        native_unit_of_measurement=UnitOfPower.WATT,
        device_class=SensorDeviceClass.POWER,
        entity_category=EntityCategory.DIAGNOSTIC,
    ),
    ApsSensorDescription(
        key="ems_charge_max",
        translation_key="ems_charge_max",
        path=("systemstatus", "ems", "chargeMax"),
        native_unit_of_measurement=UnitOfPower.WATT,
        device_class=SensorDeviceClass.POWER,
        entity_category=EntityCategory.DIAGNOSTIC,
    ),
    ApsSensorDescription(
        key="ems_discharge_max",
        translation_key="ems_discharge_max",
        path=("systemstatus", "ems", "dischargeMax"),
        native_unit_of_measurement=UnitOfPower.WATT,
        device_class=SensorDeviceClass.POWER,
        entity_category=EntityCategory.DIAGNOSTIC,
    ),
    ApsSensorDescription(
        key="parallel_role",
        translation_key="parallel_role",
        path=("systemstatus", "parallel", "role"),
        device_class=SensorDeviceClass.ENUM,
        options=["single", "master", "slave"],
        icon="mdi:connection",
    ),
    ApsSensorDescription(
        key="parallel_devices",
        translation_key="parallel_devices",
        path=("systemstatus", "parallel", "devices"),
        entity_category=EntityCategory.DIAGNOSTIC,
    ),
    ApsSensorDescription(
        key="modbus_addr",
        translation_key="modbus_addr",
        path=("systemstatus", "modbus", "addr"),
        entity_category=EntityCategory.DIAGNOSTIC,
    ),
    ApsSensorDescription(
        key="modbus_method",
        translation_key="modbus_method",
        path=("systemstatus", "modbus", "method"),
        entity_category=EntityCategory.DIAGNOSTIC,
    ),
    ApsSensorDescription(
        key="modbus_baud",
        translation_key="modbus_baud",
        path=("systemstatus", "modbus", "baud"),
        entity_category=EntityCategory.DIAGNOSTIC,
    ),
    ApsSensorDescription(
        key="modbus_power",
        translation_key="modbus_power",
        path=("systemstatus", "modbus", "power"),
        native_unit_of_measurement=UnitOfPower.WATT,
        device_class=SensorDeviceClass.POWER,
        entity_category=EntityCategory.DIAGNOSTIC,
    ),
    ApsSensorDescription(
        key="generator_grid_source",
        translation_key="generator_grid_source",
        path=("systemstatus", "generator", "gridSource"),
        device_class=SensorDeviceClass.ENUM,
        options=["detecting", "non_generator", "generator"],
        value_map=GRID_SOURCE_TO_OPTION,
        icon="mdi:engine",
    ),
    ApsSensorDescription(
        key="generator_work_status",
        translation_key="generator_work_status",
        path=("systemstatus", "generator", "workStatus"),
        entity_category=EntityCategory.DIAGNOSTIC,
    ),
    ApsSensorDescription(
        key="panel_index",
        translation_key="panel_index",
        path=("systemstatus", "panel", "index"),
        entity_category=EntityCategory.DIAGNOSTIC,
    ),
)


class ApsSensor(ApsEntity, SensorEntity):
    """Numeric or enum sensor backed by a coordinator path."""

    entity_description: ApsSensorDescription

    def __init__(
        self, coordinator: ApsCoordinator, description: ApsSensorDescription
    ) -> None:
        super().__init__(coordinator, description.key)
        self.entity_description = description

    @property
    def native_value(self) -> Any:
        raw = get_value(self.coordinator.data, self.entity_description.path)
        if raw is None:
            return None
        if self.entity_description.value_map:
            return self.entity_description.value_map.get(str(raw))
        return raw


class ApsTouScheduleSensor(ApsEntity, SensorEntity):
    """Read-only view of the TOU groups."""

    _attr_translation_key = "tou_schedule"
    _attr_icon = "mdi:calendar-clock"
    _attr_entity_category = EntityCategory.DIAGNOSTIC

    def __init__(self, coordinator: ApsCoordinator) -> None:
        super().__init__(coordinator, "tou_schedule")

    @property
    def native_value(self) -> int:
        groups = get_value(
            self.coordinator.data, ("mode", "energyStrategy", "TMI")
        )
        return len(groups) if isinstance(groups, list) else 0

    @property
    def extra_state_attributes(self) -> dict[str, Any]:
        groups = get_value(
            self.coordinator.data, ("mode", "energyStrategy", "TMI")
        )
        return {"groups": groups if isinstance(groups, list) else []}


class ApsLimitWindowSensor(ApsEntity, SensorEntity):
    """Read-only view of zero-export or peak-shaving windows."""

    _attr_icon = "mdi:timeline-clock"

    def __init__(
        self,
        coordinator: ApsCoordinator,
        key: str,
        block: str,
        inner: str,
        list_key: str,
    ) -> None:
        super().__init__(coordinator, key)
        self._attr_translation_key = key
        self._block = block
        self._inner = inner
        self._list_key = list_key

    @property
    def native_value(self) -> int:
        windows = get_value(
            self.coordinator.data,
            ("mode", self._block, self._inner, self._list_key),
        )
        return len(windows) if isinstance(windows, list) else 0

    @property
    def extra_state_attributes(self) -> dict[str, Any]:
        block = get_value(self.coordinator.data, ("mode", self._block))
        return block if isinstance(block, dict) else {}


class ApsPanelScheduleSensor(ApsEntity, SensorEntity):
    """Read-only view of the local control panel schedule."""

    _attr_translation_key = "panel_schedule"
    _attr_icon = "mdi:calendar-range"
    _attr_entity_category = EntityCategory.DIAGNOSTIC

    def __init__(self, coordinator: ApsCoordinator) -> None:
        super().__init__(coordinator, "panel_schedule")

    @property
    def native_value(self) -> int:
        power = get_value(self.coordinator.data, ("systemstatus", "panel", "power"))
        return len(power) if isinstance(power, list) else 0

    @property
    def extra_state_attributes(self) -> dict[str, Any]:
        panel = get_value(self.coordinator.data, ("systemstatus", "panel"))
        return panel if isinstance(panel, dict) else {}


class ApsAlarmDetailSensor(ApsEntity, SensorEntity):
    """Raw alarm words exposed only as diagnostics attributes."""

    _attr_translation_key = "alarm_detail"
    _attr_icon = "mdi:code-json"
    _attr_entity_category = EntityCategory.DIAGNOSTIC
    _attr_entity_registry_enabled_default = False

    def __init__(self, coordinator: ApsCoordinator) -> None:
        super().__init__(coordinator, "alarm_detail")

    @property
    def native_value(self) -> str | None:
        detail = (self.coordinator.data or {}).get("alarmdetail")
        if not isinstance(detail, dict):
            return None
        return detail.get("model")

    @property
    def extra_state_attributes(self) -> dict[str, Any]:
        detail = (self.coordinator.data or {}).get("alarmdetail")
        if not isinstance(detail, dict):
            return {}
        return {
            "layout": detail.get("layout"),
            "words": detail.get("words"),
        }


async def async_setup_entry(
    hass: HomeAssistant,
    entry: ConfigEntry,
    async_add_entities: AddEntitiesCallback,
) -> None:
    coordinator: ApsCoordinator = entry.runtime_data.coordinator
    entities: list[SensorEntity] = [
        ApsSensor(coordinator, description) for description in SENSORS
    ]
    entities.extend(
        [
            ApsTouScheduleSensor(coordinator),
            ApsLimitWindowSensor(
                coordinator, "zero_export_windows", "zeroExport", "ZEI", "ZET"
            ),
            ApsLimitWindowSensor(
                coordinator, "peak_shaving_windows", "peakShaving", "PSI", "PST"
            ),
            ApsPanelScheduleSensor(coordinator),
            ApsAlarmDetailSensor(coordinator),
        ]
    )
    async_add_entities(entities)
