"""Cliente do Ollama (LLM local). Implementação real fica para a Fase 1.

Mantido como stub explícito, em vez de silenciosamente falhar em runtime,
para deixar claro que a Fase 0 é só o esqueleto.
"""

from app.core.config import settings


class OllamaClient:
    def __init__(self, host: str | None = None, model: str | None = None):
        self.host = host or settings.ollama_host
        self.model = model or settings.ollama_model

    async def chat(self, messages: list[dict]) -> str:
        raise NotImplementedError(
            "Implementar na Fase 1: POST {self.host}/api/chat com streaming "
            "e parsing de tool-calls (ver app/llm/tools.py)."
        )


ollama_client = OllamaClient()
