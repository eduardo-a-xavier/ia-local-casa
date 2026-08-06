#!/usr/bin/env bash
# Baixa o modelo LLM padrão para dentro do container do Ollama.
# Requer que `docker compose up -d ollama` já tenha rodado.
set -euo pipefail

cd "$(dirname "$0")/.."

MODEL="${OLLAMA_MODEL:-$(grep -E '^OLLAMA_MODEL=' .env 2>/dev/null | cut -d= -f2)}"
MODEL="${MODEL:-qwen2.5:14b-instruct-q4_K_M}"

echo "== Baixando modelo '$MODEL' no Ollama =="
docker compose exec ollama ollama pull "$MODEL"
echo "Concluído. Modelos disponíveis:"
docker compose exec ollama ollama list
