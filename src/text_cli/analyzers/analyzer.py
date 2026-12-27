from collections.abc import Callable


class TextAnalyzer:
    """Хранит текст и названия выполненных действий."""

    def __init__(self, text: str) -> None:
        self._data = text
        self._history: list[str] = []

    def __call__(self, transformer: Callable[[str], str]) -> str:
        self._data = transformer(self._data)
        name = getattr(transformer, "__name__", type(transformer).__name__)
        self._history.append(name)
        return self._data

    def __len__(self) -> int:
        return len(self._data)

    def __str__(self) -> str:
        return f"TextAnalyzer(len={len(self)}, preview={self._data[:50]!r})"

    def history(self) -> list[str]:
        """Возвращает копию истории."""
        return self._history.copy()
