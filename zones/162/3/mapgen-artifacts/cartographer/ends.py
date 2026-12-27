p='out/drawing.svg'; s=open(p).read()
R=[(1024,858,1046,870),(1114,832,1126,854),(1130,922,1152,934),(1178,1088,1190,1110),(1194,1178,1216,1190),(1114,1194,1126,1216),(832,1178,854,1190),(858,1258,870,1280),(938,1242,960,1254)]
o='<g id="sealed-corridors" data-name="Sealed corridor ends">\n'
for i,(a,b,c,d) in enumerate(R): o+=f'<polygon id="floor-{9+i}" class="rm-f-floor_built" data-layer="floor-L0" points="{a},{b} {c},{b} {c},{d} {a},{d}"/>\n'
i=s.index('<g id="main-hall"')
open(p,'w').write(s[:i]+o+'</g>\n'+s[i:])
