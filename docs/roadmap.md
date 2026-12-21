# Roadmap

## Fase 0 — Fundação (estado atual)

- Estrutura do repositório, `docker-compose.yml` (+ override de GPU),
  documentação (`docs/`), esqueleto do `core-api` (FastAPI), esqueleto do
  `voice-gateway`, esqueleto do `web-panel`, configs de exemplo de
  WireGuard/Home Assistant/Caddy.
- Nenhuma chamada real a Ollama/Home Assistant ainda — isso depende de
  rodar em hardware real (ver `docs/hardware.md`), que este ambiente de
  desenvolvimento não tem.

## Fase 1 — LLM local + chat de texto

- Subir Ollama de verdade e baixar o modelo inicial.
- Implementar `/chat` (REST + WebSocket) no `core-api` com histórico em
  SQLite.
- Verificação: capturar tráfego de rede durante uma conversa e confirmar
  zero chamadas para fora — a garantia de "100% local" testada de verdade,
  não só assumida.

## Fase 2 — Pipeline de voz

- `voice-gateway`: wake word (openWakeWord) → VAD → STT (faster-whisper) →
  chama o mesmo endpoint `/chat` do `core-api` → TTS (Piper) → reprodução.
- Verificação: desconectar a internet totalmente e confirmar que
  "wake word → resposta falada" continua funcionando.

## Fase 3 — Painel web + acesso remoto + autenticação real

- Autenticação de verdade no `core-api`: 2 contas, JWT, sessões
  revogáveis, rate limiting.
- `network_guard` em produção, restringindo por `LAN_CIDR`/`WIREGUARD_CIDR`.
- Servidor WireGuard self-hosted, um peer por dispositivo.
- Caddy com HTTPS interno.
- Painel web completo em React (login, chat, placeholder de dispositivos).

## Fase 4 — Integração com Home Assistant

- Usuário HA dedicado e não-admin, token de escopo mínimo.
- `app/integrations/home_assistant.py` chamando a API REST/WebSocket do HA.
- `app/llm/tools.py` com allow-list explícita (ex.: `turn_on_light`,
  `set_thermostat`), validada no servidor antes de qualquer chamada ao HA.
- Log de auditoria de toda ação executada.

## Fase 5 — Verificação de voz por locutor (stretch)

- Não implementado ainda — apenas o ponto de extensão existe em
  `services/core-api/app/auth/speaker_verification/`.
- Ideia: `verify_speaker(audio_embedding) -> user_id | None`, chamado antes
  de executar ações marcadas como "sensíveis" na allow-list, com
  enrollment prévio da voz das 2 pessoas autorizadas.
- Candidatos (todos self-hostable, não escolhidos ainda): Resemblyzer,
  pyannote.audio, SpeechBrain ECAPA-TDNN.
