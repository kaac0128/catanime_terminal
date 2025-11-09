import os
import sys
import subprocess
import webbrowser


def open_in_browser(url: str) -> bool:
    try:
        webbrowser.open(url)
        return True
    except Exception:
        return False


def open_in_app(url: str) -> bool:
    try:
        subprocess.Popen(["mpv", url])
        return True
    except Exception:
        pass
    # Intentar VLC
    try:
        subprocess.Popen(["vlc", url])
        return True
    except Exception:
        pass
    # Intentar Windows Media Player
    try:
        subprocess.Popen(["wmplayer", url])
        return True
    except Exception:
        pass
    try:
        # Windows
        if os.name == "nt":
            os.startfile(url)  # type: ignore[attr-defined]
            return True
        # macOS
        if sys.platform == "darwin":
            subprocess.Popen(["open", url])
            return True
        # Linux / others
        subprocess.Popen(["xdg-open", url])
        return True
    except Exception:
        return False
