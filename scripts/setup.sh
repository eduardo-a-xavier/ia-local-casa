#!/usr/bin/env bash
# Preparação inicial na máquina doméstica. Roda checagens básicas e
# copia os arquivos de exemplo de config, sem sobrescrever nada existente.
set -euo pipefail

cd "$(dirname "$0")/.."

echo "== ia-local-casa: setup =="

command -v docker >/dev/null || { echo "Docker não encontrado. Instale o Docker antes de continuar."; exit 1; }
docker compose version >/dev/null || { echo "Docker Compose plugin não encontrado."; exit 1; }

if [ ! -f .env ]; then
  cp .env.example .env
  echo "Criado .env a partir de .env.example — edite os valores antes de subir os containers."
else
  echo ".env já existe, não sobrescrito."
fi

if [ ! -f infra/wireguard/wg0.conf ]; then
  echo "AVISO: infra/wireguard/wg0.conf não existe ainda."
  echo "Siga infra/wireguard/README.md para gerar as chaves e criar esse arquivo."
fi

if [ ! -f infra/home-assistant/configuration.yaml ]; then
  cp infra/home-assistant/configuration.yaml.example infra/home-assistant/configuration.yaml
  echo "Criado infra/home-assistant/configuration.yaml a partir do exemplo — ajuste para seus dispositivos."
fi

echo "== Próximos passos =="
echo "1. Edite .env com os valores reais (JWT_SECRET_KEY, tokens, CIDRs)."
echo "2. Configure o WireGuard (infra/wireguard/README.md)."
echo "3. Rode scripts/download_models.sh para baixar o modelo do Ollama."
echo "4. docker compose up -d"
