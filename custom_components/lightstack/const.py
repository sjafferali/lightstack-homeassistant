"""Constants for LightStack integration."""

from typing import Final

# Base component constants
NAME: Final = "LightStack"
DOMAIN: Final = "lightstack"
VERSION: Final = "1.0.0"
MANUFACTURER: Final = "LightStack"

ISSUE_URL: Final = "https://github.com/sjafferali/lightstack-homeassistant/issues"

# Icons
ICON_ALERT: Final = "mdi:alert"
ICON_ALERT_CIRCLE: Final = "mdi:alert-circle"
ICON_CHECK_CIRCLE: Final = "mdi:check-circle"
ICON_CLEAR_ALL: Final = "mdi:notification-clear-all"
ICON_LED: Final = "mdi:led-on"
ICON_LED_OFF: Final = "mdi:led-off"
ICON_LED_STRIP: Final = "mdi:led-strip-variant"

# Platforms
BINARY_SENSOR: Final = "binary_sensor"
SENSOR: Final = "sensor"
BUTTON: Final = "button"
PLATFORMS: Final = [BINARY_SENSOR, SENSOR, BUTTON]

# Configuration
CONF_HOST: Final = "host"
CONF_PORT: Final = "port"

# Defaults
DEFAULT_HOST: Final = "localhost"
DEFAULT_PORT: Final = 8080

# WebSocket event types (server -> client)
WS_EVENT_CONNECTION_ESTABLISHED: Final = "connection_established"
WS_EVENT_ALERT_TRIGGERED: Final = "alert_triggered"
WS_EVENT_ALERT_CLEARED: Final = "alert_cleared"
WS_EVENT_ALL_ALERTS_CLEARED: Final = "all_alerts_cleared"
WS_EVENT_CURRENT_ALERT_CHANGED: Final = "current_alert_changed"
WS_EVENT_LED_PLAN_CHANGED: Final = "led_plan_changed"
WS_EVENT_COMMAND_RESULT: Final = "command_result"
WS_EVENT_ERROR: Final = "error"

# WebSocket command types (client -> server)
WS_CMD_PING: Final = "ping"
WS_CMD_GET_STATE: Final = "get_state"
WS_CMD_GET_ACTIVE_ALERTS: Final = "get_active_alerts"
WS_CMD_GET_ALL_ALERTS: Final = "get_all_alerts"
WS_CMD_TRIGGER_ALERT: Final = "trigger_alert"
WS_CMD_CLEAR_ALERT: Final = "clear_alert"
WS_CMD_CLEAR_ALL_ALERTS: Final = "clear_all_alerts"

# Priority levels
PRIORITY_CRITICAL: Final = 1
PRIORITY_HIGH: Final = 2
PRIORITY_MEDIUM: Final = 3
PRIORITY_LOW: Final = 4
PRIORITY_INFO: Final = 5

PRIORITY_NAMES: Final = {
    PRIORITY_CRITICAL: "Critical",
    PRIORITY_HIGH: "High",
    PRIORITY_MEDIUM: "Medium",
    PRIORITY_LOW: "Low",
    PRIORITY_INFO: "Info",
}

# LED bar geometry. LED 1 is the bottom of the switch, LED 7 the top.
LED_COUNT: Final = 7
LED_MIN: Final = 1
LED_MAX: Final = 7

# Where an alert renders.
LED_SCOPE_BAR: Final = "bar"
LED_SCOPE_INDIVIDUAL: Final = "individual"

# What the switch as a whole is doing.
LED_MODE_BAR: Final = "bar"
LED_MODE_INDIVIDUAL: Final = "individual"
LED_MODE_IDLE: Final = "idle"

# Effects the switch accepts for the whole LED bar.
BAR_EFFECT_NAMES: Final = {
    "off": "Off",
    "solid": "Solid",
    "fast_blink": "Fast Blink",
    "slow_blink": "Slow Blink",
    "pulse": "Pulse",
    "chase": "Chase",
    "open_close": "Open/Close",
    "small_to_big": "Small to Big",
    "aurora": "Aurora",
    "slow_falling": "Slow Falling",
    "medium_falling": "Medium Falling",
    "fast_falling": "Fast Falling",
    "slow_rising": "Slow Rising",
    "medium_rising": "Medium Rising",
    "fast_rising": "Fast Rising",
    "medium_blink": "Medium Blink",
    "slow_chase": "Slow Chase",
    "fast_chase": "Fast Chase",
    "fast_siren": "Fast Siren",
    "slow_siren": "Slow Siren",
    "clear_effect": "Clear Effect",
}

# Effects the switch accepts for a single LED. The bar-wide animations have no
# per-LED equivalent, and falling/rising replace the speed variants.
INDIVIDUAL_EFFECT_NAMES: Final = {
    "off": "Off",
    "solid": "Solid",
    "fast_blink": "Fast Blink",
    "slow_blink": "Slow Blink",
    "pulse": "Pulse",
    "chase": "Chase",
    "falling": "Falling",
    "rising": "Rising",
    "aurora": "Aurora",
    "clear_effect": "Clear Effect",
}

