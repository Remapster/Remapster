cd "$(dirname "$0")/.."
while read -r a; do [ -z "$a" ] && continue; echo "== $a"; ./mgpy measure.py line $a --trim canal 2>&1 | head -${N:-30}; done
