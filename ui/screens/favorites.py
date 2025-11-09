from typing import Dict, Any

from rich.console import Console
from rich.text import Text
from rich import box
from rich.panel import Panel

from ui.theme import pastel_style
from ui.list_select import list_select
from services.storage_service import StorageService
from services.anime_service import AnimeService
from .episodes import episodes_screen


def favorites_screen(console: Console, storage: StorageService, anime: AnimeService):
    favs = storage.get_favorites()

    def render_row(item: Dict[str, Any], selected: bool):
        if item.get("__header__"):
            return ["Título", "Año", "Estado", "❤"]
        heart = "🩷"
        return [item.get("title", ""), str(item.get("year", "")), str(item.get("status", "")), heart]

    def toggle_fav(item: Dict[str, Any]):
        storage.remove_favorite(str(item.get("id")))
        return "Quitado de favoritos"

    choice = list_select(
        console,
        title="Tus favoritos",
        items=favs,
        render_row=render_row,
        accent_color="pink",
        on_toggle_fav=toggle_fav,
        help_text="Enter ver episodios, f quitar de favoritos, Esc volver",
    )

    if choice:
        episodes_screen(console, storage, anime, choice)