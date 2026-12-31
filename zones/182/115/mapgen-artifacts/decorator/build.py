import re,json
p='out/decor.svg'; s=open(p).read()
def put(g,rows):
    global s
    m=re.search(r'(<g id="%s"[^>]*>\n).*?(</g>)'%g,s,re.S)
    s=s[:m.start()]+m[1]+''.join(r+'\n' for r in rows)+m[2]+s[m.end():]
def L(i,x1,y1,x2,y2): return f'<line id="{i}" class="rm-s-stair" data-layer="stairs" x1="{x1}" y1="{y1}" x2="{x2}" y2="{y2}"/>'
def flight(n,x1,x2,ys): return [L(f'stairs-{n}-{k+1}',x1,y,x2,y) for k,y in enumerate(ys)]
def pillar(i,x,y): return f'<rect id="{i}" class="rm-f-paper rm-s-building" data-layer="landmarks" x="{x-5}" y="{y-5}" width="10" height="10"/>'
def tree(i,x,y,k):
    w,h=44*k,52*k
    return f'<use id="{i}" href="#rm-tree" data-layer="decorations" x="{x-22*k:.1f}" y="{y-50*k:.1f}" width="{w:.1f}" height="{h:.1f}"/>'
put('walkway-f7',flight('f7',773,795,range(806,923,6)))
put('walkway-i7',flight('i7',1157,1179,range(806,923,6)))
put('walkway-g10',flight('g10',901,923,range(1192,1307,6)))
put('walkway-h10',flight('h10',1029,1051,range(1192,1307,6)))
put('walkway-h7',flight('h7',1029,1051,range(886,923,6)))
r=flight('g13',901,923,range(1574,1617,6)); r[-1]=L('stairs-g13-8',906,1616,923,1616); put('walkway-g13',r)
put('walkway-k5',[L(f'stairs-k5-{k+1}',x,597,x,614 if x==1408 else 619) for k,x in enumerate(range(1366,1409,6))])
put('hall-h11',[pillar('pillar-h11',976,1440)])
put('hall-i8',[pillar('pillar-i8',1104,1056),tree('tree-i8-1',1142,1034,.95),tree('tree-i8-2',1157,1080,.95),tree('tree-i8-3',1051,1077,.9)])
put('hall-e5',[tree('tree-e5-1',674,684,.92),tree('tree-e5-2',706,724,1)])
open(p,'w').write(s)
H=[
{"id":"no-labels","for":["reviewer"],"text":"labels.json is empty on purpose. There is no game map, and the brief names no area of this map. The only exit entry is the Veridical Conflux at (986,1499), a way inside the zone that is a marker in Remapster, so it has no label here (N-01, N-02, T-06).","applies_to":{"box":[640,590,1420,1626]}},
{"id":"trees-in-halls","for":["reviewer"],"text":"The trim takes the trees away, so the texture map shows only bare earth. The 3D view has two trees in the hall at E-5 and three in the hall at I-8, on that earth. They are drawn with the stencil tree, moved up to about 15 px so that no crown crosses a wall. Bushes and grass are left out.","applies_to":{"box":[640,630,1182,1090]}},
{"id":"drops-without-arrow","for":["reviewer"],"text":"The four drops in stops.geojson run along the edges of large invisible planes that nobody is known to reach. None lies at a ledge people jump from, so there is no one-way arrow.","applies_to":{"box":[720,800,1232,1312]}},
{"id":"scenery-left-out","for":["reviewer"],"text":"The halls nobody reaches (H-5, K-6, E-8, F-11, J-10) and the floating islands are not in the floorplan, and no decor stands in for them (T-06). If the editors want them, the cartographer draws them first.","applies_to":{"box":[460,460,1460,1840]}}]
json.dump(H,open('out/handoff.json','w'),indent=1)
open('out/report.md','w').write('''# Walk of Echoes, map 182/115: decorator, round r0

There were no findings and no remarks.

Drawn:
- Stairs: seven flights, on the walkways at F-7, G-10, H-10, I-7, H-7, K-5 and G-13. Their ends come from the height map.
- Landmarks: the two single pillars at H-11 and I-8.
- Decorations: two trees in the hall at E-5 and three in the hall at I-8, where the 3D view has them on bare earth.

Left out:
- Water: the data has none.
- Labels: no source names a place on this map.
- One-way arrows: the drops in the data lie on planes nobody is known to reach.
- The pillar pairs with arches at the mouths of the walkways, as in the cartographer's floorplan.

Unsure:
- Whether the editors want the trees. The rule for a single arena goes by the scenery on the game map, and this map has no game map.
- Whether the halls nobody reaches and the floating islands should show faintly. They are not in the floorplan.
''')
