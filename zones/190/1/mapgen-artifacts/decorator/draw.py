import subprocess
def add(area,x):
    r=subprocess.run(["./mgpy","svgq.py","add",area,x],capture_output=True,text=True); print(area,r.returncode,(r.stdout+r.stderr).strip()[-160:])
n={}
def st(name,pts):
    return "".join(f'<path id="stair-{name}-{i+1}" class="rm-s-stair" data-layer="stairs" d="M{a},{b} L{c},{d}"/>' for i,(a,b,c,d) in enumerate(pts))
add("northwest-court",st("nw",[(858,y,870,y) for y in (762,766,770)]))
add("northeast-court",st("ne",[(x,730,x,742) for x in (1278,1282,1286)]))
add("southeast-court",st("se",[(x,986,x,998) for x in (1278,1282,1286)]))
s=[(923,y,933,y) for y in range(1089,1125,5)]+[(x,1126,x,1136) for x in (920,915,910)]+[(898,y,908,y) for y in range(1139,1170,5)]
add("south-corridors",st("west",s))
s=[(1116,y,1125,y) for y in range(1089,1125,5)]+[(x,1126,x,1136) for x in (1128,1133,1138)]+[(1141,y,1150,y) for y in range(1139,1170,5)]
add("south-corridors",st("east",s))
add("west-chamber",st("chamber",[(x,986,x,998) for x in (948,952)]))
add("tomb-chamber",st("tomb",[(x,1050,x,1062) for x in (1012,1016)]))
def pil(name,ps): return "".join(f'<circle id="pillar-{name}-{i+1}" class="rm-f-ink_deco" data-layer="decorations" cx="{x}" cy="{y}" r="2"/>' for i,(x,y) in enumerate(ps))
add("west-chamber",pil("west",[(x,y) for y in (984,1000) for x in (904,915,928,939)]))
add("tomb-chamber",pil("tomb",[(x,y) for y in (1048,1064) for x in (979,992)]))
def mon(i,x,y,l): return f'<path id="{i}" class="rm-f-paper rm-s-building" data-layer="landmarks" d="M{x},{y} L{x+12},{y} L{x+12},{y+12} L{x},{y+12} Z"/><path id="{i}-stone" class="rm-s-building" data-layer="landmarks" d="{l}"/>'
add("tomb-chamber",mon("tomb",964,1050,"M969,1054 L969,1058"))
add("south-court",mon("gravestone",1083,1248,"M1087,1255 L1091,1255"))
def tree(i,cx,cy,k):  # crown and trunk centred on the trunk of the data
    w,h=round(44*k,1),round(52*k,1)
    return f'<use id="{i}" href="#rm-tree" data-layer="decorations" x="{round(cx-22*k,1)}" y="{round(cy-29.5*k,1)}" width="{w}" height="{h}"/>'
add("northwest-court",tree("tree-northwest",837,699,.9))
add("south-court",tree("tree-south",1024,1270,.9))
add("east-yard",tree("tree-yard-1",1446,806,1.05)+tree("tree-yard-2",1432,889,.95)+tree("tree-yard-3",1450,956,.9))
