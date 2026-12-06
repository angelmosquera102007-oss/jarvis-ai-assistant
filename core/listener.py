"""Detección de voz pasiva y transcripción local con faster-whisper."""

from __future__ import annotations

import queue
import threading
from dataclasses import dataclass
from typing import Callable, Optional

import numpy as np
import sounddevice as sd
from faster_whisper import WhisperModel


@dataclass
class ListenerConfig:
      sample_rate: int = 16000
      block_duration: float = 0.5
      silence_threshold: float = 0.01
      silence_blocks_to_stop: int = 4
      model_size: str = "small"


class PassiveListener:
      """Escucha el micrófono en segundo plano y transcribe cuando detecta voz.

          No requiere una palabra de activación: monitorea el nivel de energia del
              audio y comienza a grabar en cuanto detecta que alguien esta hablando,
                  cerrando el segmento tras un periodo de silencio.
                      """

    def __init__(
              self,
              on_transcript: Callable[[str], None],
              config: Optional[ListenerConfig] = None,
    ) -> None:
              self.config = config or ListenerConfig()
              self.on_transcript = on_transcript
              self._audio_queue: "queue.Queue[np.ndarray]" = queue.Queue()
              self._running = False
              self._thread: Optional[threading.Thread] = None
              self._model = WhisperModel(self.config.model_size, compute_type="int8")

    def start(self) -> None:
              if self._running:
                            return
                        self._running = True
        self._thread = threading.Thread(target=self._run, daemon=True)
        self._thread.start()

    def stop(self) -> None:
              self._running = False
        if self._thread:
                      self._thread.join(timeout=2)

    def _run(self) -> None:
              block_size = int(self.config.sample_rate * self.config.block_duration)
        buffer: list[np.ndarray] = []
        silence_run = 0
        speaking = False

        def callback(indata, frames, time_info, status):  # noqa: ANN001
                      self._audio_queue.put(indata.copy())

        with sd.InputStream(
                      samplerate=self.config.sample_rate,
                      channels=1,
                      blocksize=block_size,
                      callback=callback,
        ):
                      while self._running:
                                        try:
                                                              block = self._audio_queue.get(timeout=1)
except queue.Empty:
                    continue

                energy = float(np.abs(block).mean())

                if energy > self.config.silence_threshold:
                                      speaking = True
                                      silence_run = 0
                                      buffer.append(block)
elif speaking:
                    silence_run += 1
                    buffer.append(block)
                    if silence_run >= self.config.silence_blocks_to_stop:
                                              self._flush(buffer)
                                              buffer = []
                                              speaking = False
                                              silence_run = 0

    def _flush(self, buffer: list[np.ndarray]) -> None:
              if not buffer:
                            return
                        audio = np.concatenate(buffer, axis=0).flatten().astype(np.float32)
        segments, _info = self._model.transcribe(audio, language="es")
        text = " ".join(segment.text.strip() for segment in segments).strip()
        if text:
                      self.on_transcript(text)
          
