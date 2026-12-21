# ia-local-casa

[![CI](https://github.com/eduardo-a-xavier/ia-local-casa/actions/workflows/ci.yml/badge.svg)](https://github.com/eduardo-a-xavier/ia-local-casa/actions/workflows/ci.yml)
![Python 3.12](https://img.shields.io/badge/Python-3.12-3776AB?logo=python&logoColor=white)
![FastAPI](https://img.shields.io/badge/FastAPI-009688?logo=fastapi&logoColor=white)
![Docker Compose](https://img.shields.io/badge/Docker_Compose-2496ED?logo=docker&logoColor=white)

A self-hosted home AI assistant, designed so that the language model, speech recognition and speech synthesis all run on your own hardware.

[Versão em português](README.pt-BR.md) · The documents in [`docs/`](docs/) are in Portuguese.

> **Status: Phase 0 (foundation).** The service structure, network guard, security helpers, Home Assistant client and tests exist. Chat, login, voice and device endpoints answer `501 Not Implemented` for now. See [What works today](#what-works-today).

## The problem

Commercial voice assistants send what you say at home to someone else's cloud. This project is built around four rules:

1. **Local inference.** No conversation or voice command goes to a third-party AI API.
2. **No relay for remote access.** Outside the house, you connect through your own WireGuard tunnel.
3. **Two independent checks.** A request must come from the LAN or VPN *and* carry a valid login.
4. **The model proposes, the server decides.** Device actions must be on an explicit allow-list before they reach Home Assistant.

## Architecture

```mermaid
flowchart LR
    user["Browser<br/>LAN or WireGuard"] -->|HTTPS 443| caddy[Caddy]
    mic[Microphone] -.-> voice["voice-gateway<br/>Python"]

    subgraph docker["Docker Compose internal network"]
        caddy -->|/| web["web-panel<br/>React + Vite"]
        caddy -->|/api| api["core-api<br/>FastAPI"]
        voice -.-> api
        api -.-> ollama["Ollama<br/>local LLM"]
        api -.-> ha[Home Assistant]
        api --> db[(SQLite)]
    end
```

Solid lines are wired today. Dotted lines are planned in the [roadmap](docs/roadmap.md). Caddy is the only service that publishes a port on the host. The reasoning behind the design is in [`docs/architecture.md`](docs/architecture.md).

## What works today

| Area | State |
| --- | --- |
| Network guard for HTTP and WebSocket (LAN and VPN ranges only) | Working, tested |
| Argon2id password hashing, JWT creation and validation | Working, tested; not yet used by the login route |
| Home Assistant REST client | Implemented, tested against mocks; not yet used by a route |
| Device action allow-list | Name check working, tested; execution is Phase 4 |
| `POST /auth/login`, `POST /chat`, `POST /voice/transcript`, `GET /devices` | Contract only, answer `501` |
| Voice pipeline (wake word, speech-to-text, text-to-speech) | Phase 2 |

**Known limitation:** API calls made through Caddy get `403`. The network guard sees Caddy's container address instead of the real client, so it fails closed. Safe `X-Forwarded-For` handling is planned for Phase 3.

## Run it with Docker Compose

You need Docker with the Compose plugin, a Bash shell and several GB of free disk space for the images.

```bash
git clone https://github.com/eduardo-a-xavier/ia-local-casa.git
cd ia-local-casa
./scripts/setup.sh              # creates .env and the Home Assistant config from the examples
docker compose up -d --build
./scripts/healthcheck.sh        # checks core-api, Ollama and Home Assistant
```

Before real use, edit `.env`: set `JWT_SECRET_KEY` (generate it with `openssl rand -hex 32`) and your own `LAN_CIDR`.

To open the panel at `https://casa.local`, point that name to the server in your DNS or hosts file. Caddy uses its own local certificate authority, so the browser warns you until you install its root certificate.

Optional:

- `./scripts/download_models.sh` downloads the model set in `OLLAMA_MODEL` (the default is a 14B model, several GB).
- `docker-compose.gpu.yml` enables NVIDIA acceleration for Ollama. See [`docs/hardware.md`](docs/hardware.md).
- Remote access: [`infra/wireguard/README.md`](infra/wireguard/README.md).

Stop everything with `docker compose down`.

## Develop and test the API

The tests need no Ollama, GPU, Home Assistant or Docker; external calls are mocked.

```bash
cd services/core-api
python -m venv .venv
source .venv/bin/activate       # Windows PowerShell: .venv\Scripts\Activate.ps1
pip install -r requirements-dev.txt

pytest
ruff check .
ruff format --check .
```

To run only the API on your machine, allow loopback and use a local database file:

```bash
LAN_CIDR=127.0.0.0/8 DATABASE_URL=sqlite:///dev.db uvicorn app.main:app --port 8000
curl http://localhost:8000/health   # {"status":"ok"}
```

The interactive API docs are then at `http://localhost:8000/docs`.

## Project layout

```text
services/core-api/        FastAPI: network guard, security, routes, integrations, tests
services/voice-gateway/   Voice client skeleton (Compose profile "voice")
services/web-panel/       React + TypeScript panel: login and chat screens
infra/                    Caddy, Home Assistant and WireGuard example configs
scripts/                  Setup, model download and health check
docs/                     Architecture, security, hardware and roadmap (Portuguese)
```

## Security

Only example configuration is versioned. `.env`, WireGuard keys and configs, databases and everything Home Assistant writes to its config folder are ignored by Git. The full model is in [`docs/security.md`](docs/security.md).
