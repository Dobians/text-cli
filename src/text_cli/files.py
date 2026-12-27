import logging
from pathlib import Path

from .modes import transform

LOG = Path("data/app.log")


def setup_log(verbose: bool) -> None:
    """Добавляет записи в журнал, а с -v показывает их на экране."""
    LOG.parent.mkdir(parents=True, exist_ok=True)
    handlers = [logging.FileHandler(LOG, mode="a", encoding="utf-8")]
    if verbose:
        handlers.append(logging.StreamHandler())
    logging.basicConfig(
        level=logging.INFO, handlers=handlers, force=True,
        format="[%(asctime)s] [%(levelname)s] %(message)s",
        datefmt="%Y-%m-%d %H:%M:%S",
    )


def run(source: Path, target: Path, mode: str, old: str, new: str,
        prefix: str, min_length: int) -> int:
    """Читает файл, обрабатывает текст и сохраняет результат."""
    logging.info("Начало работы")
    logging.info("Вход: %s", source)
    logging.info("Выход: %s", target)
    logging.info("Режим: %s", mode)
    logging.info("Чтение файла")
    try:
        text = source.read_text(encoding="utf-8")
    except UnicodeDecodeError:
        logging.error("Файл не в кодировке UTF-8")
        return 3
    except OSError as error:
        logging.error("Не удалось прочитать файл: %s", error)
        return 1

    if not text:
        logging.warning("Входной файл пуст")
    result = transform(text, mode, old, new, prefix, min_length)
    logging.info("Символов в результате: %d", len(result))
    try:
        if target.resolve() == LOG.resolve():
            logging.error("Нельзя записать результат в журнал")
            return 2
        target.parent.mkdir(parents=True, exist_ok=True)
        target.write_text(result, encoding="utf-8")
    except OSError as error:
        logging.error("Не удалось записать файл: %s", error)
        return 2
    logging.info("Результат сохранён")
    return 0
