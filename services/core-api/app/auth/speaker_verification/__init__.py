"""Ponto de extensão para verificação de voz por locutor (Fase 5).

Não implementado na Fase 0. Este módulo existe para que o resto do código
(ex.: app/api/voice.py) já tenha um lugar estável para importar de quando
a Fase 5 for implementada, sem precisar de refatoração de rotas depois.

Ideia de uso futuro: antes de executar uma ação marcada como "sensível" na
allow-list de app/llm/tools.py, o endpoint de voz chamaria
`verify_speaker(audio_embedding)` e só prosseguiria se o retorno bater com
um dos 2 usuários autorizados. Perguntas/respostas comuns não passariam
por essa checagem, para não introduzir fricção em todo turno de voz.

Candidatos de tecnologia (self-hosted, nenhum escolhido ainda):
Resemblyzer, pyannote.audio, SpeechBrain (ECAPA-TDNN).
"""

from typing import Optional


def verify_speaker(audio_embedding: bytes) -> Optional[str]:
    """Retorna o user_id reconhecido, ou None se não reconhecido.

    Levanta NotImplementedError propositalmente: nenhum chamador deve
    depender silenciosamente disto antes da Fase 5 estar implementada.
    """
    raise NotImplementedError("Verificação de voz por locutor é Fase 5 — ver docs/roadmap.md")
