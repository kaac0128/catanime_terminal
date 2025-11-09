from typing import Dict, Any

from rich.console import Console
from rich.panel import Panel
from rich.table import Table
from rich.text import Text
from rich import box

from ui.theme import pastel_style
from services.storage_service import StorageService
from services.anime_service import AnimeService
from .episodes import episodes_screen


def anime_actions_screen(console: Console, storage: StorageService, anime: AnimeService, anime_item: Dict[str, Any]):
    console.clear()
    is_fav = storage.is_favorite(str(anime_item.get("id")))
    heart = "🩷" if is_fav else "🤍"
    table = Table(box=box.SIMPLE_HEAVY)
    table.add_column("Acción")
    table.add_column("Descripción")
    table.add_row("📚 Ver episodios [Enter]", anime_item.get("title", ""))
    table.add_row("💖 Alternar favorito [F]", f"Estado: {heart}")
    console.print(Panel(table, title=f"{anime_item.get('title')} - Opciones", border_style=pastel_style("lavender"), style=pastel_style("beige")))
    console.print(Text("Enter ver episodios, F alternar favorito, Esc volver", style=pastel_style("mint")))

    import msvcrt
    status_msg: str = ""
    while True:
        if status_msg:
            console.print(Text(status_msg, style=pastel_style("pink")))
            status_msg = ""
        ch = msvcrt.getch()
        if ch in (b"\x1b",):
            return
        if ch in (b"\r", b"\n"):
            episodes_screen(console, storage, anime, anime_item)
            return
        if ch.lower() == b"f":
            aid = str(anime_item.get("id"))
            if storage.is_favorite(aid):
                storage.remove_favorite(aid)
                status_msg = "Quitado de favoritos"
            else:
                storage.add_favorite(anime_item)
                status_msg = "Añadido a favoritos"
            # re-render panel header with updated heart
            console.clear()
            is_fav = storage.is_favorite(str(anime_item.get("id")))
            heart = "🩷" if is_fav else "🤍"
            table = Table(box=box.SIMPLE_HEAVY)
            table.add_column("Acción")
            table.add_column("Descripción")
            table.add_row("📚 Ver episodios [Enter]", anime_item.get("title", ""))
            table.add_row("💖 Alternar favorito [F]", f"Estado: {heart}")
            console.print(Panel(table, title=f"{anime_item.get('title')} - Opciones", border_style=pastel_style("lavender"), style=pastel_style("beige")))
            console.print(Text("Enter ver episodios, F alternar favorito, Esc volver", style=pastel_style("mint")))