"""Detecção de atividade de voz (VAD) — delimita o fim da fala do usuário
após a wake word, para saber quando parar de gravar. Implementação real
(webrtcvad ou silero-vad) na Fase 2.
"""


def record_until_silence() -> bytes:
    raise NotImplementedError("VAD/gravação é Fase 2 — ver docs/roadmap.md")
