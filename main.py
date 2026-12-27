import argparse
import logging
import sys
from pathlib import Path

from text_cli.files import run, setup_log


def main() -> int:
    """Разбирает аргументы и запускает обработку файла."""
    parser = argparse.ArgumentParser(description="Обработка текста в UTF-8")
    parser.add_argument("-i", "--input", type=Path, required=True, help="входной файл")
    parser.add_argument("-o", "--output", type=Path, default=Path("data/output.txt"),
                        help="куда записать результат (по умолчанию data/output.txt)")
    parser.add_argument("-m", "--mode", choices=["process", "analyze", "stats"],
                        default="process", help="обработка, просмотр или статистика")
    parser.add_argument("-v", "--verbose", action="store_true", help="показать журнал")
    parser.add_argument("--old", default="", help="что заменить")
    parser.add_argument("--new", default="", help="на что заменить")
    parser.add_argument("--prefix", default="", help="начало каждой строки")
    parser.add_argument("--min-length", type=int, default=0, help="минимальная длина слова")
    args = parser.parse_args()
    if args.min_length < 0:
        parser.error("Длина слова не может быть отрицательной")
    if args.new and not args.old:
        parser.error("Для --new укажите --old")

    try:
        setup_log(args.verbose)
    except OSError as error:
        print(f"Не удалось открыть журнал: {error}", file=sys.stderr)
        return 2

    if not args.verbose:
        console = logging.StreamHandler()
        console.setLevel(logging.WARNING)
        logging.getLogger().addHandler(console)
    return run(args.input, args.output, args.mode, args.old, args.new,
               args.prefix, args.min_length)


if __name__ == "__main__":
    sys.exit(main())
