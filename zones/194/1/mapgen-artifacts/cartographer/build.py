import re
W='class="rm-s-wall_built" data-layer="walls"'
def sq(x,y,s): # counter-wound hole
    return f"M{x},{y} L{x},{y+s} L{x+s},{y+s} L{x+s},{y} Z"
def wall(i,d): return f'<path id="{i}" {W} d="{d}"/>'
def floor(i,l,d,c="rm-f-floor_built"): return f'<path id="{i}" class="{c}" data-layer="{l}" d="{d}"/>'
g=[]
g.append(("entrance","Entrance way",[
 floor("floor-entrance","floor-L0","M1008,602 L1042,602 L1042,614 L1008,614 Z"),
 floor("context-sarutabaruta","context","M1042,602 L1114,602 L1114,614 L1042,614 Z")]))
g.append(("north-west-hall","North-west hall",[
 floor("floor-north-west-hall","floor-L0","M976,592 L1008,592 L1008,624 L976,624 Z"),
 wall("wall-t6d066","M986,739 L986,624 L976,624 L976,592 L1008,592 L1008,602 L1042,602"),
 wall("wall-t7e7bc","M998,730 L998,624 L1008,624 L1008,614 L1042,614")]))
g.append(("south-stairway","South stairway",[
 floor("floor-south-stairway","floor-L0","M986,624 L998,624 L998,730 L986,739 Z")]))
hall="M998,730 L1043,730 L1062,749 L1062,851 L1043,870 L1005,870 L986,851 L986,749 L991,744 L986,739 Z"
items=[floor("floor-central-hall","floor-L0",hall+" "+sq(1019,776,10)+" "+sq(1019,814,10)),
 wall("wall-t675c5","M998,730 L1043,730 L1062,749 L1062,794 L1104,794 L1104,784 L1136,784 L1136,796"),
 wall("wall-teb89f","M986,739 L991,744 L986,749 L986,794 L944,794 L944,784 L912,784 L912,816 L944,816 L944,806 L986,806 L986,851 L1005,870 L1043,870 L1062,851 L1062,806 L1104,806 L1104,816 L1136,816 L1136,804"),
 wall("wall-t5a858",sq(1019,776,10)), wall("wall-t7d48e",sq(1019,814,10))]
ids={(0,757):"t49ccb",(1,757):"t8ddf8",(0,795):"tf2124",(1,795):"tcf506",(0,833):"tcb845",(1,833):"t2137b"}
for (e,y),t in ids.items():
    a,b=((1009,1019),(1039,1029))[e]
    items.append(floor(f"floor-platform-{'we'[e]}{y}","floor-L1",f"M{a},{y} L{b},{y} L{b},{y+10} L{a},{y+10} Z"))
    items.append(wall("ledge-"+t,f"M{a},{y} L{b},{y} L{b},{y+10} L{a},{y+10}"))
g.append(("central-hall","Central hall",items))
g.append(("west-hall","West side hall",[floor("floor-west-hall","floor-L0","M912,784 L944,784 L944,794 L986,794 L986,806 L944,806 L944,816 L912,816 Z")]))
g.append(("east-hall","East side hall",[floor("floor-east-hall","floor-L0","M1062,794 L1104,794 L1104,784 L1136,784 L1136,794 L1139,794 L1139,806 L1136,806 L1136,816 L1104,816 L1104,806 L1062,806 Z"),
 wall("wall-t675c5.1","M1136,794 L1139,794"), wall("wall-teb89f.1","M1136,806 L1139,806"),
 floor("context-map-5","context","M1139,794 L1171,794 L1171,806 L1139,806 Z")]))
s=open("drawing.svg").read()
body="\n".join(f'<g id="{i}" data-name="{n}">\n'+"\n".join(x)+"\n</g>" for i,n,x in g)
n=iter(range(1,99))
body=re.sub(r'id="(floor|context)-[^"]*"(?= class)',lambda m:f'id="floor-{next(n)}"',body)
open("out/drawing.svg","w").write(s.replace("</svg>",body+"\n</svg>"))
