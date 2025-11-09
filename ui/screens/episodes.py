from typing import Dict, Any, Optional
import os

from rich.console import Console
from rich.panel import Panel
from rich.table import Table
from rich.text import Text
from rich import box

from ui.theme import pastel_style
from ui.list_select import list_select
from services.storage_service import StorageService
from services.anime_service import AnimeService
from services.playback_service import open_in_browser, open_in_app
from services.download_service import download_file


def _episode_servers(console: Console, anime: AnimeService, episode: Dict[str, Any]) -> Optional[Dict[str, Any]]:
    with console.status("Obteniendo servidores…", spinner="dots"):
        try:
            eid = episode.get("id") or episode.get("url", "")
            servers = anime.get_servers(eid)
            # Añadir enlaces directos al inicio si están disponibles
            direct = anime.get_direct_links(eid)
        except Exception as e:
            console.print(Panel(f"[red]Error:[/red] {e}", box=box.ROUNDED))
            return None

    def render_row(item: Dict[str, Any], selected: bool):
        if item.get("__header__"):
            return ["Servidor", "Calidad", "URL"]
        return [item.get("name", ""), item.get("quality", ""), item.get("url", "")]

    items = (direct or []) + (servers or [])
    return list_select(console, title=f"Servidores - {episode.get('title')}", items=items, render_row=render_row, accent_color="mint")


def _play_or_download(console: Console, storage: StorageService, server: Dict[str, Any], anime_item: Dict[str, Any], episode: Dict[str, Any]):
    console.clear()
    url = server.get("url", "")
    is_direct = (server.get("quality") == "direct")
    table = Table(box=box.SIMPLE_HEAVY)
    table.add_column("Opción")
    table.add_column("Descripción")
    table.add_row("📺 Reproducir en navegador [Enter]", url)
    table.add_row("🎞️ Intentar app (mpv) [A]", url)
    table.add_row("💾 Descargar [D]", url)
    console.print(Panel(table, title=f"{anime_item.get('title')} - Episodio {episode.get('number')}", border_style=pastel_style("lavender"), style=pastel_style("beige")))
    console.print(Text("Enter navegador, A app, D descargar, Esc volver", style=pastel_style("mint")))

    from ui.mskeys import msvcrt
    while True:
        ch = msvcrt.getch()
        if ch in (b"\x1b",):
            return
        if ch in (b"\r", b"\n"):
            open_in_browser(url)
            storage.update_continue(str(anime_item.get("id")), episode)
            return
        if ch.lower() == b"a":
            if not is_direct:
                console.print(Panel("Este servidor no es un enlace directo. Elige uno 'direct' o usa navegador.", box=box.ROUNDED, border_style=pastel_style("pink")))
            else:
                open_in_app(url)
                storage.update_continue(str(anime_item.get("id")), episode)
                return
        if ch.lower() == b"d":
            if not is_direct:
                console.print(Panel("No es posible descargar desde un servidor no directo. Elige un enlace 'direct'.", box=box.ROUNDED, border_style=pastel_style("pink")))
            else:
                dest_dir = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "downloads")
                res = download_file(url, dest_dir)
                storage.add_download({
                    "id": f"{anime_item.get('id')}-{episode.get('id')}",
                    "anime": anime_item.get("title"),
                    "episode": episode.get("number"),
                    "status": res.get("status"),
                    "path": res.get("path"),
                })
                return


def episodes_screen(console: Console, storage: StorageService, anime: AnimeService, anime_item: Dict[str, Any]):
    # Reintento si falla o no hay episodios
    while True:
        with console.status("Cargando episodios…", spinner="dots"):
            try:
                episodes = anime.get_episodes(anime_item.get("id") or anime_item.get("url", ""))
            except Exception as e:
                console.print(Panel(f"[red]Error:[/red] {e}", box=box.ROUNDED, border_style=pastel_style("pink")))
                console.print(Text("Pulsa R para reintentar, Esc para volver", style=pastel_style("mint")))
                import msvcrt
                while True:
                    ch = msvcrt.getch()
                    if ch in (b"\x1b",):
                        return
                    if ch.lower() == b"r":
                        break
                continue
        if not episodes:
            console.print(Panel("No se pudieron cargar episodios", box=box.ROUNDED, border_style=pastel_style("pink")))
            console.print(Text("Pulsa R para reintentar, Esc para volver", style=pastel_style("mint")))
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
            return ["#", "Título", "❤"]
        heart = "🩷" if storage.is_favorite(str(anime_item.get("id"))) else "🤍"
        return [str(item.get("number", "")), item.get("title", ""), heart]

    def toggle_fav(_item: Dict[str, Any]):
        aid = str(anime_item.get("id"))
        if storage.is_favorite(aid):
            storage.remove_favorite(aid)
            return "Quitado de favoritos"
        else:
            storage.add_favorite(anime_item)
            return "Añadido a favoritos"

    choice = list_select(
        console,
        title=f"Episodios - {anime_item.get('title')}",
        items=episodes,
        render_row=render_row,
        accent_color="lavender",
        on_toggle_fav=toggle_fav,
        help_text="↑/↓ mover, Enter elegir episodio, f favorito del anime, Esc volver",
    )

    if choice:
        server_choice = _episode_servers(console, anime, choice)
        if server_choice:
            _play_or_download(console, storage, server_choice, anime_item, choice)