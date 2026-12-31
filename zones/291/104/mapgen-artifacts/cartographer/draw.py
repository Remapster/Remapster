p='out/drawing.svg'; s=open(p).read()
s=s.replace('</defs>\n</svg>','''</defs>
<g id="pond" data-name="Pond">
<path id="wall-1" class="rm-s-wall" data-layer="walls" d="M1349,1612 L1307,1513 L1234,1437 L1170,1353 L1065,1330 L918,1330 L838,1307 L757,1270 L634,1173 L592,1118 L562,1038 L549,962 L549,803 L560,621 L636,512 L748,468 L838,438 L1075,438 L1261,449 L1371,525 L1416,638 L1443,722 L1443,962 L1467,1122 L1432,1364 L1433,1446 L1443,1530 L1443,1760 L1417,1843 L1383,1924 L1338,1986 L1285,2048"/>
</g>
<g id="stream" data-name="Stream">
<path id="wall-2" class="rm-s-wall" data-layer="walls" d="M1349,1612 L1375,1601 L1408,1611 L1414,1644 L1408,1666 L1374,1683 L1349,1680 L1337,1662 L1337,1630 Z"/>
<path id="wall-3" class="rm-s-wall" data-layer="walls" d="M1349,1680 L1349,1753 L1326,1856 L1240,1926 L1165,1994 L1067,2038 L921,2038 L885,2048"/>
</g>
</svg>''')
open(p,'w').write(s)
