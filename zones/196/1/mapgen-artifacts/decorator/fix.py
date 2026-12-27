import re,json
p='out/decor.svg'; s=open(p).read()
for i,xs,a,b in(('upper',(984,988,992,996,1000),893,900),('middle',(978,982,986,990),886,893),('foot',(980,984,988),879,886)):
    d=' '.join(f'M{x},{a} L{x},{b}' for x in xs)
    s,n=re.subn(r'(id="stairs\.%s"[^>]* d=")[^"]*'%i, lambda m:m.group(1)+d, s); assert n==1
open(p,'w').write(s)
p='out/labels.json'; d=json.load(open(p))
for l in d['labels']:
    if l['id'].endswith('z5g2'): l['arrow']['length']=112
    else: l['label']['offset']=[-146,-22]
json.dump(d,open(p,'w'),indent=2)
json.dump([
 {"id":"pool-shores","for":["cartographer"],"text":"The floor ends at each pool in an angular shore with a sharp corner at the top: (752, 919) in the west, (1296, 918) in the east. The game map draws both pools round. A softer shore in floor-1, bowed towards the tunnel and running up to the wall, would read better; the water lies under the floor, so the decor cannot round it alone. Small, not urgent. The water and its edge line follow whatever shore is drawn.","applies_to":{"box":[726,912,1322,944]}},
 {"id":"north-door-passages","for":["reviewer"],"text":"The three ways to map 196/15 run on dashed under the north deck and have no arrow or name. The cartographer asked for a passage arrow or link at each. The style guide has none for a passage, and E-04 says that nothing on a map says which map a passage leads to. The game map marks nothing there either.","applies_to":{"box":[944,774,1040,816]}},
 {"id":"oldton-name","for":["reviewer"],"text":"The game map prints no name for the exit to Oldton Movalpolos and draws its way shut. The exit is in the data, so it has its name and arrow. The name stands below grid line 1344: higher up it would touch the entrance tunnel or lie on that line.","applies_to":{"box":[1010,1185,1230,1445]}},
 {"id":"mine-things-left-out","for":["reviewer"],"text":"Rails, carts, the shed roof at (960, 888) and the lookout at (998, 890) are not drawn. The game map shows none of them. The shed roof looks like fanned stairs from above, but is a roof on posts.","applies_to":{"box":[940,810,1053,900]}}
],open('out/handoff.json','w'),indent=2)
open('out/report.md','w').write('''# Report of the decorator, map 196/1, round r0

There were no remarks and no findings.

## Drawn

- **Water**: a pond at the west and at the east end of the long tunnel, in the pond colour as on the game map, cut at the wall, with a thin edge along the shore.
- **Stairs**: the four flights in the great cavern, from the landing at 60 yalm to the floor at 40. The slopes in the tunnels have no treads in the texture and stay plain.
- **Labels**: Konschtat Highlands in two lines as the game map prints it, a little higher so that no grid line runs through it. Oldton Movalpolos, which the game map does not name, below its arrow.
- The game map has no landmarks and no other names.

## Unsure

- The three doors to map 196/15 have no arrow, though the cartographer asked for one: the style guide has none for passages.
- The shore of both ponds is angular, as the floor is. Rounding it is up to the cartographer (handoff `pool-shores`).
- Rails run through most tunnels. They are left out, as on the game map.
''')
