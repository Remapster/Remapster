set -e
F=out/drawing.svg
a(){ ./mgpy svgq.py add -f $F arena "<path id=\"$1\" class=\"rm-s-wall\" data-layer=\"walls\" d=\"$2\"/>"; }
a ledge-auto "M1061,973 L1055,975 L1049,979 L1048,983 L1050,988 L1055,992 L1060,996 L1068,998"
a ledge-auto "M987,1075 L993,1072 L999,1069 L999,1064 L998,1060 L993,1056 L988,1052 L980,1050"
a ledge-auto "M1044,917 L1046,923 L1045,928 L1047,935 L1048,940"
a ledge-auto "M983,940 L987,938 L992,939 L997,937 L1004,936"
a ledge-auto "M1000,1107 L1000,1113 L1003,1119 L1002,1126 L1004,1130"
a ledge-auto "M1044,1112 L1051,1111 L1056,1109 L1061,1110 L1065,1108"
./mgpy svgq.py set -f $F floor-6 data-covered=yes
