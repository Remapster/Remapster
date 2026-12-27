P='out/drawing.svg'; s=open(P).read()
for a,b in (('M1064,1033 L1069,1027 L1073,1022 L1090,1033','M1069,1027 L1073,1022 L1090,1033'),('M1070,1038 L1074,1033 L1076,1030 L1086,1037','M1074,1033 L1076,1030 L1086,1037')):
    assert s.count(a)==1; s=s.replace(a,b)
i=s.index('<path id="floor-33"'); s=s[:i]+'<path id="floor-35" class="rm-f-floor_built" data-layer="floor-L1" d="M1069,1027 L1073,1022 L1090,1033 L1086,1037 L1076,1030 L1074,1033 Z"/>\n'+s[i:]
open(P,'w').write(s)
