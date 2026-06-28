# Lampada Ansiedade

Projeto simples que simula uma lâmpada inteligente para suporte de relaxamento e foco.

## Uso

Instale as dependências:

```bash
python -m pip install -r requirements.txt
```

Execute a aplicação:

```bash
python lampada_ansiedade/app.py
```

## Testes

```bash
pytest
```

## GitHub Actions

O workflow de CI foi configurado para rodar em:

- `push` para `main`
- `push` para `develop`
- `pull_request` para `develop`

Isso garante validações em branches principais e em solicitações de alteração direcionadas ao branch `develop`.

## Integração ESP32

A lâmpada agora foi projetada como um objeto inteligente capaz de se conectar a um ESP32.

- `LampController.connect(device_id)` simula a conexão com um dispositivo ESP32.
- `LampController.send_state_to_esp32()` gera o payload JSON que seria enviado ao dispositivo.
- `LampController.update_from_payload(payload)` permite aplicar um estado recebido do ESP32.
