from collections.abc import Callable, Iterable, Iterator

Step = Callable[[str], str]


class TextProcessor:
    """Выполняет действия с текстом по очереди."""

    def __init__(self, transformers: Iterable[Step]) -> None:
        self._transformers = list(transformers)

    def process(self, text: str) -> str:
        """Передаёт результат каждого шага следующему."""
        for step in self:
            text = step(text)
        return text

    def __len__(self) -> int:
        return len(self._transformers)

    def __iter__(self) -> Iterator[Step]:
        return iter(self._transformers)
