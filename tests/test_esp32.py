import json
from pathlib import Path

from lampada_ansiedade.controller import LampController
from lampada_ansiedade.esp32 import ESP32Device


def test_esp32_connect_and_payload() -> None:
    controller = LampController()
    esp32 = ESP32Device(device_id="ESP32-TEST-001")

    esp32.connect()
    payload = esp32.send(controller)

    assert esp32.is_connected()
    assert "ESP32-TEST-001" in payload
    data = json.loads(payload)
    assert data["device_id"] == "ESP32-TEST-001"
    assert data["connected"] is True


def test_esp32_receive_and_update_controller(tmp_path: Path) -> None:
    controller = LampController()
    esp32 = ESP32Device(device_id="ESP32-TEST-002")
    esp32.connect()

    controller.turn_on(brightness=40)
    payload = esp32.send(controller)

    updated_controller = LampController()
    esp32.update_controller(updated_controller, payload)

    assert updated_controller.state.mode == controller.state.mode
    assert updated_controller.state.brightness == controller.state.brightness
    assert updated_controller.state.color == controller.state.color


def test_esp32_persist_state(tmp_path: Path) -> None:
    controller = LampController()
    esp32 = ESP32Device(device_id="ESP32-TEST-003")
    esp32.connect()

    controller.focus_mode()
    file_path = tmp_path / "esp32_state.json"
    esp32.persist_state(file_path, controller)

    assert file_path.exists()
    content = file_path.read_text(encoding="utf-8")
    data = json.loads(content)
    assert data["device_id"] == "ESP32-TEST-003"
    assert data["state"]["mode"] == "focus"
