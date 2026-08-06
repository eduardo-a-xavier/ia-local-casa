"""Loop principal do voice-gateway. Esqueleto — a implementação real (wake
word -> VAD -> STT -> core-api -> TTS) é a Fase 2 (ver docs/roadmap.md).
"""

from app.config import WAKE_WORD_MODEL
from app.wakeword import listen_for_wake_word


def main() -> None:
    print(f"[voice-gateway] Fase 0: esqueleto apenas. Wake word configurada: {WAKE_WORD_MODEL}")
    print("[voice-gateway] Implementação do pipeline de voz é a Fase 2 — ver docs/roadmap.md")
    # Fase 2: listen_for_wake_word(WAKE_WORD_MODEL) inicia o loop real.
    raise SystemExit(0)


if __name__ == "__main__":
    main()
