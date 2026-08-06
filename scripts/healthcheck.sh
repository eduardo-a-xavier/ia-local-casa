#!/usr/bin/env bash
# Checagem rápida de que os serviços essenciais estão de pé.
set -uo pipefail

cd "$(dirname "$0")/.."

fail=0

check() {
  local name="$1" url="$2"
  if docker compose exec -T core-api python3 -c "import urllib.request,sys; sys.exit(0 if urllib.request.urlopen('$url', timeout=3).status==200 else 1)" 2>/dev/null; then
    echo "OK   $name"
  else
    echo "FAIL $name ($url)"
    fail=1
  fi
}

check "core-api" "http://localhost:8000/health"
check "ollama"   "http://ollama:11434/"
check "home-assistant" "http://home-assistant:8123/"

exit $fail
