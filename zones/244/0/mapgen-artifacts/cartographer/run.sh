cd .
./mgpy scratch/draw.py || exit 1
./mg compose 244 --preview | tail -15
for b in "660,480 1080,960" "760,860 1230,1290" "1000,1180 1340,1520"; do ./xi crop 244 0 $b --zoom 3 --maps map | grep png; done
for b in "660,540 1010,960" "780,860 1220,1290" "1000,1180 1340,1520"; do ./xi crop 244 0 $b --zoom 3 --maps texture-overlay:street | grep png; done
./mgpy svgq.py finish > scratch/finish.txt; head -c 7500 scratch/finish.txt
