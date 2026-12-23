cr(){ ./xi crop 235 0 $1 $2 --zoom 2 --maps $3 --ruler --ids traced | grep -o 'views/.*png.*'; }
for b in "850,440 1280,980" "540,900 960,1200" "480,1180 860,1480" "900,940 1300,1340" "1220,960 1700,1320"; do set -- $b; cr $1 $2 walls; cr $1 $2 height; done
