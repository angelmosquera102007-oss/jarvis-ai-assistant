"""Configuración de ejemplo para JARVIS.

Copia este archivo a config.py y ajusta los valores segun tu entorno.
"""

OLLAMA_MODEL = "qwen3:8b"
OLLAMA_HOST = "http://localhost:11434"

TTS_VOICE = "es-ES-AlvaroNeural"

WAKE_TIMEOUT_SECONDS = 25

MEMORY_FILE = "memory_store.json"

SPOTIFY_CLIENT_ID = ""
SPOTIFY_CLIENT_SECRET = ""
SPOTIFY_REDIRECT_URI = "http://localhost:8080/callback"
