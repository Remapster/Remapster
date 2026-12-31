while read x y; do ./mg view 38/106 --at $x,$y --yaw 0 --pitch -90 --height 17 --fov 125 --size 640x640 --out views/t_${x}_${y}.png >/dev/null 2>&1; done
