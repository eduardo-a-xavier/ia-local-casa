# Arquitetura

## Visão geral

```
                 ┌───────────────┐
   [voz] ───────►│ voice-gateway │──┐
                 └───────────────┘  │
                                     │        ┌─────────┐      ┌────────┐
   [painel web] ────────────────────┼───────►│core-api │─────►│ Ollama │  (LLM local)
                                     │        │(FastAPI)│      └────────┘
   [chat remoto, via VPN] ──────────┘        │         │
                                              │         │──────►┌───────────────┐
                                              │         │       │ Home Assistant│ (luzes, dispositivos)
                                              │         │       └───────────────┘
                                              │         │
                                              │         │──────►┌────────┐
                                              └─────────┘       │ SQLite │ (contas, histórico)
                                                                 └────────┘
```

## Por que um único `core-api` para as três interfaces

Voz, painel web e chat remoto poderiam, em teoria, ter seus próprios
mecanismos de autenticação. Isso foi evitado de propósito: a regra "só as
2 contas autorizadas, só a partir da LAN ou da VPN" precisa valer em um
lugar só. Se cada interface reimplementasse a checagem, bastaria um bug em
uma delas para abrir uma brecha. Por isso `voice-gateway` e `web-panel` são
só *clientes* do `core-api` — a mesma sessão/JWT que autentica o painel web
autentica o comando de voz.

## Por que Home Assistant como hub de dispositivos

Protocolos de automação residencial (Zigbee, Z-Wave, Wi-Fi proprietário de
cada fabricante) são um problema já resolvido pelo Home Assistant, que é
ele mesmo self-hosted. Reimplementar isso no `core-api` seria trabalho
duplicado e mais superfície de bugs. O `core-api` fala apenas com a API
REST/WebSocket local do HA, e apenas para uma lista de ações
explicitamente permitida (ver `docs/security.md` e `app/llm/tools.py`).

## Por que não usar o pipeline de voz nativo do Home Assistant

O HA tem seu próprio pipeline de voz (Assist / protocolo Wyoming), testado
e funcional. Não foi escolhido aqui porque criaria uma segunda porta de
entrada de comandos com sua própria lógica de autorização, fora do
`core-api`. Manter uma única porta de entrada é mais simples de auditar e
de manter seguro com apenas 2 usuários autorizados.

## Fluxo de uma pergunta de voz

1. `voice-gateway` escuta continuamente por uma wake word local (openWakeWord).
2. Detectada a wake word, grava o áudio até o silêncio (VAD).
3. Transcreve localmente com faster-whisper.
4. Envia o texto para `core-api` (mesmo endpoint usado pelo chat/web),
   autenticado com a identidade da sessão/dispositivo já provisionada.
5. `core-api` consulta o Ollama; se a resposta envolve uma ação de
   dispositivo, valida contra a allow-list e chama o Home Assistant.
6. A resposta em texto volta para o `voice-gateway`, que sintetiza áudio
   com Piper e toca no alto-falante.

## Rede

- `LAN_CIDR` e `WIREGUARD_CIDR` (definidos em `.env`) são as únicas origens
  aceitas pelo middleware `network_guard` do `core-api`.
- O único serviço com porta exposta ao host é o `caddy` (HTTPS interno) —
  e mesmo essa porta só é alcançável de dentro da LAN ou via túnel
  WireGuard, nunca da internet pública.
- Detalhes de configuração da VPN: `infra/wireguard/README.md`.
