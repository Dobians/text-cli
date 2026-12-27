#!/usr/bin/env bash
# Запуск из корня проекта в активном окружении.
tmp=$(mktemp -d) || exit 1
: > "$tmp/empty.txt"
printf '\377' > "$tmp/bad.txt"

python main.py -i data/input.txt -o "$tmp/out.txt"
echo $?
python main.py -i "$tmp/empty.txt" -o "$tmp/out.txt"
echo $?
python main.py -i "$tmp/missing.txt"
echo $?
python main.py -i "$tmp"
echo $?
python main.py -i data/input.txt -o "$tmp"
echo $?
python main.py -i "$tmp/bad.txt"
echo $?

rm -f "$tmp/empty.txt" "$tmp/bad.txt" "$tmp/out.txt"
rmdir "$tmp"
