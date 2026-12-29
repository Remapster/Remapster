import subprocess
def r(a,b,c,d): return f"M{a},{b} H{c} V{d} H{a} Z"
W={"f6":"M672,736 H760 V800 H736 V824 H672 Z","e7":r(648,840,760,952),"g6":r(776,712,1016,952),"i6":r(1032,712,1272,952),
"j6":r(1288,736,1344,800),"f8":r(648,968,888,1208),"h8":r(904,968,1144,1208),"i8":r(1160,968,1272,1080),"i9":r(1184,1096,1248,1208),
"i10":r(1160,1224,1272,1336),"j10":r(1288,1248,1344,1312),"g10":"M800,1224 H864 V1248 H888 V1312 H800 Z","h10":r(904,1224,1016,1336),
"h10-east":"M1056,1224 H1120 V1312 H1032 V1248 H1056 Z","h11":r(928,1352,992,1408)}
G={"ne-n":r(1340,720,1348,759),"ne-s":r(1340,777,1348,816),"se-n":r(1340,1232,1348,1271),"se-s":r(1340,1289,1348,1328),
"s-w":r(912,1404,951,1412),"s-e":r(969,1404,1008,1412)}
def add(g,s): print(subprocess.run(["./mgpy","svgq.py","add",g,s],capture_output=True,text=True))
for k,d in W.items(): add("waterway-walls",f'<path id="water-{k}" data-layer="water" class="rm-f-water" d="{d}"/>')
for k,d in G.items(): add("waterway-walls",f'<path id="gate-{k}" data-layer="landmarks" class="rm-f-paper rm-s-building" d="{d}"/>')
