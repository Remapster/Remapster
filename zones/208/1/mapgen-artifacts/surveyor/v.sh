v(){ o=$1; shift; ./mg view 208/1 "$@" --out views/$o.png | tail -1; }
v a --at 1220,1656 --yaw 90 --pitch 25 --height 1
v a2 --at 1220,1656 --yaw 90 --pitch -10 --height 5
v b --at 1148,1760 --yaw 180 --pitch 55 --height -2
v c --at 1560,600 --yaw 0 --pitch 20 --height 18
v d --at 1216,730 --yaw 180 --pitch 0 --height 11
v e --at 600,700 --yaw 180 --pitch 10 --height 4
v f --at 1100,1210 --yaw 60 --pitch 0 --height 3
v g --at 970,1540 --yaw 90 --pitch 10 --height 1
v h --at 700,1200 --yaw 0 --pitch 5 --height 3
