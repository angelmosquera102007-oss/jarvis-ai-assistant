"""Cliente del modelo de lenguaje local (vía Ollama) y armado del prompt."""

from __future__ import annotations

from typing import List

import requests

from .memory import ConversationMemory


class LocalBrain:
      """Envía el texto transcrito a un LLM local y devuelve la respuesta."""

    def __init__(self, model: str, host: str, memory: ConversationMemory) -> None:
              self.model = model
              self.host = host.rstrip("/")
              self.memory = memory

    def think(self, user_text: str) -> str:
              history = self.memory.recent(turns=6)
              prompt = self._build_prompt(history, user_text)

        response = requests.post(
                      f"{self.host}/api/generate",
                      json={"model": self.model, "prompt": prompt, "stream": False},
                      timeout=120,
        )
        response.raise_for_status()
        answer = response.json().get("response", "").strip()

        self.memory.add_turn(user_text, answer)
        return answer

    @staticmethod
    def _build_prompt(history: List[dict], user_text: str) -> str:
              lines = [
                            "Eres JARVIS, un asistente de voz util, conciso y amable.",
                            "Responde en español de forma natural, en pocas frases.",
              ]
              for turn in history:
                            lines.append(f"Usuario: {turn['user']}")
                            lines.append(f"JARVIS: {turn['assistant']}")
                        lines.append(f"Usuario: {user_text}")
        lines.append("JARVIS:")
        return "\n".join(lines)
