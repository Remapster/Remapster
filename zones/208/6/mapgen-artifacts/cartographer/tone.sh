./mg compose 208/6 --preview >/dev/null
for q in "1024 1024 crossing" "1278 1070 bend" "1300 1152 corridor" "1370 1150 corridor2" "1410 1205 top" "1408 1300 hall" "643 815 tunnel-low" "643 780 tun2" "580 768 tun3" "510 715 tunnel-exit" "650 905 pit" "1100 870 north" "1130 1340 south-corr"; do set -- $q
magick preview/map.png -format "$3 %[hex:p{$(($1*2)),$(($2*2))}]  " info:; done; echo
