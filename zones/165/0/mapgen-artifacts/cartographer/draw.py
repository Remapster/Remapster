# West half, north side; the rest is mirrored: x about 1016, y about 1024.
p='out/drawing.svg'
s=open(p).read(); head=s[:s.index('</defs>')+7]
door=(554,1014); corner=(554,950); sill0=(554,960)
sill=[sill0,(576,963),(590,969),(603,978),(613,990),(620,1003),(622,1009),(622,1017)]
spikes=[(630,1017),(634,1010)]
join=(664,1006)
gal=[corner,(584,950),(601,958),(619,976),(639,995),join]
walk=[join,(682,1008),(776,1008),(798,1003),(825,986),(846,1001),(862,1008),(929,1008),
      (929,999),(933,988),(940,976),(954,959),(967,949),(983,941),(1000,936),(1016,934)]
mx=lambda P:[(2032-x,y) for x,y in P]
my=lambda P:[(x,2048-y) for x,y in P]
d=lambda P,z='':'M'+' L'.join(f'{x},{y}' for x,y in P)+z
full=walk+mx(walk)[::-1][1:]
W='class="rm-s-wall_built" data-layer="walls"'
def hall(side,flip,ids):
    out=[]
    for ns,f in(('n',lambda P:P),('s',my)):
        g=lambda P:f(flip(P))
        out+=[f'<path id="wall-{ {'westn':4,'wests':5,'eastn':6,'easts':7}[side+ns] }" {W} data-unreached="1" d="{d(g([sill0]+gal))}"/>']
    a,b=flip([(472,0),(554,0)]); 
    out.append(f'<path id="floor-{2 if side=='west' else 3}" class="rm-f-floor_built" data-layer="context" d="{d([(a[0],1014),(b[0],1014),(b[0],1034),(a[0],1034)]," Z")}"/>')
    return '\n'.join(out)
side=[door]+sill+spikes; line=side+full+mx(side)[::-1]
north=gal+full[1:-1]+mx(gal)[::-1]
floor=north+my(north)[::-1]
body=f'''
<g id="arena" data-name="Arena and walks">
<path id="floor-1" class="rm-f-floor_built" data-layer="floor-L0" d="{d(floor,' Z')}"/>
<path id="wall-tacd1b" {W} d="{d(line)}"/>
<path id="wall-tfb9fb" {W} d="{d(my(line))}"/>
</g>
<g id="west-hall" data-name="West hall">
{hall('west',lambda P:P,{'n':'wall-1','s':'wall-2'})}
</g>
<g id="east-hall" data-name="East hall">
{hall('east',mx,{'n':'wall-3','s':'wall-tcdc2c'})}
</g>
</svg>
'''
open(p,'w').write(head+body)
