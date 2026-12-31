import subprocess,sys
def add(a,x):
    r=subprocess.run(['./mgpy','svgq.py','add',a,x],capture_output=True,text=True)
    if r.returncode: sys.exit(a+r.stdout+r.stderr)
H=[('h-4',992,512),('h-5',992,640),('f-7',736,896),('f-9',736,1152),('h-11',992,1408),('h-12',992,1536)]
V=[('g-6',864,768),('g-10',864,1280)]
for L,h in((H,1),(V,0)):
    for n,x,y in L:
        s=''
        for i,o in enumerate(range(-20,21,5),1):
            a=(x+o,y-14,x+o,y+14) if h else (x-14,y+o,x+14,y+o)
            s+='<line id="stair-%s-%d" data-layer="stairs" class="rm-s-stair" x1="%d" y1="%d" x2="%d" y2="%d"/>'%((n,i)+a)
        add('stairs-'+n,s)
for n,cx,cy in(('e-5',608,640),('e-11',608,1408),('i-8',1120,1024)):
    s=''
    for q,sx,sy in(('nw',1,1),('ne',-1,1),('sw',1,-1),('se',-1,-1)):
        p=lambda x,y:'%d,%d'%(cx+sx*x,cy+sy*y)
        A=' A13,13 0 0 %d '%(sx*sy>0)
        s+='<path id="base-%s-%s" data-layer="landmarks" class="rm-s-decoration" d="M%s%s%s L%s%s%s L%s%s%s Z"/>'%(n,q,p(-59,-46),A,p(-46,-59),p(-27,-59),A,p(-18,-37),p(-37,-18),A,p(-59,-27))
        for i,(x,y) in enumerate(((-46,-46),(-27,-46),(-46,-27)),1):
            s+='<circle id="pillar-%s-%s-%d" data-layer="landmarks" class="rm-f-paper rm-s-building" cx="%d" cy="%d" r="5"/>'%(n,q,i,cx+sx*x,cy+sy*y)
    add('hall-'+n,s)
for n,cy,f in(('k-7',896,1),('k-9',1152,-1)):
    s='<circle id="round-base-%s" data-layer="landmarks" class="rm-s-decoration" cx="1376" cy="%d" r="13"/><circle id="round-pillar-%s" data-layer="landmarks" class="rm-f-paper rm-s-building" cx="1376" cy="%d" r="6"/>'%(n,cy,n,cy)
    for i,(x,y) in enumerate(((-13,-7),(13,-7),(0,15)),1):
        s+='<circle id="post-%s-%d" data-layer="landmarks" class="rm-f-ink_deco" cx="%d" cy="%d" r="2.5"/>'%(n,i,1376+x,cy+f*y)
    add('room-'+n,s)
