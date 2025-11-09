from typing import List


try:
    import msvcrt as _msvcrt  # type: ignore

    class _MS:
        def getch(self):
            return _msvcrt.getch()

    msvcrt = _MS()
except Exception:
    import readchar
    from readchar import key as _key

    class _MS:
        def __init__(self):
            self._queue: List[bytes] = []

        def getch(self) -> bytes:
            if self._queue:
                return self._queue.pop(0)
            k = readchar.readkey()
            if k == _key.ENTER:
                return b"\r"
            if k == _key.ESC:
                return b"\x1b"
            if k == _key.UP:
                # Emular prefijo 0xE0 seguido del código de flecha como en msvcrt
                self._queue.append(bytes([72]))  # 'H'
                return b"\xe0"
            if k == _key.DOWN:
                self._queue.append(bytes([80]))  # 'P'
                return b"\xe0"
            if k == _key.LEFT:
                self._queue.append(bytes([75]))  # 'K'
                return b"\xe0"
            if k == _key.RIGHT:
                self._queue.append(bytes([77]))  # 'M'
                return b"\xe0"
            if isinstance(k, str) and len(k) == 1:
                return k.lower().encode("utf-8")
            return b""

    msvcrt = _MS()