# the stairs' floor as pieces of their own, sharing edges with the walls
import re
p='out/drawing.svg'; s=open(p).read()
A='L911,1238 L914,1251 L919,1261 L930,1264 L960,1266 L988,1264 L1001,1258 L1007,1246 L1007,1232 L1009,1216'
B='L1040,1232 L1041,1252 L1040,1267 L1031,1280 L1018,1291 L1003,1296 L960,1293 L916,1297 L903,1291 L889,1279 L880,1268 L879,1254 L881,1236 L881,1216'
assert 'M911,1216 '+A in s and B+' Z' in s
s=s.replace('d="M911,1216 '+A+' ','d="M1009,1216 ',1).replace(' '+B+' Z',' Z',1)
s=s.replace('<path id="floor-2"',f'<path id="floor-4" class="rm-f-floor_field" data-layer="floor-L0" d="M911,1216 {A} L1039,1216 {B} Z"/>\n<path id="floor-2"',1)
open(p,'w').write(s)
