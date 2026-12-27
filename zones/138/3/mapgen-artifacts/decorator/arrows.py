import sys,re
# usage: scale past  -> decor.svg with 12 arrows; past = px from the edge to the arrow's tip
s=float(sys.argv[1]);past=float(sys.argv[2])
rot={'nw':(896,832),'ne':(1088,832),'se':(1088,1152),'sw':(896,1152)}
m={'nw':['nw','sw','se'],'ne':['ne','se','sw'],'se':['se','ne','nw'],'sw':['sw','nw','ne']}
ang={'nw':45,'ne':135,'se':225,'sw':315}
d={'nw':(-1,-1),'ne':(1,-1),'se':(1,1),'sw':(-1,1)}
t=open('scratch/decor.r0.svg').read()
for r,(cx,cy) in rot.items():
    L=[]
    for k in m[r]:
        # middle of the inner edge is 10.5 px each way from the centre
        ex,ey=cx+d[k][0]*10.5,cy+d[k][1]*10.5
        back=60*s-past           # arrow moved back so its tip lies `past` px beyond the edge
        q=0.70710678
        ax,ay=ex+d[k][0]*q*back,ey+d[k][1]*q*back
        L.append(f'<use id="drop-{r}-{k}" data-layer="decorations" href="#rm-one-way" x="{ax-44*s:.1f}" y="{ay-21*s:.1f}" width="{112*s:.1f}" height="{40*s:.1f}" transform="rotate({ang[k]} {ax:.1f} {ay:.1f})"/>')
    t=re.sub(rf'(<g id="rotunda-{r}"[^>]*>\n)',lambda x:x.group(1)+'\n'.join(L)+'\n',t)
open('out/decor.svg','w').write(t)
