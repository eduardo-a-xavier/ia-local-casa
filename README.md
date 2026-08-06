# ia-local-casa

Assistente de IA doméstica pessoal — local, privada, sua.

## Princípios

1. **100% local.** O modelo de linguagem (LLM), o reconhecimento de voz (STT) e a
   síntese de voz (TTS) rodam inteiramente em hardware da sua casa. Nenhuma
   conversa, comando de voz ou dado doméstico é enviado para APIs de IA em
   nuvem de terceiros (OpenAI, Google, etc.).
2. **Acesso remoto sem intermediário de terceiros.** Quando você está fora de
   casa, o acesso acontece por um túnel VPN (WireGuard) direto para o seu
   servidor doméstico — não existe um servidor-relay de terceiros no meio.
3. **Acesso restrito.** Apenas duas contas existem (os moradores da casa).
   Toda requisição precisa vir da rede local ou da VPN **e** ter login válido.
4. **Sem reinventar integrações de dispositivo.** Luzes, tomadas e outros
   dispositivos são controlados via [Home Assistant](https://www.home-assistant.io/),
   que já resolve os protocolos (Zigbee, Z-Wave, Wi-Fi etc). O assistente só
   fala com a API local do Home Assistant, e apenas com uma lista explícita
   de ações permitidas.

## Arquitetura (resumo)

```
[voz]  → voice-gateway ─┐
[web]  → web-panel     ─┼─→ core-api (FastAPI, autenticação única) ─┬─→ Ollama (LLM local)
[chat] → core-api      ─┘                                          ├─→ Home Assistant (dispositivos)
                                                                     └─→ SQLite (histórico, contas)
```

Veja detalhes em [`docs/architecture.md`](docs/architecture.md).

## Estado do projeto

Este repositório está na **Fase 0**: scaffold inicial do projeto (estrutura de
pastas, `docker-compose`, esqueleto dos serviços, documentação). Ainda não há
integração real com Ollama/Home Assistant rodando — isso é o próximo passo,
feito na sua própria máquina/servidor doméstico. Veja o roteiro completo em
[`docs/roadmap.md`](docs/roadmap.md).

## Como começar (na sua casa)

1. Leia [`docs/hardware.md`](docs/hardware.md) para escolher/preparar a máquina.
2. Copie `.env.example` para `.env` e preencha os valores.
3. Gere as chaves WireGuard seguindo [`infra/wireguard/README.md`](infra/wireguard/README.md).
4. `docker compose up -d` (ou `docker compose -f docker-compose.yml -f docker-compose.gpu.yml up -d` se tiver GPU NVIDIA).
5. Baixe um modelo no Ollama com `scripts/download_models.sh`.

Documentação de segurança e privacidade: [`docs/security.md`](docs/security.md).
