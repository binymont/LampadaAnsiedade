from pathlib import Path

from lampada_ansiedade.controller import LampController, LampMode


def test_turn_on_sets_mode_and_brightness() -> None:
    controller = LampController()
    state = controller.turn_on(brightness=70)

    assert state.mode == LampMode.ON
    assert state.brightness == 70


def test_turn_on_normalizes_brightness() -> None:
    controller = LampController()
    state = controller.turn_on(brightness=150)

    assert state.brightness == 100


def test_turn_off_sets_mode_off() -> None:
    controller = LampController()
    state = controller.turn_off()

    assert state.mode == LampMode.OFF
    assert state.brightness == 0


def test_relax_mode_sets_soft_blue_color() -> None:
    controller = LampController()
    state = controller.relax_mode()

    assert state.mode == LampMode.RELAX
    assert state.color == "soft blue"


def test_set_color_changes_color() -> None:
    controller = LampController()
    state = controller.set_color("lavender")

    assert state.color == "lavender"


def test_set_brightness_bounds() -> None:
    controller = LampController()
    controller.set_brightness(200)
    assert controller.state.brightness == 100
    controller.set_brightness(-10)
    assert controller.state.brightness == 0


def test_connect_sets_device_and_connected() -> None:
    controller = LampController()
    device_id = controller.connect("ESP32-ANSIEDADE-001")

    assert controller.is_connected()
    assert device_id == "ESP32-ANSIEDADE-001"
    assert controller.esp32_payload()["device_id"] == device_id


def test_send_state_to_esp32_requires_connection() -> None:
    controller = LampController()

    try:
        controller.send_state_to_esp32()
        assert False, "Expected RuntimeError when ESP32 is disconnected"
    except RuntimeError as exc:
        assert "not connected" in str(exc)


def test_update_from_payload_applies_state() -> None:
    controller = LampController()
    payload = {
        "device_id": "ESP32-RECEIVER-002",
        "state": {"mode": "focus", "brightness": 90, "color": "warm white"},
    }

    controller.update_from_payload(payload)

    assert controller.device_id == "ESP32-RECEIVER-002"
    assert controller.state.mode == LampMode.FOCUS
    assert controller.state.brightness == 90
    assert controller.state.color == "warm white"


def test_save_and_load_configuration(tmp_path: Path) -> None:
    controller = LampController()
    controller.connect("ESP32-ANSIEDADE-001")
    controller.relax_mode()
    file_path = tmp_path / "config.json"

    controller.save_configuration(file_path)
    restored = LampController()
    restored.load_configuration(file_path)

    assert restored.device_id == "ESP32-ANSIEDADE-001"
    assert restored.connected is True
    assert restored.state.mode == LampMode.RELAX
    assert restored.state.color == "soft blue"
    assert file_path.read_text(encoding="utf-8").startswith("{")
