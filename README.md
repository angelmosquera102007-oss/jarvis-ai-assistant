# JARVIS AI Assistant

Asistente de voz personal estilo "JARVIS", escrito en Python. Escucha comandos por voz, los transcribe localmente, razona con un modelo de lenguaje local y responde por voz, desde una interfaz de escritorio ligera.

## Características

- Detección de voz pasiva: escucha en segundo plano y activa el reconocimiento solo cuando detecta habla, sin necesidad de pulsar un botón.
- Transcripción local con [faster-whisper](https://github.com/SYSTRAN/faster-whisper), sin depender de servicios en la nube.
- Respuesta por voz generada con [edge-tts](https://github.com/rany2/edge-tts).
- Razonamiento con un LLM local (por ejemplo `qwen3:8b`) servido con [Ollama](https://ollama.com/), sin depender de APIs de pago.
- Memoria persistente: guarda el historial de conversación entre sesiones en un archivo local.
- Control de música opcional vía Spotify (`spotipy`).
- Interfaz gráfica simple con `tkinter`, con indicador de estado (escuchando / pensando / hablando).
- Timeout de inactividad: corta la escucha activa tras un periodo sin uso para ahorrar recursos.

## Arquitectura

```
jarvis/
├── main.py              # Punto de entrada: arranca la GUI y el loop de eventos
├── config.py             # Configuración centralizada (modelos, voces, rutas)
├── core/
│   ├── listener.py        # Detección de voz y transcripción (faster-whisper)
│   ├── brain.py           # Cliente del LLM local (Ollama) + gestión de memoria
│   ├── speaker.py         # Texto a voz (edge-tts) y reproducción de audio
│   └── memory.py          # Persistencia del historial de conversación
├── integrations/
│   └── spotify_client.py  # Integración opcional con Spotify
├── ui/
│   └── app_window.py      # Interfaz gráfica (tkinter)
└── requirements.txt
```

El flujo básico es:

Paso 1: `listener.py` escucha el micrófono de forma pasiva y detecta cuándo hay voz.

Paso 2: el audio detectado se transcribe localmente con faster-whisper.

Paso 3: el texto transcrito se envía a `brain.py`, que arma el prompt (incluyendo memoria reciente) y lo manda al LLM local vía Ollama.

Paso 4: la respuesta del modelo se convierte a voz con `speaker.py` y se reproduce.

Paso 5: `memory.py` guarda el intercambio para dar contexto a futuras conversaciones.

## Puesta en marcha

### Requisitos

- Python 3.10 o superior
- [Ollama](https://ollama.com/) instalado y corriendo localmente, con un modelo descargado (ej. `ollama pull qwen3:8b`)
- Micrófono y salida de audio funcionando en el sistema

### Instalación

```bash
git clone https://github.com/angelmosquera102007-oss/jarvis-ai-assistant.git
cd jarvis-ai-assistant
python -m venv venv
source venv/bin/activate   # En Windows: venv\Scripts\activate
pip install -r requirements.txt
```

### Configuración

Copia `config.example.py` a `config.py` y ajusta:

- `OLLAMA_MODEL`: nombre del modelo local (ej. `qwen3:8b`)
- `WAKE_TIMEOUT_SECONDS`: segundos de inactividad antes de apagar la escucha activa
- `SPOTIFY_CLIENT_ID` / `SPOTIFY_CLIENT_SECRET`: opcional, solo si se usa control de música

### Ejecutar

```bash
python main.py
```

## Roadmap

- Soporte multi-idioma en la transcripción
- Plugins para abrir aplicaciones y controlar el sistema operativo
- Empaquetado como ejecutable (PyInstaller)
- Modo "solo texto" sin micrófono, para pruebas rápidas

## Licencia

MIT — ver [LICENSE](LICENSE).
