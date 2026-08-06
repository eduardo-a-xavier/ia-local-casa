FROM python:3.12-slim

# libasound2/portaudio serão necessários na Fase 2 para captura de áudio
# real; adicionados aqui antecipadamente para não precisar rebuild de
# imagem base depois.
RUN apt-get update && apt-get install -y --no-install-recommends \
    libasound2 \
    && rm -rf /var/lib/apt/lists/*

WORKDIR /app

COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt

COPY app ./app

CMD ["python", "-m", "app.main"]