# Every effect name, for resolving a display name regardless of scope.
LED_EFFECT_NAMES: Final = {**BAR_EFFECT_NAMES, **INDIVIDUAL_EFFECT_NAMES}

# Inovelli LED Color mapping (0-255)
LED_COLOR_RED: Final = 0
LED_COLOR_ORANGE: Final = 21
LED_COLOR_YELLOW: Final = 42
LED_COLOR_GREEN: Final = 85
LED_COLOR_CYAN: Final = 127
LED_COLOR_BLUE: Final = 170
LED_COLOR_PURPLE: Final = 212
LED_COLOR_PINK: Final = 234
LED_COLOR_WHITE: Final = 255

LED_COLOR_NAMES: Final = {
    LED_COLOR_RED: "Red",
    LED_COLOR_ORANGE: "Orange",
    LED_COLOR_YELLOW: "Yellow",
    LED_COLOR_GREEN: "Green",
    LED_COLOR_CYAN: "Cyan",
    LED_COLOR_BLUE: "Blue",
    LED_COLOR_PURPLE: "Purple",
    LED_COLOR_PINK: "Pink",
    LED_COLOR_WHITE: "White",
}

# Service names
SERVICE_TRIGGER_ALERT: Final = "trigger_alert"
SERVICE_CLEAR_ALERT: Final = "clear_alert"
SERVICE_CLEAR_ALL_ALERTS: Final = "clear_all_alerts"
SERVICE_APPLY_LED_PLAN: Final = "apply_led_plan"

# Service data fields
ATTR_ALERT_KEY: Final = "alert_key"
ATTR_PRIORITY: Final = "priority"
ATTR_NOTE: Final = "note"
ATTR_TOPIC: Final = "topic"
ATTR_DELAY_MS: Final = "delay_ms"

# The switch has no bitmask for LED targeting, so each LED is addressed by its
# own command. Inovelli spaces its per-LED commands about this far apart, which
# keeps the Zigbee link from dropping them.
DEFAULT_COMMAND_DELAY_MS: Final = 100

# The MQTT integration carries the LED commands to the switch.
MQTT_DOMAIN: Final = "mqtt"
MQTT_SERVICE_PUBLISH: Final = "publish"

# Sensor attributes
ATTR_IS_ALL_CLEAR: Final = "is_all_clear"
ATTR_ACTIVE_COUNT: Final = "active_count"
ATTR_LED_COLOR: Final = "led_color"
ATTR_LED_COLOR_NAME: Final = "led_color_name"
ATTR_LED_EFFECT: Final = "led_effect"
ATTR_LED_EFFECT_NAME: Final = "led_effect_name"
ATTR_LED_BRIGHTNESS: Final = "led_brightness"
ATTR_LED_DURATION: Final = "led_duration"
ATTR_LED_DURATION_NAME: Final = "led_duration_name"
ATTR_LAST_TRIGGERED: Final = "last_triggered"
ATTR_DESCRIPTION: Final = "description"
ATTR_EFFECTIVE_PRIORITY: Final = "effective_priority"
ATTR_PRIORITY_NAME: Final = "priority_name"
ATTR_LED_SCOPE: Final = "led_scope"
ATTR_LED_POSITIONS: Final = "led_positions"

# LED plan attributes
ATTR_MODE: Final = "mode"
ATTR_BAR_ALERT_KEY: Final = "bar_alert_key"
ATTR_LEDS: Final = "leds"
ATTR_LIT_COUNT: Final = "lit_count"
ATTR_SHOWING: Final = "showing"
ATTR_SUPPRESSED: Final = "suppressed"
ATTR_COMMANDS: Final = "commands"

# Error codes from WebSocket API
ERROR_MISSING_ALERT_KEY: Final = "MISSING_ALERT_KEY"
ERROR_ALERT_NOT_FOUND: Final = "ALERT_NOT_FOUND"
ERROR_INVALID_MESSAGE: Final = "INVALID_MESSAGE"
ERROR_INVALID_JSON: Final = "INVALID_JSON"
ERROR_UNKNOWN_COMMAND: Final = "UNKNOWN_COMMAND"

# Reconnection settings
RECONNECT_INTERVAL: Final = 5  # seconds
CONNECTION_TIMEOUT: Final = 10  # seconds

# State values
STATE_ALL_CLEAR: Final = "All Clear"

STARTUP_MESSAGE: Final = f"""
-------------------------------------------------------------------
{NAME}
Version: {VERSION}
This is a custom integration!
If you have any issues with this you need to open an issue here:
{ISSUE_URL}
-------------------------------------------------------------------
"""
