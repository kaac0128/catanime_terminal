import os
import uuid
import requests
from typing import Optional, Dict

from rich.progress import Progress, SpinnerColumn, BarColumn, TextColumn, TimeElapsedColumn, DownloadColumn, TransferSpeedColumn


def download_file(url: str, dest_dir: str, filename: Optional[str] = None) -> Dict[str, str]:
    os.makedirs(dest_dir, exist_ok=True)
    if not filename:
        filename = url.split("/")[-1] or f"download-{uuid.uuid4().hex}.bin"
    dest_path = os.path.join(dest_dir, filename)

    with Progress(
        SpinnerColumn(),
        TextColumn("[bold]Descargando[/bold]"),
        BarColumn(),
        DownloadColumn(),
        TransferSpeedColumn(),
        TimeElapsedColumn(),
    ) as progress:
        task = progress.add_task("Bajando", total=None)
        try:
            with requests.get(url, stream=True, timeout=30) as r:
                r.raise_for_status()
                total = int(r.headers.get("content-length", 0)) or None
                if total:
                    progress.update(task, total=total)
                with open(dest_path, "wb") as f:
                    for chunk in r.iter_content(chunk_size=1024 * 64):
                        if chunk:
                            f.write(chunk)
                            progress.update(task, advance=len(chunk))
            return {"status": "ok", "path": dest_path}
        except Exception as e:
            return {"status": "error", "error": str(e), "path": dest_path}
