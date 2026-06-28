import json
from pathlib import Path
from typing import Any, Dict

from lampada_ansiedade.controller import LampController


class ESP32Device:
    def __init__(self, device_id: str = "ESP32-0001") -> None:
        self.device_id = str(device_id).strip() or "ESP32-0001"
        self.connected = False

    def connect(self) -> None:
        self.connected = True

    def disconnect(self) -> None:
        self.connected = False

    def is_connected(self) -> bool:
        return self.connected

    def payload(self, controller: LampController) -> Dict[str, Any]:
        return {
            "device_id": self.device_id,
            "connected": self.connected,
            "state": controller.state.as_dict(),
        }

    def send(self, controller: LampController) -> str:
        if not self.connected:
            raise RuntimeError("ESP32 device is not connected")
        return json.dumps(self.payload(controller), indent=2)

    def receive(self, payload: str) -> Dict[str, Any]:
        try:
            return json.loads(payload)
        except json.JSONDecodeError as exc:
            raise ValueError("Invalid ESP32 payload") from exc

    def persist_state(self, path: Path, controller: LampController) -> None:
        path.parent.mkdir(parents=True, exist_ok=True)
        path.write_text(self.send(controller), encoding="utf-8")

    def update_controller(self, controller: LampController, payload: str) -> LampController:
        data = self.receive(payload)
        controller.update_from_payload(data)
        self.device_id = str(data.get("device_id", self.device_id))
        self.connected = bool(data.get("connected", self.connected))
        return controller
