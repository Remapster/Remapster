a(){ ./mgpy svgq.py add "$1" "$2"; }
W="512,1381 540,1386 586,1382 626,1386 661,1386 691,1383 718,1386 755,1382 768,1380 794,1361 818,1344 827,1332 836,1310 840,1307 851,1306 865,1300 891,1276 909,1257 915,1255 998,1256 1015,1253 1023,1249 1030,1228 1037,1227 1053,1231 1060,1238 1063,1254 1060,1267 1060,1293 1065,1310 1076,1317 1088,1318 1107,1322 1169,1322 1175,1326 1193,1346 1216,1353 1230,1349 1254,1337 1267,1340 1293,1340 1331,1337 1357,1350 1370,1350 1395,1342 1421,1342 1459,1340 1498,1346 1536,1342"
D="M$(echo $W | sed 's/ / L/g') L1528,1420 L1496,1500 L1440,1560 L1350,1604 L1220,1630 L1024,1640 L828,1630 L698,1604 L608,1560 L552,1500 L520,1430 Z"
a harbour "<path id=\"water.harbour\" data-layer=\"water\" class=\"rm-f-water_city\" d=\"$D\"/>"
a harbour '<path id="rowboat" data-layer="landmarks" class="rm-f-paper rm-s-building" d="M958,1266 Q967,1260 977,1260 Q987,1260 996,1266 Q987,1272 977,1272 Q967,1272 958,1266 Z"/>'
a harbour '<path id="agency" data-layer="landmarks" class="rm-f-building rm-s-building" d="M1101,1239 L1119,1239 L1119,1244 L1126,1244 L1126,1263 L1119,1263 L1119,1268 L1101,1268 L1101,1263 L1094,1263 L1094,1244 L1101,1244 Z"/>'
a harbour '<path id="lean-to" data-layer="landmarks" class="rm-f-building rm-s-building" d="M839,1236 L843,1241 L831,1252 L826,1248 Z"/>'
a guild-terraces '<path id="shed" data-layer="landmarks" class="rm-f-building rm-s-building" d="M1099,1165 L1119,1165 L1119,1180 L1099,1180 Z"/>'
a gate-road '<path id="gatehouse" data-layer="landmarks" class="rm-f-building rm-s-building" d="M1100,873 L1141,873 L1141,898 L1100,898 Z"/>'
a guild-houses '<path id="guild-west" data-layer="landmarks" class="rm-f-building" d="M957,1096 L998,1096 L998,1108 L1003,1108 L1003,1147 L998,1147 L998,1187 L996,1194 L992,1200 L985,1204 L978,1205 L971,1204 L964,1200 L959,1194 L957,1187 Z"/>'
a guild-houses '<path id="guild-east" data-layer="landmarks" class="rm-f-building" d="M1093,1096 L1052,1096 L1052,1108 L1047,1108 L1047,1147 L1052,1147 L1052,1187 L1054,1194 L1058,1200 L1065,1204 L1072,1205 L1079,1204 L1086,1200 L1091,1194 L1093,1187 Z"/>'
a inn-yard '<path id="inn" data-layer="landmarks" class="rm-f-building" d="M1237,1044 L1237,1131 L1160,1131 A19,19 0 0 1 1160,1093 L1199,1093 L1199,1082 L1160,1082 A19,19 0 0 1 1160,1044 Z"/>'
a inn-yard '<path id="inn-edge" data-layer="landmarks" class="rm-s-building" d="M1222,1131 L1237,1131 L1237,1044 L1160,1044 A19,19 0 0 0 1160,1082 L1199,1082 L1199,1093 L1160,1093 A19,19 0 0 0 1160,1131 L1214,1131"/>'
a mayors-yard '<path id="residence" data-layer="landmarks" class="rm-f-building" d="M819,1133 L873,1187 A19,19 0 0 1 846,1214 L818,1186 L814,1190 L788,1164 Z"/>'
a mayors-yard '<path id="residence-edge" data-layer="landmarks" class="rm-s-building" d="M829,1143 L819,1133 L788,1164 L814,1190 L818,1186 L846,1214 A19,19 0 0 0 873,1187 L835,1149"/>'
