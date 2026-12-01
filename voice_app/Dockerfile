FROM python:3.12-slim

ENV PYTHONDONTWRITEBYTECODE=1 \
    PYTHONUNBUFFERED=1 \
    PORT=8080

WORKDIR /app

COPY voice_app/requirements.txt /app/voice_app/requirements.txt
RUN pip install --no-cache-dir -r /app/voice_app/requirements.txt

# Copy repository knowledge base, simulations, and voice_app
COPY SKILL.md RESEARCH_PROTOCOL.md DISCOVERY_COMPENDIUM.md /app/
COPY directions /app/directions
COPY hypotheses /app/hypotheses
COPY voice_app /app/voice_app

EXPOSE 8080

CMD ["sh", "-c", "uvicorn voice_app.main:app --host 0.0.0.0 --port ${PORT}"]
