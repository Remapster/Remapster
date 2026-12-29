i=0; while read m p y t; do ./mg view 73 $m --at $p --yaw $y --pitch $t --size 640x480 --out scratch/w$i.png 2>&1 | grep -E 'floors' ; i=$((i+1)); done <<L
4 960,1045 0 -15
4 864,1015 0 -15
1 896,1045 0 -15
3 864,945 0 -15
2 896,785 180 -5
2 855,825 90 -5
7 985,835 135 -5
7 1060,850 225 -5
L
