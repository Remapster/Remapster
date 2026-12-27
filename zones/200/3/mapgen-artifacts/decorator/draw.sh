add(){ ./mgpy svgq.py add "$1" "$2"; }
v(){ g=$1;id=$2;y1=$3;y2=$4;shift 4;n=1;for x in "$@";do add $g "<path id=\"$id-$n\" class=\"rm-s-stair\" data-layer=\"stairs\" d=\"M$x,$y1 L$x,$y2\"/>";n=$((n+1));done; }
h(){ g=$1;id=$2;x1=$3;x2=$4;shift 4;n=1;for y in "$@";do add $g "<path id=\"$id-$n\" class=\"rm-s-stair\" data-layer=\"stairs\" d=\"M$x1,$y L$x2,$y\"/>";n=$((n+1));done; }
v west-corridor stair-west 986 998 845 850 855 860 865 870 875 880
h east-corridor stair-cave 1050 1062 966 971 976 981
v east-corridor stair-mid 986 998 1065 1070 1075 1080
h east-corridor stair-north 1114 1126 937 942 947 952
v east-corridor stair-upper 922 934 1129 1134 1139 1144
add furnace-room '<circle id="furnace" data-layer="landmarks" class="rm-f-paper rm-s-building" cx="1184" cy="858" r="4"/>'
