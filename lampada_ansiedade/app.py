from argparse import ArgumentParser
from pathlib import Path

from lampada_ansiedade.smart_lamp import SmartLamp
from lampada_ansiedade.utils import current_status, ensure_directories


def parse_args() -> ArgumentParser:
    parser = ArgumentParser(
        description="Simula a lâmpada inteligente anti-ansiedade com ESP32"
    )
    parser.add_argument(
        "--scene",
        "-s",
        choices=list(SmartLamp.PRESETS.keys()),
        help="Cena predefinida a aplicar",
    )
    parser.add_argument(
        "--config",
        "-c",
        default="configs/lamp_config.json",
        help="Caminho para salvar/carregar a configuração",
    )
    return parser


def main() -> None:
    parser = parse_args()
    args = parser.parse_args()

    base_path = Path(__file__).resolve().parent.parent
    ensure_directories(base_path)
    config_path = base_path / args.config

    lamp = SmartLamp(device_id="ESP32-ANSIEDADE-001")
    lamp.connect_device()

    print("Lâmpada de Ansiedade iniciada")
    print(f"Conectado ao dispositivo ESP32: {lamp.device.device_id}")

    scenes = [args.scene] if args.scene else ["relax", "focus", "warm"]
    for scene in scenes:
        lamp.apply_scene(scene)
        status = lamp.status()
        print(f"Cena: {scene}", current_status(status))
        print("Payload ESP32:", lamp.send_to_esp32())

    lamp.save_state(config_path)
    print(f"Configuração salva em {config_path}")

    restored_lamp = SmartLamp()
    restored_lamp.load_state(config_path)
    restored_status = restored_lamp.status()
    print("Configuração restaurada:", current_status(restored_status))
    print("Restored payload ESP32:", restored_lamp.send_to_esp32())


if __name__ == "__main__":
    main()
