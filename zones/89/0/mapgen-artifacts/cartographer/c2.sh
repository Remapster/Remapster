q(){ ./xi crop 89 0 "$2" "$3" --zoom $4 --maps map,gamemap --out scratch/e$1 >/dev/null 2>&1; cp "$(ls -t scratch/e$1/sheet*.png|head -1)" scratch/u$1.png; }
r(){ ./xi crop 89 0 "$2" "$3" --zoom $4 --maps map --out scratch/g$1 | tail -1; }
r 1 1220,360 1540,560 5; r 2 1120,960 1310,1240 5; r 3 1230,640 1500,890 4; r 4 300,1780 420,1900 6; r 5 460,1040 560,1100 8; r 6 780,1510 860,1570 8; r 7 1310,860 1400,930 8
