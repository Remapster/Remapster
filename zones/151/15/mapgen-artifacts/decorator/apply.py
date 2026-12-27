import re,json
p="out/decor.svg"; s=open(p).read()
def stairs(id,v,a,b,vert=False):
    return "\n".join(f'<path id="stair-{id}-{i+1}" data-layer="stairs" class="rm-s-stair" d="'+(f"M{q},{a} L{q},{b}" if vert else f"M{a},{q} L{b},{q}")+'"/>' for i,q in enumerate(v))
R=lambda a,b:list(range(a,b+1,5))
# north corridor
n=[stairs("nw",R(964,984),666,678,True),stairs("n1",R(680,700),986,998),stairs("n2",R(716,761),986,998),stairs("n3",R(772,792),986,998),
   stairs("n4",R(1000,1045),794,806,True),stairs("n5",R(808,828),1050,1062),stairs("n6",R(844,889),1050,1062)]
e=[stairs("e1",R(1095,1140),1178,1190),stairs("e2",R(1157,1207),1178,1190),stairs("e3",R(1222,1267),1178,1190),stairs("e4",R(1346,1366),1178,1190),
   stairs("e5",R(1193,1238),1370,1382,True),stairs("e6",R(1347,1367),1242,1254)]
s=s.replace('data-name="North Corridor">\n','data-name="North Corridor">\n'+"\n".join(n)+"\n")
s=s.replace('data-name="East Corridor">\n','data-name="East Corridor">\n'+"\n".join(e)+"\n")
s=re.sub(r'<path id="drop-line".*\n','',s)
s=re.sub(r'<path id="drop-arrow".*','<use id="drop-arrow" data-layer="decorations" href="#rm-one-way" x="1076" y="1079" width="112" height="40" transform="rotate(-90 1120 1100)"/>',s)
s=re.sub(r'<circle id="water.pool".*','<circle id="water.pool" data-layer="water" class="rm-f-pond rm-s-water_edge" cx="1024" cy="1088" r="14"/>',s)
s=re.sub(r'(id="shrine-dais".* d=)"[^"]*"',r'\1"M1053,1178 L1050,1186 L1050,1191 L1053,1194 L1059,1194 L1062,1191 L1062,1186 L1059,1178"',s)
s=s.replace('cx="1056" cy="1187" r="2.5"','cx="1056" cy="1190" r="2"')
open(p,"w").write(s)
L=json.load(open("out/labels.json")); l=L["labels"][0]
l["anchor"]["map"]=[887,1248]; l["arrow"]["gap"]=56; l["label"]["offset"]=[-156,0]
l["note"]="exits: Altar Room (rid:z472>z481); the arrow starts 8 px past the end of the drawn road at x 839"
json.dump(L,open("out/labels.json","w"),indent=2)
