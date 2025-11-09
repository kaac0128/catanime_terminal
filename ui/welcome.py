import time
from rich.console import Console
from rich.panel import Panel
from rich.align import Align
from rich.text import Text
from rich import box

from ui.theme import pastel_style


CAT_ASCII = """
     /\_/\   
  😺 ( ^.^ ) 
      > ^ <  
"""


def glitch_text(console: Console, text: str, style: str):
    for i in range(2):
        console.print(Text(text, style=style), end="\r")
        time.sleep(0.05)
        console.print(Text(text.replace(" ", "  "), style=style), end="\r")
        time.sleep(0.05)
    console.print(Text(text, style=style))


def type_writer(console: Console, text: str, style: str = "", delay: float = 0.015):
    out = ""
    for ch in text:
        out += ch
        console.print(Text(out, style=style), end="\r")
        time.sleep(delay)
    console.print(Text(text, style=style))


def show_welcome(console: Console):
    console.clear()
    title = "🐾 Bienvenido a CatAnime Terminal"
    msg = (
        "Busca, guarda en favoritos 🩷, reproduce 📺 o descarga 💾 "
        "— todo con una estética futurista en tu terminal. ¡Nyaa~!"
    )

    border_color = pastel_style("neon")
    panel_color = pastel_style("beige")
    console.print(
        Panel(
            Align.center(Text(CAT_ASCII, style=pastel_style("lavender")), vertical="middle"),
            box=box.ROUNDED,
            border_style=border_color,
            style=panel_color,
            padding=(1, 2),
        )
    )

    glitch_text(console, title, style=border_color)
    type_writer(console, msg, style=pastel_style("mint"))
    tip = Text("Pulsa Enter para continuar…", style=pastel_style("blue"))
    console.print(Align.center(tip))
    try:
        time.sleep(0.3)
        input()
    except KeyboardInterrupt:
        pass