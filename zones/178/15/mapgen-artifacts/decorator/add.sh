set -e
q="./mgpy svgq.py add"
$q west-hall '<path id="water-alcove-nw" class="rm-f-water" data-layer="water" d="M743,912 A14 14 0 0 1 722,932 L715,925 L700,906 L682,903 L683,889 L697,875 L711,875 L713,892 L731,905 Z"/>'
$q west-hall '<path id="water-alcove-sw" class="rm-f-water" data-layer="water" d="M743,1264 A14 14 0 0 0 722,1244 L715,1251 L700,1270 L682,1273 L683,1287 L697,1301 L711,1301 L713,1284 L731,1271 Z"/>'
$q east-hall '<path id="water-alcove-ne" class="rm-f-water" data-layer="water" d="M1305,912 A14 14 0 0 0 1326,932 L1333,925 L1348,906 L1366,903 L1365,889 L1351,875 L1337,875 L1335,892 L1317,905 Z"/>'
$q east-hall '<path id="water-alcove-se" class="rm-f-water" data-layer="water" d="M1305,1264 A14 14 0 0 1 1326,1244 L1333,1251 L1348,1270 L1366,1273 L1365,1287 L1351,1301 L1337,1301 L1335,1284 L1317,1271 Z"/>'
$q north-round-room '<path id="platform-north-ramp" class="rm-f-paper rm-s-building" data-layer="landmarks" d="M1086,888 L1115,888 L1115,904 L1086,904 Z"/>'
$q north-round-room '<circle id="platform-north" class="rm-f-paper rm-s-building" data-layer="landmarks" cx="1086" cy="896" r="16"/>'
$q south-round-room '<path id="platform-south-ramp" class="rm-f-paper rm-s-building" data-layer="landmarks" d="M962,1272 L933,1272 L933,1288 L962,1288 Z"/>'
$q south-round-room '<circle id="platform-south" class="rm-f-paper rm-s-building" data-layer="landmarks" cx="962" cy="1280" r="16"/>'
$q spiral-room '<path id="ramp-foot" class="rm-s-slope" data-layer="decorations" d="M967,1088 L1005,1088"/>'
