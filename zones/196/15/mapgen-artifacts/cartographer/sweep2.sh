try(){ sed "s|$1|$2|" scratch/base.svg > out/drawing.svg; ./mg compose 196/15 --preview >/dev/null 2>&1; echo "$(grep -o 'rm-clip-way-[0-9]*"' preview/map.svg | sort -u | wc -l)  $2"; }
for y in 708 706 704 702 700 698; do try "M1305,730 L1305,697 L1318,697 L1318,730 Z" "M1305,730 L1305,$y L1318,$y L1318,730 Z"; done
cp scratch/base.svg out/drawing.svg
