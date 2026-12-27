import re,json
p='out/decor.svg'; s=open('decor.svg').read()
s=re.sub(r'(<g id="[^"]+" data-name="[^"]*">\n).*?(</g>)',r'\1\2',s,flags=re.S)
d=open('drawing.svg').read()
def path(i): return re.search(r'id="%s"[^>]* d="([^"]+)"'%re.escape(i),d).group(1).replace(' Z','')
def el(i,layer,cls,D,x=''): return f'<path id="{i}" data-layer="{layer}" class="{cls}"{x} d="{D}"/>\n'
G={}
pond=path('wall-t6b86e.1')+' L'+path('wall-t9cead')[1:]+' L1152,1069 L1152,1043 L1146,1043 L1139,1037 L1139,1018 L1136,1005 L1126,995 L1114,992 L973,992 L960,979 Z'
G['pond-shore']=el('water.pond','water','rm-f-water',pond)+'<use id="tree.islet" data-layer="decorations" href="#rm-tree" x="1082" y="868" width="44" height="52"/>\n'
G['blacktea-river']=el('water.blacktea-river','water','rm-f-water',path('wall-t475e6')+' Z')
gold='rm-f-building rm-s-building'
G['pond-shops']=''.join(el(n,'landmarks',gold,path(f)+' Z') for n,f in(('shop.west','floor-6'),('shop.federal-magic-reserve','floor-7'),('shop.baren-moren','floor-8')))
G['gingerberry-grove']=el('house.grove','landmarks',gold,'M598,785 L611,787 L620,796 L622,808 L622,868 L620,880 L611,889 L598,892 L586,889 L577,880 L575,868 L575,808 L577,796 L586,787 Z')+el('house.grove-porch','landmarks',gold,'M610,814 L635,814 L635,858 L610,858 Z')+el('house.grove-porch-line','landmarks','rm-s-building','M622,814 L622,838 M610,838 L635,838')
G['rhinostery']=el('garden.rhinostery','decorations','rm-f-vegetation','M1280,916 L1318,916 L1330,919 L1340,928 L1343,941 L1343,960 L1280,960 Z')+el('garden.rhinostery-edge','decorations','rm-s-decoration','M1280,917 L1280,960 L1342,960')+el('rhinostery.houses','landmarks',gold,'M1248,974 L1312,974 L1328,980 L1337,991 L1339,1002 L1337,1013 L1328,1024 L1312,1030 L1275,1030 L1275,1076 L1300,1076 L1300,1084 L1314,1084 L1329,1090 L1338,1101 L1340,1111 L1338,1122 L1329,1132 L1314,1138 L1308,1138 L1308,1152 L1250,1152 L1250,1138 L1233,1132 L1224,1121 L1222,1111 L1224,1101 L1233,1090 L1248,1084 L1259,1084 L1259,1030 L1248,1030 L1233,1024 L1224,1013 L1222,1002 L1224,991 L1233,980 Z')+el('rhinostery.line','landmarks','rm-s-building','M1250,1138 L1292,1138')+el('stairs.rhinostery-south','stairs','rm-s-stair',' '.join(f'M{x},1152 L{x},1171' for x in(1243,1248,1253,1258,1263,1268)))
G['lakeside-street']=el('garden.lakeside','decorations','rm-f-vegetation','M1076,993 L1114,993 L1125,996 L1135,1005 L1138,1018 L1138,1036 L1076,1036 Z')+el('garden.lakeside-edge','decorations','rm-s-decoration','M1076,994 L1076,1036 L1137,1036')
def tower(n,x,y): return el(n,'landmarks','rm-f-paper rm-s-building',' L'.join(f'{x+a},{y+b}' for a,b in((-4,-9),(4,-9),(9,-4),(9,4),(4,9),(-4,9),(-9,4),(-9,-4))).join(('M',' Z')))
G['lakeside-street']+=tower('west-gate-north',819,987)+tower('west-gate-south',852,1032)+tower('south-gate-west',1003,1090)+tower('south-gate-east',1059,1090)
def tufts(n,pts): return ''.join(f'<use id="{n}-{i}" data-layer="decorations" href="#rm-tuft" x="{x-12}" y="{y-15}" width="24" height="16"/>\n' for i,(x,y) in enumerate(pts,1))
G['rhinostery']+=tufts('garden.rhinostery-plant',[(1296,936),(1322,938),(1308,955)])
G['lakeside-street']+=tufts('garden.lakeside-plant',[(1092,1012),(1118,1013),(1105,1031)])
for k,v in G.items():
    s,n=re.subn(r'(<g id="%s"[^>]*>\n)'%k,lambda m:m.group(1)+v,s); assert n==1
open(p,'w').write(s)
L=[
{"id":"shop.baren-moren","type":"building","anchor":{"map":[998,946]},"label":{"text":"Baren-Moren\n- Hatter","offset":[-208,-200],"align":"center"},"leader":{"points":[[-78,-198]],"shape":"straight","attach":"right","start":"dot"},"note":"gamemap: printed at (790, 740)"},
{"id":"shop.federal-magic-reserve","type":"building","anchor":{"map":[934,932]},"label":{"text":"Federal Magic\nReserve","offset":[-60,222],"align":"center"},"leader":{"points":[],"shape":"straight","attach":"top","start":"dot"},"note":"gamemap: printed at (795, 1192); moved up between two grid lines and east under its leader"},
{"id":"building.rhinostery","type":"building","anchor":{"map":[1264,1002]},"label":{"text":"Rhinostery","offset":[76,-257],"align":"left"},"leader":{"points":[[0,-257]],"shape":"straight","start":"dot"},"note":"gamemap: printed at (1516, 710); moved west and down, clear of the river's true banks and the grid line"},
{"id":"place.gingerberry-grove","type":"place","anchor":{"map":[424,1046]},"label":{"text":"Gingerberry\nGrove","offset":[0,0],"align":"center","valign":"middle"},"note":"gamemap: printed at (508, 1050); moved west, off the road"}]
L+=[dict(x,anchor={"map":[1661,925]},note="gamemap: printed at (1645, 930); position from water-names.json, moved up 11 px off the grid line y=960") for x in json.load(open('water-names.json'))['labels']]
json.dump({"units":"px","labels":L},open('out/labels.json','w'),indent=1,ensure_ascii=False)
