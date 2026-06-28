import time


def main() -> None:
    """Simula o funcionamento de uma lâmpada inteligente anti-ansiedade."""
    print("Lâmpada de Ansiedade iniciada")
    for nivel in range(1, 6):
        print(f"Nivel de acalanto: {nivel}/5")
        time.sleep(0.5)
    print("A lâmpada entrou em modo relaxamento. Respire fundo.")


if __name__ == "__main__":
    main()
