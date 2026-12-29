s=open('scratch/draw.py').read()
i=s.index("for x,y in H:"); j=s.index("s=open('drawing.svg')")
s=s[:i]+'''# small bridges: deck from the cliff to its inner side, only that side has a line
def small(rect,edge):
    n[0]+=1
    q=box(*rect).intersection(full)
    if q.geom_type!='Polygon': q=max(q.geoms,key=lambda t:t.area)
    c=[(round(x),round(y)) for x,y in q.exterior.coords[:-1]]
    add('camp',f'<path id="floor-{n[0]}" data-layer="floor-L1" class="rm-f-floor_built" d="{path(c,True)}"/>')
    line('camp',edge,cls='rm-s-wall_built')
for x,y in H:
    x+=2; w=9
    if y in(855,920): small((x,y-9,x+w,y+6),[(x,y+6),(x+w,y+6)])   # cliff to the north
    else: small((x,y,x+w,y+14),[(x,y),(x+w,y)])
for x,y in V:
    y+=2; w=9
    if x in(1060,1122): small((x,y,x+14,y+w),[(x,y),(x,y+w)])      # cliff to the east
    else: small((x-9,y,x+6,y+w),[(x+6,y),(x+6,y+w)])
'''+s[j:]
open('scratch/draw.py','w').write(s)
r=open('scratch/run.sh').read().split('\n'); r=[l for l in r if 'traced copy' not in l]
open('scratch/run.sh','w').write('\n'.join(r).replace('tail -40','tail -1'))
