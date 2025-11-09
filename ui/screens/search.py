from typing import Dict, Any

from rich.console import Console
from rich.panel import Panel
from rich.text import Text
from rich import box

from ui.theme import pastel_style
from ui.list_select import list_select
from services.storage_service import StorageService
from services.anime_service import AnimeService
from .actions import anime_actions_screen


ASCII_COVER = """
  /\_/\
 ( •.• )
 / >💖 \
"""


def search_screen(console: Console, storage: StorageService, anime: AnimeService):
    console.clear()
    console.print(Panel("Escribe el nombre del anime y presiona Enter", box=box.ROUNDED, border_style=pastel_style("neon"), style=pastel_style("beige")))
    try:
        query = input("🔎 Buscar: ")
    except KeyboardInterrupt:
        return
    if not query.strip():
        return

    # Reintento si falla o no hay resultados
    while True:
        with console.status("Buscando…", spinner="dots", speed=0.9):
            try:
                results = anime.search_anime(query.strip())
            except Exception as e:
                console.print(Panel(f"[red]Error al buscar:[/red] {e}", box=box.ROUNDED, border_style=pastel_style("pink")))
                console.print("Pulsa R para reintentar, Esc para volver")
                import msvcrt
                while True:
                    ch = msvcrt.getch()
                    if ch in (b"\x1b",):
                        return
                    if ch.lower() == b"r":
                        break
                continue
        if not results:
            console.print(Panel("No se encontraron resultados", box=box.ROUNDED, border_style=pastel_style("pink")))
            console.print("Pulsa R para reintentar, Esc para volver")
            import msvcrt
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
            return ["Carátula", "Título", "Año", "Estado", "❤"]
        heart = "🩷" if storage.is_favorite(str(item.get("id"))) else "🤍"
        cover = ASCII_COVER.splitlines()[1] if not selected else ASCII_COVER.splitlines()[2]
        return [cover, item.get("title", ""), str(item.get("year", "")), str(item.get("status", "")), heart]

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
        title=f"Resultados para '{query}'",
        items=results,
        render_row=render_row,
        accent_color="pink",
        on_toggle_fav=toggle_fav,
    )

    if choice:
        storage.add_history(choice)
        anime_actions_screen(console, storage, anime, choice)