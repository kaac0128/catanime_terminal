from typing import Dict, Any

from rich.console import Console
from rich.panel import Panel
from rich import box

from ui.theme import pastel_style
from ui.list_select import list_select
from services.storage_service import StorageService
from services.anime_service import AnimeService
from .episodes import episodes_screen


def history_screen(console: Console, storage: StorageService, anime: AnimeService):
    hist = storage.get_history()

    def render_row(item: Dict[str, Any], selected: bool):
        if item.get("__header__"):
            return ["Título", "Año", "Estado"]
        return [item.get("title", ""), str(item.get("year", "")), str(item.get("status", ""))]

    choice = list_select(
        console,
        title="Historial",
        items=hist,
        render_row=render_row,
        accent_color="lavender",
        help_text="Enter ver episodios, Esc volver",
    )

    if choice:
        episodes_screen(console, storage, anime, choice)