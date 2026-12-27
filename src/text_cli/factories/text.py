from collections.abc import Callable, Iterable

Step = Callable[[str], str]


def create_replacer(old: str, new: str) -> Step:
    """Создаёт функцию замены подстроки."""
    def replace_text(text: str) -> str:
        return text.replace(old, new)

    return replace_text


def create_prefix_adder(prefix: str) -> Step:
    """Добавляет префикс к каждой строке."""
    def add_prefix(text: str) -> str:
        return "\n".join(prefix + line for line in text.splitlines())

    return add_prefix


def create_word_filter(min_length: int) -> Step:
    """Оставляет слова длиной от min_length."""
    def filter_words(text: str) -> str:
        lines = []
        for line in text.splitlines():
            kept = [word for word in line.split() if len(word) >= min_length]
            lines.append(" ".join(kept))
        return "\n".join(lines)

    return filter_words


def create_pipeline(funcs: Iterable[Step]) -> Step:
    """Собирает несколько функций в одну."""
    steps = list(funcs)

    def pipeline(text: str) -> str:
        for step in steps:
            text = step(text)
        return text

    return pipeline
