import re,json
p='out/decor.svg'; s=open(p).read()
def fl(x,y): return ' '.join(f'M{x+6*i},{y-2*i} L{x+25+6*i},{y+76-2*i}' for i in range(7))
for i,d in (('stairs-corridor-west',fl(694,1127)),('stairs-corridor-east',fl(781,1098))):
    s,n=re.subn(r'(<path id="%s"[^>]* d=")[^"]*'%i,lambda m:m[1]+d,s); assert n==1
open(p,'w').write(s)
p='out/handoff.json'; h=json.load(open(p))
for e in h:
    if e['id']=='stair-line-spacing':
        e['text']="Each corridor flight has only three step edges in the data, about 18 px apart, and slightly wavy. They are drawn as seven straight lines about 6 px apart over the same stretch, as F-08 asks, so there are more lines than steps. They run from wall to wall on the straightened walls, also across the foot of the piers that the cartographer left out (ticket-2026-12-31). The two steps up to the stage are drawn the same way."
        e['applies_to']['box']=[690,1084,850,1206]
json.dump(h,open(p,'w'),indent=2,ensure_ascii=False)
open('out/report.md','w').write("""# La'Loff Amphitheater (180/102), decorator, r0 of the regeneration ticket

There were no remarks and no open findings for the decorator. The ticket's remark (ticket-2026-12-31) is the cartographer's: the corridor's walls are now straight. This map has no game map, so everything follows the texture map and the height map.

## Changed
- Corridor, F-9: both flights of steps now run from wall to wall on the straightened walls. The west flight has seven lines like the east one; the seventh was left out before because it ran along a pier that is no longer drawn. Its first line moved 2 px west, onto the first real step edge.

## Kept as it was
- Arena: the twelve-sided edge of the stage, its two low rails, and the steps between them.
- Exit label "Ru'Aun Gardens" at the stone door at the west end, on two lines. The door did not change.

## Left out
- Water: the data has none.
- Names inside the map: nothing here names the corridor, the arena or the stage.
- The painted rings and hexagons on the stage floor: they are only its texture.
- Red arrows: `stops.geojson` lists no drop, and people walk up every step.

## Unsure
- The flights have three real step edges each, about 18 px apart. The lines follow the 4 to 6 px of F-08, so they show more lines than there are steps.
- The stage's edge is the thin brown line, so that it does not read as a wall. L-01 gives landmarks the darker `rm-s-building`.
""")
