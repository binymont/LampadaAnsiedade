import json
from dataclasses import dataclass
from enum import Enum
from pathlib import Path
from typing import Any, Dict, Mapping


class LampMode(Enum):
    OFF = "off"
    ON = "on"
    RELAX = "relax"
    FOCUS = "focus"


@dataclass
class LampState:
    mode: LampMode
    brightness: int
    color: str

    def as_dict(self) -> Dict[str, Any]:
        return {
            "mode": self.mode.value,
            "brightness": self.brightness,
            "color": self.color,
        }


class LampController:
    """Gerencia estados e efeitos da lâmpada de ansiedade."""

    DEFAULT_COLOR = "blue"
    DEFAULT_BRIGHTNESS = 0
    DEFAULT_DEVICE_ID = "ESP32-0001"

    def __init__(self, device_id: str | None = None) -> None:
        self.device_id = device_id or self.DEFAULT_DEVICE_ID
        self.connected = False
        self.state = LampState(
            mode=LampMode.OFF,
            brightness=self.DEFAULT_BRIGHTNESS,
            color=self.DEFAULT_COLOR,
        )

    def connect(self, device_id: str) -> str:
        self.device_id = str(device_id).strip() or self.DEFAULT_DEVICE_ID
        self.connected = True
        return self.device_id

    def disconnect(self) -> None:
        self.connected = False

    def is_connected(self) -> bool:
        return self.connected

    def turn_on(self, brightness: int = 50) -> LampState:
        self.state.mode = LampMode.ON
        self.state.brightness = self._normalize_brightness(brightness)
        return self.state

    def turn_off(self) -> LampState:
        self.state.mode = LampMode.OFF
        self.state.brightness = 0
        return self.state

    def relax_mode(self) -> LampState:
        self.state.mode = LampMode.RELAX
        self.state.brightness = 30
        self.state.color = "soft blue"
        return self.state

    def focus_mode(self) -> LampState:
        self.state.mode = LampMode.FOCUS
        self.state.brightness = 80
        self.state.color = "warm white"
        return self.state

    def set_color(self, color: str) -> LampState:
        self.state.color = str(color).strip() or self.DEFAULT_COLOR
        return self.state

    def set_brightness(self, brightness: int) -> LampState:
        self.state.brightness = self._normalize_brightness(brightness)
        return self.state

    def esp32_payload(self) -> Dict[str, Any]:
        return {
            "device_id": self.device_id,
            "connected": self.connected,
            "state": self.state.as_dict(),
        }

    def send_state_to_esp32(self) -> str:
        if not self.connected:
            raise RuntimeError("ESP32 device is not connected")
        return json.dumps(self.esp32_payload(), indent=2)

    def update_from_payload(self, payload: Mapping[str, Any]) -> LampState:
        device_id = payload.get("device_id")
        if device_id:
            self.device_id = str(device_id)

        state = payload.get("state", {})
        self.state.mode = LampMode(state.get("mode", self.state.mode.value))
        self.state.brightness = self._normalize_brightness(
            state.get("brightness", self.state.brightness)
        )
        self.state.color = str(state.get("color", self.state.color))
        return self.state

    def save_configuration(self, path: Path) -> None:
        path.parent.mkdir(parents=True, exist_ok=True)
        configuration = {
            "device_id": self.device_id,
            "connected": self.connected,
            **self.state.as_dict(),
        }
        path.write_text(json.dumps(configuration, indent=2), encoding="utf-8")

    def load_configuration(self, path: Path) -> None:
        if not path.exists():
            return

        try:
            config = json.loads(path.read_text(encoding="utf-8"))
        except (json.JSONDecodeError, TypeError, ValueError):
            return

        self.device_id = config.get("device_id", self.device_id)
        self.connected = bool(config.get("connected", self.connected))
        self.state.mode = LampMode(config.get("mode", self.state.mode.value))
        self.state.brightness = self._normalize_brightness(
            config.get("brightness", self.DEFAULT_BRIGHTNESS)
        )
        self.state.color = str(config.get("color", self.DEFAULT_COLOR))

    @staticmethod
    def _normalize_brightness(brightness: Any) -> int:
        try:
            value = int(brightness)
        except (TypeError, ValueError):
            return 0
        return max(0, min(value, 100))
