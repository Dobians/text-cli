from .analyzers import TextAnalyzer
from .factories import create_prefix_adder, create_replacer, create_word_filter
from .pipeline import TextProcessor


def transform(text: str, mode: str, old: str, new: str,
              prefix: str, min_length: int) -> str:
    """Сначала меняет текст, затем готовит ответ для выбранного режима."""
    steps = []
    if old:
        steps.append(create_replacer(old, new))
    if prefix:
        steps.append(create_prefix_adder(prefix))
    if min_length > 0:
        steps.append(create_word_filter(min_length))

    text = TextProcessor(steps).process(text)
    if mode == "analyze":
        return str(TextAnalyzer(text))
    if mode == "stats":
        return (f"Строк: {len(text.splitlines())}\n"
                f"Слов: {len(text.split())}\n"
                f"Символов: {len(text)}")
    return text
