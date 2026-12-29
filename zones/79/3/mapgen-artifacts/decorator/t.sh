./mg compose 79/3 --preview --role decorator >/dev/null; echo "== $1"
grep -oE '<[^>]*id="coast-[^>]*>' preview/map.svg | grep rm-m-dec | sed -E 's/data-area.*//'
