# CatAnime Terminal (Rich + animeflvV2)

Una aplicación de terminal futurista y animada, hecha en Python, que permite buscar, ver, marcar favoritos y descargar episodios de anime usando la API `animeflvV2`, con interfaz visual construida con `Rich`.

## Características

- Búsqueda de animes con lista estilizada (carátula ASCII, título, año, estado, ❤).
- Episodios por anime con selección rápida y servidores de video.
- Reproducir en navegador o intentar abrir en app (mpv).
- Descargas con barra de progreso en terminal.
- Historial, Favoritos, Descargas y Continuar viendo.
- Últimos animes agregados desde la API.
- UI pastel/neón futurista con animaciones de bienvenida, spinners y resaltado.

## Requisitos

- Python 3.11+ (probado con 3.12).
- Librerías: `rich`, `animeflvV2`, `requests`.

Instalación rápida en entorno virtual:

```powershell
python -m venv .venv
.venv\Scripts\activate
pip install rich animeflvV2 requests
```

## Estructura

```
├── main.py
├── services/
│   ├── anime_service.py
│   ├── storage_service.py
│   ├── playback_service.py
│   └── download_service.py
├── ui/
│   ├── theme.py
│   ├── welcome.py
│   ├── menu.py
│   ├── list_select.py
│   └── screens/
│       ├── search.py
│       ├── episodes.py
│       ├── favorites.py
│       ├── history.py
│       ├── downloads.py
│       ├── latest.py
│       └── continue_watch.py
└── data/
    ├── history.json
    ├── favorites.json
    ├── downloads.json
    └── continue.json
```

## Uso

```powershell
.venv\Scripts\python.exe main.py
```

- Usa `↑/↓` para moverte, `Enter` para elegir y `Esc` para volver/salir.
- En listas, pulsa `f` para añadir o quitar de favoritos.
- En episodios: `Enter` reproduce en navegador, `A` intenta app (mpv), `D` descarga.

## Instalación global y comandos (Windows/Linux)

Puedes instalar la app como comando de sistema con `pip` o `pipx`:

```bash
# Instalar desde el proyecto local
pip install .
# (Recomendado) Instalar aislado con pipx
pipx install .
# Asegurar que la ruta de pipx esté en PATH (una vez)
pipx ensurepath
```

Esto registrará los siguientes comandos:

- `catanime`: inicia la app en la terminal.
- `catanime-open`: alias rápido para abrir la app.
- `catanime-install-ytdlp`: instala `yt-dlp` en el entorno activo.

Notas de PATH:

- En Linux/Mac, los binarios suelen quedar en `~/.local/bin` (añade esa ruta a `PATH`).
- En Windows, si usas un virtualenv, se instalan en `.venv\\Scripts\\`. Con instalación global por `pip`, se crean en la carpeta de Scripts de Python.
  - Con `pipx`, añade `%USERPROFILE%\AppData\Local\pipx\bin` a tu `PATH` (o ejecuta `pipx ensurepath`).

### Instalación rápida con un comando

- Windows (PowerShell):
  - `powershell -ExecutionPolicy Bypass -File scripts\install.ps1`

- Linux/macOS (bash):
  - `bash scripts/install.sh`

Tras esto, podrás ejecutar `catanime` desde cualquier carpeta.

## Multiplataforma (Windows, Linux y macOS)

### Instalación y ejecución

- Windows (venv recomendado):
  - `python -m venv .venv`
  - ` .venv\\Scripts\\activate`
  - `pip install -e .`
  - Ejecuta: `catanime` (o ` .venv\\Scripts\\catanime.exe`)

- Linux/macOS (pipx recomendado):
  - `pipx install .`
  - Ejecuta: `catanime`
  - Si usas `pip --user`, añade `~/.local/bin` a tu `PATH`.

### Teclado y apertura de reproductor

- Teclado: en Windows se usa `msvcrt`, en Linux/macOS se usa `readchar`; flechas, `Enter` y `Esc` funcionan igual.
- Apertura: intenta `mpv`/`vlc`; si no, usa el sistema (`startfile` en Windows, `open` en macOS, `xdg-open` en Linux).

### Problemas comunes

- “No se reconoce el comando”: añade la carpeta de scripts a tu `PATH`.
  - Windows (user install): `C:\\Users\\<usuario>\\AppData\\Local\\Packages\\PythonSoftwareFoundation.Python.3.12_qbz5n2kfra8p0\\LocalCache\\local-packages\\Python312\\Scripts`
  - Linux/macOS: `~/.local/bin`
- Verifica qué `pip` usas: `python -m pip --version` y prefiere el del venv.

- “ModuleNotFoundError: No module named 'cloudscraper'” al ejecutar `catanime`:
  - Causa: estás usando la instalación global de `pip --user` previa que no tenía `cloudscraper` como dependencia.
  - Solución rápida: instala `cloudscraper` en ese entorno de usuario:
    - `python -m pip install --user cloudscraper`
  - Solución recomendada: usa pipx y elimina la instalación que eclipsa:
    - `python -m pip uninstall catanime-terminal`
    - `python -m pipx install . --force`
    - `python -m pipx ensurepath`
  - Comprueba qué ejecutable se usa: `where catanime` debería apuntar a `%USERPROFILE%\AppData\Local\pipx\bin\catanime.exe` o `%USERPROFILE%\.local\bin\catanime.exe`.

## Notas

- mpv es opcional; si no está disponible, se abre el navegador por defecto.
- Los archivos JSON de `data/` se crean automáticamente si no existen.
- Esta app NO utiliza datos quemados. Si la API falla, se muestran errores claros en pantalla.

## Licencia

MIT