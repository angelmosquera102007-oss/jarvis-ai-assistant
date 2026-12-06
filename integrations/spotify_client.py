"""Integración opcional de control de música vía Spotify (spotipy)."""

from __future__ import annotations

from typing import Optional

import spotipy
from spotipy.oauth2 import SpotifyOAuth


class SpotifyClient:
      def __init__(
                self,
                client_id: str,
                client_secret: str,
                redirect_uri: str,
      ) -> None:
                self._client: Optional[spotipy.Spotify] = None
                if client_id and client_secret:
                              auth = SpotifyOAuth(
                                                client_id=client_id,
                                                client_secret=client_secret,
                                                redirect_uri=redirect_uri,
                                                scope="user-modify-playback-state user-read-playback-state",
                              )
                              self._client = spotipy.Spotify(auth_manager=auth)

            @property
      def enabled(self) -> bool:
                return self._client is not None

    def play(self, query: str) -> str:
              if not self._client:
                            return "Spotify no esta configurado."
                        results = self._client.search(q=query, type="track", limit=1)
        items = results.get("tracks", {}).get("items", [])
        if not items:
                      return f"No encontre nada para '{query}'."
                  track = items[0]
        self._client.start_playback(uris=[track["uri"]])
        return f"Reproduciendo {track['name']} de {track['artists'][0]['name']}."

    def pause(self) -> str:
              if not self._client:
                            return "Spotify no esta configurado."
                        self._client.pause_playback()
        return "Musica pausada."
