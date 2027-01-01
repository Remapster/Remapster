while read g x y yaw; do
 for s in 0 180; do
  read ax ay yy < <(python3 -I -c "
import math;y=$yaw+$s;r=math.radians(y);print(round($x-8*math.sin(r)),round($y+8*math.cos(r)),y%360)")
  ./mg view 84 0 --at $ax,$ay --yaw $yy --pitch -5 --size 480x360 --out scratch/v_${g}_$s.png >/dev/null 2>&1 || echo fail $g $s
 done
done <<L
2c0 1403 1172 135
2c1 1345 1116 45
2c2 1350 1055 135
2c3 1088 1096 90
2c4 1213 880 90
2c5 1086 780 90
2c6 684 762 0
2c7 798 623 90
2c8 721 598 135
2c9 768 1086 0
2ca 1434 1078 117
L
