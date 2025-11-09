from typing import Any, Dict, List, Optional

from rich.console import Console


class AnimeService:
    def __init__(self, console: Optional[Console] = None):
        self.console = console
        from animeflvV2 import AnimeFLV  # type: ignore

        self.AnimeFLV = AnimeFLV

    @staticmethod
    def _shape_anime(item: Any) -> Dict[str, Any]:
        # item puede ser dict (search) o dataclass AnimeInfo (latest)
        if hasattr(item, "id") and hasattr(item, "title"):
            # dataclass AnimeInfo
            return {
                # La API get_latest_animes devuelve id sin prefijo 'anime/', lo normalizamos
                "id": f"anime/{getattr(item, 'id')}",
                "title": getattr(item, "title"),
                "year": getattr(item, "debut", "?"),
                "status": getattr(item, "type", "?"),
                "url": "",
            }
        # dict de search/ultimate
        return {
            "id": str(item.get("id") or item.get("slug") or item.get("link") or item.get("title") or ""),
            "title": item.get("title") or item.get("name") or "(Sin título)",
            "year": item.get("debut") or item.get("year") or "?",
            "status": item.get("type") or item.get("status") or "?",
            "url": item.get("url") or item.get("link") or "",
        }

    @staticmethod
    def _shape_episode(item: Dict[str, Any]) -> Dict[str, Any]:
        return {
            "id": str(item.get("id") or item.get("link") or item.get("url") or ""),
            "number": int(item.get("episode") or item.get("number") or item.get("ep", 0)),
            "title": item.get("title") or f"Episodio {item.get('episode')}",
            "url": item.get("id") or item.get("url") or "",
        }

    @staticmethod
    def _shape_server(item: Dict[str, Any]) -> Dict[str, Any]:
        return {
            "name": item.get("server") or item.get("title") or "Servidor",
            "quality": item.get("quality") or item.get("q") or "",
            "url": item.get("url") or item.get("code") or "",
        }

    def search_anime(self, query: str) -> List[Dict[str, Any]]:
        q = (query or "").strip()
        results: List[Any] = []
        try:
            with self.AnimeFLV() as api:
                results = api.search(q)
        except Exception:
            results = []

        # Fallbacks si la búsqueda directa no devuelve nada (CF bloquea o cambios de HTML)
        if not results:
            try:
                with self.AnimeFLV() as api:
                    # Filtrar en últimos animes y listas auxiliares
                    latest = api.get_latest_animes()
                    ults = api.ultimateAnime()
                    emis = api.emissionAnime()
                    pool: List[Any] = []
                    pool.extend(latest or [])
                    pool.extend(ults or [])
                    pool.extend(emis or [])
                    # Además, buscar por páginas ordenadas por título (hasta 5 páginas máx)
                    try:
                        page1 = api.allAnime(1) or []
                        total_pages = 1
                        if page1 and isinstance(page1[0], dict) and page1[0].get("total"):
                            try:
                                total_pages = int(page1[0]["total"]) if str(page1[0]["total"]).isdigit() else 1
                            except Exception:
                                total_pages = 1
                        # recorre primeras páginas por rendimiento
                        for p in range(1, min(total_pages, 5) + 1):
                            for item in api.allAnime(p) or []:
                                pool.append(item)
                    except Exception:
                        pass

                    # Filtrar por query en título o id
                    qlower = q.lower()
                    filtered: List[Any] = []
                    seen = set()
                    for it in pool:
                        try:
                            title = getattr(it, "title", None) or (it.get("title") if isinstance(it, dict) else None)
                            _id = getattr(it, "id", None) or (it.get("id") if isinstance(it, dict) else None)
                            if (title and qlower in str(title).lower()) or (_id and qlower in str(_id).lower()):
                                key = f"{_id}-{title}"
                                if key not in seen:
                                    filtered.append(it)
                                    seen.add(key)
                        except Exception:
                            pass
                    results = filtered
            except Exception:
                results = []

        return [self._shape_anime(x) for x in (results or [])]

    def get_anime_info(self, anime_id: str) -> Dict[str, Any]:
        # getAnimeInfo devuelve una lista con datos y al final {'id', 'genres', 'episodes'}
        with self.AnimeFLV() as api:
            info_list = api.getAnimeInfo(anime_id)
        info: Dict[str, Any] = {}
        if isinstance(info_list, list) and info_list:
            # Mezcla de diccionarios, tomamos el último para episodes y complementamos con el primero
            base = info_list[0] if isinstance(info_list[0], dict) else {}
            tail = info_list[-1] if isinstance(info_list[-1], dict) else {}
            info = {**base, **tail}
        return info

    def get_episodes(self, anime_id: str) -> List[Dict[str, Any]]:
        info = self.get_anime_info(anime_id)
        eps = info.get("episodes") or []
        return [self._shape_episode(x) for x in eps]

    def get_servers(self, episode_id: str) -> List[Dict[str, Any]]:
        with self.AnimeFLV() as api:
            res = api.get_video_servers(episode_id)
            flat: List[Dict[str, Any]] = []
            for x in res or []:
                if isinstance(x, list):
                    for y in x:
                        if isinstance(y, dict):
                            flat.append(y)
                elif isinstance(x, dict):
                    flat.append(x)
        return [self._shape_server(x) for x in flat]

    @staticmethod
    def _parse_slug_and_number(episode_id: str) -> Optional[Dict[str, str]]:
        # episode_id ejemplo: '15730/high-school-dxd-10' o 'anime/high-school-dxd-10'
        try:
            parts = episode_id.split("/")
            last = parts[-1]
            segs = last.split("-")
            number = segs[-1]
            slug = "-".join(segs[:-1])
            return {"slug": slug, "number": number}
        except Exception:
            return None

    def get_direct_links(self, episode_id: str) -> List[Dict[str, Any]]:
        # Usa get_links para enlaces directos de descarga/reproducción
        info = self._parse_slug_and_number(episode_id)
        if not info:
            return []
        try:
            with self.AnimeFLV() as api:
                links = api.get_links(info["slug"], info["number"])  # default SUB/LAT
        except Exception:
            return []
        shaped: List[Dict[str, Any]] = []
        for x in links or []:
            # x puede ser dataclass DownloadLinkInfo
            server = getattr(x, "server", None) or (x.get("server") if isinstance(x, dict) else None)
            url = getattr(x, "url", None) or (x.get("url") if isinstance(x, dict) else None)
            if url:
                shaped.append({"name": server or "Directo", "quality": "direct", "url": url})
        return shaped

    def get_latest(self) -> List[Dict[str, Any]]:
        with self.AnimeFLV() as api:
            res = api.get_latest_animes()
            return [self._shape_anime(x) for x in (res or [])]