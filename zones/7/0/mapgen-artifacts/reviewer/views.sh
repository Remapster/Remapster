i=0
while read x1 y1 x2 y2; do
yaw=$(python3 -I -c "import math;print(round(math.degrees(math.atan2($x2-$x1,-($y2-$y1)))%360))")
h=$( [ $x1 -lt 1000 ] && echo 7 || echo -17 )
./mg view 7 0 --at $x1,$y1 --yaw $yaw --pitch -14 --height $h --size 640x480 --out scratch/v/$(printf %02d $i).png >/dev/null 2>&1; echo $i $x1 $y1 $x2 $y2; i=$((i+1)); done
