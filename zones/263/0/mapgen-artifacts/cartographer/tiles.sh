for x in 640 910 1180; do for y in 690 950 1210; do ./xi crop 263 0 $x,$y $((x+280)),$((y+270)) --zoom 5 --maps texture --filter dark >/dev/null; done; done
