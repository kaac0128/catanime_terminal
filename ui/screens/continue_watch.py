from typing import Dict, Any

from rich.console import Console
from rich.table import Table
from rich.panel import Panel
from rich import box
from rich.text import Text

from ui.theme import pastel_style
from services.storage_service import StorageService
from services.anime_service import AnimeService
from ui.list_select import list_select
from .episodes import _episode_servers, _play_or_download


def continue_screen(console: Console, storage: StorageService, anime: AnimeService):
    cont = storage.get_continue()
    items = []
    # Construir una lista seleccionable con título del anime si es posible
    for aid, ep in cont.items():
        title = aid
        try:
            info = anime.get_anime_info(aid)
            title = info.get("title") or title
        except Exception:
            pass
        items.append({
            "id": aid,
            "title": title,
            "episode": ep.get("number"),
            "ep_id": ep.get("id"),
            "ep_title": ep.get("title"),
        })

    def render_row(item: Dict[str, Any], selected: bool):
        if item.get("__header__"):
            return ["Anime", "Episodio", "Título"]
        return [str(item.get("title")), str(item.get("episode")), str(item.get("ep_title"))]

    choice = list_select(
        console,
        title="Continuar viendo",
        items=items,
        render_row=render_row,
        accent_color="lavender",
        help_text="Enter reanudar, f sin uso aquí, Esc volver",
    )

    if choice:
        # Preparar estructuras para reutilizar flujo de reproducción
        anime_item = {"id": choice.get("id"), "title": choice.get("title")}
        episode = {"id": choice.get("ep_id"), "number": choice.get("episode"), "title": choice.get("ep_title")}

        server_choice = _episode_servers(console, anime, episode)
        if server_choice:
            _play_or_download(console, storage, server_choice, anime_item, episode)