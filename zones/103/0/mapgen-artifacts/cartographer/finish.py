exec(open('scratch/build.py').read())
CTX=[('dunes',[(1463,695),(1459,680),(1461,658),(1484,658),(1488,676),(1480,694)]),
('dunes',[(906,1148),(908,1158),(902,1164),(890,1166),(880,1170),(884,1180),(892,1172),(905,1170),(914,1164),(916,1156),(914,1147)]),
('konschtat-side',[(1588,1376),(1592,1383),(1590,1410),(1620,1410),(1621,1394),(1612,1375)])]
for a,P in CTX: floor(a,[P],layer='context')
P='rm-f-paper'
def tunnel(a,s1,s2=None):
    ring=s1+(s2[::-1] if s2 else [])
    floor(a,[ring],P)
    for s in (s1,s2):
        if s:
            auto[0]+=1; put(a,(2,f'<path id="wall-{auto[0]}" class="rm-s-trail" data-layer="walls" d="{d(s)}"/>'))
exec(open('scratch/hand.py').read())
names={'dunes':'Valkurm Dunes','west-beach':'West Beach','konschtat-side':'Konschtat Side','coast':'Coast','tunnel-west-beach':'Tunnel to the West Beach','tunnel-konschtat':'Tunnel to the Konschtat Side','tunnel-gustav':'Tunnel to Gustav Tunnel','tunnel-whitebone':'Whitebone Sands Tunnel','tunnel-siren':'Siren Sands Tunnel'}
base=open('drawing.svg').read(); head=base[:base.index('</defs>')+7]
o=head+'\n'
for k,n in names.items():
    o+=f'<g id="{k}" data-name="{n}">\n'+'\n'.join(s for _,s in sorted(areas.get(k,[]),key=lambda t:t[0]))+'\n</g>\n'
open('out/drawing.svg','w').write(o+'</svg>\n')
