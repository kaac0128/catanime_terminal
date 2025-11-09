from rich.theme import Theme

# Paleta neon pastel (futurista, suave)
PALETTE = {
    "pink": "#ff7aa2",
    "blue": "#7ad3ff",
    "lavender": "#cdb4db",
    "mint": "#b9fbc0",
    "beige": "#f7ede2",
    "neon": "#9b5de5",
}


def pastel_style(name: str) -> str:
    return PALETTE.get(name, "#cdb4db")


THEME = Theme(
    {
        "title": PALETTE["neon"],
        "subtitle": PALETTE["lavender"],
        "accent": PALETTE["mint"],
        "panel": PALETTE["beige"],
        "selected": "bold " + PALETTE["neon"],
        "dim": "dim " + PALETTE["lavender"],
        "warn": "bold #FFB6C1",
        "ok": "bold #98FB98",
    }
)