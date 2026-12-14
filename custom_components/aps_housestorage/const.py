"""Constants for the APS HouseStorage integration."""

DOMAIN = "aps_housestorage"

DEFAULT_PORT = 80
DEFAULT_SCAN_INTERVAL = 60
MIN_SCAN_INTERVAL = 15
MAX_SCAN_INTERVAL = 3600

CONF_ALARMDETAIL = "alarmdetail"
CONF_ALARMDETAIL_INTERVAL = "alarmdetail_interval"
DEFAULT_ALARMDETAIL_INTERVAL = 300
MIN_ALARMDETAIL_INTERVAL = 60

ENDPOINTS = (
    "devices",
    "alarms",
    "alarmdetail",
    "monitor",
    "energies",
    "mode",
    "systemstatus",
)

MODE_TO_OPTION = {
    "1": "ai",
    "2": "self_consumption",
    "3": "time_of_use",
    "4": "backup",
}
OPTION_TO_MODE = {value: key for key, value in MODE_TO_OPTION.items()}

AI_OFFLINE_TO_OPTION = {"0": "self_consumption", "1": "remote_shutdown"}
OPTION_TO_AI_OFFLINE = {value: key for key, value in AI_OFFLINE_TO_OPTION.items()}

PCS_STATUS_TO_OPTION = {"0": "normal", "1": "sleep", "2": "fault"}
GRID_STATUS_TO_OPTION = {"0": "on_grid", "1": "off_grid"}
EPS_TO_OPTION = {"0": "off", "1": "on"}
ROLE_TO_OPTION = {"single": "single", "master": "master", "slave": "slave"}
GRID_SOURCE_TO_OPTION = {
    "0": "detecting",
    "1": "non_generator",
    "2": "generator",
}

ALARM_KEYS = (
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

MAX_SET_POWER = 6000
MAX_GRID_CURRENT = 200

PLATFORMS = ["sensor", "binary_sensor", "select", "number", "switch"]
