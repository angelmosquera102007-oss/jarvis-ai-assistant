"""Persistencia simple del historial de conversación entre sesiones."""

from __future__ import annotations

import json
from pathlib import Path
from typing import List


class ConversationMemory:
      def __init__(self, path: str) -> None:
                self.path = Path(path)
                self._turns: List[dict] = self._load()

      def _load(self) -> List[dict]:
                if self.path.exists():
                              try:
                                                return json.loads(self.path.read_text(encoding="utf-8"))
except json.JSONDecodeError:
                return []
        return []

    def add_turn(self, user_text: str, assistant_text: str) -> None:
              self._turns.append({"user": user_text, "assistant": assistant_text})
              self._save()

    def recent(self, turns: int = 6) -> List[dict]:
              return self._turns[-turns:]

    def _save(self) -> None:
              self.path.write_text(
                            json.dumps(self._turns, ensure_ascii=False, indent=2), encoding="utf-8"
              )
      
