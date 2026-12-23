./mgpy scratch/build.py && ./mg compose 235 --preview | tail -2
while read a b; do ./xi crop 235 0 $a $b --zoom 2 --maps map --ruler | grep -o 'views/.*png'; done <<'X'
840,470 1290,980
530,890 1000,1240
480,1180 860,1480
900,930 1330,1340
1220,960 1700,1330
X
