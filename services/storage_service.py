import os
import json
from typing import Any, Dict, List


class StorageService:
    def __init__(self, data_dir: str):
        self.data_dir = data_dir
        os.makedirs(self.data_dir, exist_ok=True)
        self._files = {
            "history": os.path.join(self.data_dir, "history.json"),
            "favorites": os.path.join(self.data_dir, "favorites.json"),
            "downloads": os.path.join(self.data_dir, "downloads.json"),
            "continue": os.path.join(self.data_dir, "continue.json"),
        }
        for name, path in self._files.items():
            if not os.path.isfile(path):
                with open(path, "w", encoding="utf-8") as f:
                    json.dump([], f) if name in ("history", "favorites", "downloads") else json.dump({}, f)

    def _get(self, key: str) -> Any:
        with open(self._files[key], "r", encoding="utf-8") as f:
            return json.load(f)

    def _set(self, key: str, data: Any) -> None:
        with open(self._files[key], "w", encoding="utf-8") as f:
            json.dump(data, f, ensure_ascii=False, indent=2)

    # History
    def add_history(self, item: Dict[str, Any]) -> None:
        hist = self._get("history")
        hist = [h for h in hist if h.get("id") != item.get("id")]
        hist.insert(0, item)
        self._set("history", hist[:200])

    def get_history(self) -> List[Dict[str, Any]]:
        return self._get("history")

    # Favorites
    def add_favorite(self, item: Dict[str, Any]) -> None:
        fav = self._get("favorites")
        if not any(f.get("id") == item.get("id") for f in fav):
            fav.insert(0, item)
            self._set("favorites", fav)

    def remove_favorite(self, anime_id: str) -> None:
        fav = self._get("favorites")
        fav = [f for f in fav if f.get("id") != anime_id]
        self._set("favorites", fav)

    def is_favorite(self, anime_id: str) -> bool:
        fav = self._get("favorites")
        return any(f.get("id") == anime_id for f in fav)

    def get_favorites(self) -> List[Dict[str, Any]]:
        return self._get("favorites")

    # Downloads
    def add_download(self, item: Dict[str, Any]) -> None:
        dl = self._get("downloads")
        dl.insert(0, item)
        self._set("downloads", dl)

    def update_download(self, download_id: str, updates: Dict[str, Any]) -> None:
        dl = self._get("downloads")
        for d in dl:
            if d.get("id") == download_id:
                d.update(updates)
                break
        self._set("downloads", dl)

    def get_downloads(self) -> List[Dict[str, Any]]:
        return self._get("downloads")

    # Continue watching
    def update_continue(self, anime_id: str, episode: Dict[str, Any]) -> None:
        cont = self._get("continue")
        cont[anime_id] = episode
        self._set("continue", cont)

    def get_continue(self) -> Dict[str, Any]:
        return self._get("continue")