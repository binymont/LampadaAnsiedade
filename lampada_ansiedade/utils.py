from pathlib import Path
from typing import Any, Dict


def ensure_directories(base_path: Path) -> None:
    base_path.mkdir(parents=True, exist_ok=True)
    (base_path / "logs").mkdir(exist_ok=True)
    (base_path / "configs").mkdir(exist_ok=True)


def current_status(state: Dict[str, Any]) -> str:
    return (
        f"Lâmpada: {state['mode']} | Brilho: {state['brightness']} "
        f"| Cor: {state['color']}"
    )
