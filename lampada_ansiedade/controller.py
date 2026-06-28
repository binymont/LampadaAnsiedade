from dataclasses import dataclass
from enum import Enum
from pathlib import Path
from typing import Dict, List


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


class LampController:
    """Gerencia estados e efeitos da lâmpada de ansiedade."""

    def __init__(self) -> None:
        self.state = LampState(mode=LampMode.OFF, brightness=0, color="blue")

    def turn_on(self, brightness: int = 50) -> LampState:
        self.state.mode = LampMode.ON
        self.state.brightness = max(0, min(brightness, 100))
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

    def save_configuration(self, path: Path) -> None:
        configuration = {
            "mode": self.state.mode.value,
            "brightness": self.state.brightness,
            "color": self.state.color,
        }
        path.write_text(str(configuration), encoding="utf-8")

    def load_configuration(self, path: Path) -> None:
        if not path.exists():
            return
        data = path.read_text(encoding="utf-8")
        config = eval(data)
        self.state.mode = LampMode(config.get("mode", "off"))
        self.state.brightness = int(config.get("brightness", 0))
        self.state.color = config.get("color", "blue")
