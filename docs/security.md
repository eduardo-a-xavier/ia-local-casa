# Segurança e privacidade

## Princípios que guiam cada decisão técnica

- Nenhum dado de voz/conversa sai para nuvem de terceiros.
- Nenhuma porta além da VPN é exposta à internet pública.
- O modelo de linguagem nunca executa uma ação de dispositivo diretamente —
  ele só *propõe*; o `core-api` valida contra uma allow-list antes de
  executar qualquer coisa no Home Assistant.

## Rede

- O único porto exposto à internet pública é a porta UDP do WireGuard.
  WireGuard descarta silenciosamente pacotes não autenticados, o que
  também dificulta scanning/reconhecimento externo.
- Todo o resto (`core-api`, `web-panel`, `home-assistant`, `caddy`) só
  escuta na rede interna Docker e, através do Caddy, na LAN/VPN — nunca em
  uma interface voltada para a internet.
- `network_guard` (middleware do `core-api`) rejeita qualquer requisição
  cuja origem não esteja em `LAN_CIDR` ou `WIREGUARD_CIDR`, **antes mesmo**
  de checar o JWT. As duas checagens (rede + login) são independentes e
  ambas obrigatórias.

## Autenticação

- Exatamente 2 contas (os moradores da casa), senha com hash argon2id.
- Tokens JWT de curta duração + refresh token, sessões revogáveis (útil se
  um celular for perdido).
- Rate limiting no login para as 2 contas.
- Ponto de extensão para verificação de voz por locutor (biometria vocal)
  fica em `services/core-api/app/auth/speaker_verification/` — não
  implementado na Fase 0, ver `docs/roadmap.md` (Fase 5).

## Home Assistant / dispositivos

- O `core-api` usa um usuário HA dedicado, **não-admin**, com token de
  acesso de longa duração com escopo mínimo.
- `app/llm/tools.py` define uma allow-list explícita de ações que o LLM
  pode propor (ex.: `turn_on_light(entity_id)`), mapeadas para entidades/
  serviços HA específicos. Qualquer ação fora da lista é rejeitada no
  `core-api`, independentemente do que o modelo "alucine".
- Toda ação executada é registrada em log com o usuário/sessão que a
  disparou (trilha de auditoria).

## Dados

- Áudio bruto não é persistido além do buffer transitório de
  processamento; qualquer log de depuração de áudio é opt-in e cifrado.
- Recomenda-se criptografia em disco (LUKS) no volume onde ficam o SQLite
  (histórico de conversas, credenciais) e backups.
- Backups do banco e da config do Home Assistant devem ser cifrados.

## Manutenção

- Fixar versões/digests das imagens de container.
- Manter Ollama, faster-whisper, Piper e Home Assistant atualizados —
  estar isolado das nuvens de IA não isola de CVEs do sistema operacional
  ou dos containers, já que o stack continua acessível pela VPN.
- UPS (nobreak) para desligamento gracioso, protegendo a integridade do
  banco SQLite em queda de energia.
