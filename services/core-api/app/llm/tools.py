"""Allow-list explícita de ações que o LLM pode propor sobre o Home Assistant.

O modelo NUNCA chama o Home Assistant diretamente. Ele só pode emitir uma
tool-call cujo nome esteja neste dicionário; o core-api valida os
argumentos contra o schema declarado aqui antes de repassar para
app/integrations/home_assistant.py. Qualquer coisa fora desta lista é
rejeitada, não importa o que o modelo "alucine". Ver docs/security.md.

Implementação real (parsing das tool-calls do Ollama e execução) fica para
a Fase 4, junto com a integração de verdade com o Home Assistant.
"""

from dataclasses import dataclass
from typing import Callable


@dataclass(frozen=True)
class ToolDefinition:
    name: str
    description: str
    # nomes de parâmetros esperados -> tipo (validação simples de schema)
    parameters: dict[str, type]
    handler: Callable | None = None  # ligado na Fase 4


# Exemplo de shape da allow-list — entidades reais dependem da instalação
# de Home Assistant de cada usuário e devem ser configuradas via .env ou
# um arquivo de mapeamento (ex.: infra/home-assistant/tools.yaml), não
# hardcoded aqui.
TOOL_REGISTRY: dict[str, ToolDefinition] = {
    "turn_on_light": ToolDefinition(
        name="turn_on_light",
        description="Liga uma luz específica da casa.",
        parameters={"entity_id": str},
    ),
    "turn_off_light": ToolDefinition(
        name="turn_off_light",
        description="Desliga uma luz específica da casa.",
        parameters={"entity_id": str},
    ),
}


def is_allowed(tool_name: str) -> bool:
    return tool_name in TOOL_REGISTRY
