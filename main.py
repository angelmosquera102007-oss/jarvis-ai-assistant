"""Punto de entrada de JARVIS: conecta escucha, cerebro, voz y GUI."""

from __future__ import annotations

import threading

import config
from core.brain import LocalBrain
from core.listener import PassiveListener
from core.memory import ConversationMemory
from core.speaker import Speaker
from ui.app_window import JarvisWindow


def main() -> None:
    memory = ConversationMemory(config.MEMORY_FILE)
    brain = LocalBrain(model=config.OLLAMA_MODEL, host=config.OLLAMA_HOST, memory=memory)
    speaker = Speaker(voice=config.TTS_VOICE)

    window = JarvisWindow(on_close=lambda: window.root.destroy())

    def handle_transcript(text: str) -> None:
        window.set_state("thinking")
        window.append_line(f"Tú: {text}")
        answer = brain.think(text)
        window.append_line(f"JARVIS: {answer}")
        window.set_state("speaking")
        speaker.say(answer)
        window.set_state("listening")

    listener = PassiveListener(on_transcript=handle_transcript)

    def start_listener() -> None:
        window.set_state("listening")
        listener.start()

    threading.Thread(target=start_listener, daemon=True).start()
    window.run()


if __name__ == "__main__":
    main()
