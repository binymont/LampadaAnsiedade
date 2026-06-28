from pathlib import Path

from lampada_ansiedade.smart_lamp import SmartLamp


def test_apply_scene_sets_state() -> None:
    lamp = SmartLamp(device_id="ESP32-TEST-010")
    lamp.connect_device()

    lamp.apply_scene("focus")

    status = lamp.status()
    assert status["mode"] == "focus"
    assert status["brightness"] == 80
    assert status["color"] == "warm white"


def test_available_scenes_contains_relax_focus_warm() -> None:
    lamp = SmartLamp()

    scenes = lamp.available_scenes()

    assert "relax" in scenes
    assert "focus" in scenes
    assert "warm" in scenes


def test_load_and_save_state(tmp_path: Path) -> None:
    lamp = SmartLamp(device_id="ESP32-TEST-011")
    lamp.connect_device()
    lamp.apply_scene("relax")
    config_path = tmp_path / "lamp_state.json"

    lamp.save_state(config_path)

    restored = SmartLamp()
    restored.load_state(config_path)

    assert restored.status()["device_id"] == "ESP32-TEST-011"
    assert restored.status()["connected"] is True
    assert restored.status()["mode"] == "relax"
