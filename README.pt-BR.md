# ia-local-casa

Assistente de IA para casa, self-hosted, projetado para que o modelo de linguagem, o reconhecimento de voz e a síntese de voz rodem no seu próprio hardware.

[English version](README.md)

> **Estado: Fase 0 (fundação).** A estrutura dos serviços, a trava de rede, as funções de segurança, o cliente do Home Assistant e os testes existem. Os endpoints de chat, login, voz e dispositivos ainda respondem `501 Not Implemented`.

## O problema

Assistentes de voz comerciais enviam o que você fala em casa para a nuvem de outra empresa. Este projeto segue quatro regras:

1. **Inferência local.** Nenhuma conversa ou comando de voz vai para uma API de IA de terceiros.
2. **Acesso remoto sem intermediário.** Fora de casa, a conexão passa pelo seu próprio túnel WireGuard.
3. **Duas checagens independentes.** A requisição precisa vir da LAN ou da VPN *e* ter login válido.
4. **O modelo propõe, o servidor decide.** Ações em dispositivos precisam estar numa lista explícita antes de chegar ao Home Assistant.

O diagrama de arquitetura está no [README em inglês](README.md#architecture), e as decisões de projeto em [`docs/architecture.md`](docs/architecture.md).

## O que funciona hoje

| Área | Estado |
| --- | --- |
| Trava de rede para HTTP e WebSocket (só faixas da LAN e da VPN) | Funciona, testada |
| Hash de senha Argon2id, criação e validação de JWT | Funciona, testado; a rota de login ainda não usa |
| Cliente REST do Home Assistant | Implementado, testado com mocks; nenhuma rota usa ainda |
| Lista de ações permitidas em dispositivos | Checagem por nome funciona, testada; a execução é Fase 4 |
| `POST /auth/login`, `POST /chat`, `POST /voice/transcript`, `GET /devices` | Só o contrato, respondem `501` |
| Pipeline de voz (wake word, fala para texto, texto para fala) | Fase 2 |

**Limitação conhecida:** chamadas à API feitas pelo Caddy recebem `403`. A trava de rede vê o endereço do contêiner do Caddy, e não o do cliente real, e por isso bloqueia. O tratamento seguro de `X-Forwarded-For` está previsto para a Fase 3.

## Rodar com Docker Compose

Você precisa do Docker com o plugin Compose, de um shell Bash e de vários GB livres em disco para as imagens.

```bash
git clone https://github.com/eduardo-a-xavier/ia-local-casa.git
cd ia-local-casa
./scripts/setup.sh              # cria o .env e a config do Home Assistant a partir dos exemplos
docker compose up -d --build
./scripts/healthcheck.sh        # checa core-api, Ollama e Home Assistant
```

Antes do uso real, edite o `.env`: defina `JWT_SECRET_KEY` (gere com `openssl rand -hex 32`) e o `LAN_CIDR` da sua rede.

Para abrir o painel em `https://casa.local`, aponte esse nome para o servidor no seu DNS ou arquivo hosts. O Caddy usa uma autoridade certificadora local, então o navegador mostra um aviso até você instalar o certificado raiz dele.

Opcional:

- `./scripts/download_models.sh` baixa o modelo definido em `OLLAMA_MODEL` (o padrão é um modelo de 14B, com vários GB).
- `docker-compose.gpu.yml` ativa a aceleração NVIDIA no Ollama. Veja [`docs/hardware.md`](docs/hardware.md).
- Acesso remoto: [`infra/wireguard/README.md`](infra/wireguard/README.md).

Para parar tudo: `docker compose down`.

## Desenvolver e testar a API

Os testes não precisam de Ollama, GPU, Home Assistant nem Docker; as chamadas externas são simuladas.

```bash
cd services/core-api
python -m venv .venv
source .venv/bin/activate       # Windows PowerShell: .venv\Scripts\Activate.ps1
pip install -r requirements-dev.txt

pytest
ruff check .
ruff format --check .
```

Para rodar só a API na sua máquina, libere o loopback e use um banco local:

```bash
LAN_CIDR=127.0.0.0/8 DATABASE_URL=sqlite:///dev.db uvicorn app.main:app --port 8000
curl http://localhost:8000/health   # {"status":"ok"}
```

A documentação interativa da API fica em `http://localhost:8000/docs`.

## Segurança

Só configurações de exemplo são versionadas. O `.env`, as chaves e configs do WireGuard, os bancos de dados e tudo o que o Home Assistant grava na pasta de configuração são ignorados pelo Git. O modelo completo está em [`docs/security.md`](docs/security.md).
