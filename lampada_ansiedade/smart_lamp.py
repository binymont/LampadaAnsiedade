from pathlib import Path
from typing import Dict

from lampada_ansiedade.controller import LampController, LampMode
from lampada_ansiedade.esp32 import ESP32Device


class SmartLamp:
    PRESETS: Dict[str, Dict[str, object]] = {
        "relax": {
            "mode": LampMode.RELAX,
            "brightness": 30,
            "color": "soft blue",
        },
        "focus": {
            "mode": LampMode.FOCUS,
            "brightness": 80,
            "color": "warm white",
        },
        "warm": {
            "mode": LampMode.ON,
            "brightness": 50,
            "color": "amber",
        },
        "cool": {
            "mode": LampMode.ON,
            "brightness": 70,
            "color": "cool white",
        },
        "off": {
            "mode": LampMode.OFF,
            "brightness": 0,
            "color": LampController.DEFAULT_COLOR,
        },
    }

    def __init__(self, device_id: str | None = None) -> None:
        self.controller = LampController(device_id=device_id)
        self.device = ESP32Device(device_id=self.controller.device_id)

    def connect_device(self) -> str:
        self.device.connect()
        return self.controller.connect(self.device.device_id)

    def disconnect_device(self) -> None:
        self.device.disconnect()
        self.controller.disconnect()

    def apply_scene(self, scene_name: str) -> None:
        scene = self.PRESETS.get(scene_name.lower())
        if not scene:
            raise ValueError(f"Cena desconhecida: {scene_name}")

        self.controller.state.mode = scene["mode"]
        self.controller.state.brightness = int(scene["brightness"])
        self.controller.state.color = str(scene["color"])

    def send_to_esp32(self) -> str:
        if not self.device.is_connected():
            raise RuntimeError("ESP32 não está conectado")
        return self.device.send(self.controller)

    def receive_from_esp32(self, payload: str) -> None:
        self.device.update_controller(self.controller, payload)

    def save_state(self, path: Path) -> None:
        self.controller.save_configuration(path)

    def load_state(self, path: Path) -> None:
        self.controller.load_configuration(path)
        self.device.device_id = self.controller.device_id
        self.device.connected = self.controller.connected

    def available_scenes(self) -> list[str]:
        return list(self.PRESETS.keys())

    def status(self) -> Dict[str, object]:
        return {
            "device_id": self.device.device_id,
            "connected": self.device.is_connected(),
            **self.controller.state.as_dict(),
        }
