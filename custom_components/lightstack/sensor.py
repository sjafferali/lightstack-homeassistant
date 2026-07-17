"""Sensor platform for LightStack integration."""

from __future__ import annotations

from typing import Any

from homeassistant.components.sensor import SensorEntity
from homeassistant.config_entries import ConfigEntry
from homeassistant.core import HomeAssistant
from homeassistant.helpers.entity_platform import AddEntitiesCallback

from .const import (
    ATTR_ACTIVE_COUNT,
    ATTR_ALERT_KEY,
    ATTR_BAR_ALERT_KEY,
    ATTR_COMMANDS,
    ATTR_DESCRIPTION,
    ATTR_EFFECTIVE_PRIORITY,
    ATTR_IS_ALL_CLEAR,
    ATTR_LAST_TRIGGERED,
    ATTR_LED_BRIGHTNESS,
    ATTR_LED_COLOR,
    ATTR_LED_COLOR_NAME,
    ATTR_LED_DURATION,
    ATTR_LED_DURATION_NAME,
    ATTR_LED_EFFECT,
    ATTR_LED_EFFECT_NAME,
    ATTR_LED_POSITIONS,
    ATTR_LED_SCOPE,
    ATTR_LEDS,
    ATTR_LIT_COUNT,
    ATTR_MODE,
    ATTR_PRIORITY_NAME,
    ATTR_SHOWING,
    ATTR_SUPPRESSED,
    DOMAIN,
    ICON_ALERT,
    ICON_CHECK_CIRCLE,
    ICON_LED,
    ICON_LED_OFF,
    ICON_LED_STRIP,
    LED_COLOR_NAMES,
    LED_EFFECT_NAMES,
    LED_MODE_INDIVIDUAL,
    PRIORITY_NAMES,
    STATE_ALL_CLEAR,
)
from .coordinator import LightStackCoordinator, LightStackLedPlan
from .entity import LightStackEntity


async def async_setup_entry(
    hass: HomeAssistant,
    entry: ConfigEntry,
    async_add_entities: AddEntitiesCallback,
) -> None:
    """Set up LightStack sensors based on a config entry."""
    coordinator: LightStackCoordinator = hass.data[DOMAIN][entry.entry_id]
    async_add_entities(
        [
            LightStackCurrentAlertSensor(coordinator, entry.entry_id),
            LightStackLedPlanSensor(coordinator, entry.entry_id),
        ]
    )


class LightStackCurrentAlertSensor(LightStackEntity, SensorEntity):
    """Sensor showing the current (highest priority) active alert."""

    _attr_translation_key = "current_alert"

    def __init__(
        self,
        coordinator: LightStackCoordinator,
        entry_id: str,
    ) -> None:
        """Initialize the sensor."""
        super().__init__(coordinator, entry_id)
        self._attr_unique_id = f"{entry_id}_current_alert"

    @property
    def native_value(self) -> str:
        """Return the current alert name or 'All Clear'."""
        if self.coordinator.data is None:
            return STATE_ALL_CLEAR

        if self.coordinator.data.is_all_clear:
            return STATE_ALL_CLEAR

        alert = self.coordinator.data.current_alert
        if alert is None:
            return STATE_ALL_CLEAR

        return alert.name or alert.alert_key

    @property
    def icon(self) -> str:
        """Return the icon based on alert status."""
        if self.coordinator.data is None or self.coordinator.data.is_all_clear:
            return ICON_CHECK_CIRCLE
        return ICON_ALERT

    @property
    def extra_state_attributes(self) -> dict[str, Any]:
        """Return additional state attributes."""
        if self.coordinator.data is None:
            return {
                ATTR_IS_ALL_CLEAR: True,
                ATTR_ACTIVE_COUNT: 0,
            }

        attrs = {
            ATTR_IS_ALL_CLEAR: self.coordinator.data.is_all_clear,
            ATTR_ACTIVE_COUNT: self.coordinator.data.active_count,
        }

        alert = self.coordinator.data.current_alert
        if alert is not None:
            attrs[ATTR_ALERT_KEY] = alert.alert_key
            attrs[ATTR_EFFECTIVE_PRIORITY] = alert.effective_priority
            attrs[ATTR_PRIORITY_NAME] = PRIORITY_NAMES.get(
                alert.effective_priority, "Unknown"
            )
            # Where the alert renders: the whole bar, or specific LEDs (1-7).
            attrs[ATTR_LED_SCOPE] = alert.led_scope
            attrs[ATTR_LED_POSITIONS] = alert.led_positions
            # LED color attributes
            attrs[ATTR_LED_COLOR] = alert.led_color
            attrs[ATTR_LED_COLOR_NAME] = self._get_color_name(alert.led_color)
            # LED effect attributes
            attrs[ATTR_LED_EFFECT] = alert.led_effect
            attrs[ATTR_LED_EFFECT_NAME] = self._get_effect_name(alert.led_effect)
            # LED brightness and duration
            attrs[ATTR_LED_BRIGHTNESS] = alert.led_brightness
            attrs[ATTR_LED_DURATION] = alert.led_duration
            attrs[ATTR_LED_DURATION_NAME] = self._get_duration_name(alert.led_duration)
            # Other attributes
            attrs[ATTR_LAST_TRIGGERED] = alert.last_triggered_at
            attrs[ATTR_DESCRIPTION] = alert.description

        return attrs

    def _get_color_name(self, color_value: int | None) -> str | None:
        """Get the color name for a color value."""
        return get_color_name(color_value)

    def _get_effect_name(self, effect_value: str | None) -> str | None:
        """Get the display name for an effect value."""
        return get_effect_name(effect_value)

    def _get_duration_name(self, duration_value: int | None) -> str | None:
        """Get the human-readable duration name."""
        return get_duration_name(duration_value)


