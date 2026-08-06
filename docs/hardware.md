# Hardware recomendado

O gargalo real do projeto é a inferência do LLM local — STT (faster-whisper)
e TTS (Piper) são leves em comparação e rodam bem até em CPU.

## Tier 1 — Satélite de voz (não recomendado como cérebro principal)

**Raspberry Pi 5 (8–16GB)** — ~US$120–200 + acessórios (mic, alto-falante).

Suficiente para prototipar a Fase 0/1, ou depois como um nó "satélite" de
voz (wake word + captura de áudio) em outro cômodo, falando por rede local
com a máquina principal. Sozinho, inferência de LLM em CPU é lenta demais
para uma resposta com latência tipo Alexa.

## Tier 2 — Recomendado para começar

**Mini-PC / SFF com GPU NVIDIA RTX 3060 (12GB) ou RTX 4060 Ti (16GB), 32GB
RAM, NVMe SSD** — ~US$700–1100 total.

12–16GB de VRAM rodam confortavelmente modelos de 7B–14B parâmetros
quantizados (Q4_K_M) com boa latência, e aceleram o faster-whisper para STT
quase instantâneo. Consumo de energia (~150–250W sob carga) é razoável para
um equipamento ligado o tempo todo. **Este é o tier recomendado para a
primeira máquina "cérebro" do projeto.**

## Tier 3 — Alto desempenho / à prova de futuro

**SFF com RTX 4070/4080 (16GB+) ou Mac mini/Studio Apple Silicon (32–64GB
de memória unificada)** — ~US$1200–2500+.

Viabiliza modelos de 30B–70B parâmetros quantizados, múltiplos canais de
voz simultâneos e espaço para expandir para modelos de visão ou mais
automações no futuro. Apple Silicon é eficiente e silencioso com o backend
Metal do Ollama/llama.cpp, mas é mais caro e menos flexível para uso geral
de GPU.

## Recomendação

Como ainda não há hardware, comece pelo **Tier 2** como máquina principal.
Um Raspberry Pi 5 (Tier 1) pode ser adicionado depois como satélite de voz
em outro cômodo, uma vez que o Tier 2 já esteja funcionando — não como
ponto de partida.
