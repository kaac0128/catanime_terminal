import os
from typing import Optional

from rich.console import Console
from rich.panel import Panel
from rich import box

from ui.theme import THEME, pastel_style
from ui.welcome import show_welcome
from ui.menu import run_menu

from services.storage_service import StorageService
from services.anime_service import AnimeService
from ui.screens.search import search_screen
from ui.screens.favorites import favorites_screen
from ui.screens.history import history_screen
from ui.screens.downloads import downloads_screen
from ui.screens.latest import latest_screen
from ui.screens.continue_watch import continue_screen


def ensure_data_dir() -> str:
    base = os.path.dirname(os.path.abspath(__file__))
    data_dir = os.path.join(base, "data")
    os.makedirs(data_dir, exist_ok=True)
    # Preseed JSON files if missing
    seeds = {
        "history.json": [],
        "favorites.json": [],
        "downloads.json": [],
        "continue.json": {},
    }
    for name, default in seeds.items():
        path = os.path.join(data_dir, name)
        if not os.path.isfile(path):
            import json

            with open(path, "w", encoding="utf-8") as f:
                json.dump(default, f, ensure_ascii=False, indent=2)
    return data_dir


def main():
    console = Console(theme=THEME)
    data_dir = ensure_data_dir()

    storage = StorageService(data_dir)
    anime = AnimeService(console=console)

    show_welcome(console)

    while True:
        selection = run_menu(
            console,
            title="CatAnime Terminal — Futurista",
            subtitle="Navega con ↑/↓, Enter, Esc",
            options=[
                ("🔎 Buscar", "search"),
                ("🩷 Favoritos", "favorites"),
                ("📜 Historial", "history"),
                ("💾 Descargas", "downloads"),
                ("🎞️ Últimos", "latest"),
                ("⏳ Continuar", "continue"),
                ("🚪 Salir", "exit"),
            ],
            accent_color="pink",
        )

        if selection is None or selection == "exit":
            console.print(Panel("Hasta la próxima. ¡Nyaa~ 🐾", box=box.ROUNDED, style=pastel_style("lavender")))
            break

        try:
            if selection == "search":
                search_screen(console, storage, anime)
            elif selection == "favorites":
                favorites_screen(console, storage, anime)
            elif selection == "history":
                history_screen(console, storage, anime)
            elif selection == "downloads":
                downloads_screen(console, storage)
            elif selection == "latest":
                latest_screen(console, storage, anime)
            elif selection == "continue":
                continue_screen(console, storage, anime)
        except KeyboardInterrupt:
            pass
        except Exception as e:
            console.print(Panel(f"[red]Error:[/red] {e}", box=box.ROUNDED))


if __name__ == "__main__":
    main()