class LightStackLedPlanSensor(LightStackEntity, SensorEntity):
    """
    What the switch is displaying across all seven LEDs.

    Several alerts can be on the switch at once, each holding its own LEDs, so
    this reports the whole bar rather than a single winning alert. The
    `commands` attribute is the Zigbee2MQTT payload sequence that reproduces it.
    """

    _attr_translation_key = "led_plan"

    def __init__(
        self,
        coordinator: LightStackCoordinator,
        entry_id: str,
    ) -> None:
        """Initialize the sensor."""
        super().__init__(coordinator, entry_id)
        self._attr_unique_id = f"{entry_id}_led_plan"

    @property
    def _plan(self) -> LightStackLedPlan:
        """Return the current LED plan."""
        if self.coordinator.data is None:
            return LightStackLedPlan()
        return self.coordinator.data.led_plan

    @property
    def native_value(self) -> str:
        """
        Return how the switch is being driven: idle, bar, or individual.

        This stays stable while the alerts behind it come and go, which makes it
        a poor automation trigger on its own — trigger on the entity's state
        changes instead, which fire on attribute changes too.
        """
        return self._plan.mode

    @property
    def icon(self) -> str:
        """Return the icon based on whether anything is lit."""
        plan = self._plan
        if plan.is_all_clear:
            return ICON_LED_OFF
        return ICON_LED_STRIP if plan.mode == LED_MODE_INDIVIDUAL else ICON_LED

    @property
    def extra_state_attributes(self) -> dict[str, Any]:
        """Return the full display state, including the payloads to publish."""
        plan = self._plan

        return {
            ATTR_MODE: plan.mode,
            ATTR_IS_ALL_CLEAR: plan.is_all_clear,
            ATTR_BAR_ALERT_KEY: plan.bar_alert_key,
            ATTR_LIT_COUNT: len(plan.lit_leds),
            # The alerts on the switch right now, bottom LED first.
            ATTR_SHOWING: plan.showing,
            # Active alerts that are not on the switch: either outranked on every
            # LED they claim, or hidden underneath a whole-bar alert.
            ATTR_SUPPRESSED: plan.suppressed,
            ATTR_LEDS: [
                {
                    "led": slot.led,
                    "alert_key": slot.alert_key,
                    "effect": slot.effect,
                    "effect_name": get_effect_name(slot.effect),
                    "color": slot.color,
                    "color_name": get_color_name(slot.color),
                    "level": slot.level,
                    "duration": slot.duration,
                }
                for slot in plan.leds
            ],
            # Publish these to zigbee2mqtt/<device>/set, in order.
            ATTR_COMMANDS: plan.commands,
        }


def get_color_name(color_value: int | None) -> str | None:
    """Get the color name for an Inovelli color value."""
    if color_value is None:
        return None

    if color_value in LED_COLOR_NAMES:
        return LED_COLOR_NAMES[color_value]

    closest_color = min(LED_COLOR_NAMES.keys(), key=lambda x: abs(x - color_value))
    return LED_COLOR_NAMES[closest_color]


def get_effect_name(effect_value: str | None) -> str | None:
    """Get the display name for an effect value."""
    if effect_value is None:
        return None
    return LED_EFFECT_NAMES.get(effect_value, effect_value.replace("_", " ").title())


def get_duration_name(duration_value: int | None) -> str | None:
    """Get the human-readable duration name.

    Duration encoding:
    - 0: Disabled
    - 1-60: seconds
    - 61-120: minutes (value - 60)
    - 121-254: hours (value - 120)
    - 255: Indefinitely
    """
    if duration_value is None:
        return None
    if duration_value == 0:
        return "Disabled"
    if duration_value <= 60:
        return f"{duration_value} Second{'s' if duration_value != 1 else ''}"
    if duration_value <= 120:
        minutes = duration_value - 60
        return f"{minutes} Minute{'s' if minutes != 1 else ''}"
    if duration_value <= 254:
        hours = duration_value - 120
        return f"{hours} Hour{'s' if hours != 1 else ''}"
    return "Indefinitely"
