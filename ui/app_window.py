"""Interfaz gráfica simple (tkinter) con indicador de estado de JARVIS."""

from __future__ import annotations

import queue
import tkinter as tk
from tkinter import scrolledtext
from typing import Callable


class JarvisWindow:
      STATES = {
                "idle": "En espera",
                "listening": "Escuchando...",
                "thinking": "Pensando...",
                "speaking": "Hablando...",
      }

    def __init__(self, on_close: Callable[[], None]) -> None:
              self.root = tk.Tk()
              self.root.title("JARVIS")
              self.root.geometry("420x500")
              self.root.protocol("WM_DELETE_WINDOW", on_close)

        self.status_var = tk.StringVar(value=self.STATES["idle"])
        status_label = tk.Label(
                      self.root, textvariable=self.status_var, font=("Segoe UI", 12, "bold")
        )
        status_label.pack(pady=10)

        self.log = scrolledtext.ScrolledText(self.root, wrap=tk.WORD, state="disabled")
        self.log.pack(fill=tk.BOTH, expand=True, padx=10, pady=10)

        self._ui_queue: "queue.Queue[tuple[str, str]]" = queue.Queue()
        self.root.after(100, self._drain_queue)

    def set_state(self, state: str) -> None:
              self._ui_queue.put(("state", state))

    def append_line(self, text: str) -> None:
              self._ui_queue.put(("log", text))

    def _drain_queue(self) -> None:
              while not self._ui_queue.empty():
                            kind, value = self._ui_queue.get()
                            if kind == "state":
                                              self.status_var.set(self.STATES.get(value, value))
elif kind == "log":
                self.log.configure(state="normal")
                self.log.insert(tk.END, value + "\n")
                self.log.see(tk.END)
                self.log.configure(state="disabled")
        self.root.after(100, self._drain_queue)

    def run(self) -> None:
              self.root.mainloop()
      
