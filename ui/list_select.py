from ui.mskeys import msvcrt
from typing import List, Callable, Optional

from rich.console import Console
from rich.table import Table
from rich.panel import Panel
from rich.text import Text
from rich import box

from ui.theme import pastel_style


def list_select(
    console: Console,
    title: str,
    items: List[dict],
    render_row: Callable[[dict, bool], List[str]],
    help_text: str = "↑/↓ mover, Enter elegir, f favorito, Esc volver",
    accent_color: str = "lavender",
    on_toggle_fav: Optional[Callable[[dict], None]] = None,
) -> Optional[dict]:
    if not items:
        console.print(Panel(Text("No hay elementos"), box=box.ROUNDED, border_style=pastel_style("pink")))
        return None

    idx = 0

    status_msg: Optional[str] = None

    def render():
        console.clear()
        table = Table(box=box.SIMPLE_HEAVY)
        table.add_column(" ")
        cols = render_row({"__header__": True}, False)
        for c in cols:
            table.add_column(c)
        for i, item in enumerate(items):
            selected = i == idx
            row = render_row(item, selected)
            marker = "➤" if selected else " "
            table.add_row(marker, *row, style=(f"bold {pastel_style(accent_color)}" if selected else pastel_style("blue")))
        panel = Panel(table, title=title, border_style=pastel_style(accent_color), style=pastel_style("beige"))
        console.print(panel)
        console.print(Text(help_text, style=pastel_style("mint")))
        if status_msg:
            console.print(Text(status_msg, style=pastel_style("pink")))

    render()

    while True:
        ch = msvcrt.getch()
        if ch in (b"\x1b",):  # ESC
            return None
        if ch in (b"\r", b"\n"):
            return items[idx]
        if ch.lower() == b"f":
            if on_toggle_fav:
                try:
                    ret = on_toggle_fav(items[idx])
                    if isinstance(ret, str) and ret:
                        status_msg = ret
                    else:
                        status_msg = "Favoritos actualizado"
                except Exception as e:
                    status_msg = f"Error al actualizar favoritos: {e}"
            render()
        if ch in (b"\xe0", b"\x00"):
            ch2 = msvcrt.getch()
            if ch2 == b"H":
                idx = (idx - 1) % len(items)
                render()
            elif ch2 == b"P":
                idx = (idx + 1) % len(items)
                render()