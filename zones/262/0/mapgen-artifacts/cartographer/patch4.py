s=open('scratch/draw.py').read()
def r(a,b):
    global s
    assert a in s,a; s=s.replace(a,b)
r("(1003,1109),(1000,1099),(993,1093),(987,1093)","(1003,1109),(999,1097),(991,1091),(983,1095)")
r("(555,1302),(546,1304),(540,1309),(540,1315)","(555,1302),(546,1304),(538,1309),(536,1317),(541,1323)")
r("mouths=[]","mouths=[]; TS=[]")
r("        add(o,f'<path id=\"auto\" class=\"rm-s-trail\"","        TS.append(tuple(np.round(o.coords[0])))\n        add(o,f'<path id=\"auto\" class=\"rm-s-trail\"")
r("            add(LineString(pts),f'<path id=\"auto\" class=\"{cl}\"","""            if not closed:
                for e in (0,-1):
                    c=min(TS,key=lambda t:np.hypot(t[0]-pts[e][0],t[1]-pts[e][1]))
                    if 0<np.hypot(c[0]-pts[e][0],c[1]-pts[e][1])<7: pts[e]=c
            add(LineString(pts),f'<path id=\"auto\" class=\"{cl}\"""")
open('scratch/draw.py','w').write(s)
import json
B=[('north-centre',[907,694,1037,1032]),('north',[728,598,877,882]),('south-east',[1195,1173,1387,1395]),('sand-clearing',[752,1334,864,1489]),('exit-z7a2',[907,1094,1165,1427]),('exit-z7a4',[550,848,664,1045]),('exit-z7a6',[557,928,877,1401])]
H=[dict(id='island-'+n,text='This land is parted from the others by the rivers. People cross at the five shallow crossings (doors _7a0 to _7aj) or by boat, so no floor joins it. No mistake.',applies_to={'box':b},meant=True,**{'for':['decorator','reviewer']}) for n,b in B]
def h(i,f,t,b): H.append({'id':i,'for':f,'text':t,'applies_to':{'box':b}})
DR=['decorator','reviewer']
h('land-is-paper',DR,'Only the sunken paths, clearings, landings and beaches are floor, as on the game map. The green land between them (about 11 yalms) has steep banks and stays paper, although the walkable data covers it. The upper step some 10 px behind the shore is left out on purpose: the game map has one line there and nobody walks between the two.',[444,548,1500,1508])
h('landing-shore',DR,'Where a path or beach meets the water the shore is the lighter water edge, not a wall: people step into the water, or a boat, there. The five river crossings lie where two such edges face each other. The water itself is yours: rivers, and the sea in the west and south.',[568,712,1208,1312])
h('coast-south-west',DR,'The data ends straight here. The coast from (524,1440) to (860,1500) is drawn freely, to close the land as the game map does. The game map lets a channel run to the sea between (690,1430) and (720,1500); in the data the river ends at a bank at y 1430, so it is closed here.',[520,1440,864,1526])
h('open-coasts',DR,'The banks end open where the data ends: rivers in the north, west and east, the west coast at (523,1286) and the south-east coast at (1354,1354). Let water fade out there, and land run on behind the south-east coast as on the game map.',[444,580,1500,1430])
h('sand-clearing-added',DR,'The sand clearing and its path are real floor that the game map leaves out (it has trees there). Keep trees off it. The funnel at its south end (828,1486) drops to about -7 yalms and leads to no known floor; it is not marked as a pit.',[752,1334,864,1489])
h('tunnel-ends',DR,'The four exits run through tunnels under the land: dashed covered ways. Past z7a2 and z7a6 the way bends, as the tunnel does, so that it does not cut the coast beside it.',[534,1086,1010,1328])
h('path-width',['reviewer'],'The narrow paths are drawn about 2 to 3 px wider on each side than the reddish ground, up to the bank, so that two walls leave light floor between them as on the game map.',[550,598,1387,1489])
json.dump(H,open('out/handoff.json','w'),indent=1)
open('out/report.md','w').write("""# Foret de Hennetiel, 262/0, round r0

First round: no remarks and no findings to answer.

## What I drew
- Floor: the sunken reddish paths, clearings, landings and beaches, taken from the texture and the heights, then simplified. Walls run along the foot of the bank. The land between stays paper, as the surveyor advised and as on the game map.
- One shore line round the land. Where a path or a beach meets the water it is the lighter water edge.
- The two rocks in the rivers as outlines.
- The first part of the four exit tunnels as covered ways, with a short piece beyond each zone line.

## Moved or left out on purpose
- The traced lines were short pieces along the paths, so the walls are new lines, not traced ones.
- The upper step behind the shore, the small terraces and the rocks on the land are left out.
- The narrow paths are 2 to 3 px wider on each side than the reddish ground.
- The coast from (524,1440) to (860,1500) lies past the end of the data and is drawn freely, after the game map.
- The sand clearing and its path are added; the game map has only trees there.
- The strips along the river mouth at (1156,1340) and (1236,1360) are floor: 0 to 2 yalms high and joined to the beaches.

## Unsure
- Whether people can climb the banks onto the green land. The data says yes, the pictures say no.
- The funnel at the south end of the sand clearing (828,1486): no floor is known below, and it has no mark.
- Whether the lighter shore line is right at the five river crossings, or whether they should be open.
""")
