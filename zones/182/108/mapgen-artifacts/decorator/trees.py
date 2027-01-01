import re,json
p='out/decor.svg'; s=open(p).read()
for i,x,y,k in [("west",1280,985,.9),("south-1",1360,1200,.92),("south-2",1383,1217,.9)]:
    new=f'<use id="tree-{i}" data-layer="decorations" href="#rm-tree" x="{x-22*k:.1f}" y="{y-50*k:.1f}" width="{44*k:.1f}" height="{52*k:.1f}"/>'
    s,n=re.subn(rf'<use id="tree-{i}"[^>]*/>',new,s); assert n==1
open(p,'w').write(s)
p='out/handoff.json'; h=json.load(open(p))
for e in h:
    if e['id']=='trees-moved':
        e['text']="Five broadleaf trees stand in the four beds of the east hall, two of them in the south-east bed. Each symbol is moved up to about 20 px from its trunk to keep it clear of walls, cracks, the pillar and the other tree. The foot of each stands on the soil of its bed; only the west one stands on the edge, as its crown would cross the wall farther in. The low bushes and flowers are left out."
json.dump(h,open(p,'w'),indent=2,ensure_ascii=False)
