import re,math
C=1024
def rot(p,k):
    a=math.radians(22.5*k); x,y=p[0]-C,p[1]-C
    r=lambda v:int(math.copysign(math.floor(abs(v)+.5),v))
    return (C+r(x*math.cos(a)-y*math.sin(a)), C+r(x*math.sin(a)+y*math.cos(a)))
s=lambda ps:'M'+' L'.join(f'{x},{y}' for x,y in ps)
tr={}
for i,d in re.findall(r'<path id="(wall-\w+)".*? d="([^"]+)"',open('walls.svg').read()):
    tr[i]=[tuple(map(int,p.split(','))) for p in re.findall(r'\d+,\d+',d)]
# one pillar base north-north-west, one side of the rim north; 16 turns of each
def mir(p): # over the pillar's axis, 11.25 degrees west of north
    a=math.radians(11.25); ux,uy=-math.sin(a),-math.cos(a); x,y=p[0]-C,p[1]-C; d=2*(x*ux+y*uy)
    return (C+d*ux-x, C+d*uy-y)
outR,rimR,inR=(928,384),(934.4,421.4),(939,446)
outL,rimL,inL=map(mir,(outR,rimR,inR))
grass=[mir((950.5,522)),mir((956,569)),(956,569),(950.5,522)]
floor=[];field=[];walls=[]
for k in range(16):
    R=lambda p:rot(p,k)
    floor+=[R(rimL),R(inL),R(inR),R(rimR)]; field+=[R(p) for p in grass]
    face=[R(inL),R(inR)]
    i=[n for n,p in tr.items() if len(p)==4 and all(min(math.dist(q,f) for q in p)<4 for f in face)]
    print(k,i,R(rimR),rot(rimL,k+1))
    walls.append((i[0] if i else 'auto',s([R(outL),R(rimL),R(inL),R(inR),R(rimR),R(outR)])+' Z'))
    walls.append(('wall-td50d4' if k==0 else 'auto', s([R(rimR),rot(rimL,k+1)])))
g=['<g id="arena" data-name="Arena">',
 f'<path id="floor-1" class="rm-f-floor_built" data-layer="floor-L0" d="{s(floor)} Z"/>',
 f'<path id="floor-2" class="rm-f-floor_field" data-layer="floor-L0" d="{s(field)} Z"/>']
n=0
for i,d in walls:
    if i=='auto': n+=1; i=f'wall-{n}'
    g.append(f'<path id="{i}" class="rm-s-wall_built" data-layer="walls" d="{d}"/>')
g.append('</g>')
t=open('drawing.svg').read()
open('out/drawing.svg','w').write(t.replace('</defs>','</defs>\n'+'\n'.join(g)))
