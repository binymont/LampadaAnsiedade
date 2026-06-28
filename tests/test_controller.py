from pathlib import Path

from lampada_ansiedade.controller import LampController, LampMode


def test_turn_on_sets_mode_and_brightness() -> None:
    controller = LampController()
    state = controller.turn_on(brightness=70)

    assert state.mode == LampMode.ON
    assert state.brightness == 70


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


def test_save_and_load_configuration(tmp_path: Path) -> None:
    controller = LampController()
    controller.relax_mode()
    file_path = tmp_path / "config.txt"

    controller.save_configuration(file_path)
    restored = LampController()
    restored.load_configuration(file_path)

    assert restored.state.mode == LampMode.RELAX
    assert restored.state.color == "soft blue"
