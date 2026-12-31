p='out/drawing.svg'; t=open(p).read()
R=["M1361,1015 L1369,1012 L1375,1019 L1373,1025 L1363,1031 L1358,1034 L1350,1033 L1350,1027 L1357,1020 Z",
"M1420,981 L1427,981 L1434,978 L1439,984 L1433,990 L1426,995 L1419,992 Z",
"M1453,1013 L1467,1013 L1466,1022 L1455,1034 L1447,1035 L1441,1028 L1443,1023 L1449,1019 Z",
"M1390,1054 L1396,1058 L1397,1067 L1388,1067 L1381,1069 L1376,1064 L1381,1058 Z"]
end='L1095,1320 L1085,1321 Z"/>\n<path id="wall-tbf7cb"'
assert t.count(end)==1
t=t.replace(end,end.replace('Z"/>','Z '+' '.join(R)+'"/>'))
a='<path id="ledge-2"'; assert t.count(a)==1
t=t.replace(a,''.join(f'<path id="wall-{15+i}" data-layer="walls" class="rm-s-wall" d="{d}"/>\n' for i,d in enumerate(R))+a)
open(p,'w').write(t)
