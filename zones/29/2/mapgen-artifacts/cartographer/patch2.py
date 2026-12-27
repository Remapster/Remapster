p='scratch/build.py'
s=open(p).read()
s=s.replace("    isl.append(Polygon(g.exterior).simplify(1.1))","""    if g.distance(Point(428,1328))<5: g=g.union(W.intersection(box(418,1316,446,1333)))
    g=max(parts(g.buffer(2).buffer(-2)),key=lambda q:q.area)
    isl.append(Polygon(g.exterior).simplify(1.1))""")
s=s.replace("body=[wall","""for n,(l,w) in enumerate(lines):
    if w!='coast': continue
    c=[tuple(q) for q in l.coords]
    if c[0]==gm[0][0]: c=c[::-1]
    if c[-1]==gm[0][0]:
        if c[0][1]>1400: c=c[1:]
        lines[n]=(LineString(c+gm[0][1:]),w); print('coast joined'); break
gm=gm[1:]
body=[wall""",1)
s+='''
boxes=[[round(g.bounds[0])-2,round(g.bounds[1])-2,round(g.bounds[2])+2,round(g.bounds[3])+2] for g in isl]
H=[{"id":f"island-{i+1}","for":["decorator","reviewer"],"meant":True,"text":"One of the 16 floating islands. No way on foot joins them in the data, so a closed rim with no opening is right.","applies_to":{"box":b}} for i,b in enumerate(boxes)]
H+=[{"id":"central-land","for":["decorator","reviewer"],"text":"Scenery nobody reaches and without floor in the data: only its coast, hill feet and inner cliffs are drawn, with paler lines and no floor (F-03, F-04). The game map tints its low ground like the islands; leaving that out is on purpose, so that the walkable islands stand out. The game map's second line along the hills is left out.","applies_to":{"box":[830,935,1625,1410]}},
{"id":"south-lines","for":["decorator","reviewer"],"text":"The coast south-west of 946,1244 and the open line round 1050,1300 follow the game map alone: the geometry of this map is cut off at y 1248. The other open line ends in the south also stop at that cut, as the game map lets its lines run out.","applies_to":{"box":[830,1240,1525,1410]}},
{"id":"rocks-left-out","for":["decorator","reviewer"],"text":"The floating rocks, the wooded block at 520,1100 to 760,1364 and the island at 448,1352 to 520,1508 have no floor here and are not on the game map, so they are not drawn.","applies_to":{"box":[350,650,1800,1510]}},
{"id":"rims","for":["reviewer"],"text":"Each island's line is the edge of the walkable floor, so the rocky slope outside it, up to about 10 px wide, is left out. The brief's upper-level pieces are turf or rim rocks and are drawn as one floor-L0. Drops that svgq finish reports beside the floor are rocks and notches at the rim.","applies_to":{"box":[350,700,1700,1340]}},
{"id":"zone-markers","for":["decorator","reviewer"],"text":"The two zone markers of the brief, at 655,1097 and 1764,1105, lie in the open air and not on an island. The brief lists no exit, so no rim is opened for them.","applies_to":{"box":[640,1080,1780,1120]}}]
json.dump(H,open('out/handoff.json','w'),indent=1)
open('out/report.md','w').write("""# Report, map 29/2, round r0

There were no remarks and no findings.

- **Islands**: all 16 are drawn as plain natural floor inside one closed rim. The rim is the edge of the walkable floor, smoothed, and checked against the texture map and the game map.
- **Central land**: coast, hill feet, two mesas, the central hole and the north-east bay with their rocks, from the height map. Nobody reaches it and the data has no floor there, so it has pale lines and no floor.
- **From the game map alone**: the south-west coast below y 1248 and one open line round 1050,1300. The geometry of this map ends there.
- **Left out**: floating rocks, the wooded block in the west, the island at 121,348, and the second line the game map draws along the hills.

## Unsure

- Whether the central land should have the floor colour, as its low ground has on the game map.
- Whether the flat invisible sheets are floor. I followed the surveyor and ended the floor at the rim.
- What the two zone markers in the open air mean; the brief lists no exits.
""")
'''
open(p,'w').write(s)
