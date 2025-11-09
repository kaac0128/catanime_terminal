from typing import Dict, Any

from rich.console import Console
from rich.table import Table
from rich.panel import Panel
from rich import box

from ui.theme import pastel_style
from services.storage_service import StorageService


def downloads_screen(console: Console, storage: StorageService):
    dls = storage.get_downloads()
    table = Table(title="Descargas", box=box.SIMPLE_HEAVY)
    table.add_column("Anime")
    table.add_column("Episodio")
    table.add_column("Estado")
    table.add_column("Ruta")
    for d in dls:
        table.add_row(str(d.get("anime")), str(d.get("episode")), str(d.get("status")), str(d.get("path")))

    console.clear()
    console.print(Panel(table, border_style=pastel_style("mint"), style=pastel_style("beige")))
    console.print("Presiona Enter o Esc para volver…")
    try:
        input()
    except KeyboardInterrupt:
        pass