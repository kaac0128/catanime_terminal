import msvcrt
from typing import List, Tuple, Optional

from rich.console import Console
from rich.panel import Panel
from rich.table import Table
from rich.text import Text
from rich.align import Align
from rich import box

from ui.theme import pastel_style


def _render_menu(console: Console, title: str, subtitle: str, options: List[Tuple[str, str]], idx: int, accent_color: str) -> None:
    console.clear()
    panel_color = pastel_style("beige")
    border_color = pastel_style(accent_color)

    table = Table.grid(padding=(0, 2))
    table.add_row(Text(title, style=border_color))
    table.add_row(Text(subtitle, style=pastel_style("lavender")))
    table.add_row(Text(""))

    for i, (label, _value) in enumerate(options):
        if i == idx:
            table.add_row(Text(f"➤ {label}", style=f"bold {border_color}"))
        else:
            table.add_row(Text(f"  {label}", style=pastel_style("blue")))

    console.print(Panel(table, box=box.ROUNDED, border_style=border_color, style=panel_color))
    console.print(Align.center(Text("↑/↓ mover, Enter elegir, Esc salir", style=pastel_style("mint"))))


def run_menu(
    console: Console,
    title: str,
    subtitle: str,
    options: List[Tuple[str, str]],
    accent_color: str = "pink",
) -> Optional[str]:
    idx = 0
    _render_menu(console, title, subtitle, options, idx, accent_color)

    while True:
        ch = msvcrt.getch()
        if ch in (b"\x1b",):  # ESC
            return None
        if ch in (b"\r", b"\n"):  # Enter
            return options[idx][1]
        if ch in (b"\xe0", b"\x00"):  # special key prefix
            ch2 = msvcrt.getch()
            if ch2 == b"H":  # up
                idx = (idx - 1) % len(options)
                _render_menu(console, title, subtitle, options, idx, accent_color)
            elif ch2 == b"P":  # down
                idx = (idx + 1) % len(options)
                _render_menu(console, title, subtitle, options, idx, accent_color)