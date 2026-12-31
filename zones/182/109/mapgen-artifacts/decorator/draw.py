import json
S=json.load(open('style/stencils.json'))
o=[]
def stair(id,d): o.append(f'<path id="{id}" data-layer="stairs" class="rm-s-stair" d="{d}"/>')
rng=range(1043,1159,5)
stair('stairs-west',' '.join(f'M877,{y} L899,{y}' for y in rng))
stair('stairs-east',' '.join(f'M1133,{y} L1155,{y}' for y in rng))
stair('stairs-broken-west','M687,1217 L687,1239 M682,1217 L682,1239 M677,1222 L677,1239 M672,1229 L672,1239')
stair('stairs-broken-east','M1261,1157 L1283,1157 M1261,1152 L1283,1152 M1261,1147 L1282,1147 M1261,1142 L1273,1142 M1261,1137 L1270,1137')
def st(id,s,x,y,k,flip=0):
    w,h=S[s]['size_px'];a,b=S[s]['anchor_px']
    f=f' transform="translate({2*x} 0) scale(-1 1)"' if flip else ''
    o.append(f'<use id="{id}" data-layer="decorations" href="#rm-{s}" x="{x-a*k:.1f}" y="{y-b*k:.1f}" width="{w*k:.1f}" height="{h*k:.1f}"{f}/>')
st('tree-middle-1','tree',994,827,1); st('tree-middle-2','tree',1047,811,1.05,1)
st('bush-middle-1','bush-3',1014,850,1); st('bush-middle-2','bush-3',1048,838,.92,1)
st('tree-north-east','tree',1094,762,.95); st('bush-north-east','bush-3',1102,782,.92,1)
st('tree-east-1','tree',1231,896,.9,1); st('bush-east','bush-3',1261,889,.9)
st('tree-east-2','tree',1204,946,.92)
st('tree-south-east','tree',1156,1310,.95); st('bush-south-east','bush-3',1186,1323,.9)
p='out/decor.svg';t=open('decor.svg').read()
i=t.rindex('</g>');open(p,'w').write(t[:i]+'\n'.join(o)+'\n'+t[i:])
json.dump([
 {"id":"stops-below","for":["reviewer"],"meant":True,"text":"No one-way arrows: the blue drops of stops.geojson lie at heights -32 to -56, on planes under the arena (its floor is 0 to -27), or on the outer rim beyond the parapet. None is a ledge in the arena.","applies_to":{"box":[820,770,1340,1140]}},
 {"id":"no-names","for":["reviewer"],"text":"labels.json is empty on purpose: there is no game map, the data names no place in the arena, and the one exit of the brief is the conflux inside it, set by hand, without a zone line (T-06).","applies_to":{"sub_area":"arena"}},
 {"id":"trees-real","for":["reviewer"],"text":"The trees and shrubs are in the data, on the five patches of earth (L-09, seen with mg view). Not every shrub is drawn. The trees at (1231,896) and (1204,946) stand 15 to 32 px from their true trunks, so that their crowns cross no wall and not each other.","applies_to":{"box":[966,705,1284,1335]}},
 {"id":"scenery-not-drawn","for":["reviewer"],"text":"Left out: the spires on the outer rim, the arch over the north arm at about y 646 and the two small braziers at about (996,690) and (1035,690). The first stand outside the rim (T-06), the arch leaves the way open, the braziers are about 2 px wide.","applies_to":{"box":[660,590,1290,990]}}
],open('out/handoff.json','w'),indent=1)
open('out/report.md','w').write('''# Report of the decorator, map 182/109, round r0

No feedback and no findings to answer. There is no game map, so all comes from the texture map, the height map and the 3D view.

Drawn:
- The two long stairs (24 lines each) and the two broken stairs.
- Six broadleaf trees and five shrubs on the five patches of earth. They explain the patches, which could be taken for holes.

Not drawn: water (there is none), one-way arrows (no drop inside the arena), names and exits (none in the data), and the scenery outside the rim.

Unsure of:
- The arch over the north arm and the two braziers by the conflux are left out; an editor may want them as landmarks.
- The trees of the east wing are moved 15 to 32 px from their trunks to keep clear of the wall and of each other.
- A few shrubs of the data are left out for want of room.
''')
