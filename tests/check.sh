#!/usr/bin/env bash
# Запуск из корня проекта в активном окружении.
tmp=$(mktemp -d) || exit 1
: > "$tmp/empty.txt"
printf '\377' > "$tmp/bad.txt"

errors=0
check() {
    expected=$1
    shift
    python main.py "$@"
    code=$?
    echo "$code"
    if [ "$code" -ne "$expected" ]; then
        echo "Ошибка: ожидался код $expected, получен $code ($*)" >&2
        errors=1
    fi
}

check 0 -i data/input.txt -o "$tmp/out.txt"
check 0 -i "$tmp/empty.txt" -o "$tmp/out.txt"
check 1 -i "$tmp/missing.txt"
check 1 -i "$tmp"
check 2 -i data/input.txt -o "$tmp"
check 3 -i "$tmp/bad.txt"

rm -f "$tmp/empty.txt" "$tmp/bad.txt" "$tmp/out.txt"
rmdir "$tmp"
exit "$errors"
