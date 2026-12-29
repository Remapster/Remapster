cd .
crp(){ ./xi crop 97 0 $1 $2 --zoom $3 --maps $4 --ruler --ids drawing | grep sheet; }
M=texture-overlay:land,walkable:land,height-overlay:land
crp 840,980 1040,1190 5 $M
crp 1040,980 1300,1160 5 $M
crp 1100,1180 1300,1290 6 $M
crp 740,1090 860,1290 6 $M
crp 1290,480 1390,570 8 $M,gamemap-overlay
crp 520,860 570,960 10 $M
crp 360,830 480,890 8 $M
crp 360,935 480,1000 8 $M
crp 520,530 570,570 12 $M
crp 1470,1040 1510,1072 14 $M
