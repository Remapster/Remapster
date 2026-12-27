crop(){ ./xi crop 68 $1 $2 $3 --zoom $4 --maps map | tail -1; }
crop 1 700,820 1360,1300 3; crop 2 460,800 1000,1280 3; crop 2 960,780 1540,1330 3; crop 3 660,540 1120,1000 3; crop 3 720,900 1130,1400 3; crop 3 1080,920 1460,1220 3; crop 4 830,900 1190,1180 3; crop 5 700,860 1340,1190 3; crop 6 900,850 1140,1190 3; crop 7 1000,680 1600,1000 3; crop 7 600,960 1100,1430 3
for i in 1 2 3 4 5 6 7; do echo "== $i"; grep -oE '<(path|use|circle|polygon|g|ellipse|rect)[^>]*>' maps/$i/decor.svg | cut -c1-260 | head -60; done
