p='out/drawing.svg'; s=open(p).read()
def rep(a,b,n):
    global s
    assert s.count(a)==n,(a,s.count(a)); s=s.replace(a,b)
# F002: stub ends at y 1362, in floor-5 and wall-48
rep('1166 1352 1166 1370 1178 1370 1178 1352','1166 1352 1166 1362 1178 1362 1178 1352',2)
piece='M 1178 1408 1201 1396 1207 1405 1186 1416 1180 1417 Z'
w7='<path id="floor-7" '; i=s.index('\n',s.index(w7))+1
s=s[:i]+f'<path id="floor-8" class="rm-f-floor_built" data-layer="floor-L0" d="{piece}"/>\n'+s[i:]
i=s.index('\n',s.index('<path id="wall-63" '))+1
s=s[:i]+f'<path id="wall-64" class="rm-s-wall_built" data-layer="walls" data-unreached="1" d="{piece}"/>\n'+s[i:]
g='''<g id="east-hall" data-name="Large east hall">
<path id="floor-9" class="rm-f-floor_built" data-layer="floor-L0" d="M 1342 888 1364 866 1380 882 1460 882 1460 792 1652 792 1652 984 1460 984 1460 894 1380 894 1364 910 Z"/>
<path id="wall-65" class="rm-s-wall_built" data-layer="walls" d="M 1342 888 1364 866 1380 882 1460 882 1460 792 1652 792 1652 984 1460 984 1460 894 1380 894 1364 910 Z"/>
</g>
'''
i=s.index('<g id="east" '); s=s[:i]+g+s[i:]
open(p,'w').write(s)
