"""Texto a voz usando edge-tts, con reproducción inmediata del audio."""

from __future__ import annotations

import asyncio
import os
import tempfile

import edge_tts

try:
      import playsound
except ImportError:  # pragma: no cover - dependencia opcional segun plataforma
      playsound = None


class Speaker:
      def __init__(self, voice: str) -> None:
                self.voice = voice

      def say(self, text: str) -> None:
                if not text:
                              return
                          audio_path = asyncio.run(self._synthesize(text))
                self._play(audio_path)
                os.remove(audio_path)

      async def _synthesize(self, text: str) -> str:
                fd, path = tempfile.mkstemp(suffix=".mp3")
                os.close(fd)
                communicate = edge_tts.Communicate(text, self.voice)
                await communicate.save(path)
                return path

      def _play(self, path: str) -> None:
                if playsound is not None:
                              playsound.playsound(path)
else:  # pragma: no cover - fallback simple
            print(f"[JARVIS] Audio generado en: {path}")
  
