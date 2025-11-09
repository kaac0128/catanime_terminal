from typing import Dict, Any

from rich.console import Console
from rich.panel import Panel
from rich import box
from ui.theme import pastel_style
from ui.list_select import list_select
from services.storage_service import StorageService
from services.anime_service import AnimeService
from .actions import anime_actions_screen


def latest_screen(console: Console, storage: StorageService, anime: AnimeService):
    # Reintento si falla o no hay elementos
    while True:
        with console.status("Cargando últimos animes…", spinner="dots"):
            try:
                items = anime.get_latest()
            except Exception as e:
                console.print(Panel(f"[red]Error:[/red] {e}", box=box.ROUNDED, border_style=pastel_style("pink")))
                console.print("Pulsa R para reintentar, Esc para volver")
                from ui.mskeys import msvcrt
                while True:
                    ch = msvcrt.getch()
                    if ch in (b"\x1b",):
                        return
                    if ch.lower() == b"r":
                        break
                continue
        if not items:
            console.print(Panel("No hay últimos animes por mostrar", box=box.ROUNDED, border_style=pastel_style("pink")))
            console.print("Pulsa R para reintentar, Esc para volver")
            from ui.mskeys import msvcrt
            while True:
                ch = msvcrt.getch()
                if ch in (b"\x1b",):
                    return
                if ch.lower() == b"r":
                    break
            continue
        break

    def render_row(item: Dict[str, Any], selected: bool):
        if item.get("__header__"):
            return ["Título", "Año", "Estado", "❤"]
        heart = "🩷" if storage.is_favorite(str(item.get("id"))) else "🤍"
        return [item.get("title", ""), str(item.get("year", "")), str(item.get("status", "")), heart]

    def toggle_fav(item: Dict[str, Any]):
        aid = str(item.get("id"))
        if storage.is_favorite(aid):
            storage.remove_favorite(aid)
            return "Quitado de favoritos"
        else:
            storage.add_favorite(item)
            return "Añadido a favoritos"

    choice = list_select(
        console,
        title="Últimos agregados",
        items=items,
        render_row=render_row,
        accent_color="mint",
        help_text="Enter ver episodios, f alternar favorito, Esc volver",
        on_toggle_fav=toggle_fav,
    )

    if choice:
        storage.add_history(choice)
        anime_actions_screen(console, storage, anime, choice)