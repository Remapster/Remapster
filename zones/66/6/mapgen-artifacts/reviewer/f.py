import json,re
p='out/review-delta.json'
d=json.load(open(p))
d['coverage'].update({"H-9":"Door _1uh is open at (992,1088), tunnel, closed dead end at (1034,1120) and ledge-24 are right. Clean.",
"H-10":"Chamber with ledge-26 and the closed dead end at (1012,1248), way on to the east. Clean.",
"I-10":"Only the way past the passage to 66/5, open, solid sides, fading. Clean."})
pairs=[("north hall",[((941,862),(954,864)),((924,877),(926,887)),((926,907),(926,914)),((940,932),(951,929)),((1035,860),(1044,860)),((1058,878),(1058,886)),((1060,908),(1060,915)),((1031,929),(1042,930))]),
("south-west hall",[((812,1052),(821,1052)),((902,1056),(915,1054)),((798,1070),(798,1078)),((932,1069),(930,1079)),((796,1100),(796,1107)),((930,1099),(930,1106)),((814,1122),(825,1121)),((905,1121),(916,1124))]),
("east hall",[((1133,926),(1146,928)),((1163,924),(1172,924)),((1116,941),(1118,951)),((1186,942),(1186,950)),((1069,990),(1082,992)),((1052,1005),(1054,1015)),((1054,1035),(1054,1042)),((1188,1036),(1188,1043)),((1068,1060),(1079,1057)),((1159,1057),(1170,1058))])]
svg=open('drawing.svg').read()
ends={}
for m in re.finditer(r'<path id="(ledge-[^"]+)"[^>]*data-layer="walls" d="M([^"]+)"',svg):
    pts=[tuple(map(int,q.split(','))) for q in re.findall(r'\d+,\d+',m[2])]
    for e in pts: ends.setdefault(e,[]).append(m[1])
ids=[]
n=0
for h,l in pairs:
    for a,b in l:
        n+=1
        for e in (a,b):
            assert e in ends,(h,e)
            ids+= [i for i in ends[e] if i not in ids]
assert n==26
txt="; ".join(h+": "+", ".join("(%d,%d) to (%d,%d)"%(*a,*b) for a,b in l) for h,l in pairs)
d['new']=[{"role":"cartographer","cell":"H-7/c1","box":[782,846,1198,1140],"ids":ids,"severity":"medium","category":"missing",
"title":"The 26 small bridges have no line along their edge towards the hall",
"text":"At each bridge the ledge line stops on both sides, so the light floor lies between two open line ends and the terrace edge looks broken. At (1040,857) the ends are (1035,860) and (1044,860). The height map has the bridge there about 4 yalm over the corner shelf, so its edge is a drop, and a bridge has solid edges (F-07, W-05). The regeneration ticket asks for the same and says that 66/1 to 66/5, 66/7 and 66/9 have this line (Z-01). Right: on walls, one solid rm-s-wall line along the bridge's inner edge, the long side towards the hall, that joins the two ledge ends and shares their end points. The bridge stays open at its two short ends, where people step on and off, and needs no line on the side of the cliff. The faint lines under it on walls-hidden and the light floors stay as they are. The free ends at the three ramps, at ledge-20 and in the tunnel chambers are right and stay open. The ends to join, "+txt+". Also in: G-7, I-7, F-8, G-8, H-8, I-8, F-9, G-9."}]
d['summary']="The map reads well: three halls with terraces, tunnels between them and six open passages, as the data and the game map have them. The change the regeneration ticket asks for is not in it: all 26 small bridges still lie between open ledge ends. One finding for the cartographer; nothing else is wrong."
json.dump(d,open(p,'w'),indent=1)
print(len(ids),ids)
