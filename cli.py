import sys
import subprocess


def main():
    from main import main as run_main
    run_main()


def run_open():
    # Alias simple para abrir la app
    main()


def install_ytdlp_cmd():
    """Instala yt-dlp en el entorno actual si no está presente."""
    try:
        import yt_dlp  # type: ignore
        print("yt-dlp ya está instalado.")
        return 0
    except Exception:
        pass

    print("Instalando yt-dlp…")
    subprocess.check_call([sys.executable, "-m", "pip", "install", "yt-dlp"])
    print("yt-dlp instalado.")
    return 0