set -e
./mgpy svgq.py add garden '<path id="water.pool" data-layer="water" class="rm-f-pond" d="M1013,954 L1026,952 L1035,945 L1043,944 L1064,951 L1077,948 L1083,951 L1095,952 L1098,963 L1103,971 L1103,984 L1099,990 L1097,997 L1098,1008 L1100,1013 L1096,1020 L1096,1032 L1084,1033 L1074,1029 L1067,1033 L1061,1044 L1059,1056 L1060,1082 L1052,1082 L1053,1050 L1050,1042 L1038,1039 L1027,1033 L1016,1036 L1011,1043 L1013,1052 L1006,1058 L992,1055 L990,1046 L993,1039 L1000,1035 L1012,1034 L1015,1030 L1014,1021 L1009,1013 L1008,1004 L1015,983 L1012,971 L1015,966 Z"/>'
i=0
for p in "1022 938 4" "1096 937 4" "1108 948 4" "1000 1022 4" "977 1048 6" "995 1066 4" "1036 1062 6" "1071 1045 4"; do set -- $p; i=$((i+1))
./mgpy svgq.py add garden "<circle id=\"palm.$i\" data-layer=\"decorations\" class=\"rm-f-vegetation rm-s-detail\" cx=\"$1\" cy=\"$2\" r=\"$3\"/>"
done
./mgpy svgq.py add gallery '<path id="gallery.line-north" data-layer="landmarks" class="rm-s-detail" d="M986,922 L996,914 L1006,911 L1108,911 L1120,915 L1130,925 L1137,939 L1137,1046"/>'
./mgpy svgq.py add gallery '<path id="gallery.line-west" data-layer="landmarks" class="rm-s-detail" d="M977,936 L977,1022"/>'
./mgpy svgq.py add gallery '<path id="gallery.line-south" data-layer="landmarks" class="rm-s-detail" d="M1078,1071 L1108,1072 L1122,1064 L1132,1062"/>'
