import json
S={k:[] for k in("halls","square-room","round-hall","south-room","east-corridor")}
def st(g,i,d): S[g].append(f'<path id="{i}" data-layer="stairs" class="rm-s-stair" d="{d}"/>')
def sh(g,i,layer,cls,d): S[g].append(f'<path id="{i}" data-layer="{layer}" class="{cls}" d="{d}"/>')
def post(g,i,x,y,r): S[g].append(f'<circle id="{i}" data-layer="landmarks" class="rm-f-paper rm-s-decoration" cx="{x}" cy="{y}" r="{r}"/>')
for n,x in enumerate((904,909,914)): st("square-room",f"stair-platform-{n+1}",f"M{x},892 L{x},900")
for n,x in enumerate(range(1097,1138,5)): st("east-corridor",f"stair-east-{n+1}",f"M{x},885 L{x},907")
for n,y in enumerate(range(911,957,5)): st("east-corridor",f"stair-south-{n+1}",f"M1141,{y} L1163,{y}")
for n,y in enumerate((1326,1330,1334)): st("south-room",f"stair-shrine-{n+1}",f"M1017,{y} L1031,{y}")
S["round-hall"].append('<circle id="lift" data-layer="landmarks" class="rm-s-detail" cx="1024" cy="1024" r="12"/>')
for n,(x,y) in enumerate(((1012,1012),(1036,1012),(1012,1036),(1036,1036))): post("round-hall",f"pillar-{n+1}",x,y,3)
sh("south-room","shrine","landmarks","rm-f-paper rm-s-building","M1006,1306 L1010,1297 L1015,1290 L1033,1290 L1038,1297 L1042,1306 Z")
sh("south-room","shrine-ribs","landmarks","rm-s-detail","M1018,1306 L1020,1302 L1024,1300 L1028,1302 L1030,1306 M1024,1300 L1024,1290 M1020,1302 L1012,1296 M1028,1302 L1036,1296")
for n,(x,y) in enumerate(((1001,1292),(1047,1292),(1001,1318),(1047,1318))): post("south-room",f"stump-{n+1}",x,y,3)
for i,d in(("rubble-column","M1143,1014 L1151,1011 L1153,1016 L1145,1019 Z"),("rubble-slab-1","M1143,1024 L1147,1022 L1154,1031 L1150,1034 Z"),("rubble-slab-2","M1158,1014 L1162,1017 L1158,1028 L1154,1025 Z")):
    sh("east-corridor",i,"decorations","rm-f-paper rm-s-decoration",d)
t=open("decor.svg").read()
for g,l in S.items():
    a=t.index(f'<g id="{g}"'); b=t.index("\n",a)+1
    t=t[:b]+"".join(x+"\n" for x in l)+t[b:]
open("out/decor.svg","w").write(t)
L=[{"id":"door.beaucedine","type":"door","anchor":{"map":[890,896]},"label":{"text":"Beaucedine\nGlacier","offset":[-38,0],"align":"right"},"note":"brief: Exits, the teleport on the platform (Beaucedine Glacier, 111); no zone line, so a name in the door type (N-02)"},
{"id":"door.elevator","type":"door","anchor":{"map":[1024,1024]},"label":{"text":"Elevator","offset":[70,30],"align":"left"},"note":"brief: Exits, 'Elevator to' Pso'Xja 9/2; E-10"}]
json.dump({"units":"px","labels":L},open("out/labels.json","w"),indent=1)
